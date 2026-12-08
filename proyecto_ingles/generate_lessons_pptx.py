from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from datetime import datetime

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# --- COLORES CORPORATIVOS ---
NAVY = RGBColor(0x1E, 0x3A, 0x5F)
TEAL = RGBColor(0x0D, 0x94, 0x88)
GOLD = RGBColor(0xF5, 0x9E, 0x0B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xF8, 0xFA, 0xFC)
DARK_GRAY = RGBColor(0x33, 0x41, 0x55)

def add_background(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_title_bar(slide, title_text, subtitle_text=""):
    # Barra superior
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = NAVY
    shape.line.fill.background()
    
    # Título
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(10), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Subtítulo
    if subtitle_text:
        txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(0.75), Inches(10), Inches(0.4))
        tf2 = txBox2.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = subtitle_text
        p2.font.size = Pt(14)
        p2.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

def add_bullet_slide(slide, title, items, x=0.8, y=1.5, width=11, font_size=18):
    txBox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(5.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(12)
        p.level = 0

# ============ SLIDE 1: PORTADA ============
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
add_background(slide, NAVY)

# Título principal
txBox = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(1.5))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "Executive English Accelerator"
p.font.size = Pt(48)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

# Subtítulo
txBox2 = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(11), Inches(0.8))
tf2 = txBox2.text_frame
p2 = tf2.paragraphs[0]
p2.text = "Lecciones Aprendidas — 8 de Diciembre de 2026"
p2.font.size = Pt(24)
p2.font.color.rgb = GOLD
p2.alignment = PP_ALIGN.CENTER

# Autor
txBox3 = slide.shapes.add_textbox(Inches(1), Inches(5), Inches(11), Inches(0.6))
tf3 = txBox3.text_frame
p3 = tf3.paragraphs[0]
p3.text = "Miguel Seoane | MacBook Air M4 | Python 3.15.2"
p3.font.size = Pt(16)
p3.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
p3.alignment = PP_ALIGN.CENTER

# ============ SLIDE 2: AGENDA ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, LIGHT_GRAY)
add_title_bar(slide, "📋 Agenda del Día", "Resumen ejecutivo de la sesión")

agenda_items = [
    "✅ Logros alcanzados en la sesión",
    "🚨 Bloqueos técnicos y soluciones aplicadas",
    "🏗️ Arquitectura final del proyecto",
    "⚙️ Comandos clave para el día a día",
    "📊 Métricas del proyecto",
    "📋 Pendientes y próximos pasos",
]
add_bullet_slide(slide, "Agenda", agenda_items, y=1.8, font_size=22)

# ============ SLIDE 3: LOGROS ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, LIGHT_GRAY)
add_title_bar(slide, "✅ Logros del Día", "6 hitos completados en la sesión")

logros = [
    "🌐 App web funcional en http://localhost:8000 con 76 chunks y 43 errores",
    "🎨 6 ilustraciones de dominio (brújula, escudo, paraguas, silos-hub, data-cash, puente)",
    "🖼️ 10 ilustraciones únicas por chunk generadas con Nano Banana (IDs: 9,10,11,12,20,24,26,27,28,29)",
    "🔧 Script seed_chunk_images.py mapea dominio → chunk para fallback visual",
    "👁️ Modo Estudio (Visual) y Modo Evaluación (Sin Imagen) operativos",
    "☁️ Backup completo a GitHub: 89 archivos, 35.15 MB subidos",
]
add_bullet_slide(slide, "Logros", logros, y=1.6, font_size=20)

# ============ SLIDE 4: BLOQUEOS ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, LIGHT_GRAY)
add_title_bar(slide, "🚨 Bloqueos y Soluciones", "4 errores críticos resueltos")

bloqueos = [
    "1️⃣ API Key formato AQ vs AIza: Google migró a claves AQ pero Nano Banana las rechaza. Solución: imágenes manuales + fallback por dominio.",
    "2️⃣ Comillas en Terminal (dquote>): Al pegar export sin cerrar comillas. Fix: escribir \" solo y Enter, o Ctrl+C.",
    "3️⃣ Comentarios con # en Terminal: Causa command not found. Fix: ejecutar línea por línea sin comentarios.",
    "4️⃣ Imágenes duplicadas por dominio: Seed inicial asigna 1 imagen por dominio. Fix: generar imágenes únicas con Nano Banana.",
]
add_bullet_slide(slide, "Bloqueos", bloqueos, y=1.6, font_size=18)

# ============ SLIDE 5: ARQUITECTURA ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, NAVY)
add_title_bar(slide, "🏗️ Arquitectura Final", "Estructura del proyecto proyecto_ingles")

arquitectura = """proyecto_ingles/
├── index.html              (app web interactiva)
├── data.json               (76 chunks + 43 errores)
├── generate_assets.py      (Nano Banana image generator)
├── seed_chunk_images.py    (domain fallback mapper)
├── sync_sheet.py           (sync from Google Sheets)
├── assets/
│   ├── domains/            (6 ilustraciones de dominio)
│   └── chunks/             (76 imágenes: 10 únicas + 66 fallback)
└── .venv/                  (entorno virtual Python)"""

txBox = slide.shapes.add_textbox(Inches(1), Inches(1.8), Inches(11), Inches(5))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = arquitectura
p.font.size = Pt(16)
p.font.color.rgb = RGBColor(0x0D, 0x94, 0x88)
p.font.name = "Courier New"

# ============ SLIDE 6: COMANDOS CLAVE ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, LIGHT_GRAY)
add_title_bar(slide, "⚙️ Comandos Clave", "Ritual diario de trabajo")

comandos = [
    "cd ~/Desarrollo/proyecto_ingles          → Entrar al proyecto",
    "source .venv/bin/activate                → Activar entorno",
    "python generate_assets.py --limit 10     → Generar 10 imágenes",
    "python -m http.server 8000               → Levantar app",
    "deactivate                               → Desactivar entorno",
    "git add . && git commit -m '...' && git push → Backup",
]
add_bullet_slide(slide, "Comandos", comandos, y=1.6, font_size=18)

# ============ SLIDE 7: MÉTRICAS ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, LIGHT_GRAY)
add_title_bar(slide, "📊 Métricas del Proyecto", "Estado actual al 8 de diciembre")

metricas = [
    ("Total de chunks", "76"),
    ("Errores registrados", "43"),
    ("Dominios cubiertos", "6 (Strategy, Data, Framing, Governance, EA, Leadership)"),
    ("Imágenes únicas", "10 (13%)"),
    ("Imágenes de dominio", "66 (87%)"),
    ("Tamaño del repositorio", "35.15 MB"),
]

# Crear tabla
rows = len(metricas) + 1
cols = 2
left = Inches(2)
top = Inches(2)
width = Inches(9)
height = Inches(4.5)

table = slide.shapes.add_table(rows, cols, left, top, width, height).table

# Encabezados
table.cell(0, 0).text = "Métrica"
table.cell(0, 1).text = "Valor"
for cell in [table.cell(0, 0), table.cell(0, 1)]:
    cell.fill.solid()
    cell.fill.fore_color.rgb = NAVY
    for paragraph in cell.text_frame.paragraphs:
        paragraph.font.color.rgb = WHITE
        paragraph.font.bold = True
        paragraph.font.size = Pt(16)

# Datos
for i, (metrica, valor) in enumerate(metricas, 1):
    table.cell(i, 0).text = metrica
    table.cell(i, 1).text = valor
    for cell in [table.cell(i, 0), table.cell(i, 1)]:
        cell.fill.solid()
        cell.fill.fore_color.rgb = WHITE if i % 2 == 1 else LIGHT_GRAY
        for paragraph in cell.text_frame.paragraphs:
            paragraph.font.size = Pt(14)
            paragraph.font.color.rgb = DARK_GRAY

# ============ SLIDE 8: PENDIENTES ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, LIGHT_GRAY)
add_title_bar(slide, "📋 Pendientes", "Próximos pasos estratégicos")

pendientes = [
    "☐ Resolver API key AQ para Nano Banana (esperar fix de Google o conseguir clave AIza)",
    "☐ Generar imágenes únicas para los 66 chunks restantes",
    "☐ Integrar daily_brain_eater.py para ingesta automática desde CSV",
    "☐ Agregar modo de repetición espaciada (SM-2/FSRS)",
    "☐ Conectar Speaking Gym con corrección automática de errores",
    "☐ Exportar progreso semanal a PDF para seguimiento",
]
add_bullet_slide(slide, "Pendientes", pendientes, y=1.6, font_size=20)

# ============ SLIDE 9: REGLAS DE ORO ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, NAVY)
add_title_bar(slide, "🏆 Reglas de Oro Aplicadas", "Lecciones del ecosistema Python")

reglas = [
    "1. Siempre verifica dónde estás con pwd (la terminal no tiene GPS)",
    "2. Activa el .venv antes de instalar o ejecutar (cada proyecto tiene sus librerías)",
    "3. Comandos siempre con espacios (cd .. no cd..)",
    "4. Nunca subas .venv a GitHub (pesa mucho y es específico de tu Mac)",
    "5. Documenta cada error que resuelvas (no repetirás el mismo error)",
    "6. Meta-regla: Si algo no funciona, detente y verifica antes de seguir",
]
add_bullet_slide(slide, "Reglas", reglas, y=1.6, font_size=20)

# ============ SLIDE 10: CIERRE ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, NAVY)

txBox = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(2))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "Sesión completada ✅"
p.font.size = Pt(48)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

txBox2 = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(11), Inches(1))
tf2 = txBox2.text_frame
p2 = tf2.paragraphs[0]
p2.text = "8 de diciembre de 2026 | 76 chunks | 43 errores | 10 imágenes únicas"
p2.font.size = Pt(20)
p2.font.color.rgb = GOLD
p2.alignment = PP_ALIGN.CENTER

txBox3 = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(11), Inches(0.8))
tf3 = txBox3.text_frame
p3 = tf3.paragraphs[0]
p3.text = "Próxima sesión: Speaking Gym + generación de imágenes restantes"
p3.font.size = Pt(16)
p3.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
p3.alignment = PP_ALIGN.CENTER

# ============ GUARDAR ============
output_path = 'Lecciones_Aprendidas_08Dic2026.pptx'
prs.save(output_path)
print(f'✅ Presentación generada: {output_path}')
print(f'📊 Total de slides: {len(prs.slides)}')
