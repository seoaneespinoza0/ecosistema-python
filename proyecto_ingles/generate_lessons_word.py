from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime

doc = Document()

# --- ESTILOS ---
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

# --- TÍTULO ---
title = doc.add_heading('Lecciones Aprendidas — Executive English Accelerator', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# --- METADATA ---
meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
meta.add_run('Fecha: ').bold = True
meta.add_run('8 de diciembre de 2026\n')
meta.add_run('Autor: ').bold = True
meta.add_run('Miguel Seoane\n')
meta.add_run('Proyecto: ').bold = True
meta.add_run('Executive English Accelerator v1.0')

doc.add_paragraph()

# --- SECCIÓN 1: LOGROS ---
doc.add_heading('✅ Logros del Día', level=1)
logros = [
    ('App web funcional', 'http://localhost:8000 con 76 chunks y 43 errores'),
    ('6 ilustraciones de dominio', 'Brújula, escudo, paraguas, silos-hub, data-cash, puente'),
    ('10 ilustraciones únicas', 'Chunks #9, 10, 11, 12, 20, 24, 26, 27, 28, 29 generadas con Nano Banana'),
    ('Script de fallback visual', 'seed_chunk_images.py mapea dominio → chunk'),
    ('Modo Estudio y Evaluación', 'Visual con imagen / Sin imagen para memoria pura'),
    ('Backup a GitHub', '89 archivos, 35.15 MB subidos a ecosistema-python'),
]
for titulo, desc in logros:
    p = doc.add_paragraph()
    p.add_run(f'• {titulo}: ').bold = True
    p.add_run(desc)

# --- SECCIÓN 2: BLOQUEOS Y SOLUCIONES ---
doc.add_heading('🚨 Bloqueos y Soluciones', level=1)
bloqueos = [
    ('API Key formato AQ vs AIza', 
     'Google migró a claves AQ pero el endpoint de imágenes de Nano Banana aún las rechaza con API_KEY_INVALID. Solución temporal: imágenes manuales + fallback por dominio.'),
    ('Comillas en Terminal (dquote>)', 
     'Al pegar export GEMINI_API_KEY="..." sin cerrar comillas, la Terminal queda en modo dquote>. Fix: escribir " solo y Enter, o Ctrl+C y reintentar.'),
    ('Comentarios con # en Terminal', 
     'Pegar bloques con # causa command not found: #. Fix: ejecutar línea por línea sin comentarios.'),
    ('Imágenes duplicadas por dominio', 
     'El seed inicial asigna 1 imagen por dominio a todos los chunks de esa categoría. Fix: generar imágenes únicas por chunk con Nano Banana cuando la API funcione.'),
]
for titulo, desc in bloqueos:
    p = doc.add_paragraph()
    p.add_run(f'{titulo}: ').bold = True
    p.add_run(desc)

# --- SECCIÓN 3: ARQUITECTURA ---
doc.add_heading('🏗️ Arquitectura Final', level=1)
arquitectura = """proyecto_ingles/
├── index.html          (app web)
├── data.json           (76 chunks + 43 errores)
├── generate_assets.py  (Nano Banana image generator)
├── seed_chunk_images.py (domain fallback mapper)
├── sync_sheet.py       (sync from Google Sheets)
├── assets/
│   ├── domains/        (6 ilustraciones de dominio)
│   └── chunks/         (76 imágenes: 10 únicas + 66 fallback)
└── .venv/              (entorno virtual Python)"""

p = doc.add_paragraph()
p.add_run(arquitectura).font.name = 'Courier New'
p.add_run('').font.size = Pt(9)

# --- SECCIÓN 4: COMANDOS CLAVE ---
doc.add_heading('⚙️ Comandos Clave', level=1)
comandos = [
    ('Entrar al proyecto', 'cd ~/Desarrollo/proyecto_ingles'),
    ('Activar entorno', 'source .venv/bin/activate'),
    ('Generar imágenes (lote)', 'python generate_assets.py --limit 10'),
    ('Generar todas', 'python generate_assets.py'),
    ('Levantar app', 'python -m http.server 8000'),
    ('Desactivar entorno', 'deactivate'),
    ('Backup a GitHub', 'git add . && git commit -m "..." && git push'),
]
for accion, cmd in comandos:
    p = doc.add_paragraph()
    p.add_run(f'{accion}: ').bold = True
    run = p.add_run(cmd)
    run.font.name = 'Courier New'
    run.font.size = Pt(10)

# --- SECCIÓN 5: PENDIENTES ---
doc.add_heading('📋 Pendientes', level=1)
pendientes = [
    'Resolver API key AQ para Nano Banana (esperar fix de Google o conseguir clave AIza)',
    'Generar imágenes únicas para los 66 chunks restantes',
    'Integrar daily_brain_eater.py para ingesta automática desde CSV',
    'Agregar modo de repetición espaciada (SM-2/FSRS)',
    'Conectar Speaking Gym con corrección automática de errores',
]
for item in pendientes:
    doc.add_paragraph(f'☐ {item}', style='List Bullet')

# --- SECCIÓN 6: MÉTRICAS ---
doc.add_heading('📊 Métricas del Proyecto', level=1)
metricas = [
    ('Total de chunks', '76'),
    ('Errores registrados', '43'),
    ('Dominios cubiertos', '6 (Strategy, Data, Framing, Governance, EA, Leadership)'),
    ('Imágenes únicas', '10 (13%)'),
    ('Imágenes de dominio', '66 (87%)'),
    ('Tamaño del repositorio', '35.15 MB'),
]
tabla = doc.add_table(rows=1, cols=2)
tabla.style = 'Light Grid Accent 1'
hdr_cells = tabla.rows[0].cells
hdr_cells[0].text = 'Métrica'
hdr_cells[1].text = 'Valor'
for metrica, valor in metricas:
    row_cells = tabla.add_row().cells
    row_cells[0].text = metrica
    row_cells[1].text = valor

# --- GUARDAR ---
output_path = 'Lecciones_Aprendidas_08Dic2026.docx'
doc.save(output_path)
print(f'✅ Documento generado: {output_path}')
