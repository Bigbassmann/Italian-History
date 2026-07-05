# Create Desktop shortcut for Campania History Viewer
$root = Split-Path $PSScriptRoot -Parent
$launcher = Join-Path $root "Start-Italian-History.ps1"
$desktop = [Environment]::GetFolderPath("Desktop")
$shortcutPath = Join-Path $desktop "Campania History Viewer.lnk"

if (-not (Test-Path $launcher)) {
    Write-Error "Launcher not found: $launcher"
    exit 1
}

$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($shortcutPath)
$shortcut.TargetPath = "powershell.exe"
$shortcut.Arguments = "-ExecutionPolicy Bypass -NoProfile -File `"$launcher`""
$shortcut.WorkingDirectory = $root
$shortcut.Description = "Start Campania History localhost viewer and open browser"
$shortcut.IconLocation = "$env:SystemRoot\System32\imageres.dll,109"
$shortcut.Save()

Write-Host "Created desktop shortcut:"
Write-Host "  $shortcutPath"
Write-Host ""
Write-Host "Double-click to build (if needed), start localhost server, and open the viewer."
