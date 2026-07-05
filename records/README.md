# Records — source content

Edit JSON files here. The build pipeline copies them to `app/public/data/` and bundles them into the dashboard HTML.

| File | Purpose |
|------|---------|
| `campania.json` | Main content — Roman history, art, food, travel, military, timeline |
| `glossary.json` | Optional override for term definitions (merged with campania glossary) |

After editing, run `Start-Italian-History.ps1` or `python scripts/make_html.py` to rebuild.
