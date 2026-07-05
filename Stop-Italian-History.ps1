# Stop the localhost server started by Start-Italian-History.ps1
$root = Split-Path $PSScriptRoot -Parent
$pidFile = Join-Path $root ".server.pid"

if (-not (Test-Path $pidFile)) {
  Write-Host "No server PID file found. Server may not be running."
  exit 0
}

$pid = Get-Content $pidFile -ErrorAction SilentlyContinue
if ($pid -and (Get-Process -Id $pid -ErrorAction SilentlyContinue)) {
  Stop-Process -Id $pid -Force
  Write-Host "Stopped server (PID $pid)."
} else {
  Write-Host "Server process not found."
}
Remove-Item $pidFile -Force -ErrorAction SilentlyContinue
