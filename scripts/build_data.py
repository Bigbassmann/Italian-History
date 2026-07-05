"""Copy records content to app/public/data for bundling."""
from __future__ import annotations

from common import RECORDS, ensure_data_dir, read_json, utc_now_iso, write_json


def main() -> None:
    data_dir = ensure_data_dir()
    campania = read_json(RECORDS / "campania.json", {})
    if not campania:
        raise SystemExit("records/campania.json not found or empty")

    meta = campania.setdefault("meta", {})
    meta["builtAt"] = utc_now_iso()

    glossary_override = read_json(RECORDS / "glossary.json")
    if glossary_override:
        base = campania.get("glossary") or {}
        if isinstance(glossary_override, dict):
            base.update(glossary_override)
        campania["glossary"] = base

    write_json(data_dir / "campania.json", campania)
    print(f"Wrote {data_dir / 'campania.json'}")


if __name__ == "__main__":
    main()
