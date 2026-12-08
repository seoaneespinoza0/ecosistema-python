import json, os
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
DOMAINS = os.path.join(BASE, "assets", "domains")
OUT = os.path.join(BASE, "assets", "chunks")
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(BASE, "data.json"), encoding="utf-8") as f:
    data = json.load(f)
chunks = data["chunks"] if isinstance(data, dict) and "chunks" in data else data

MAP = {
    "Strategy Delivery": "compass_grid.jpg",
    "Personal Brand": "compass_grid.jpg",
    "Data & BI": "data_cash.jpg",
    "International Cooperation": "data_cash.jpg",
    "Executive Framing": "gate_bridge.jpg",
    "Change Management": "gate_bridge.jpg",
    "Leadership": "trust_umbrella.jpg",
    "Stakeholder Management": "trust_umbrella.jpg",
    "Executive Presence": "trust_umbrella.jpg",
    "Risk & Governance": "guardrails_shield.jpg",
    "AI & Governance": "guardrails_shield.jpg",
    "Enterprise Architecture": "silos_hub.jpg",
    "Digital Transformation": "silos_hub.jpg",
}
DEFAULT = "compass_grid.jpg"

made, skipped = 0, 0
for c in chunks:
    cid = c.get("id")
    dst = os.path.join(OUT, f"{cid}.png")
    if os.path.exists(dst):
        skipped += 1
        continue
    img = MAP.get(c.get("d", ""), DEFAULT)
    Image.open(os.path.join(DOMAINS, img)).convert("RGB").save(dst, "PNG")
    made += 1

print(f"✅ {made} imágenes creadas | {skipped} ya existían")
print("👉 Recarga http://localhost:8000 con Cmd+Shift+R")
