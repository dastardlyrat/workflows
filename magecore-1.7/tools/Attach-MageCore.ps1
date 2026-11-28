[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectPath,
    [string]$CorePath = (Split-Path -Parent $PSScriptRoot),
    [switch]$Force
)

$ErrorActionPreference = 'Stop'

function Resolve-ExistingDirectory {
    param([Parameter(Mandatory = $true)][string]$LiteralPath)

    if (-not (Test-Path -LiteralPath $LiteralPath -PathType Container)) {
        throw "Directory does not exist: $LiteralPath"
    }
    return (Resolve-Path -LiteralPath $LiteralPath).Path
}

$resolvedProject = Resolve-ExistingDirectory -LiteralPath $ProjectPath
$resolvedCore = Resolve-ExistingDirectory -LiteralPath $CorePath
$coreManifestPath = Join-Path $resolvedCore 'mage-core.json'

if (-not (Test-Path -LiteralPath $coreManifestPath -PathType Leaf)) {
    throw "MAGE core manifest is missing: $coreManifestPath"
}

$coreManifest = Get-Content -LiteralPath $coreManifestPath -Raw | ConvertFrom-Json
if ($coreManifest.core_id -ne 'mage-core' -or -not $coreManifest.version) {
    throw "Invalid MAGE core manifest: $coreManifestPath"
}

$projectLeaf = Split-Path -Leaf $resolvedProject
$projectId = ($projectLeaf.ToLowerInvariant() -replace '[^a-z0-9._-]', '-').Trim('-')
if (-not $projectId) { $projectId = 'project' }

$mageDirectory = Join-Path $resolvedProject '.mage'
$descriptorPath = Join-Path $mageDirectory 'project.json'
if ((Test-Path -LiteralPath $descriptorPath -PathType Leaf) -and -not $Force) {
    throw "MAGE descriptor already exists. Re-run with -Force only after reviewing it: $descriptorPath"
}

$descriptor = [ordered]@{
    schema_version = '0.1'
    osg_contract = 'OSG-3'
    project = [ordered]@{ id = $projectId; root = $resolvedProject }
    core = [ordered]@{ id = 'mage-core'; path = $resolvedCore; version = [string]$coreManifest.version }
    attachment = [ordered]@{ mode = 'reference'; created_utc = [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ') }
    authority = [ordered]@{
        external_scope = 'deny_unlisted'
        destructive_actions = 'explicit_confirmation'
        model_role = 'advisory'
    }
    paths = [ordered]@{ state = '.mage/state'; output = '.mage/output' }
}

if ($PSCmdlet.ShouldProcess($descriptorPath, 'Attach MAGE Core by writing a version-pinned project descriptor')) {
    if (-not (Test-Path -LiteralPath $mageDirectory -PathType Container)) {
        New-Item -ItemType Directory -Path $mageDirectory | Out-Null
    }
    $descriptor | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $descriptorPath -Encoding utf8
}

[pscustomobject]@{
    attached = -not $WhatIfPreference
    descriptor = $descriptorPath
    project = $resolvedProject
    core = $resolvedCore
    version = [string]$coreManifest.version
    osg_contract = 'OSG-3'
} | ConvertTo-Json -Depth 4

