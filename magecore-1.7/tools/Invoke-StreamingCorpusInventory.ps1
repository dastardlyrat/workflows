[CmdletBinding()]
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

function Test-ExcludedDirectoryName {
    param(
        [string]$Name,
        [System.Collections.Generic.HashSet[string]]$ExactNames,
        [string[]]$Patterns
    )
    if ($ExactNames.Contains($Name)) { return $true }
    foreach ($pattern in $Patterns) {
        if ($Name -like $pattern) { return $true }
    }
    return $false
}

function Write-CsvRow {
    param(
        [Parameter(Mandatory = $true)]
        [IO.StreamWriter]$Writer,
        [Parameter(Mandatory = $true)]
        [AllowEmptyCollection()]
        [object[]]$Values
    )
    $escaped = foreach ($value in $Values) {
        $rendered = if ($null -eq $value) { '' } else { [string]$value }
        '"' + $rendered.Replace('"', '""') + '"'
    }
    $Writer.WriteLine(($escaped -join ','))
}

function Write-Checkpoint {
    param(
        [string]$Path,
        [string]$Status,
        [string]$RootId,
        [string]$CurrentDirectory,
        [long]$Directories,
        [long]$Files,
        [long]$Bytes,
        [long]$Errors
    )
    [ordered]@{
        status = $Status
        root_id = $RootId
        current_directory = $CurrentDirectory
        directories_reported = $Directories
        files_reported = $Files
        bytes_reported = $Bytes
        errors_reported = $Errors
        updated_utc = (Get-Date).ToUniversalTime().ToString('o')
    } | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $Path -Encoding UTF8
}

$resolvedConfig = (Resolve-Path -LiteralPath $ConfigPath).Path
$configDirectory = Split-Path -Parent $resolvedConfig
$projectRoot = Split-Path -Parent $configDirectory
$config = Get-Content -LiteralPath $resolvedConfig -Raw -Encoding UTF8 | ConvertFrom-Json

$outputRoot = Resolve-ConfiguredPath -RawPath ([string]$config.output_root) -ProjectRoot $projectRoot
$inventoryOutput = Join-Path $outputRoot '01_inventory'
$hashMode = ([string]$config.inventory.hash_mode).ToLowerInvariant()
if ($hashMode -ne 'none') {
    throw 'The streaming privacy inventory currently requires inventory.hash_mode to be none.'
}

$excludeNames = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
foreach ($name in @($config.inventory.exclude_directory_names)) {
    [void]$excludeNames.Add([string]$name)
}
$metadataPatterns = @($config.inventory.metadata_only_filename_patterns | ForEach-Object { [string]$_ })
$excludeDirectoryPatterns = @($config.inventory.exclude_directory_patterns | ForEach-Object { [string]$_ })
$followReparsePoints = [bool]$config.inventory.follow_reparse_points
if ($followReparsePoints) { throw 'Streaming privacy inventory refuses to follow reparse points.' }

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

$rootRegistryPath = Join-Path $inventoryOutput 'root_registry.csv'
$directoryPath = Join-Path $inventoryOutput 'directory_access.csv'
$manifestPath = Join-Path $inventoryOutput 'file_manifest.csv'
$duplicatesPath = Join-Path $inventoryOutput 'duplicate_groups.csv'
$errorsPath = Join-Path $inventoryOutput 'inventory_errors.csv'
$summaryPath = Join-Path $inventoryOutput 'inventory_summary.json'
$checkpointPath = Join-Path $inventoryOutput 'inventory_checkpoint.json'

$materialOutputs = @($rootRegistryPath, $directoryPath, $manifestPath, $duplicatesPath, $errorsPath, $summaryPath)
foreach ($path in $materialOutputs) {
    if (Test-Path -LiteralPath $path) {
        throw "Refusing to overwrite an existing inventory output: $path"
    }
}

$utf8NoBom = [Text.UTF8Encoding]::new($false)
$rootWriter = [IO.StreamWriter]::new($rootRegistryPath, $false, $utf8NoBom)
$directoryWriter = [IO.StreamWriter]::new($directoryPath, $false, $utf8NoBom)
$manifestWriter = [IO.StreamWriter]::new($manifestPath, $false, $utf8NoBom)
$duplicateWriter = [IO.StreamWriter]::new($duplicatesPath, $false, $utf8NoBom)
$errorWriter = [IO.StreamWriter]::new($errorsPath, $false, $utf8NoBom)

$rootRows = [System.Collections.Generic.List[object]]::new()
$extensionCounts = @{}
$directoryCount = [long]0
$fileCount = [long]0
$totalBytes = [long]0
$readableFiles = [long]0
$nonreadableFiles = [long]0
$metadataOnlyFiles = [long]0
$reparseFilesSkipped = [long]0
$errorCount = [long]0

try {
    Write-CsvRow $rootWriter @('RootId', 'ResolvedPath', 'Description', 'DirectoryCount', 'FileCount', 'TotalBytes', 'Started', 'Completed')
    Write-CsvRow $directoryWriter @('RootId', 'RelativePath', 'AbsolutePath', 'AccessStatus', 'ImmediateChildCount', 'Error')
    Write-CsvRow $manifestWriter @('RootId', 'RelativePath', 'AbsolutePath', 'FileName', 'Extension', 'Bytes', 'Created', 'Modified', 'Attributes', 'AccessStatus', 'MetadataOnly', 'SHA256', 'DuplicateGroupId', 'Error')
    Write-CsvRow $duplicateWriter @('DuplicateGroupId', 'SHA256', 'Bytes', 'RootId', 'RelativePath', 'AbsolutePath')
    Write-CsvRow $errorWriter @('RootId', 'RelativePath', 'AbsolutePath', 'ItemType', 'Stage', 'Error')

    foreach ($root in $resolvedRoots) {
        $rootStart = Get-Date
        $rootDirectoryCount = [long]0
        $rootFileCount = [long]0
        $rootBytes = [long]0
        $stack = [System.Collections.Generic.Stack[string]]::new()
        $stack.Push($root.Path)

        while ($stack.Count -gt 0) {
            $directoryAbsolutePath = $stack.Pop()
            $relativeDirectory = [IO.Path]::GetRelativePath($root.Path, $directoryAbsolutePath)
            if ($relativeDirectory -eq '.') { $relativeDirectory = '' }
            $status = 'readable'
            $errorText = ''
            $children = @()
            try {
                $children = @(Get-ChildItem -LiteralPath $directoryAbsolutePath -Force -ErrorAction Stop)
            }
            catch {
                $status = 'unreadable'
                $errorText = $_.Exception.Message
                $errorCount++
                Write-CsvRow $errorWriter @($root.RootId, $relativeDirectory, $directoryAbsolutePath, 'directory', 'enumeration', $errorText)
            }

            $rootDirectoryCount++
            $directoryCount++
            Write-CsvRow $directoryWriter @($root.RootId, $relativeDirectory, $directoryAbsolutePath, $status, $children.Count, $errorText)

            if ($status -eq 'readable') {
                foreach ($child in $children) {
                    $isReparse = ($child.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0
                    if ($child.PSIsContainer) {
                        $relative = [IO.Path]::GetRelativePath($root.Path, $child.FullName)
                        if (Test-ExcludedDirectoryName -Name $child.Name -ExactNames $excludeNames -Patterns $excludeDirectoryPatterns) {
                            $rootDirectoryCount++
                            $directoryCount++
                            Write-CsvRow $directoryWriter @($root.RootId, $relative, $child.FullName, 'excluded_by_name', 0, '')
                            continue
                        }
                        if ($isReparse) {
                            $rootDirectoryCount++
                            $directoryCount++
                            Write-CsvRow $directoryWriter @($root.RootId, $relative, $child.FullName, 'reparse_point_skipped', 0, '')
                            continue
                        }
                        $stack.Push($child.FullName)
                        continue
                    }

                    $rootFileCount++
                    $fileCount++
                    $size = [long]$child.Length
                    $rootBytes += $size
                    $totalBytes += $size
                    $relativeFile = [IO.Path]::GetRelativePath($root.Path, $child.FullName)
                    $extension = $child.Extension.ToLowerInvariant()
                    $metadataOnly = Test-MetadataOnlyName -Name $child.Name -Patterns $metadataPatterns
                    $accessStatus = 'readable'
                    $fileError = ''

                    if ($metadataOnly) {
                        $metadataOnlyFiles++
                        $accessStatus = 'metadata_only_not_opened'
                    }
                    elseif ($isReparse) {
                        $reparseFilesSkipped++
                        $accessStatus = 'reparse_point_skipped'
                    }
                    else {
                        try {
                            $stream = [IO.File]::Open($child.FullName, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite -bor [IO.FileShare]::Delete)
                            $stream.Dispose()
                        }
                        catch {
                            $accessStatus = 'unreadable'
                            $fileError = $_.Exception.Message
                            $errorCount++
                            Write-CsvRow $errorWriter @($root.RootId, $relativeFile, $child.FullName, 'file', 'read_test', $fileError)
                        }
                    }

                    if ($accessStatus -eq 'readable') { $readableFiles++ } else { $nonreadableFiles++ }
                    Write-CsvRow $manifestWriter @(
                        $root.RootId,
                        $relativeFile,
                        $child.FullName,
                        $child.Name,
                        $extension,
                        $size,
                        $child.CreationTimeUtc.ToString('o'),
                        $child.LastWriteTimeUtc.ToString('o'),
                        $child.Attributes.ToString(),
                        $accessStatus,
                        $metadataOnly.ToString().ToLowerInvariant(),
                        '',
                        '',
                        $fileError
                    )

                    if (-not $extensionCounts.ContainsKey($extension)) {
                        $extensionCounts[$extension] = [ordered]@{ files = [long]0; bytes = [long]0 }
                    }
                    $extensionCounts[$extension].files++
                    $extensionCounts[$extension].bytes += $size
                }
            }

            if (($directoryCount % 250) -eq 0) {
                $directoryWriter.Flush()
                $manifestWriter.Flush()
                $errorWriter.Flush()
                Write-Checkpoint -Path $checkpointPath -Status 'IN_PROGRESS' -RootId $root.RootId -CurrentDirectory $relativeDirectory -Directories $directoryCount -Files $fileCount -Bytes $totalBytes -Errors $errorCount
                Write-Progress -Activity 'Streaming corpus inventory' -Status "$directoryCount directories; $fileCount files" -PercentComplete -1
            }
        }

        $rootCompleted = Get-Date
        $rootRow = [pscustomobject]@{
            RootId = $root.RootId
            ResolvedPath = $root.Path
            Description = $root.Description
            DirectoryCount = $rootDirectoryCount
            FileCount = $rootFileCount
            TotalBytes = $rootBytes
            Started = $rootStart.ToUniversalTime().ToString('o')
            Completed = $rootCompleted.ToUniversalTime().ToString('o')
        }
        $rootRows.Add($rootRow)
        Write-CsvRow $rootWriter @($rootRow.RootId, $rootRow.ResolvedPath, $rootRow.Description, $rootRow.DirectoryCount, $rootRow.FileCount, $rootRow.TotalBytes, $rootRow.Started, $rootRow.Completed)
        $rootWriter.Flush()
    }

    $extensionSummary = @(
        foreach ($key in $extensionCounts.Keys) {
            [ordered]@{
                extension = $key
                files = [long]$extensionCounts[$key].files
                bytes = [long]$extensionCounts[$key].bytes
            }
        }
    ) | Sort-Object files -Descending

    $summary = [ordered]@{
        config_path = $resolvedConfig
        output_root = $outputRoot
        completed_utc = (Get-Date).ToUniversalTime().ToString('o')
        inventory_mode = 'streaming_privacy_safe'
        hash_mode = 'none'
        follow_reparse_points = $false
        roots = @($rootRows)
        totals = [ordered]@{
            directories_reported = $directoryCount
            files = $fileCount
            bytes = $totalBytes
            readable_files = $readableFiles
            unreadable_or_error_files = $nonreadableFiles
            metadata_only_files = $metadataOnlyFiles
            reparse_files_skipped = $reparseFilesSkipped
            hashed_files = 0
            duplicate_groups = 0
            files_in_duplicate_groups = 0
            errors = $errorCount
        }
        by_extension = $extensionSummary
        outputs = [ordered]@{
            root_registry = $rootRegistryPath
            directory_access = $directoryPath
            file_manifest = $manifestPath
            duplicate_groups = $duplicatesPath
            inventory_errors = $errorsPath
            checkpoint = $checkpointPath
        }
    }

    $summary | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $summaryPath -Encoding UTF8
    Write-Checkpoint -Path $checkpointPath -Status 'COMPLETE' -RootId '' -CurrentDirectory '' -Directories $directoryCount -Files $fileCount -Bytes $totalBytes -Errors $errorCount
    Write-Progress -Activity 'Streaming corpus inventory' -Completed
    $summary | ConvertTo-Json -Depth 8
}
finally {
    foreach ($writer in @($rootWriter, $directoryWriter, $manifestWriter, $duplicateWriter, $errorWriter)) {
        if ($null -ne $writer) { $writer.Dispose() }
    }
}
