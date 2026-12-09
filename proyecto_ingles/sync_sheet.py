"""
Syncs your Google Sheet tabs (Chunk Bank, Error Table, Phrasal Verbs & Idioms, Connectors & Discourse)
automatically into local data.json.

Option 1 (Automatic URLs): Save your published CSV URLs once in sheet_config.json, then just run:
  python sync_sheet.py

Option 2 (CLI flags):
  python sync_sheet.py --chunks-csv URL1 --errors-csv URL2 --phrasals-csv URL3 --connectors-csv URL4
"""

import argparse
import json
from pathlib import Path
import pandas as pd

DATA_FILE = Path("data.json")
CONFIG_FILE = Path("sheet_config.json")


def load_config() -> dict:
    if CONFIG_FILE.exists():
        return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    return {}


def main():
    cfg = load_config()
    parser = argparse.ArgumentParser(description="Sync Google Sheet CSVs into data.json")
    parser.add_argument("--chunks-csv", default=cfg.get("chunks_csv"))
    parser.add_argument("--errors-csv", default=cfg.get("errors_csv"))
    parser.add_argument("--phrasals-csv", default=cfg.get("phrasals_csv"))
    parser.add_argument("--connectors-csv", default=cfg.get("connectors_csv"))
    args = parser.parse_args()

    existing = json.loads(DATA_FILE.read_text(encoding="utf-8")) if DATA_FILE.exists() else {
        "chunks": [], "errors": [], "phrasals": [], "connectors": []
    }

    if args.chunks_csv:
        df = pd.read_csv(args.chunks_csv).fillna("")
        existing["chunks"] = [
            {
                "id": i + 1,
                "d": str(r.get("Domain", "Executive Framing")).strip(),
                "s": str(r.get("Source", "Sheet")).strip(),
                "en": str(r.get("English Chunk", "")).strip(),
                "es": str(r.get("Spanish Translation", "")).strip(),
                "ex": str(r.get("Personal Executive Example", "")).strip(),
            }
            for i, r in df.iterrows() if str(r.get("English Chunk", "")).strip()
        ]

    if args.errors_csv:
        df = pd.read_csv(args.errors_csv).fillna("")
        existing["errors"] = [
            {
                "id": i + 1,
                "said": str(r.get("You Said", "")).strip(),
                "correct": str(r.get("Correct", "")).strip(),
                "rule": str(r.get("Rule", "")).strip(),
                "rec": "yes" in str(r.get("Recurrent", "")).lower(),
            }
            for i, r in df.iterrows()
            if str(r.get("You Said", "")).strip() and str(r.get("#", "")).strip().lower() != "total"
        ]

    if args.phrasals_csv:
        df = pd.read_csv(args.phrasals_csv).fillna("")
        existing["phrasals"] = [
            {
                "expr": str(r.get("Expression", "")).strip(),
                "cat": str(r.get("Category", "")).strip(),
                "es": str(r.get("Spanish Translation", "")).strip(),
                "reg": str(r.get("Register", "")).strip(),
                "ex": str(r.get("Executive Example", "")).strip(),
                "src": str(r.get("Video Source", "")).strip(),
            }
            for _, r in df.iterrows() if str(r.get("Expression", "")).strip()
        ]

    if args.connectors_csv:
        df = pd.read_csv(args.connectors_csv).fillna("")
        existing["connectors"] = [
            {
                "conn": str(r.get("Connector", "")).strip(),
                "fn": str(r.get("Function", "")).strip(),
                "es": str(r.get("Spanish Translation", "")).strip(),
                "use": str(r.get("Interview Usage", "")).strip(),
                "ex": str(r.get("Example Sentence", "")).strip(),
                "src": str(r.get("Video Source", "")).strip(),
            }
            for _, r in df.iterrows() if str(r.get("Connector", "")).strip()
        ]

    DATA_FILE.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    print(
        f"Synced: {len(existing.get('chunks', []))} chunks, "
        f"{len(existing.get('errors', []))} errors, "
        f"{len(existing.get('phrasals', []))} phrasals, "
        f"{len(existing.get('connectors', []))} connectors."
    )


if __name__ == "__main__":
    main()
