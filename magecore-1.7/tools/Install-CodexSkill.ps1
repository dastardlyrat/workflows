[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string]$CorePath = (Split-Path -Parent $PSScriptRoot),
    [string]$SkillsRoot
)

$ErrorActionPreference = 'Stop'
$resolvedCore = (Resolve-Path -LiteralPath $CorePath).Path
$sourceSkill = Join-Path $resolvedCore 'adapters/codex/mage-core'
if (-not (Test-Path -LiteralPath (Join-Path $sourceSkill 'SKILL.md') -PathType Leaf)) {
    throw "MAGE skill is missing: $sourceSkill"
}

if (-not $SkillsRoot) {
    if ($env:CODEX_HOME) { $SkillsRoot = Join-Path $env:CODEX_HOME 'skills' }
    else { $SkillsRoot = Join-Path $env:USERPROFILE '.codex/skills' }
}

if (-not (Test-Path -LiteralPath $SkillsRoot -PathType Container)) {
    throw "Codex skills directory does not exist: $SkillsRoot"
}

$resolvedSkillsRoot = (Resolve-Path -LiteralPath $SkillsRoot).Path
$target = Join-Path $resolvedSkillsRoot 'mage-core'
if (Test-Path -LiteralPath $target) {
    $existing = Get-Item -LiteralPath $target -Force
    $targets = @($existing.Target | ForEach-Object { [string]$_ })
    if ($existing.LinkType -eq 'Junction' -and $targets -contains $sourceSkill) {
        [pscustomobject]@{ installed = $true; changed = $false; target = $target; source = $sourceSkill } | ConvertTo-Json
        exit 0
    }
    throw "A different skill already exists at $target. It was not changed."
}

if ($PSCmdlet.ShouldProcess($target, "Create a directory junction to $sourceSkill")) {
    New-Item -ItemType Junction -Path $target -Target $sourceSkill | Out-Null
}

[pscustomobject]@{
    installed = -not $WhatIfPreference
    changed = -not $WhatIfPreference
    target = $target
    source = $sourceSkill
} | ConvertTo-Json

