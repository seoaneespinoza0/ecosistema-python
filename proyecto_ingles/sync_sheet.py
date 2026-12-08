"""
Optional helper to sync your Google Sheet (Chunk Bank & Error Table) into local data.json.
Publish each tab as CSV (File -> Share -> Publish to web -> CSV) or export CSVs locally.

Usage:
  python sync_sheet.py --chunks-csv chunk_bank.csv --errors-csv error_table.csv
"""

import argparse
import json
from pathlib import Path
import pandas as pd

DATA_FILE = Path("data.json")


def main():
    parser = argparse.ArgumentParser(description="Sync Google Sheet CSVs into data.json")
    parser.add_argument("--chunks-csv", required=True, help="Path or published URL to Chunk Bank CSV")
    parser.add_argument("--errors-csv", help="Optional path or published URL to Error Table CSV")
    args = parser.parse_args()

    existing = json.loads(DATA_FILE.read_text(encoding="utf-8")) if DATA_FILE.exists() else {"chunks": [], "errors": []}

    df_c = pd.read_csv(args.chunks_csv).fillna("")
    chunks = []
    for idx, row in df_c.iterrows():
        en = str(row.get("English Chunk", "")).strip()
        if not en:
            continue
        chunks.append({
            "id": idx + 1,
            "d": str(row.get("Domain", "Executive Framing")).strip(),
            "s": str(row.get("Source", "Sheet")).strip(),
            "en": en,
            "es": str(row.get("Spanish Translation", "")).strip(),
            "ex": str(row.get("Personal Executive Example", "")).strip(),
        })
    existing["chunks"] = chunks

    if args.errors_csv:
        df_e = pd.read_csv(args.errors_csv).fillna("")
        errors = []
        for idx, row in df_e.iterrows():
            said = str(row.get("You Said", "")).strip()
            if not said or str(row.get("#", "")).strip().lower() == "total":
                continue
            errors.append({
                "id": idx + 1,
                "said": said,
                "correct": str(row.get("Correct", "")).strip(),
                "rule": str(row.get("Rule", "")).strip(),
                "rec": "yes" in str(row.get("Recurrent", "")).lower(),
            })
        existing["errors"] = errors

    DATA_FILE.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Synced {len(existing['chunks'])} chunks and {len(existing['errors'])} errors into data.json.")


if __name__ == "__main__":
    main()
