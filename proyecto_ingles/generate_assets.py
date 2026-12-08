"""
Generate custom visual mnemonic illustrations for each chunk using Nano Banana (gemini-2.5-flash-image).
Caches images locally in assets/chunks/<id>.png so existing images are never regenerated.

Usage:
  export GEMINI_API_KEY="your_api_key"   # Windows PowerShell: $env:GEMINI_API_KEY="your_api_key"
  python generate_assets.py --limit 10   # Generate up to 10 missing images
  python generate_assets.py              # Generate all missing images
"""

import argparse
import io
import json
import os
import time
from pathlib import Path
from PIL import Image
from google import genai
from google.genai import types

MODEL_ID = "gemini-2.5-flash-image"
DATA_FILE = Path("data.json")
ASSETS_DIR = Path("assets/chunks")


def build_prompt(chunk: dict) -> str:
    return (
        f"Minimalist modern flat vector illustration on a clean soft pastel background "
        f"visually representing the executive concept '{chunk['en']}' "
        f"in the context of {chunk['d']}. "
        f"Context hint: {chunk['ex']}. "
        f"Clean composition, text-free, no watermarks, no letters, no numbers, no words."
    )


def main():
    parser = argparse.ArgumentParser(description="Generate chunk illustrations via Nano Banana.")
    parser.add_argument("--limit", type=int, default=0, help="Max number of new images to generate (0 = all).")
    parser.add_argument("--delay", type=float, default=1.5, help="Seconds to wait between API calls.")
    args = parser.parse_args()

    if not os.environ.get("GEMINI_API_KEY"):
        raise SystemExit("ERROR: Set GEMINI_API_KEY environment variable first.")

    if not DATA_FILE.exists():
        raise SystemExit("ERROR: data.json not found in current directory.")

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    chunks = data.get("chunks", [])

    client = genai.Client()
    generated = 0

    for chunk in chunks:
        cid = chunk["id"]
        out_path = ASSETS_DIR / f"{cid}.png"
        if out_path.exists():
            continue

        if args.limit and generated >= args.limit:
            print(f"Reached --limit {args.limit}. Run again to continue.")
            break

        print(f"[{cid}] Generating image for: {chunk['en']} ({chunk['d']})...")
        try:
            response = client.models.generate_content(
                model=MODEL_ID,
                contents=build_prompt(chunk),
                config=types.GenerateContentConfig(
                    response_modalities=["IMAGE"],
                    image_config=types.ImageConfig(aspect_ratio="4:3"),
                ),
            )
            saved = False
            for part in response.candidates[0].content.parts:
                if part.inline_data is not None:
                    img = Image.open(io.BytesIO(part.inline_data.data))
                    img.save(out_path, format="PNG")
                    saved = True
                    break

            if saved:
                generated += 1
                print(f"  -> Saved {out_path}")
            else:
                print(f"  -> Warning: no image returned for chunk {cid}")
        except Exception as exc:
            print(f"  -> Error on chunk {cid}: {exc}")

        time.sleep(args.delay)

    print(f"Done. Generated {generated} new image(s). Total cached: {len(list(ASSETS_DIR.glob('*.png')))}")


if __name__ == "__main__":
    main()
