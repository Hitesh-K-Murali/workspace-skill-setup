<#
.SYNOPSIS
  Link every kit skill into ~/.claude/skills as a directory junction, so every
  project in the workspace (git repo or not) sees the same skills.

.DESCRIPTION
  Junctions need no admin rights or Developer Mode. Each link points back into
  _kit/skills, so editing a kit skill updates it everywhere at once. Re-run after
  adding, renaming, or removing a skill; stale links into the kit are removed.
  Existing folders or links that point elsewhere are never touched.

.EXAMPLE
  powershell -ExecutionPolicy Bypass -File C:\Users\hibub\workspace\_kit\scripts\link-skills.ps1 -DryRun
  powershell -ExecutionPolicy Bypass -File C:\Users\hibub\workspace\_kit\scripts\link-skills.ps1
  powershell -ExecutionPolicy Bypass -File C:\Users\hibub\workspace\_kit\scripts\link-skills.ps1 -Unlink
#>
param(
    [switch]$Unlink,
    [switch]$DryRun,
    # Where the links go. Override only to test the script against a scratch folder.
    [string]$Destination = (Join-Path $HOME '.claude\skills')
)

$ErrorActionPreference = 'Stop'
$source = (Resolve-Path (Join-Path $PSScriptRoot '..\skills')).Path
$dest = $Destination

function Get-LinkTarget($item) {
    if (-not $item.LinkType) { return $null }
    return [string]($item.Target | Select-Object -First 1)
}

function Remove-Link([string]$path) {
    # rmdir removes only the junction itself, never the files it points at.
    if ($DryRun) { Write-Host "  would unlink $path"; return }
    cmd /c rmdir "$path" | Out-Null
    Write-Host "  unlinked $path"
}

if (-not (Test-Path $dest)) {
    if ($DryRun) { Write-Host "would create $dest" }
    else { New-Item -ItemType Directory -Path $dest | Out-Null }
}

# Links in ~/.claude/skills that point into the kit: remove when unlinking or stale.
if (Test-Path $dest) {
    foreach ($item in Get-ChildItem -Path $dest -Force -Directory) {
        $target = Get-LinkTarget $item
        if (-not $target -or -not $target.StartsWith($source, [StringComparison]::OrdinalIgnoreCase)) { continue }
        if ($Unlink -or -not (Test-Path (Join-Path $target 'SKILL.md'))) { Remove-Link $item.FullName }
    }
}
if ($Unlink) { exit 0 }

$linked = 0; $kept = 0; $skipped = 0
foreach ($skill in Get-ChildItem -Path $source -Directory) {
    $link = Join-Path $dest $skill.Name
    if (Test-Path $link) {
        $target = Get-LinkTarget (Get-Item $link -Force)
        if ($target -and $target.TrimEnd('\') -ieq $skill.FullName.TrimEnd('\')) { $kept++; continue }
        Write-Warning "$link already exists and is not this kit's link; left alone. Rename one of them."
        $skipped++
        continue
    }
    if ($DryRun) { Write-Host "  would link $link -> $($skill.FullName)" }
    else {
        New-Item -ItemType Junction -Path $link -Target $skill.FullName | Out-Null
        Write-Host "  linked $($skill.Name)"
    }
    $linked++
}
Write-Host "link-skills: $linked linked, $kept already linked, $skipped skipped$(if ($DryRun) { ' (dry run)' })"
