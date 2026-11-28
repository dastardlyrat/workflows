[CmdletBinding()]
param(
    [string]$CorePath = (Split-Path -Parent $PSScriptRoot),
    [string]$ProjectPath
)

$ErrorActionPreference = 'Stop'
$errors = [System.Collections.Generic.List[string]]::new()
$warnings = [System.Collections.Generic.List[string]]::new()

if (-not (Test-Path -LiteralPath $CorePath -PathType Container)) {
    $errors.Add("Core directory does not exist: $CorePath")
    $resolvedCore = $CorePath
} else {
    $resolvedCore = (Resolve-Path -LiteralPath $CorePath).Path
}

$manifestPath = Join-Path $resolvedCore 'mage-core.json'
$manifest = $null
if (-not (Test-Path -LiteralPath $manifestPath -PathType Leaf)) {
    $errors.Add("Missing core manifest: $manifestPath")
} else {
    try { $manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json }
    catch { $errors.Add("Invalid core manifest JSON: $($_.Exception.Message)") }
}

if ($manifest) {
    if ($manifest.core_id -ne 'mage-core') { $errors.Add('core_id must be mage-core') }
    if (-not $manifest.version) { $errors.Add('core version is missing') }
    if ($manifest.contract.id -ne 'OSG-3') { $errors.Add('contract id must be OSG-3') }
    if ($manifest.contract.name -ne 'Overlay System Gestalt') { $errors.Add('contract name must be Overlay System Gestalt') }
    if ($manifest.contract.acronym_expansion_status -ne 'USER_DECLARED') { $errors.Add('OSG expansion status must be USER_DECLARED') }
    if ($manifest.contract.suffix -ne '3') { $errors.Add('contract suffix must be 3') }
    if ($manifest.contract.suffix_meaning_status -ne 'USER_DECLARED') { $errors.Add('OSG suffix meaning status must be USER_DECLARED') }
    if ($manifest.contract.suffix_meaning.mode -ne 'MULTIVALENT') { $errors.Add('OSG suffix meaning mode must be MULTIVALENT') }
    if (@($manifest.contract.suffix_meaning.meanings).Count -lt 2) { $errors.Add('OSG suffix must retain both declared meanings') }
    if ($manifest.contract.suffix_meaning.technical_mapping_status -ne 'UNRESOLVED') { $errors.Add('OSG technical lineage mapping must remain UNRESOLVED') }
    $manifestPaths = @($manifest.contract.path, $manifest.attachment_schema, $manifest.codex_skill, $manifest.mining_protocol)
    if ($manifest.tools) {
        $manifestPaths += @($manifest.tools.PSObject.Properties | ForEach-Object { [string]$_.Value })
    }
    foreach ($relative in $manifestPaths) {
        if (-not $relative) {
            $errors.Add('Core manifest contains an empty required path')
            continue
        }
        $candidate = Join-Path $resolvedCore ([string]$relative)
        if (-not (Test-Path -LiteralPath $candidate)) { $errors.Add("Core manifest target is missing: $candidate") }
    }
}

$skillPath = Join-Path $resolvedCore 'adapters/codex/mage-core/SKILL.md'
if (Test-Path -LiteralPath $skillPath -PathType Leaf) {
    if ((Get-Content -LiteralPath $skillPath -Raw) -match '\[TODO') {
        $errors.Add("Codex skill still contains a TODO marker: $skillPath")
    }
} else {
    $errors.Add("Codex skill is missing: $skillPath")
}

$projectResult = $null
if ($ProjectPath) {
    if (-not (Test-Path -LiteralPath $ProjectPath -PathType Container)) {
        $errors.Add("Project directory does not exist: $ProjectPath")
    } else {
        $resolvedProject = (Resolve-Path -LiteralPath $ProjectPath).Path
        $descriptorPath = Join-Path $resolvedProject '.mage/project.json'
        if (-not (Test-Path -LiteralPath $descriptorPath -PathType Leaf)) {
            $errors.Add("Project is not attached: $descriptorPath")
        } else {
            try {
                $descriptorRaw = Get-Content -LiteralPath $descriptorPath -Raw
                $schemaPath = Join-Path $resolvedCore 'schemas/mage-project.schema.json'
                if (-not (Test-Path -LiteralPath $schemaPath -PathType Leaf)) {
                    $errors.Add("Project descriptor schema is missing: $schemaPath")
                } else {
                    try {
                        if (-not ($descriptorRaw | Test-Json -SchemaFile $schemaPath -ErrorAction Stop)) {
                            $errors.Add("Project descriptor does not conform to schema: $descriptorPath")
                        }
                    } catch {
                        $errors.Add("Project descriptor schema validation failed: $($_.Exception.Message)")
                    }
                }
                $descriptor = $descriptorRaw | ConvertFrom-Json
                if ($descriptor.schema_version -ne '0.1') { $errors.Add('Project descriptor schema_version must be 0.1') }
                if ($descriptor.osg_contract -ne 'OSG-3') { $errors.Add('Project descriptor osg_contract must be OSG-3') }
                if ($descriptor.project.root -ne $resolvedProject) { $errors.Add('Project descriptor root does not match the resolved project path') }
                if ($manifest -and $descriptor.core.version -ne $manifest.version) {
                    $errors.Add("Pinned core version $($descriptor.core.version) does not match live core version $($manifest.version)")
                }
                if ($descriptor.core.path -ne $resolvedCore) { $warnings.Add('Project descriptor points to a different MAGE core path') }
                if ($descriptor.authority.model_role -ne 'advisory') { $errors.Add('Project descriptor model role must be advisory') }
                $projectResult = [ordered]@{ descriptor = $descriptorPath; attached = $true }
            } catch {
                $errors.Add("Invalid project descriptor JSON: $($_.Exception.Message)")
            }
        }
    }
}

$result = [ordered]@{
    valid = ($errors.Count -eq 0)
    core = $resolvedCore
    version = if ($manifest) { [string]$manifest.version } else { $null }
    osg_contract = if ($manifest) { [string]$manifest.contract.id } else { $null }
    project = $projectResult
    warnings = @($warnings)
    errors = @($errors)
}

$result | ConvertTo-Json -Depth 6
if ($errors.Count -gt 0) { exit 2 }
