import requests
import os
import json
import time
from urllib.parse import quote

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets", "chunks")
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(BASE, "data.json"), encoding="utf-8") as f:
    data = json.load(f)
chunks = data["chunks"] if isinstance(data, dict) and "chunks" in data else data

# Prompts mnemotécnicos por chunk (concepto visual literal)
PROMPTS = {
    1: "minimalist flat vector illustration of transformation arrow turning red block into gold block, business strategy context",
    2: "minimalist flat vector illustration of executive pointing from personal perspective, thought bubble with chart",
    3: "minimalist flat vector illustration of diagnostic magnifying glass evolving into 4-year roadmap scroll",
    4: "minimalist flat vector illustration of diverse stakeholders around round table with connection lines",
    5: "minimalist flat vector illustration of leader making measurable impact with ripple effect waves",
    6: "minimalist flat vector illustration of lifelong learner with growing book tree and graduation cap",
    7: "minimalist flat vector illustration of personal brand badge with professional silhouette and star",
    8: "minimalist flat vector illustration of reluctant person resisting change with locked door and key",
    9: "minimalist flat vector illustration of armored truck vs data wave with lightning bolt speed comparison",
    10: "minimalist flat vector illustration of kanban board with funnel limiting work in progress pile",
    11: "minimalist flat vector illustration of cracked data silos with broken connections and isolated teams",
    12: "minimalist flat vector illustration of server handing golden steering wheel to business person",
    13: "minimalist flat vector illustration of X vs Y comparison with scale and executive decision",
    14: "minimalist flat vector illustration of professional visualizing future self with telescope and career path",
    15: "minimalist flat vector illustration of firsthand experience with magnifying glass on factory floor",
    16: "minimalist flat vector illustration of strategic roadmap with milestones and compass navigation",
    17: "minimalist flat vector illustration of formulating strategic plan with blueprint and architect tools",
    18: "minimalist flat vector illustration of digital transformation bridge from legacy to cloud",
    19: "minimalist flat vector illustration of disparate data silos with isolated databases and broken pipes",
    20: "minimalist flat vector illustration of single source of truth with 4 databases merging into one crystal hub",
    21: "minimalist flat vector illustration of data governance shield protecting information flow",
    22: "minimalist flat vector illustration of actionable insights dashboard with charts and decision arrows",
    23: "minimalist flat vector illustration of regulatory compliance checklist with legal documents and stamp",
    24: "minimalist flat vector illustration of stakeholder alignment with orbiting icons around target compass",
    25: "minimalist flat vector illustration of executive presence with confident speaker and audience engagement",
    26: "minimalist flat vector illustration of bridge connecting laboratory research to production factory",
    27: "minimalist flat vector illustration of securing executive buy-in with handshake and signed contract",
    28: "minimalist flat vector illustration of end-to-end visibility with all-seeing eye over complete pipeline",
    29: "minimalist flat vector illustration of measurable ROI with ascending bars and magnifying glass checkmark",
    30: "minimalist flat vector illustration of risk mitigation with umbrella protecting assets from storm",
    31: "minimalist flat vector illustration of guardrails and shield protecting governance framework",
    32: "minimalist flat vector illustration of business capability mapping with modular building blocks",
    33: "minimalist flat vector illustration of enterprise architecture blueprint with interconnected systems",
    34: "minimalist flat vector illustration of siloed organizations breaking down into connected network",
    35: "minimalist flat vector illustration of change management with people moving through transformation funnel",
    36: "minimalist flat vector illustration of leadership trust umbrella protecting team from uncertainty",
    37: "minimalist flat vector illustration of raising the bar across teams with ascending staircase and flag",
    38: "minimalist flat vector illustration of reducing cognitive load with simplified dashboard and clear path",
    39: "minimalist flat vector illustration of cross-team collaboration with connected puzzle pieces",
    40: "minimalist flat vector illustration of continuous improvement cycle with infinity loop and growth arrow",
    41: "minimalist flat vector illustration of innovation pipeline with ideas flowing into production",
    42: "minimalist flat vector illustration of agile methodology with sprint cycles and iterative feedback",
    43: "minimalist flat vector illustration of cloud migration with data moving from on-premise to cloud",
    44: "minimalist flat vector illustration of data lake consolidation with streams merging into reservoir",
    45: "minimalist flat vector illustration of business intelligence dashboard with KPIs and insights",
    46: "minimalist flat vector illustration of stakeholder engagement with diverse group in discussion",
    47: "minimalist flat vector illustration of strategic alignment with compass pointing to north star",
    48: "minimalist flat vector illustration of value delivery with package reaching customer satisfaction",
    49: "minimalist flat vector illustration of process optimization with gear efficiency and speedometer",
    50: "minimalist flat vector illustration of digital maturity assessment with ladder and milestones",
    51: "minimalist flat vector illustration of technology adoption curve with innovators to laggards",
    52: "minimalist flat vector illustration of organizational change with people climbing transformation mountain",
    53: "minimalist flat vector illustration of executive decision-making with chess pieces and strategy board",
    54: "minimalist flat vector illustration of playing the long game with chess clock and strategic patience",
    55: "minimalist flat vector illustration of sustainable growth with tree roots and ascending chart",
    56: "minimalist flat vector illustration of competitive advantage with shield and sword in market",
    57: "minimalist flat vector illustration of market positioning with target and arrow hitting bullseye",
    58: "minimalist flat vector illustration of customer journey mapping with path and touchpoints",
    59: "minimalist flat vector illustration of user experience design with person interacting with interface",
    60: "minimalist flat vector illustration of product-market fit with puzzle piece completing the picture",
    61: "minimalist flat vector illustration of scalable architecture with building blocks growing upward",
    62: "minimalist flat vector illustration of system integration with connected modules and data flow",
    63: "minimalist flat vector illustration of API ecosystem with interconnected services and endpoints",
    64: "minimalist flat vector illustration of microservices architecture with independent containers",
    65: "minimalist flat vector illustration of DevOps pipeline with code to deployment automation",
    66: "minimalist flat vector illustration of continuous integration with code merging and testing",
    67: "minimalist flat vector illustration of quality assurance with checklist and approval stamp",
    68: "minimalist flat vector illustration of performance monitoring with dashboard and alert system",
    69: "minimalist flat vector illustration of security compliance with lock and audit trail",
    70: "minimalist flat vector illustration of disaster recovery with backup systems and restoration",
    71: "minimalist flat vector illustration of business continuity with resilient infrastructure",
    72: "minimalist flat vector illustration of data privacy with encrypted vault and access control",
    73: "minimalist flat vector illustration of ethical AI with balanced scales and transparent algorithm",
    74: "minimalist flat vector illustration of responsible innovation with guardrails and ethical compass",
    75: "minimalist flat vector illustration of future-ready organization with telescope and emerging tech",
    76: "minimalist flat vector illustration of accelerate overall throughput with conveyor belt speed and efficiency",
}

def generate_image(chunk_id, prompt):
    dst = os.path.join(OUT, f"{chunk_id}.png")
    if os.path.exists(dst):
        print(f"[{chunk_id}/76] Ya existe, saltando...")
        return False
    
    # Pollinations.ai URL (gratuito, sin API key)
    encoded_prompt = quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=768&seed={chunk_id}&nologo=true"
    
    try:
        response = requests.get(url, timeout=30)
        if response.status_code == 200:
            with open(dst, 'wb') as f:
                f.write(response.content)
            print(f"[{chunk_id}/76] ✅ Generada: {dst}")
            return True
        else:
            print(f"[{chunk_id}/76] ❌ Error HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"[{chunk_id}/76] ❌ Error: {str(e)}")
        return False

# Generar todas las imágenes faltantes
print("🎨 Iniciando generación de imágenes con Pollinations.ai...")
print("💡 API gratuita, sin límites, sin API key\n")

made = 0
skipped = 0
errors = 0

for chunk in chunks:
    cid = chunk.get("id")
    prompt = PROMPTS.get(cid, f"minimalist flat vector illustration of {chunk.get('en', 'business concept')}")
    
    if generate_image(cid, prompt):
        made += 1
    elif os.path.exists(os.path.join(OUT, f"{cid}.png")):
        skipped += 1
    else:
        errors += 1
    
    # Pausa de 1 segundo para no saturar el servidor
    time.sleep(1)

print(f"\n✅ Completado: {made} generadas | {skipped} existentes | {errors} errores")
print(f"📁 Total en assets/chunks/: {len([f for f in os.listdir(OUT) if f.endswith('.png')])} imágenes")
