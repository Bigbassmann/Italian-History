# Campania History Viewer

A localhost web viewer for **Campania, Italy** — Roman history, art, food, travel, and military history. Based on the [Mom-Medical](https://github.com/Bigbassmann/Mom-Medical) project pattern (single-file HTML dashboard + Python build pipeline).

## Quick start

1. **Python 3.10+** required (no Node.js needed for daily use).

2. Optional admin API:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Double-click the Desktop shortcut** *Campania History Viewer*, or run:
   ```powershell
   .\Start-Italian-History.ps1
   ```
   This rebuilds the dashboard if `records/` changed, starts a localhost server on port **8765**, and opens your browser.

4. View-only (reuse running server):
   ```powershell
   .\Start-Italian-History-View.ps1
   ```

5. Stop the server:
   ```powershell
   .\Stop-Italian-History.ps1
   ```

## Create desktop shortcut

```powershell
.\scripts\create_shortcut.ps1
```

Creates **Campania History Viewer** on your Desktop.

## Content

Edit `records/campania.json` to update topics:

| Section | Topics |
|---------|--------|
| **Overview** | Region summary, geography, highlights |
| **Timeline** | From Greek colonization to UNESCO listings |
| **Roman History** | Pompeii, Herculaneum, Paestum, Baiae, daily life |
| **Art & Culture** | MANN, Capodimonte, Caravaggio, Pompeian frescoes |
| **Food & Wine** | Pizza, mozzarella, wines, markets |
| **Travel** | Naples, Amalfi Coast, Capri, transport tips |
| **Military** | Samnites, Hannibal, Spartacus, WWII Salerno |
| **Glossary** | Historical and culinary terms |

After editing, run `Start-Italian-History.ps1` to rebuild.

## Project layout

```
records/              Source JSON content
app/public/data/      Generated JSON (build output)
scripts/              Python build + PowerShell servers
output/               Single-file dashboard HTML (gitignored)
server/               Optional Flask admin API (port 3001)
Start-Italian-History.ps1   Main launcher
```

## Ports

| Service | Port | URL |
|---------|------|-----|
| Viewer (Python http.server) | 8765 | http://localhost:8765/Campania-History-Dashboard.html |
| Admin API (optional) | 3001 | http://localhost:3001 |

## GitHub

```powershell
git init
git add .
git commit -m "Initial Campania History viewer"
gh repo create Italian-History --public --source=. --push
```

## Sharing on your network

Serve to phones/tablets on the same Wi-Fi:

```powershell
.\scripts\serve_local.ps1
# Then open http://YOUR-PC-IP:8765/Campania-History-Dashboard.html
```

## License

Private research project. Content compiled from public historical and travel sources for personal reference.
