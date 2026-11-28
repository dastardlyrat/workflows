param(
    [Parameter(Mandatory = $true)]
    [string]$ConfigPath
)

$ErrorActionPreference = 'Stop'

function Resolve-ConfiguredPath {
    param([string]$RawPath, [string]$ProjectRoot)
    if ([IO.Path]::IsPathRooted($RawPath)) {
        return [IO.Path]::GetFullPath($RawPath)
    }
    return [IO.Path]::GetFullPath((Join-Path $ProjectRoot $RawPath))
}

function Test-PathWithin {
    param([string]$ChildPath, [string]$ParentPath)
    $relative = [IO.Path]::GetRelativePath($ParentPath, $ChildPath)
    if ($relative -eq '.') { return $true }
    if ([IO.Path]::IsPathRooted($relative)) { return $false }
    return -not ($relative -eq '..' -or $relative.StartsWith('..' + [IO.Path]::DirectorySeparatorChar))
}

function Test-MetadataOnlyName {
    param([string]$Name, [string[]]$Patterns)
    foreach ($pattern in $Patterns) {
        if ($Name -like $pattern) { return $true }
    }
    return $false
}

$resolvedConfig = (Resolve-Path -LiteralPath $ConfigPath).Path
$configDirectory = Split-Path -Parent $resolvedConfig
$projectRoot = Split-Path -Parent $configDirectory
$config = Get-Content -LiteralPath $resolvedConfig -Raw -Encoding UTF8 | ConvertFrom-Json

$outputRoot = Resolve-ConfiguredPath -RawPath ([string]$config.output_root) -ProjectRoot $projectRoot
$inventoryOutput = Join-Path $outputRoot '01_inventory'
$hashMode = ([string]$config.inventory.hash_mode).ToLowerInvariant()
if ($hashMode -notin @('all', 'candidate_duplicates', 'none')) {
    throw "Unsupported hash mode: $hashMode"
}

$excludeNames = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
foreach ($name in @($config.inventory.exclude_directory_names)) {
    [void]$excludeNames.Add([string]$name)
}
$metadataPatterns = @($config.inventory.metadata_only_filename_patterns | ForEach-Object { [string]$_ })
$followReparsePoints = [bool]$config.inventory.follow_reparse_points

$enabledRoots = @($config.source_roots | Where-Object { $_.enabled -ne $false })
if ($enabledRoots.Count -eq 0) { throw 'No enabled source roots are configured.' }

$resolvedRoots = [System.Collections.Generic.List[object]]::new()
foreach ($entry in $enabledRoots) {
    $rootPath = Resolve-ConfiguredPath -RawPath ([string]$entry.path) -ProjectRoot $projectRoot
    if (-not (Test-Path -LiteralPath $rootPath -PathType Container)) {
        throw "Source root is missing or not a directory: $rootPath"
    }
    if ((Test-PathWithin -ChildPath $outputRoot -ParentPath $rootPath) -or
        (Test-PathWithin -ChildPath $rootPath -ParentPath $outputRoot)) {
        throw "Source and output paths overlap: source=$rootPath output=$outputRoot"
    }
    $resolvedRoots.Add([pscustomobject]@{
        RootId = [string]$entry.root_id
        Path = (Resolve-Path -LiteralPath $rootPath).Path
        Description = [string]$entry.description
    })
}

New-Item -ItemType Directory -Path $inventoryOutput -Force | Out-Null

$directoryRows = [System.Collections.Generic.List[object]]::new()
$fileRows = [System.Collections.Generic.List[object]]::new()
$errorRows = [System.Collections.Generic.List[object]]::new()
$rootRows = [System.Collections.Generic.List[object]]::new()

foreach ($root in $resolvedRoots) {
    $rootStart = Get-Date
    $rootDirectoryCount = 0
    $rootFileCount = 0
    $rootBytes = [int64]0
    $stack = [System.Collections.Generic.Stack[string]]::new()
    $stack.Push($root.Path)

    while ($stack.Count -gt 0) {
        $directoryPath = $stack.Pop()
        $relativeDirectory = [IO.Path]::GetRelativePath($root.Path, $directoryPath)
        if ($relativeDirectory -eq '.') { $relativeDirectory = '' }
        $status = 'readable'
        $errorText = ''
        $children = @()
        try {
            $children = @(Get-ChildItem -LiteralPath $directoryPath -Force -ErrorAction Stop)
        }
        catch {
            $status = 'unreadable'
            $errorText = $_.Exception.Message
            $errorRows.Add([pscustomobject]@{
                RootId = $root.RootId
                RelativePath = $relativeDirectory
                AbsolutePath = $directoryPath
                ItemType = 'directory'
                Stage = 'enumeration'
                Error = $errorText
            })
        }

        $rootDirectoryCount++
        $directoryRows.Add([pscustomobject]@{
            RootId = $root.RootId
            RelativePath = $relativeDirectory
            AbsolutePath = $directoryPath
            AccessStatus = $status
            ImmediateChildCount = $children.Count
            Error = $errorText
        })

        if ($status -ne 'readable') { continue }

        foreach ($child in $children) {
            if ($child.PSIsContainer) {
                if ($excludeNames.Contains($child.Name)) {
                    $relative = [IO.Path]::GetRelativePath($root.Path, $child.FullName)
                    $directoryRows.Add([pscustomobject]@{
                        RootId = $root.RootId
                        RelativePath = $relative
                        AbsolutePath = $child.FullName
                        AccessStatus = 'excluded_by_name'
                        ImmediateChildCount = 0
                        Error = ''
                    })
                    continue
                }
                $isReparse = ($child.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0
                if ($isReparse -and -not $followReparsePoints) {
                    $relative = [IO.Path]::GetRelativePath($root.Path, $child.FullName)
                    $directoryRows.Add([pscustomobject]@{
                        RootId = $root.RootId
                        RelativePath = $relative
                        AbsolutePath = $child.FullName
                        AccessStatus = 'reparse_point_skipped'
                        ImmediateChildCount = 0
                        Error = ''
                    })
                    continue
                }
                $stack.Push($child.FullName)
                continue
            }

            $rootFileCount++
            $rootBytes += [int64]$child.Length
            $relativeFile = [IO.Path]::GetRelativePath($root.Path, $child.FullName)
            $accessStatus = 'readable'
            $fileError = ''
            try {
                $stream = [IO.File]::Open($child.FullName, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite -bor [IO.FileShare]::Delete)
                $stream.Dispose()
            }
            catch {
                $accessStatus = 'unreadable'
                $fileError = $_.Exception.Message
                $errorRows.Add([pscustomobject]@{
                    RootId = $root.RootId
                    RelativePath = $relativeFile
                    AbsolutePath = $child.FullName
                    ItemType = 'file'
                    Stage = 'read_test'
                    Error = $fileError
                })
            }

            $fileRows.Add([pscustomobject]@{
                RootId = $root.RootId
                RelativePath = $relativeFile
                AbsolutePath = $child.FullName
                FileName = $child.Name
                Extension = $child.Extension.ToLowerInvariant()
                Bytes = [int64]$child.Length
                Created = $child.CreationTimeUtc.ToString('o')
                Modified = $child.LastWriteTimeUtc.ToString('o')
                Attributes = $child.Attributes.ToString()
                AccessStatus = $accessStatus
                MetadataOnly = (Test-MetadataOnlyName -Name $child.Name -Patterns $metadataPatterns)
                SHA256 = ''
                DuplicateGroupId = ''
                Error = $fileError
            })
        }
    }

    $rootRows.Add([pscustomobject]@{
        RootId = $root.RootId
        ResolvedPath = $root.Path
        Description = $root.Description
        DirectoryCount = $rootDirectoryCount
        FileCount = $rootFileCount
        TotalBytes = $rootBytes
        Started = $rootStart.ToUniversalTime().ToString('o')
        Completed = (Get-Date).ToUniversalTime().ToString('o')
    })
}

$hashCandidates = @()
if ($hashMode -eq 'all') {
    $hashCandidates = @($fileRows | Where-Object AccessStatus -eq 'readable')
}
elseif ($hashMode -eq 'candidate_duplicates') {
    $hashCandidates = @(
        $fileRows |
            Where-Object AccessStatus -eq 'readable' |
            Group-Object Bytes |
            Where-Object Count -gt 1 |
            ForEach-Object { $_.Group }
    )
}

$hashIndex = 0
foreach ($row in $hashCandidates) {
    $hashIndex++
    try {
        $row.SHA256 = (Get-FileHash -LiteralPath $row.AbsolutePath -Algorithm SHA256 -ErrorAction Stop).Hash.ToUpperInvariant()
    }
    catch {
        $row.AccessStatus = 'hash_error'
        $row.Error = $_.Exception.Message
        $errorRows.Add([pscustomobject]@{
            RootId = $row.RootId
            RelativePath = $row.RelativePath
            AbsolutePath = $row.AbsolutePath
            ItemType = 'file'
            Stage = 'hash'
            Error = $row.Error
        })
    }
    if (($hashIndex % 100) -eq 0) {
        Write-Progress -Activity 'Hashing corpus candidates' -Status "$hashIndex / $($hashCandidates.Count)" -PercentComplete (($hashIndex / [Math]::Max(1, $hashCandidates.Count)) * 100)
    }
}
Write-Progress -Activity 'Hashing corpus candidates' -Completed

$duplicateRows = [System.Collections.Generic.List[object]]::new()
$duplicateGroups = @(
    $fileRows |
        Where-Object { $_.SHA256 } |
        Group-Object SHA256 |
        Where-Object Count -gt 1 |
        Sort-Object Name
)
$duplicateNumber = 0
foreach ($group in $duplicateGroups) {
    $duplicateNumber++
    $groupId = 'DUP-{0:D6}' -f $duplicateNumber
    foreach ($row in $group.Group) {
        $row.DuplicateGroupId = $groupId
        $duplicateRows.Add([pscustomobject]@{
            DuplicateGroupId = $groupId
            SHA256 = $row.SHA256
            Bytes = $row.Bytes
            RootId = $row.RootId
            RelativePath = $row.RelativePath
            AbsolutePath = $row.AbsolutePath
        })
    }
}

$rootRegistryPath = Join-Path $inventoryOutput 'root_registry.csv'
$directoryPath = Join-Path $inventoryOutput 'directory_access.csv'
$manifestPath = Join-Path $inventoryOutput 'file_manifest.csv'
$duplicatesPath = Join-Path $inventoryOutput 'duplicate_groups.csv'
$errorsPath = Join-Path $inventoryOutput 'inventory_errors.csv'
$summaryPath = Join-Path $inventoryOutput 'inventory_summary.json'

$rootRows | Export-Csv -LiteralPath $rootRegistryPath -NoTypeInformation -Encoding UTF8
$directoryRows | Export-Csv -LiteralPath $directoryPath -NoTypeInformation -Encoding UTF8
$fileRows | Sort-Object RootId, RelativePath | Export-Csv -LiteralPath $manifestPath -NoTypeInformation -Encoding UTF8
$duplicateRows | Export-Csv -LiteralPath $duplicatesPath -NoTypeInformation -Encoding UTF8
$errorRows | Export-Csv -LiteralPath $errorsPath -NoTypeInformation -Encoding UTF8

$extensionSummary = @(
    $fileRows |
        Group-Object Extension |
        Sort-Object Count -Descending |
        ForEach-Object {
            [ordered]@{
                extension = $_.Name
                files = $_.Count
                bytes = [int64](($_.Group | Measure-Object Bytes -Sum).Sum)
            }
        }
)

$summary = [ordered]@{
    config_path = $resolvedConfig
    output_root = $outputRoot
    completed_utc = (Get-Date).ToUniversalTime().ToString('o')
    hash_mode = $hashMode
    follow_reparse_points = $followReparsePoints
    roots = @($rootRows)
    totals = [ordered]@{
        directories_reported = $directoryRows.Count
        files = $fileRows.Count
        bytes = [int64](($fileRows | Measure-Object Bytes -Sum).Sum)
        readable_files = @($fileRows | Where-Object AccessStatus -eq 'readable').Count
        unreadable_or_error_files = @($fileRows | Where-Object AccessStatus -ne 'readable').Count
        metadata_only_files = @($fileRows | Where-Object MetadataOnly -eq $true).Count
        hashed_files = @($fileRows | Where-Object SHA256).Count
        duplicate_groups = $duplicateGroups.Count
        files_in_duplicate_groups = $duplicateRows.Count
        errors = $errorRows.Count
    }
    by_extension = $extensionSummary
    outputs = [ordered]@{
        root_registry = $rootRegistryPath
        directory_access = $directoryPath
        file_manifest = $manifestPath
        duplicate_groups = $duplicatesPath
        inventory_errors = $errorsPath
    }
}

$summary | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $summaryPath -Encoding UTF8
$summary | ConvertTo-Json -Depth 8

