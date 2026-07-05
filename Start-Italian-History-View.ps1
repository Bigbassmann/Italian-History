# Open Campania History viewer without restarting server (starts server if needed).
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$out = Join-Path $root "output\Campania-History-Dashboard.html"
$port = 8765
$url = "http://localhost:${port}/Campania-History-Dashboard.html"

if (-not (Test-Path $out)) {
  Write-Host "Building dashboard first..."
  python (Join-Path $root "scripts\build_data.py")
  python (Join-Path $root "scripts\make_html.py")
}

# Check if server is already listening
$listening = $false
try {
  $tcp = New-Object System.Net.Sockets.TcpClient
  $tcp.Connect("localhost", $port)
  $listening = $tcp.Connected
  $tcp.Close()
} catch { $listening = $false }

if (-not $listening) {
  Write-Host "Starting server..."
  & (Join-Path $root "Start-Italian-History.ps1")
} else {
  Write-Host "Opening $url"
  Start-Process $url
}
