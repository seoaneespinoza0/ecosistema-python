from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
import os

# ============================================================
# CONFIGURACIÓN DE PÁGINA
# ============================================================
ANCHO_PAGINA = A4[0]  # 595.27 puntos
ALTO_PAGINA = A4[1]   # 841.89 puntos
MARGEN_IZQ = 2*cm
MARGEN_DER = 2*cm
ANCHO_UTIL = ANCHO_PAGINA - MARGEN_IZQ - MARGEN_DER  # ~17cm

salida = os.path.expanduser("~/Desarrollo/Documentacion/Ecosistema_Python_Resumen.pdf")

doc = SimpleDocTemplate(
    salida,
    pagesize=A4,
    rightMargin=MARGEN_DER,
    leftMargin=MARGEN_IZQ,
    topMargin=2*cm,
    bottomMargin=2*cm
)

# ============================================================
# ESTILOS
# ============================================================
styles = getSampleStyleSheet()

titulo_principal = ParagraphStyle(
    'TituloPrincipal', parent=styles['Title'],
    fontSize=20, textColor=HexColor('#1e3a8a'),
    spaceAfter=0.5*cm, alignment=TA_CENTER, fontName='Helvetica-Bold'
)

subtitulo = ParagraphStyle(
    'Subtitulo', parent=styles['Heading2'],
    fontSize=13, textColor=HexColor('#2563eb'),
    spaceAfter=0.3*cm, spaceBefore=0.4*cm, fontName='Helvetica-Bold'
)

subtitulo2 = ParagraphStyle(
    'Subtitulo2', parent=styles['Heading3'],
    fontSize=11, textColor=HexColor('#475569'),
    spaceAfter=0.2*cm, spaceBefore=0.3*cm, fontName='Helvetica-Bold'
)

texto_normal = ParagraphStyle(
    'TextoNormal', parent=styles['Normal'],
    fontSize=9, spaceAfter=0.15*cm, alignment=TA_JUSTIFY, leading=12
)

texto_negrita = ParagraphStyle(
    'TextoNegrita', parent=styles['Normal'],
    fontSize=9, fontName='Helvetica-Bold', spaceAfter=0.15*cm
)

codigo = ParagraphStyle(
    'Codigo', parent=styles['Normal'],
    fontSize=8, fontName='Courier',
    backColor=HexColor('#f1f5f9'),
    leftIndent=0.8*cm, rightIndent=0.8*cm,
    spaceAfter=0.2*cm, spaceBefore=0.1*cm, leading=10
)

# Estilo de tabla reutilizable (fuente pequeña, padding mínimo)
ESTILO_TABLA_BASE = [
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#1e3a8a')),
    ('TEXTCOLOR', (0, 0), (-1, 0), white),
    ('FONTSIZE', (0, 0), (-1, -1), 7.5),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('GRID', (0, 0), (-1, -1), 0.4, HexColor('#cccccc')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#f8fafc'), white]),
    ('PADDING', (0, 0), (-1, -1), 4),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
]

contenido = []

# ============================================================
# PORTADA
# ============================================================
contenido.append(Spacer(1, 3*cm))
contenido.append(Paragraph("📘 Preparación del Ecosistema Python", titulo_principal))
contenido.append(Spacer(1, 0.5*cm))
contenido.append(Paragraph("Documentación Técnica Completa", styles['Normal']))
contenido.append(Paragraph("Configuración, Errores, Soluciones y Plan de Desarrollo", styles['Normal']))
contenido.append(Spacer(1, 1.5*cm))

info_portada = [
    ["Fecha:", "4 de diciembre de 2026"],
    ["Equipo:", "MacBook Air M4 (Apple Silicon ARM64)"],
    ["Usuario:", "Seoane"],
    ["Versión Python:", "3.15.2"],
    ["Homebrew:", "7.0.19"],
]
tabla_info = Table(info_portada, colWidths=[4*cm, 9*cm])
tabla_info.setStyle(TableStyle([
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
    ('TEXTCOLOR', (0, 0), (0, -1), HexColor('#2563eb')),
    ('PADDING', (0, 0), (-1, -1), 6),
]))
contenido.append(tabla_info)
contenido.append(PageBreak())

# ============================================================
# SECCIÓN 1: ARQUITECTURA
# ============================================================
contenido.append(Paragraph("1. Arquitectura Final Instalada", subtitulo))
contenido.append(Spacer(1, 0.2*cm))

arquitectura = [
    ["Componente", "Versión", "Ruta", "Función"],
    ["Homebrew", "7.0.19", "/opt/homebrew/bin/brew", "Administrador de paquetes"],
    ["Python", "3.15.2", "/opt/homebrew/bin/python3", "Lenguaje de programación"],
    ["pip", "26.2.2", "/opt/homebrew/bin/pip3", "Gestor de librerías"],
    ["VS Code", "Último", "Aplicaciones", "Editor de código"],
    ["Git", "Instalado", "/usr/bin/git", "Control de versiones"],
]
# Anchos: 3 + 2 + 5 + 4 = 14cm (cabe en 17cm)
tabla_arq = Table(arquitectura, colWidths=[3*cm, 2*cm, 5*cm, 4*cm])
tabla_arq.setStyle(TableStyle(ESTILO_TABLA_BASE))
contenido.append(tabla_arq)
contenido.append(Spacer(1, 0.5*cm))

# ============================================================
# SECCIÓN 2: EXTENSIONES VS CODE
# ============================================================
contenido.append(Paragraph("2. Extensiones de VS Code Instaladas", subtitulo))
contenido.append(Spacer(1, 0.2*cm))

extensiones = [
    ["Extensión", "Editor", "Propósito"],
    ["Python", "Microsoft", "Soporte esencial para Python"],
    ["Pylance", "Microsoft", "Autocompletado inteligente y análisis de código"],
    ["Jupyter", "Microsoft", "Notebooks interactivos para análisis"],
    ["GitLens", "GitKraken", "Visualización avanzada de Git"],
]
tabla_ext = Table(extensiones, colWidths=[3*cm, 3*cm, 8*cm])
tabla_ext.setStyle(TableStyle(ESTILO_TABLA_BASE))
contenido.append(tabla_ext)
contenido.append(PageBreak())

# ============================================================
# SECCIÓN 3: ESTRUCTURA DE PROYECTOS
# ============================================================
contenido.append(Paragraph("3. Estructura de Proyectos Creada", subtitulo))
contenido.append(Spacer(1, 0.2*cm))

proyectos = [
    ["Proyecto", "Propósito", "Librerías Clave"],
    ["mi_primer_proyecto", "Prueba inicial (análisis financiero)", "pandas, matplotlib"],
    ["proyecto_bi", "Business Intelligence y analítica", "pandas, numpy, matplotlib, seaborn, streamlit"],
    ["proyecto_ia", "Inteligencia artificial y APIs", "openai, fastapi, uvicorn, requests, httpx"],
    ["proyecto_documentos", "Word, Excel, PDFs (CV, reportes)", "python-docx, openpyxl, reportlab, lxml, pillow"],
    ["proyecto_web", "Desarrollo web y scraping", "flask, jinja2, requests, beautifulsoup4"],
    ["proyecto_automatizacion", "Bots, RPA, hardware, IoT, industrial", "selenium, schedule, python-telegram-bot, pyserial, gpiozero, pymodbus, opcua, paho-mqtt"],
]
tabla_proj = Table(proyectos, colWidths=[4*cm, 5*cm, 5*cm])
tabla_proj.setStyle(TableStyle(ESTILO_TABLA_BASE))
contenido.append(tabla_proj)
contenido.append(PageBreak())

# ============================================================
# SECCIÓN 4: CONCEPTO .VENV
# ============================================================
contenido.append(Paragraph("4. Concepto Clave: Entornos Virtuales (.venv)", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Analogía:</b> Cada proyecto es una cocina independiente con sus propios ingredientes. Si mezclas todos los ingredientes en una sola olla, el cacao arruina la pasta y el ajo arruina el pastel.", texto_normal))
contenido.append(Spacer(1, 0.2*cm))

contenido.append(Paragraph("<b>¿Por qué separar los entornos?</b>", texto_negrita))
razones = [
    "• Evita conflictos de versiones entre proyectos (Pandas 2.0 vs Pandas 3.0)",
    "• Mantiene el sistema limpio (no contamina el Python de macOS)",
    "• Permite reproducibilidad (cualquiera puede reconstruir tu proyecto con requirements.txt)",
    "• Facilita el trabajo en equipo y la subida a GitHub",
    "• Ahorra espacio en disco (solo instalas lo que cada proyecto necesita)",
]
for razon in razones:
    contenido.append(Paragraph(razon, texto_normal))

contenido.append(Spacer(1, 0.3*cm))
contenido.append(Paragraph("<b>Ritual de Trabajo Diario:</b>", texto_negrita))
contenido.append(Spacer(1, 0.2*cm))

ritual = [
    ["Paso", "Comando", "Acción"],
    ["1", "cd ~/Desarrollo/proyecto_X", "Entrar a la carpeta del proyecto"],
    ["2", "source .venv/bin/activate", "Activar el entorno (encender la cocina)"],
    ["3", "python mi_script.py", "Trabajar (escribir código, ejecutar scripts)"],
    ["4", "deactivate", "Desactivar al terminar (apagar la cocina)"],
]
tabla_ritual = Table(ritual, colWidths=[1.5*cm, 5*cm, 7.5*cm])
tabla_ritual.setStyle(TableStyle(ESTILO_TABLA_BASE))
contenido.append(tabla_ritual)
contenido.append(Spacer(1, 0.2*cm))

contenido.append(Paragraph("<b>Indicador Visual:</b> Cuando el entorno está activo, la terminal muestra:", texto_negrita))
contenido.append(Paragraph("(.venv) seoane@MacBook-Air-de-Seoane proyecto_documentos %", codigo))
contenido.append(PageBreak())

# ============================================================
# SECCIÓN 5: LECCIONES APRENDIDAS
# ============================================================
contenido.append(Paragraph("5. Lecciones Aprendidas: Errores, Causas y Soluciones", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Esta sección documenta todos los errores cometidos durante la configuración, sus causas raíz y las soluciones aplicadas.", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

# Lista de errores (cada uno como bloque separado para evitar sobreposición)
errores = [
    {
        "titulo": "Error 1: command not found: cd..",
        "causa": "Falta de espacio entre el comando 'cd' y el argumento '..'. La terminal interpretó 'cd..' como un comando único inexistente.",
        "solucion": "Siempre separar comandos y argumentos con espacios.",
        "codigo": "cd..        # ❌ Incorrecto\ncd ..       # ✅ Correcto"
    },
    {
        "titulo": "Error 2: ModuleNotFoundError: No module named 'reportlab'",
        "causa": "Se ejecutó un script de 'proyecto_documentos' usando el Python de 'mi_primer_proyecto'. Cada entorno virtual tiene sus propias librerías.",
        "solucion": "Siempre activar el .venv del proyecto donde está el script antes de ejecutarlo.",
        "codigo": "cd ~/Desarrollo/proyecto_documentos\nsource .venv/bin/activate\npython script.py"
    },
    {
        "titulo": "Error 3: No aparece .venv al usar 'ls'",
        "causa": "En macOS y Linux, los archivos y carpetas que comienzan con un punto (.) son ocultos por convención.",
        "solucion": "Usar 'ls -la' para ver todos los archivos, incluidos los ocultos.",
        "codigo": "ls -la"
    },
    {
        "titulo": "Error 4: brew: command not found",
        "causa": "Homebrew se instaló pero su ruta no estaba en el PATH del sistema.",
        "solucion": "Agregar la ruta de Homebrew al archivo de configuración ~/.zprofile",
        "codigo": "echo 'eval \"$(/opt/homebrew/bin/brew shellenv)\"' >> ~/.zprofile\nsource ~/.zprofile"
    },
    {
        "titulo": "Error 5: Python 3.9.6 en lugar de 3.15.2",
        "causa": "El PATH del sistema priorizaba el Python antiguo de Apple sobre el Python moderno de Homebrew.",
        "solucion": "Modificar el PATH para que Homebrew tenga prioridad.",
        "codigo": "export PATH=\"/opt/homebrew/opt/python@3.15/libexec/bin:/opt/homebrew/bin:$PATH\""
    },
    {
        "titulo": "Error 6: VS Code en Restricted Mode",
        "causa": "VS Code activa el modo restringido por seguridad cuando abres una carpeta nueva.",
        "solucion": "Hacer clic en 'Manage' en el banner azul y seleccionar 'Trust'.",
        "codigo": ""
    },
    {
        "titulo": "Error 7: Carpetas creadas en lugar equivocado",
        "causa": "Al crear carpetas sin verificar la ruta actual, se crearon dentro de otra carpeta.",
        "solucion": "Siempre verificar la ruta actual con 'pwd' antes de crear archivos o carpetas.",
        "codigo": "pwd"
    },
]

for err in errores:
    bloque = []
    bloque.append(Paragraph(f"<b>{err['titulo']}</b>", subtitulo2))
    bloque.append(Paragraph(f"<b>Causa:</b> {err['causa']}", texto_normal))
    bloque.append(Paragraph(f"<b>Solución:</b> {err['solucion']}", texto_normal))
    if err['codigo']:
        bloque.append(Paragraph(err['codigo'], codigo))
    bloque.append(Spacer(1, 0.2*cm))
    contenido.append(KeepTogether(bloque))

contenido.append(Paragraph("<b>Reglas de Oro Aprendidas:</b>", texto_negrita))
reglas = [
    "1. Siempre verificar en qué carpeta estás con 'pwd' antes de crear archivos",
    "2. Activar el .venv correcto antes de instalar librerías o ejecutar scripts",
    "3. Los comandos siempre van separados por espacios (cd .., no cd..)",
    "4. Usar 'ls -la' para ver archivos ocultos (los que empiezan con punto)",
    "5. No borrar nada sin primero verificar qué hay con 'ls'",
    "6. Cada proyecto tiene su propio Python y sus propias librerías",
]
for regla in reglas:
    contenido.append(Paragraph(regla, texto_normal))
contenido.append(PageBreak())

# ============================================================
# SECCIÓN 6: GUÍA DE COMANDOS
# ============================================================
contenido.append(Paragraph("6. Guía de Comandos de Terminal (Cheat Sheet)", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("A continuación, se documentan todos los comandos utilizados durante la configuración, organizados por categoría.", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

# 6.1 Navegación
contenido.append(Paragraph("<b>6.1 Navegación por carpetas</b>", subtitulo2))
contenido.append(Paragraph("<b>cd [ruta]</b> (Change Directory): Cambia de carpeta.", texto_negrita))
contenido.append(Paragraph("cd ~/Desarrollo          # Ir a la carpeta Desarrollo", codigo))
contenido.append(Paragraph("cd proyecto_bi           # Entrar a una subcarpeta", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>cd ..</b>: Sube un nivel (sale de la carpeta actual). <i>¡Ojo! Siempre con espacio.</i>", texto_negrita))
contenido.append(Paragraph("cd ..                    # Salir de proyecto_bi y volver a Desarrollo", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>cd ~</b>: Te lleva directamente a tu carpeta de usuario (home).", texto_negrita))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>pwd</b> (Print Working Directory): Muestra la ruta exacta donde estás parado. Es tu GPS.", texto_negrita))
contenido.append(Paragraph("pwd                      # Ej: /Users/seoane/Desarrollo/proyecto_bi", codigo))
contenido.append(Spacer(1, 0.3*cm))

# 6.2 Archivos
contenido.append(Paragraph("<b>6.2 Gestión de archivos y carpetas</b>", subtitulo2))
contenido.append(Paragraph("<b>ls</b> (List): Muestra los archivos visibles en la carpeta actual.", texto_negrita))
contenido.append(Paragraph("ls                       # Lista archivos normales", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>ls -la</b>: Muestra TODOS los archivos, incluidos los ocultos (los que empiezan con punto, como .venv).", texto_negrita))
contenido.append(Paragraph("ls -la                   # Lista completa con detalles", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>mkdir</b> (Make Directory): Crea una carpeta nueva.", texto_negrita))
contenido.append(Paragraph("mkdir proyecto_web       # Crea la carpeta proyecto_web", codigo))
contenido.append(Paragraph("mkdir -p ~/Desarrollo/Documentacion/CV  # Crea carpetas anidadas", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>cat [archivo]</b>: Muestra el contenido de un archivo de texto en la terminal.", texto_negrita))
contenido.append(Paragraph("cat requirements.txt     # Lee la receta de librerías", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>rm -rf [carpeta]</b>: Borra una carpeta y todo su contenido de forma DEFINITIVA (no va a la papelera).", texto_negrita))
contenido.append(Paragraph("⚠️ USAR CON EXTREMA PRECAUCIÓN", codigo))
contenido.append(Paragraph("rm -rf ~/Desarrollo/proyecto_documentos/proyecto_web  # Borra carpeta duplicada", codigo))
contenido.append(Spacer(1, 0.3*cm))

# 6.3 Terminal y Sistema
contenido.append(Paragraph("<b>6.3 Comandos de Terminal y Sistema</b>", subtitulo2))
contenido.append(Paragraph("<b>echo</b>: Imprime un texto o mensaje en la pantalla.", texto_negrita))
contenido.append(Paragraph("echo \"Hola, estoy en BI\"   # Muestra el mensaje en terminal", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>&&</b>: Encadena comandos. Ejecuta el siguiente SOLO si el anterior fue exitoso.", texto_negrita))
contenido.append(Paragraph("cd proyecto_bi && ls     # Entra a la carpeta y luego lista su contenido", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>| grep [texto]</b>: Filtra resultados. Busca una palabra específica en una lista larga.", texto_negrita))
contenido.append(Paragraph("pip list | grep pandas   # Busca si 'pandas' está en la lista de librerías", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>open [archivo]</b>: Abre un archivo con la aplicación predeterminada de Mac.", texto_negrita))
contenido.append(Paragraph("open Ecosistema_Python_Resumen.pdf  # Abre el PDF en el visor", codigo))
contenido.append(Spacer(1, 0.3*cm))

# 6.4 Python y Entornos
contenido.append(Paragraph("<b>6.4 Python y Entornos Virtuales (.venv)</b>", subtitulo2))
contenido.append(Paragraph("<b>python3 -m venv .venv</b>: Crea un entorno virtual (una 'cocina' aislada) en la carpeta actual.", texto_negrita))
contenido.append(Paragraph("python3 -m venv .venv    # Crea la carpeta oculta .venv", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>source .venv/bin/activate</b>: Activa el entorno virtual. La terminal mostrará (.venv) al inicio.", texto_negrita))
contenido.append(Paragraph("source .venv/bin/activate # Enciende la cocina del proyecto", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>deactivate</b>: Apaga el entorno virtual y regresa al Python normal del sistema.", texto_negrita))
contenido.append(Paragraph("deactivate               # Apaga la cocina", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>which python</b>: Te dice exactamente qué Python se está usando en este momento.", texto_negrita))
contenido.append(Paragraph("which python             # Debe mostrar la ruta dentro de .venv/bin/python", codigo))
contenido.append(Spacer(1, 0.3*cm))

# 6.5 Librerías
contenido.append(Paragraph("<b>6.5 Gestión de Librerías (pip)</b>", subtitulo2))
contenido.append(Paragraph("<b>pip install [librería]</b>: Descarga e instala una librería en el entorno activo.", texto_negrita))
contenido.append(Paragraph("pip install pandas       # Instala pandas", codigo))
contenido.append(Paragraph("pip install pandas numpy matplotlib  # Instala varias a la vez", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>pip list</b>: Muestra todas las librerías instaladas en el entorno actual.", texto_negrita))
contenido.append(Paragraph("pip list                 # Lista completa de ingredientes", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>pip freeze > requirements.txt</b>: Guarda la lista exacta de librerías y versiones en un archivo.", texto_negrita))
contenido.append(Paragraph("pip freeze > requirements.txt  # Guarda la receta", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>pip install -r requirements.txt</b>: Instala todas las librerías de un archivo (para reconstruir un entorno).", texto_negrita))
contenido.append(Paragraph("pip install -r requirements.txt  # Cocina la receta", codigo))
contenido.append(Spacer(1, 0.3*cm))

# 6.6 Homebrew
contenido.append(Paragraph("<b>6.6 Homebrew y Configuración del Sistema (Mac M4)</b>", subtitulo2))
contenido.append(Paragraph("<b>brew install [paquete]</b>: Instala programas usando Homebrew.", texto_negrita))
contenido.append(Paragraph("brew install python      # Instala Python", codigo))
contenido.append(Paragraph("brew install gh          # Instala GitHub CLI", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>export PATH=...</b>: Cambia temporalmente la ruta donde la Mac busca los programas.", texto_negrita))
contenido.append(Paragraph("export PATH=\"/opt/homebrew/bin:$PATH\"  # Prioriza Homebrew", codigo))
contenido.append(Spacer(1, 0.15*cm))
contenido.append(Paragraph("<b>echo '...' >> ~/.zprofile</b>: Guarda una configuración para que sea PERMANENTE cada vez que abres la terminal.", texto_negrita))
contenido.append(Paragraph("echo 'eval \"$(/opt/homebrew/bin/brew shellenv)\"' >> ~/.zprofile", codigo))
contenido.append(PageBreak())

# ============================================================
# SECCIÓN 7: ÁREAS DE DESARROLLO DE COMPETENCIAS
# ============================================================
contenido.append(Paragraph("7. Áreas de Desarrollo de Competencias", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Basado en tu perfil (MBA, consultoría, BI) y tus objetivos (generar flujo de caja, incursionar en automatización industrial y electrónica), estas son las áreas estratégicas para desarrollar:", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

# 7.1 Desarrollo Web
contenido.append(Paragraph("<b>7.1 Desarrollo Web (Alta demanda, monetización rápida)</b>", subtitulo2))
contenido.append(Paragraph("<b>Proyectos concretos:</b>", texto_negrita))
for p in [
    "• Landing pages para consultores (Streamlit o FastAPI)",
    "• Dashboards interactivos para clientes (visualización de KPIs en tiempo real)",
    "• Portafolio personal web para mostrar servicios de consultoría",
    "• APIs REST para aplicaciones móviles o web",
]:
    contenido.append(Paragraph(p, texto_normal))
contenido.append(Paragraph("<b>Librerías:</b> FastAPI, Streamlit, Flask, Jinja2", texto_normal))
contenido.append(Paragraph("<b>Potencial de ingresos:</b> $500-$2000 USD por dashboard personalizado", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

# 7.2 Automatización Industrial
contenido.append(Paragraph("<b>7.2 Automatización Industrial (Nicho especializado, alta rentabilidad)</b>", subtitulo2))
contenido.append(Paragraph("<b>Proyectos concretos:</b>", texto_negrita))
for p in [
    "• Monitoreo de sensores IoT (simulación con Raspberry Pi, puedes empezar sin hardware)",
    "• SCADA básico (sistemas de control y adquisición de datos)",
    "• Automatización de reportes industriales (Excel → PDF automáticos para plantas)",
    "• Análisis de datos de producción (OEE, eficiencia, mantenimiento predictivo)",
]:
    contenido.append(Paragraph(p, texto_normal))
contenido.append(Paragraph("<b>Librerías:</b> PyModbus, opcua, paho-mqtt, pandas, matplotlib", texto_normal))
contenido.append(Paragraph("<b>Limitación:</b> Para proyectos reales necesitas hardware (Arduino, Raspberry Pi, PLCs). Puedes empezar con simulaciones.", texto_normal))
contenido.append(Paragraph("<b>Potencial de ingresos:</b> $80-$150 USD/hora como consultor", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

# 7.3 Electrónica y Hardware
contenido.append(Paragraph("<b>7.3 Electrónica y Hardware (Requiere inversión inicial)</b>", subtitulo2))
contenido.append(Paragraph("<b>Proyectos concretos:</b>", texto_negrita))
for p in [
    "• Estaciones meteorológicas IoT (con ESP32 o Arduino)",
    "• Sistemas de riego automatizado (agricultura o jardines)",
    "• Domótica básica (control de luces, temperatura)",
    "• Prototipos de productos para emprendedores",
]:
    contenido.append(Paragraph(p, texto_normal))
contenido.append(Paragraph("<b>Herramientas necesarias:</b>", texto_negrita))
for h in ["• Arduino Uno (~$25 USD)", "• ESP32 (~$10 USD)", "• Sensores varios (~$50 USD inicial)", "• Raspberry Pi 4 (~$60 USD) - opcional"]:
    contenido.append(Paragraph(h, texto_normal))
contenido.append(Paragraph("<b>Librerías Python:</b> pyserial, gpiozero, adafruit-circuitpython", texto_normal))
contenido.append(Paragraph("<b>Alternativa sin hardware:</b> Simuladores como Tinkercad (gratis, online) o Proteus", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

# 7.4 Automatización de Procesos
contenido.append(Paragraph("<b>7.4 Automatización de Procesos (Tu fortaleza actual)</b>", subtitulo2))
contenido.append(Paragraph("<b>Proyectos concretos:</b>", texto_negrita))
for p in [
    "• Bots de Telegram/WhatsApp para atención al cliente o notificaciones",
    "• Web scraping (extracción de datos de sitios web)",
    "• Automatización de redes sociales (publicación programada)",
    "• RPA (Robotic Process Automation) para tareas repetitivas en escritorio",
]:
    contenido.append(Paragraph(p, texto_normal))
contenido.append(Paragraph("<b>Librerías:</b> selenium, playwright, python-telegram-bot, beautifulsoup4", texto_normal))
contenido.append(Paragraph("<b>Potencial de ingresos:</b> $300-$1000 USD por automatización vendida a PyMEs", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

# 7.5 Ciencia de Datos y ML
contenido.append(Paragraph("<b>7.5 Ciencia de Datos y Machine Learning (Alto valor)</b>", subtitulo2))
contenido.append(Paragraph("<b>Proyectos concretos:</b>", texto_negrita))
for p in [
    "• Predicción de ventas (modelos simples con scikit-learn)",
    "• Análisis de sentimiento (de reseñas o redes sociales)",
    "• Sistemas de recomendación (para e-commerce)",
    "• Detección de anomalías (en transacciones financieras)",
]:
    contenido.append(Paragraph(p, texto_normal))
contenido.append(Paragraph("<b>Librerías:</b> scikit-learn, tensorflow, keras, xgboost", texto_normal))
contenido.append(PageBreak())

# 7.6 Consultoría Estratégica
contenido.append(Paragraph("<b>7.6 Consultoría Estratégica (Tu diferenciador único)</b>", subtitulo2))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Propuesta de valor:</b> Combinar MBA + TOGAF + Python para ofrecer diagnósticos empresariales reproducibles, alineamiento operativo-estratégico y diseño de modelos de negocio con servicios digitales.", texto_normal))
contenido.append(Spacer(1, 0.2*cm))

contenido.append(Paragraph("<b>Sub-áreas de servicio:</b>", texto_negrita))
consult_sub = [
    ["Sub-área", "Qué se entrega", "Herramienta Python"],
    ["Diagnóstico empresarial", "Evaluación de madurez, arquitectura, procesos", "pandas + streamlit (dashboard interactivo)"],
    ["Alineamiento operativo-estratégico", "Matriz que traduce KPIs operativos a objetivos estratégicos", "pandas + matplotlib + openpyxl"],
    ["Traducción de variables", "Modelo que convierte datos de planta/ventas/finanzas en indicadores de dirección", "scikit-learn + pandas"],
    ["Diseño de modelos digitales", "Propuestas de servicios digitales con proyección financiera", "python-docx + reportlab + Excel"],
    ["Modelos TOGAF automatizados", "Arquitectura empresarial con diagramas y matrices generadas por código", "matplotlib + graphviz + python-docx"],
]
# Anchos: 4 + 6 + 4 = 14cm
tabla_consult = Table(consult_sub, colWidths=[4*cm, 6*cm, 4*cm])
tabla_consult.setStyle(TableStyle(ESTILO_TABLA_BASE))
contenido.append(tabla_consult)
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Librerías necesarias:</b>", texto_negrita))
contenido.append(Paragraph("pandas, numpy, matplotlib, seaborn, scikit-learn, streamlit, python-docx, openpyxl, reportlab, graphviz", texto_normal))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Proyectos de portafolio sugeridos:</b>", texto_negrita))
for p in [
    "• 'Diagnóstico TOGAF Express': Dashboard web que evalúa madurez de arquitectura en 30 minutos",
    "• 'Traductor KPI': Herramienta que toma datos operativos y genera indicadores estratégicos",
    "• 'Generador de Propuestas de Valor': Script que crea PDFs profesionales de consultoría",
    "• 'Matriz de Alineamiento': Visualización interactiva que conecta objetivos estratégicos con métricas operativas",
]:
    contenido.append(Paragraph(p, texto_normal))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Potencial de ingresos:</b> $100-$300 USD/hora. Proyectos de diagnóstico: $2,000-$8,000 USD. Modelo de consultoría productizada: $5,000-$15,000 USD.", texto_normal))
contenido.append(Spacer(1, 0.5*cm))

# 7.7 IA Generativa → Agéntica
contenido.append(Paragraph("<b>7.7 Inteligencia Artificial: De Generativa a Agéntica (Ruta de migración)</b>", subtitulo2))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Visión:</b> Pasar de usar IA como 'chatbot que responde' a construir un ecosistema de agentes que ejecutan trabajo real de consultoría de forma autónoma.", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Ruta de migración en 4 fases:</b>", texto_negrita))
ia_fases = [
    ["Fase", "Nombre", "Qué se domina", "Librerías clave", "Entregable vendible"],
    ["1", "IA Generativa (actual)", "Prompts, síntesis, NotebookLM, APIs de LLMs", "openai, anthropic, requests", "Servicios de síntesis documental"],
    ["2", "IA con Memoria (RAG)", "Chatbots sobre documentos propios", "langchain, chromadb, faiss, pypdf", "Asistente corporativo sobre manuales"],
    ["3", "Agentes simples", "IA que usa herramientas (busca, calcula, escribe)", "langchain, langgraph, crewai", "Agente de análisis financiero autónomo"],
    ["4", "Ecosistema de agentes", "Múltiples agentes colaborando (diagnóstico + análisis + propuesta)", "crewai, autogen, langgraph, mcp", "Consultoría agéntica completa"],
]
# Anchos: 1 + 2.5 + 4 + 3.5 + 3 = 14cm
tabla_ia = Table(ia_fases, colWidths=[1*cm, 2.5*cm, 4*cm, 3.5*cm, 3*cm])
tabla_ia.setStyle(TableStyle(ESTILO_TABLA_BASE))
contenido.append(tabla_ia)
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Proyectos concretos para el portafolio:</b>", texto_negrita))
for p in [
    "• 'Agente de Síntesis Ejecutiva': Lee reportes largos y genera executive summaries con KPIs (Fase 1-2)",
    "• 'RAG de Consultoría': Chatbot privado sobre tu base de conocimiento (metodología TOGAF, casos, frameworks) — sin comprometer confidencialidad de clientes (Fase 2)",
    "• 'Agente Financiero': Toma un Excel de presupuesto y genera análisis + proyecciones + recomendaciones (Fase 3)",
    "• 'Ecosistema de Agentes para Diagnóstico': 3 agentes trabajando juntos — uno entrevista al cliente, uno cruza con datos, uno genera el informe final (Fase 4)",
    "• 'Agente de Propuestas': Genera propuestas de consultoría personalizadas a partir de un brief del cliente (Fase 3-4)",
]:
    contenido.append(Paragraph(p, texto_normal))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Librerías a instalar en proyecto_ia (Fase 2-4):</b>", texto_negrita))
contenido.append(Paragraph("langchain, langgraph, crewai, pyautogen, chromadb, pypdf, tiktoken, faiss-cpu, mcp", texto_normal))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Nota sobre confidencialidad:</b> Al construir servicios de IA para clientes, siempre ofrecerás modelos locales o RAG privado. Nunca se envía información de UltraVal o clientes a APIs externas sin anonimizar. Esto es tu ventaja competitiva frente a consultoras que no saben implementar IA de forma segura.", texto_normal))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Potencial de ingresos:</b> Implementación de RAG corporativo: $3,000-$10,000 USD. Ecosistema de agentes para PyME: $8,000-$25,000 USD. Mantenimiento mensual: $500-$2,000 USD.", texto_normal))
contenido.append(Spacer(1, 0.3*cm))
contenido.append(Paragraph("<b>💡 Sinergia final:</b> Consultoría Estratégica + IA Agéntica = 'Consultoría Aumentada'. Ofreces diagnósticos que se ejecutan solos, reportes que se escriben solos, y modelos que se ajustan solos. Eso es lo que ninguna consultora tradicional puede replicar con tu combinación de MBA + TOGAF + Python.", texto_negrita))
contenido.append(PageBreak())

# ============================================================
# SECCIÓN 8: PLAN DE DESARROLLO
# ============================================================
contenido.append(Paragraph("8. Plan de Desarrollo por Fases", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Dado tu perfil (MBA, consultoría, BI, necesidad de flujo de caja), se sugiere este orden de prioridad:", texto_normal))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Fase 1 (Próximas 2 semanas) - Generación rápida de ingresos</b>", subtitulo2))
for item in ["1. Automatización de procesos (ya tienes la base)", "2. Desarrollo web básico (dashboards y landing pages)"]:
    contenido.append(Paragraph(item, texto_normal))
contenido.append(Spacer(1, 0.2*cm))

contenido.append(Paragraph("<b>Fase 2 (Mes 2-3) - Diferenciación</b>", subtitulo2))
for item in ["3. Ciencia de datos aplicada (predicción, análisis avanzado)", "4. Automatización industrial (software puro, sin hardware)"]:
    contenido.append(Paragraph(item, texto_normal))
contenido.append(Spacer(1, 0.2*cm))

contenido.append(Paragraph("<b>Fase 3 (Mes 4+) - Expansión</b>", subtitulo2))
contenido.append(Paragraph("5. Electrónica/IoT (requiere inversión en hardware)", texto_normal))
contenido.append(PageBreak())

# ============================================================
# SECCIÓN 9: PRÓXIMOS PASOS
# ============================================================
contenido.append(Paragraph("9. Próximos Pasos Pendientes", subtitulo))
contenido.append(Spacer(1, 0.2*cm))

pendientes = [
    ["Tarea", "Estado", "Prioridad"],
    ["Configurar cuenta de GitHub", "⏳ Pendiente", "Alta"],
    ["Instalar GitHub CLI (gh)", "⏳ Pendiente", "Alta"],
    ["Configurar identidad Git (user.name, user.email)", "⏳ Pendiente", "Alta"],
    ["Subir primer proyecto a GitHub", "⏳ Pendiente", "Media"],
    ["Instalar Jupyter kernel en cada entorno", "⏳ Pendiente", "Media"],
    ["Crear repositorio privado para CV", "⏳ Pendiente", "Media"],
    ["Generar CVs personalizados (arquitecta, finanzas, consultoría)", "⏳ Pendiente", "Alta"],
    ["Crear sistema de seguimiento de clientes/proyectos", "⏳ Pendiente", "Media"],
    ["Instalar librerías IA Fase 2-4 (langchain, crewai)", "⏳ Pendiente", "Media"],
    ["Diseñar primer agente de síntesis ejecutiva", "⏳ Pendiente", "Alta"],
]
tabla_pend = Table(pendientes, colWidths=[8*cm, 3*cm, 3*cm])
tabla_pend.setStyle(TableStyle(ESTILO_TABLA_BASE))
contenido.append(tabla_pend)
contenido.append(Spacer(1, 1*cm))

contenido.append(Paragraph("<i>Documento generado automáticamente con Python + ReportLab el 4 de diciembre de 2026.</i>", texto_normal))
contenido.append(Paragraph("<i>Este archivo se guarda en ~/Desarrollo/Documentacion/ como referencia futura.</i>", texto_normal))

# ============================================================
# GENERAR PDF
# ============================================================
doc.build(contenido)
print(f"✅ PDF generado exitosamente en: {salida}")