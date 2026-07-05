# Start Campania History viewer on localhost — rebuild if needed, serve, open browser.
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$out = Join-Path $root "output\Campania-History-Dashboard.html"
$port = 8765
$pidFile = Join-Path $root ".server.pid"
$url = "http://localhost:${port}/Campania-History-Dashboard.html"

# Rebuild if output missing or records changed
$needsBuild = -not (Test-Path $out)
if (-not $needsBuild) {
  $outTime = (Get-Item $out).LastWriteTime
  $sources = Get-ChildItem -Path (Join-Path $root "records") -Recurse -File -ErrorAction SilentlyContinue
  foreach ($s in $sources) {
    if ($s.LastWriteTime -gt $outTime) { $needsBuild = $true; break }
  }
  $scripts = Get-ChildItem -Path (Join-Path $root "scripts\make_html.py") -ErrorAction SilentlyContinue
  if ($scripts -and $scripts.LastWriteTime -gt $outTime) { $needsBuild = $true }
}

if ($needsBuild) {
  Write-Host "Building Campania History dashboard..."
  python (Join-Path $root "scripts\build_data.py")
  python (Join-Path $root "scripts\make_html.py")
}

# Stop existing server if we started one previously
if (Test-Path $pidFile) {
  $oldPid = Get-Content $pidFile -ErrorAction SilentlyContinue
  if ($oldPid -and (Get-Process -Id $oldPid -ErrorAction SilentlyContinue)) {
    Write-Host "Stopping previous server (PID $oldPid)..."
    Stop-Process -Id $oldPid -Force -ErrorAction SilentlyContinue
  }
  Remove-Item $pidFile -Force -ErrorAction SilentlyContinue
}

# Start localhost server in background
$outputDir = Join-Path $root "output"
Write-Host "Starting server at $url"
$server = Start-Process -PassThru -WindowStyle Minimized -WorkingDirectory $outputDir `
  -FilePath "python" -ArgumentList "-m", "http.server", $port
$server.Id | Set-Content $pidFile

Start-Sleep -Seconds 1
Start-Process $url
Write-Host ""
Write-Host "Campania History Viewer is running."
Write-Host "  URL:  $url"
Write-Host "  PID:  $($server.Id)"
Write-Host ""
Write-Host "Close the minimized Python window or run Stop-Italian-History.ps1 to stop the server."
