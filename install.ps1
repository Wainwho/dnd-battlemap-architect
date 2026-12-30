<#
.SYNOPSIS
    Installs the dnd-battlemap-architect skill or Antigravity plugin locally.

.EXAMPLE
    .\install.ps1 -Target antigravity
    .\install.ps1 -Target claude -Scope user
    .\install.ps1 -Target agents -Scope project
    .\install.ps1 -Target all
#>

[CmdletBinding()]
param(
    [ValidateSet("antigravity", "claude", "agents", "codex", "gemini", "cursor", "all")]
    [string]$Target = "agents",

    [ValidateSet("user", "project")]
    [string]$Scope = "user"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$SkillName = "dnd-battlemap-architect"
$RepoRoot = $PSScriptRoot
$SkillSrc = Join-Path $RepoRoot "skills\$SkillName"

if (-not (Test-Path (Join-Path $SkillSrc "SKILL.md"))) {
    throw "Cannot find '$SkillSrc\SKILL.md'. Run this script from the repository root."
}

$BaseDir = if ($Scope -eq "project") { (Get-Location).Path } else { $HOME }

function Install-SkillDirectory {
    param([string]$Destination)
    $parent = Split-Path -Parent $Destination
    New-Item -ItemType Directory -Force -Path $parent | Out-Null
    if (Test-Path $Destination) {
        Remove-Item -Recurse -Force $Destination
    }
    Copy-Item -Recurse -Force $SkillSrc $Destination
    Write-Host "Installed skill -> $Destination" -ForegroundColor Green
}

function Install-AntigravityPlugin {
    $pluginDest = if ($Scope -eq "project") {
        Join-Path $BaseDir ".agents\plugins\$SkillName"
    } else {
        Join-Path $HOME ".gemini\config\plugins\$SkillName"
    }

    $skillsDest = Join-Path $pluginDest "skills\$SkillName"
    New-Item -ItemType Directory -Force -Path (Join-Path $pluginDest "skills") | Out-Null
    Copy-Item -Force (Join-Path $RepoRoot "plugin.json") (Join-Path $pluginDest "plugin.json")
    Copy-Item -Force (Join-Path $RepoRoot "README.md") (Join-Path $pluginDest "README.md")
    if (Test-Path $skillsDest) {
        Remove-Item -Recurse -Force $skillsDest
    }
    Copy-Item -Recurse -Force $SkillSrc $skillsDest
    Write-Host "Installed Antigravity plugin -> $pluginDest" -ForegroundColor Green
}

switch ($Target) {
    "antigravity" { Install-AntigravityPlugin }
    "claude"      { Install-SkillDirectory (Join-Path $BaseDir ".claude\skills\$SkillName") }
    "agents"      { Install-SkillDirectory (Join-Path $BaseDir ".agents\skills\$SkillName") }
    "codex"       { Install-SkillDirectory (Join-Path $BaseDir ".codex\skills\$SkillName") }
    "gemini"      { Install-SkillDirectory (Join-Path $BaseDir ".gemini\skills\$SkillName") }
    "cursor"      { Install-SkillDirectory (Join-Path $BaseDir ".cursor\skills\$SkillName") }
    "all" {
        Install-AntigravityPlugin
        Install-SkillDirectory (Join-Path $BaseDir ".claude\skills\$SkillName")
        Install-SkillDirectory (Join-Path $BaseDir ".agents\skills\$SkillName")
    }
}

Write-Host "Done! Start a new turn or reload your agent to use '$SkillName'." -ForegroundColor Cyan
