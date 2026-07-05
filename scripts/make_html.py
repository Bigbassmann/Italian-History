"""Build single-file Campania History dashboard HTML."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "app" / "public" / "data"
OUT = ROOT / "output"

CSS = """
:root {
  --terra: #c45c3e;
  --terra-dark: #9a3f28;
  --sea: #1a5f7a;
  --sea-light: #2d8cb4;
  --cream: #faf6f0;
  --sand: #e8dfd0;
  --ink: #2c2416;
  --muted: #6b5d4d;
  --gold: #c9a227;
  --card: #fff;
  --shadow: 0 2px 12px rgba(44,36,22,.08);
  --radius: 10px;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
  background: var(--cream);
  color: var(--ink);
  line-height: 1.55;
  min-height: 100vh;
}
header {
  background: linear-gradient(135deg, var(--sea) 0%, var(--sea-light) 50%, var(--terra) 100%);
  color: #fff;
  padding: 1.5rem 1.25rem 1rem;
  box-shadow: var(--shadow);
}
header h1 { font-size: 1.65rem; font-weight: 700; letter-spacing: -.02em; }
header p { opacity: .92; margin-top: .35rem; font-size: .95rem; }
.meta-bar {
  display: flex; flex-wrap: wrap; gap: .5rem 1rem;
  margin-top: .75rem; font-size: .82rem; opacity: .88;
}
.meta-bar span { background: rgba(255,255,255,.15); padding: .2rem .55rem; border-radius: 4px; }
nav {
  display: flex; flex-wrap: wrap; gap: .35rem;
  padding: .65rem 1rem;
  background: var(--card);
  border-bottom: 2px solid var(--sand);
  position: sticky; top: 0; z-index: 100;
  box-shadow: 0 1px 6px rgba(0,0,0,.06);
}
nav button {
  border: 1px solid var(--sand);
  background: var(--cream);
  color: var(--ink);
  padding: .45rem .75rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: .82rem;
  font-weight: 500;
  transition: all .15s;
}
nav button:hover { border-color: var(--sea-light); color: var(--sea); }
nav button.active {
  background: var(--sea);
  color: #fff;
  border-color: var(--sea);
}
main { max-width: 1100px; margin: 0 auto; padding: 1.25rem 1rem 3rem; }
.section { display: none; animation: fadeIn .25s ease; }
.section.active { display: block; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: none; } }
h2 { font-size: 1.35rem; color: var(--sea); margin-bottom: .75rem; border-bottom: 2px solid var(--sand); padding-bottom: .4rem; }
h3 { font-size: 1.05rem; color: var(--terra-dark); margin: 1rem 0 .5rem; }
h4 { font-size: .95rem; color: var(--ink); margin: .75rem 0 .35rem; }
p { margin-bottom: .65rem; }
.lead { font-size: 1.05rem; color: var(--muted); margin-bottom: 1rem; }
.card {
  background: var(--card);
  border: 1px solid var(--sand);
  border-radius: var(--radius);
  padding: 1rem 1.1rem;
  margin-bottom: .85rem;
  box-shadow: var(--shadow);
}
.card h3 { margin-top: 0; }
.card-header {
  display: flex; flex-wrap: wrap; align-items: center; gap: .4rem .65rem;
  margin-bottom: .5rem;
}
.badge {
  display: inline-block;
  font-size: .72rem;
  font-weight: 600;
  padding: .15rem .45rem;
  border-radius: 4px;
  text-transform: uppercase;
  letter-spacing: .03em;
}
.badge-unesco { background: #e8f4ea; color: #1e6b3a; }
.badge-era { background: var(--sand); color: var(--muted); }
.badge-type { background: #e8f0f8; color: var(--sea); }
.grid { display: grid; gap: .85rem; }
@media (min-width: 640px) { .grid-2 { grid-template-columns: 1fr 1fr; } }
@media (min-width: 800px) { .grid-3 { grid-template-columns: 1fr 1fr 1fr; } }
ul, ol { margin: .35rem 0 .65rem 1.25rem; }
li { margin-bottom: .25rem; }
.tip {
  background: #fff8e6;
  border-left: 3px solid var(--gold);
  padding: .55rem .75rem;
  margin-top: .5rem;
  font-size: .88rem;
  border-radius: 0 6px 6px 0;
}
.tip strong { color: var(--terra-dark); }
.timeline { position: relative; padding-left: 1.5rem; }
.timeline::before {
  content: "";
  position: absolute; left: .35rem; top: .25rem; bottom: .25rem;
  width: 3px; background: linear-gradient(var(--terra), var(--sea));
  border-radius: 2px;
}
.timeline-item {
  position: relative;
  margin-bottom: .85rem;
  padding: .65rem .85rem;
  background: var(--card);
  border: 1px solid var(--sand);
  border-radius: var(--radius);
}
.timeline-item::before {
  content: "";
  position: absolute; left: -1.35rem; top: .85rem;
  width: 10px; height: 10px;
  background: var(--terra);
  border: 2px solid var(--cream);
  border-radius: 50%;
}
.timeline-era { font-weight: 700; color: var(--sea); font-size: .88rem; }
.highlights {
  display: flex; flex-wrap: wrap; gap: .4rem;
  margin: .75rem 0;
}
.chip {
  background: var(--sand);
  color: var(--ink);
  padding: .3rem .6rem;
  border-radius: 20px;
  font-size: .82rem;
}
.site-detail { display: none; margin-top: .75rem; padding-top: .75rem; border-top: 1px dashed var(--sand); }
.site-detail.open { display: block; }
.btn-sm {
  border: 1px solid var(--sea-light);
  background: #fff;
  color: var(--sea);
  padding: .3rem .6rem;
  border-radius: 5px;
  cursor: pointer;
  font-size: .8rem;
}
.btn-sm:hover { background: var(--sea); color: #fff; }
.search-box {
  width: 100%;
  max-width: 400px;
  padding: .55rem .75rem;
  border: 1px solid var(--sand);
  border-radius: 6px;
  font-size: .95rem;
  margin-bottom: 1rem;
}
.search-box:focus { outline: 2px solid var(--sea-light); border-color: var(--sea-light); }
.glossary-grid { display: grid; gap: .5rem; }
@media (min-width: 600px) { .glossary-grid { grid-template-columns: 1fr 1fr; } }
.glossary-term {
  background: var(--card);
  border: 1px solid var(--sand);
  border-radius: 6px;
  padding: .55rem .75rem;
}
.glossary-term dt { font-weight: 700; color: var(--terra-dark); font-size: .9rem; }
.glossary-term dd { font-size: .85rem; color: var(--muted); margin-top: .15rem; }
.stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: .65rem;
  margin: 1rem 0;
}
.stat {
  background: var(--card);
  border: 1px solid var(--sand);
  border-radius: var(--radius);
  padding: .75rem;
  text-align: center;
}
.stat-value { font-size: 1.2rem; font-weight: 700; color: var(--sea); }
.stat-label { font-size: .78rem; color: var(--muted); margin-top: .15rem; }
footer {
  text-align: center;
  padding: 1.5rem 1rem;
  font-size: .78rem;
  color: var(--muted);
  border-top: 1px solid var(--sand);
}
.boot-error {
  background: #fde8e8;
  border: 1px solid #e57373;
  padding: 1rem;
  border-radius: var(--radius);
  margin: 1rem 0;
}
.hidden { display: none !important; }
.wine-row { display: flex; flex-wrap: wrap; gap: .35rem; align-items: baseline; margin-bottom: .35rem; }
.wine-name { font-weight: 600; min-width: 160px; }
.wine-type { font-size: .78rem; color: var(--sea); background: #e8f0f8; padding: .1rem .4rem; border-radius: 3px; }
"""

JS = r"""
var D;
const $$ = (s, el) => Array.prototype.slice.call((el || document).querySelectorAll(s));

function esc(s) {
  return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
}

function loadData() {
  var el = document.getElementById("history-data");
  if (!el) throw new Error("History data block missing.");
  return JSON.parse(el.textContent || "{}");
}

function show(id) {
  $$("nav button").forEach(function(b) { b.classList.toggle("active", b.dataset.tab === id); });
  $$(".section").forEach(function(s) { s.classList.toggle("active", s.id === id); });
  if (id === "glossary") renderGlossary(document.getElementById("glossarySearch").value);
}

function renderOverview() {
  var o = D.overview || {};
  var m = D.meta || {};
  document.getElementById("overviewSummary").textContent = o.summary || "";
  var hl = document.getElementById("overviewHighlights");
  hl.innerHTML = (o.highlights || []).map(function(h) { return "<span class='chip'>" + esc(h) + "</span>"; }).join("");
  var geo = o.geography || {};
  document.getElementById("overviewStats").innerHTML =
    stat("Region", m.region) +
    stat("Capital", m.capital) +
    stat("Area", geo.area) +
    stat("Population", geo.population) +
    stat("Coastline", geo.coastline) +
    stat("Volcano", geo.volcano);
}

function stat(label, val) {
  return "<div class='stat'><div class='stat-value'>" + esc(val || "—") + "</div><div class='stat-label'>" + esc(label) + "</div></div>";
}

function renderTimeline() {
  var items = D.timeline || [];
  document.getElementById("timelineBody").innerHTML = items.map(function(t) {
    return "<div class='timeline-item'><div class='timeline-era'>" + esc(t.era) + "</div><div>" + esc(t.event) + "</div></div>";
  }).join("");
}

function renderRoman() {
  var r = D.romanHistory || {};
  document.getElementById("romanIntro").textContent = r.intro || "";
  var sites = r.sites || [];
  document.getElementById("romanSites").innerHTML = sites.map(function(s, i) {
    var badges = (s.unesco ? "<span class='badge badge-unesco'>UNESCO</span>" : "") +
      "<span class='badge badge-era'>" + esc(s.period) + "</span>";
    var mustSee = (s.mustSee || []).map(function(m) { return "<li>" + esc(m) + "</li>"; }).join("");
    return "<div class='card' id='site-" + i + "'>" +
      "<div class='card-header'><h3 style='margin:0'>" + esc(s.name) + "</h3>" + badges + "</div>" +
      "<p><strong>" + esc(s.location) + "</strong></p>" +
      "<p>" + esc(s.description) + "</p>" +
      "<button class='btn-sm' onclick='toggleSite(" + i + ")'>Must-see & tips</button>" +
      "<div class='site-detail' id='site-detail-" + i + "'>" +
      "<h4>Must See</h4><ul>" + mustSee + "</ul>" +
      (s.tip ? "<div class='tip'><strong>Tip:</strong> " + esc(s.tip) + "</div>" : "") +
      "</div></div>";
  }).join("");
  var topics = (r.dailyLife && r.dailyLife.topics) || [];
  document.getElementById("romanDaily").innerHTML = topics.map(function(t) {
    return "<div class='card'><h3>" + esc(t.topic) + "</h3><p>" + esc(t.detail) + "</p></div>";
  }).join("");
}

function toggleSite(i) {
  var el = document.getElementById("site-detail-" + i);
  if (el) el.classList.toggle("open");
}

function renderArt() {
  var a = D.artAndCulture || {};
  document.getElementById("artIntro").textContent = a.intro || "";
  document.getElementById("artMuseums").innerHTML = (a.museums || []).map(function(m) {
    var hl = (m.highlights || []).map(function(h) { return "<li>" + esc(h) + "</li>"; }).join("");
    return "<div class='card'><h3>" + esc(m.name) + "</h3><p><strong>" + esc(m.location) + "</strong></p>" +
      (m.hours ? "<p><em>" + esc(m.hours) + "</em></p>" : "") +
      "<ul>" + hl + "</ul>" +
      (m.tip ? "<div class='tip'><strong>Tip:</strong> " + esc(m.tip) + "</div>" : "") +
      "</div>";
  }).join("");
  document.getElementById("artMovements").innerHTML = (a.movements || []).map(function(m) {
    return "<div class='card'><div class='card-header'><h3 style='margin:0'>" + esc(m.name) + "</h3>" +
      "<span class='badge badge-era'>" + esc(m.period) + "</span></div><p>" + esc(m.description) + "</p></div>";
  }).join("");
}

function renderFood() {
  var f = D.foodAndWine || {};
  document.getElementById("foodIntro").textContent = f.intro || "";
  document.getElementById("foodDishes").innerHTML = (f.dishes || []).map(function(d) {
    return "<div class='card'><h3>" + esc(d.name) + "</h3><p>" + esc(d.description) + "</p>" +
      (d.where ? "<p><strong>Where:</strong> " + esc(d.where) + "</p>" : "") +
      (d.tip ? "<div class='tip'><strong>Tip:</strong> " + esc(d.tip) + "</div>" : "") +
      "</div>";
  }).join("");
  document.getElementById("foodWines").innerHTML = (f.wines || []).map(function(w) {
    return "<div class='wine-row'><span class='wine-name'>" + esc(w.name) + "</span>" +
      "<span class='wine-type'>" + esc(w.type) + "</span><span>" + esc(w.note) + "</span></div>";
  }).join("");
  document.getElementById("foodMarkets").innerHTML = "<ul>" + (f.markets || []).map(function(m) {
    return "<li>" + esc(m) + "</li>";
  }).join("") + "</ul>";
}

function renderTravel() {
  var t = D.travel || {};
  document.getElementById("travelIntro").textContent = t.intro || "";
  document.getElementById("travelDest").innerHTML = (t.destinations || []).map(function(d) {
    var badges = (d.unesco ? "<span class='badge badge-unesco'>UNESCO</span>" : "") +
      "<span class='badge badge-type'>" + esc(d.type) + "</span>" +
      "<span class='badge badge-era'>" + esc(d.days) + " days</span>";
    var hl = (d.highlights || []).map(function(h) { return "<li>" + esc(h) + "</li>"; }).join("");
    return "<div class='card'><div class='card-header'><h3 style='margin:0'>" + esc(d.name) + "</h3>" + badges + "</div>" +
      "<ul>" + hl + "</ul>" +
      (d.tip ? "<div class='tip'><strong>Tip:</strong> " + esc(d.tip) + "</div>" : "") +
      "</div>";
  }).join("");
  var tr = t.transport || {};
  function listSection(title, items) {
    if (!items || !items.length) return "";
    return "<h3>" + esc(title) + "</h3><ul>" + items.map(function(i) { return "<li>" + esc(i) + "</li>"; }).join("") + "</ul>";
  }
  document.getElementById("travelTransport").innerHTML =
    listSection("Trains", tr.trains) + listSection("Ferries", tr.ferries) + listSection("Passes & Cards", tr.cards);
  document.getElementById("travelSeasons").innerHTML = (t.bestSeasons || []).map(function(s) {
    return "<div class='card'><h3>" + esc(s.season) + "</h3><p><strong>Pros:</strong> " + esc(s.pros) + "</p>" +
      "<p><strong>Cons:</strong> " + esc(s.cons) + "</p></div>";
  }).join("");
}

function renderMilitary() {
  var m = D.militaryHistory || {};
  document.getElementById("militaryIntro").textContent = m.intro || "";
  document.getElementById("militaryConflicts").innerHTML = (m.conflicts || []).map(function(c) {
    return "<div class='card'><div class='card-header'><h3 style='margin:0'>" + esc(c.name) + "</h3>" +
      "<span class='badge badge-era'>" + esc(c.period) + "</span></div>" +
      "<p>" + esc(c.summary) + "</p>" +
      (c.keyEvent ? "<p><strong>Key event:</strong> " + esc(c.keyEvent) + "</p>" : "") +
      (c.site ? "<p><strong>Visit:</strong> " + esc(c.site) + "</p>" : "") +
      "</div>";
  }).join("");
  document.getElementById("militaryForts").innerHTML = (m.fortifications || []).map(function(f) {
    return "<div class='card'><h3>" + esc(f.name) + "</h3><p><span class='badge badge-era'>" + esc(f.era) + "</span> " + esc(f.note) + "</p></div>";
  }).join("");
}

function renderGlossary(filter) {
  var g = D.glossary || {};
  var keys = Object.keys(g).sort();
  if (filter) {
    var q = filter.toLowerCase();
    keys = keys.filter(function(k) {
      return k.toLowerCase().includes(q) || String(g[k]).toLowerCase().includes(q);
    });
  }
  document.getElementById("glossaryBody").innerHTML = keys.map(function(k) {
    return "<dl class='glossary-term'><dt>" + esc(k) + "</dt><dd>" + esc(g[k]) + "</dd></dl>";
  }).join("");
}

function globalSearch(q) {
  q = (q || "").toLowerCase().trim();
  if (!q) { $$(".card").forEach(function(c) { c.classList.remove("hidden"); }); return; }
  $$(".section.active .card").forEach(function(c) {
    var text = c.textContent.toLowerCase();
    c.classList.toggle("hidden", !text.includes(q));
  });
}

document.addEventListener("DOMContentLoaded", function() {
  try {
    D = loadData();
    var m = D.meta || {};
    document.getElementById("pageTitle").textContent = m.title || "Campania History";
    document.getElementById("pageSubtitle").textContent = m.subtitle || "";
    document.getElementById("metaBar").innerHTML =
      "<span>" + esc(m.region) + ", " + esc(m.country) + "</span>" +
      (m.builtAt ? "<span>Updated " + esc(m.builtAt.slice(0, 10)) + "</span>" : "");
    renderOverview();
    renderTimeline();
    renderRoman();
    renderArt();
    renderFood();
    renderTravel();
    renderMilitary();
    renderGlossary("");
    $$("nav button").forEach(function(b) {
      b.addEventListener("click", function() { show(b.dataset.tab); });
    });
    document.getElementById("glossarySearch").addEventListener("input", function(e) {
      renderGlossary(e.target.value);
    });
    document.getElementById("globalSearch").addEventListener("input", function(e) {
      globalSearch(e.target.value);
    });
  } catch (err) {
    var box = document.getElementById("bootError");
    if (box) { box.style.display = "block"; box.innerHTML = "<strong>Could not load:</strong> " + esc(err.message); }
  }
});
"""

SECTIONS = """
<section id="overview" class="section active">
  <h2>Overview</h2>
  <p class="lead" id="overviewSummary"></p>
  <div class="highlights" id="overviewHighlights"></div>
  <div class="stats" id="overviewStats"></div>
</section>
<section id="timeline" class="section">
  <h2>Historical Timeline</h2>
  <div class="timeline" id="timelineBody"></div>
</section>
<section id="roman" class="section">
  <h2>Roman History</h2>
  <p class="lead" id="romanIntro"></p>
  <h3>Archaeological Sites</h3>
  <div id="romanSites"></div>
  <h3>Roman Daily Life</h3>
  <div class="grid grid-2" id="romanDaily"></div>
</section>
<section id="art" class="section">
  <h2>Art & Culture</h2>
  <p class="lead" id="artIntro"></p>
  <h3>Museums & Masterpieces</h3>
  <div id="artMuseums"></div>
  <h3>Artistic Movements</h3>
  <div class="grid grid-2" id="artMovements"></div>
</section>
<section id="food" class="section">
  <h2>Food & Wine</h2>
  <p class="lead" id="foodIntro"></p>
  <h3>Signature Dishes</h3>
  <div class="grid grid-2" id="foodDishes"></div>
  <h3>Wines</h3>
  <div class="card" id="foodWines"></div>
  <h3>Markets</h3>
  <div class="card" id="foodMarkets"></div>
</section>
<section id="travel" class="section">
  <h2>Travel Guide</h2>
  <p class="lead" id="travelIntro"></p>
  <h3>Destinations</h3>
  <div id="travelDest"></div>
  <h3>Getting Around</h3>
  <div class="card" id="travelTransport"></div>
  <h3>Best Seasons</h3>
  <div class="grid grid-2" id="travelSeasons"></div>
</section>
<section id="military" class="section">
  <h2>Military History</h2>
  <p class="lead" id="militaryIntro"></p>
  <h3>Conflicts & Campaigns</h3>
  <div id="militaryConflicts"></div>
  <h3>Fortifications</h3>
  <div class="grid grid-2" id="militaryForts"></div>
</section>
<section id="glossary" class="section">
  <h2>Glossary</h2>
  <input type="search" class="search-box" id="glossarySearch" placeholder="Search terms…">
  <div class="glossary-grid" id="glossaryBody"></div>
</section>
"""


def load_campania() -> dict:
    for path in (DATA / "campania.json", ROOT / "records" / "campania.json"):
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
    return {}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    data = load_campania()
    if not data:
        raise SystemExit("No campania.json found in records/ or app/public/data/")

    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    meta = data.get("meta", {})
    title = meta.get("title", "Campania History Viewer")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>{CSS}</style>
</head>
<body>
<header>
  <h1 id="pageTitle">{title}</h1>
  <p id="pageSubtitle"></p>
  <div class="meta-bar" id="metaBar"></div>
</header>
<nav>
  <button data-tab="overview" class="active">Overview</button>
  <button data-tab="timeline">Timeline</button>
  <button data-tab="roman">Roman</button>
  <button data-tab="art">Art</button>
  <button data-tab="food">Food</button>
  <button data-tab="travel">Travel</button>
  <button data-tab="military">Military</button>
  <button data-tab="glossary">Glossary</button>
</nav>
<main>
  <input type="search" class="search-box" id="globalSearch" placeholder="Search current section…">
  <div id="bootError" class="boot-error" style="display:none"></div>
  {SECTIONS}
</main>
<footer>Campania History Viewer — research reference for Roman heritage, art, food, travel &amp; military history</footer>
<script type="application/json" id="history-data">{payload}</script>
<script>{JS}</script>
</body>
</html>"""

    out = OUT / "Campania-History-Dashboard.html"
    out.write_text(html, encoding="utf-8")
    size = out.stat().st_size
    marker = f"\n<!-- Campania-History-Dashboard fileBytes={size} dataChars={len(payload)} -->\n"
    with out.open("a", encoding="utf-8") as f:
        f.write(marker)
    print(f"Wrote {out} ({size // 1024} KB)")


if __name__ == "__main__":
    main()
