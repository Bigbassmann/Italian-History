from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent.parent
RECORDS = ROOT / "records"
SERVER_DIR = Path(__file__).resolve().parent

app = Flask(__name__, static_folder=str(SERVER_DIR))
CORS(app)


@app.get("/")
def index():
    return jsonify({
        "name": "Campania History Admin",
        "endpoints": {
            "status": "GET /api/status",
            "refresh": "POST /api/refresh",
        },
        "viewer": "http://localhost:8765/Campania-History-Dashboard.html",
    })


@app.get("/api/status")
def status():
    out = ROOT / "output" / "Campania-History-Dashboard.html"
    campania = RECORDS / "campania.json"
    return jsonify({
        "hasBuild": out.exists(),
        "hasContent": campania.exists(),
        "buildSize": out.stat().st_size if out.exists() else 0,
    })


@app.post("/api/refresh")
def refresh():
    for script in ["build_data.py", "make_html.py"]:
        subprocess.run(["python", str(ROOT / "scripts" / script)], cwd=ROOT, check=True)
    return jsonify({"ok": True})


if __name__ == "__main__":
    print("Admin API: http://localhost:3001")
    print("Viewer:    http://localhost:8765/Campania-History-Dashboard.html")
    app.run(port=3001, debug=False)
