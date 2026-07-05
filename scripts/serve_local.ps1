# Serve Campania History dashboard on localhost (port 8765)
$root = Split-Path $PSScriptRoot -Parent
$html = Join-Path $root "output\Campania-History-Dashboard.html"

if (-not (Test-Path $html)) {
    Write-Host "Building dashboard first..."
    python (Join-Path $root "scripts\build_data.py")
    python (Join-Path $root "scripts\make_html.py")
}

$port = 8765
$url = "http://localhost:${port}/Campania-History-Dashboard.html"

Write-Host ""
Write-Host "Campania History Viewer"
Write-Host "  Open in browser: $url"
Write-Host ""
Write-Host "Press Ctrl+C to stop."
Write-Host ""

Set-Location (Join-Path $root "output")
python -m http.server $port
