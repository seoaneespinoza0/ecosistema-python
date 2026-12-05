from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
import os

# Configuración
salida = os.path.expanduser("~/Desarrollo/Documentacion/Lecciones_Aprendidas_05Dic2026.pdf")
doc = SimpleDocTemplate(salida, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)

# Estilos
styles = getSampleStyleSheet()
titulo = ParagraphStyle('Titulo', parent=styles['Title'], fontSize=20, textColor=HexColor('#1e3a8a'), spaceAfter=0.5*cm, alignment=TA_CENTER, fontName='Helvetica-Bold')
subtitulo = ParagraphStyle('Subtitulo', parent=styles['Heading2'], fontSize=13, textColor=HexColor('#2563eb'), spaceAfter=0.3*cm, spaceBefore=0.4*cm, fontName='Helvetica-Bold')
subtitulo2 = ParagraphStyle('Subtitulo2', parent=styles['Heading3'], fontSize=11, textColor=HexColor('#475569'), spaceAfter=0.2*cm, spaceBefore=0.3*cm, fontName='Helvetica-Bold')
texto = ParagraphStyle('Texto', parent=styles['Normal'], fontSize=9, spaceAfter=0.15*cm, alignment=TA_JUSTIFY, leading=12)
negrita = ParagraphStyle('Negrita', parent=styles['Normal'], fontSize=9, fontName='Helvetica-Bold', spaceAfter=0.15*cm)
codigo = ParagraphStyle('Codigo', parent=styles['Normal'], fontSize=8, fontName='Courier', backColor=HexColor('#f1f5f9'), leftIndent=0.8*cm, rightIndent=0.8*cm, spaceAfter=0.2*cm, leading=10)

ESTILO_TABLA = [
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

# PORTADA
contenido.append(Spacer(1, 3*cm))
contenido.append(Paragraph("📚 Lecciones Aprendidas", titulo))
contenido.append(Paragraph("De Cero a Ecosistema Python Profesional", styles['Normal']))
contenido.append(Spacer(1, 1*cm))
contenido.append(Paragraph("Fecha: 5 de diciembre de 2026", texto))
contenido.append(Paragraph("Autor: Seoane", texto))
contenido.append(Paragraph("Contexto: Configuración de MacBook Air M4 para desarrollo Python", texto))
contenido.append(Spacer(1, 2*cm))
contenido.append(Paragraph("<i>Este documento captura el proceso real de aprendizaje, los errores cometidos, las soluciones encontradas y las reglas de oro que surgieron de la experiencia práctica.</i>", texto))
contenido.append(PageBreak())

# SECCIÓN 1: EL PROCESO
contenido.append(Paragraph("1. El Proceso: De Cero a Ecosistema Funcional", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Contexto inicial:</b> Usuario con perfil MBA, consultoría estratégica (TOGAF), experiencia en BI y automatización, pero sin experiencia previa en desarrollo Python ni en macOS. Equipo nuevo: MacBook Air M4 con 256GB SSD.", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Fases del proceso:</b>", negrita))
fases = [
    ["Fase", "Duración", "Qué se logró", "Dificultad principal"],
    ["1. Instalación base", "30 min", "Homebrew, Python 3.15.2, VS Code", "PATH de Homebrew no configurado"],
    ["2. Primer proyecto", "45 min", "Análisis financiero con pandas/matplotlib", "Confusión entre .py y .ipynb"],
    ["3. Entornos virtuales", "1 hora", "5 proyectos con .venv independientes", "Entender la analogía de 'cocinas'"],
    ["4. Librerías por área", "30 min", "BI, IA, Docs, Web, Automatización", "Activar el .venv correcto antes de instalar"],
    ["5. Documentación", "1 hora", "PDF técnico con ReportLab", "Errores de formato en tablas"],
    ["6. GitHub", "20 min", "Repositorio público creado y subido", "Login con cuenta Google/Apple"],
]
tabla_fases = Table(fases, colWidths=[3*cm, 2*cm, 5*cm, 4*cm])
tabla_fases.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_fases)
contenido.append(Spacer(1, 0.5*cm))

contenido.append(Paragraph("<b>Resultado final:</b> Ecosistema profesional con 5 proyectos independientes, documentación completa, y respaldo en GitHub. Tiempo total: ~4 horas desde cero hasta producción.", texto))
contenido.append(PageBreak())

# SECCIÓN 2: ERRORES CRÍTICOS Y SOLUCIONES
contenido.append(Paragraph("2. Errores Críticos y Cómo Se Resolvieron", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Estos son los errores que más tiempo consumieron y las lecciones que dejaron:", texto))
contenido.append(Spacer(1, 0.3*cm))

errores = [
    {
        "titulo": "Error 1: 'command not found: cd..'",
        "impacto": "Alto - Bloqueó la navegación por 10 minutos",
        "causa_raiz": "Falta de espacio entre comando y argumento. La terminal interpretó 'cd..' como un solo comando.",
        "solucion": "Siempre usar espacios: 'cd ..' no 'cd..'",
        "leccion": "La terminal es literal. No interpreta intenciones, solo sintaxis exacta."
    },
    {
        "titulo": "Error 2: 'ModuleNotFoundError: No module named reportlab'",
        "impacto": "Alto - No se podía generar el PDF",
        "causa_raiz": "Se ejecutó el script con el Python de 'mi_primer_proyecto' en lugar de 'proyecto_documentos'. Cada .venv tiene sus propias librerías.",
        "solucion": "Siempre activar el .venv del proyecto antes de ejecutar: 'source .venv/bin/activate'",
        "leccion": "Los entornos virtuales son aislados. No puedes usar librerías de un proyecto en otro."
    },
    {
        "titulo": "Error 3: 'brew: command not found' después de instalar",
        "impacto": "Medio - Homebrew instalado pero no funcional",
        "causa_raiz": "La ruta de Homebrew no estaba en el PATH del sistema.",
        "solucion": "Agregar al .zprofile: echo 'eval \"$(/opt/homebrew/bin/brew shellenv)\"' >> ~/.zprofile",
        "leccion": "Instalar un programa no es suficiente. Debes decirle al sistema dónde encontrarlo."
    },
    {
        "titulo": "Error 4: Python 3.9.6 en lugar de 3.15.2",
        "impacto": "Alto - Se estaba usando el Python antiguo de Apple",
        "causa_raiz": "El PATH priorizaba /usr/bin/python3 (Apple) sobre /opt/homebrew/bin/python3 (Homebrew).",
        "solucion": "Modificar PATH: export PATH=\"/opt/homebrew/opt/python@3.15/libexec/bin:/opt/homebrew/bin:$PATH\"",
        "leccion": "Mac tiene su propio Python. No lo toques. Usa el de Homebrew para desarrollo."
    },
    {
        "titulo": "Error 5: Carpetas creadas en lugar equivocado",
        "impacto": "Medio - Estructura de proyectos desordenada",
        "causa_raiz": "No se verificó la ruta actual antes de crear carpetas.",
        "solucion": "Siempre usar 'pwd' antes de crear archivos o carpetas.",
        "leccion": "La terminal no tiene GPS automático. Tú debes saber dónde estás parado."
    },
]

for err in errores:
    bloque = []
    bloque.append(Paragraph(f"<b>{err['titulo']}</b>", subtitulo2))
    bloque.append(Paragraph(f"<b>Impacto:</b> {err['impacto']}", texto))
    bloque.append(Paragraph(f"<b>Causa raíz:</b> {err['causa_raiz']}", texto))
    bloque.append(Paragraph(f"<b>Solución:</b> {err['solucion']}", texto))
    bloque.append(Paragraph(f"<b>Lección:</b> {err['leccion']}", texto))
    bloque.append(Spacer(1, 0.2*cm))
    contenido.append(KeepTogether(bloque))

contenido.append(PageBreak())

# SECCIÓN 3: REGLAS DE ORO
contenido.append(Paragraph("3. Reglas de Oro del Desarrollo Python", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Estas reglas surgieron de los errores cometidos. Son no negociables:", texto))
contenido.append(Spacer(1, 0.3*cm))

reglas = [
    ["#", "Regla", "Por qué", "Ejemplo"],
    ["1", "Siempre verifica dónde estás con 'pwd'", "La terminal no tiene GPS automático", "pwd antes de crear archivos"],
    ["2", "Activa el .venv antes de instalar o ejecutar", "Cada proyecto tiene sus propias librerías", "source .venv/bin/activate"],
    ["3", "Comandos siempre con espacios", "La terminal es literal, no interpreta", "cd .. no cd.."],
    ["4", "Usa 'ls -la' para ver archivos ocultos", "Los que empiezan con . son invisibles", "ls -la para ver .venv"],
    ["5", "No borres sin verificar con 'ls'", "rm -rf es irreversible", "ls antes de rm"],
    ["6", "Cada proyecto tiene su propio Python", "No mezcles librerías entre proyectos", "which python para verificar"],
    ["7", "Guarda requirements.txt siempre", "Permite reconstruir el entorno", "pip freeze > requirements.txt"],
    ["8", "Nunca subas .venv a GitHub", "Pesa mucho y es específico de tu Mac", ".gitignore debe incluirlo"],
    ["9", "Confía en la carpeta en VS Code", "Restricted Mode bloquea ejecución", "Manage → Trust"],
    ["10", "Documenta cada error que resuelvas", "No repetirás el mismo error", "Este documento es ejemplo"],
]
tabla_reglas = Table(reglas, colWidths=[1*cm, 4*cm, 4*cm, 4*cm])
tabla_reglas.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_reglas)
contenido.append(Spacer(1, 0.5*cm))

contenido.append(Paragraph("<b>Meta-regla:</b> Si algo no funciona, no intentes 10 veces lo mismo. Detente, verifica con 'pwd', 'which python', 'ls -la', y entiende qué está pasando antes de seguir.", negrita))
contenido.append(PageBreak())

# SECCIÓN 4: RECOMENDACIONES PARA PRINCIPIANTES
contenido.append(Paragraph("4. Recomendaciones para Alguien que Empieza desde Cero", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Si tuviera que repetir este proceso, esto es lo que haría diferente:", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Antes de tocar la terminal:</b>", negrita))
rec1 = [
    "• Entiende la analogía de las 'cocinas' (.venv) antes de crear proyectos",
    "• Ten claro qué quieres construir (CV, dashboard, bot) antes de instalar librerías",
    "• Acepta que los errores son parte del aprendizaje. No te frustres, documenta.",
]
for r in rec1:
    contenido.append(Paragraph(r, texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Durante la configuración:</b>", negrita))
rec2 = [
    "• Ejecuta un comando a la vez. No copies bloques grandes sin entender.",
    "• Después de cada comando, verifica el resultado antes de seguir.",
    "• Si algo falla, lee el mensaje de error completo. La solución suele estar ahí.",
    "• Usa 'which python' constantemente para saber qué Python estás usando.",
]
for r in rec2:
    contenido.append(Paragraph(r, texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Después de configurar:</b>", negrita))
rec3 = [
    "• Haz tu primer proyecto simple (hola.py) antes de intentar algo complejo.",
    "• Documenta cada error que resuelvas. Este documento es tu mejor inversión.",
    "• Sube a GitHub desde el día 1. No esperes a que todo esté perfecto.",
    "• Crea un ritual diario: cd, activate, trabajar, deactivate, git add, commit, push.",
]
for r in rec3:
    contenido.append(Paragraph(r, texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Mentalidad:</b>", negrita))
contenido.append(Paragraph("• No eres 'programador' todavía. Eres un consultor aprendiendo una herramienta nueva.", texto))
contenido.append(Paragraph("• Tu ventaja no es saber Python. Es saber Python + MBA + TOGAF + BI.", texto))
contenido.append(Paragraph("• Los errores no son fracasos. Son datos. Documenta y sigue.", texto))
contenido.append(PageBreak())

# SECCIÓN 5: PRÓXIMOS PASOS INMEDIATOS
contenido.append(Paragraph("5. Próximos Pasos Inmediatos (Post-Configuración)", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Con el ecosistema listo, estas son las acciones de alto impacto:", texto))
contenido.append(Spacer(1, 0.3*cm))

pasos = [
    ["Prioridad", "Acción", "Impacto", "Tiempo estimado"],
    ["Alta", "Generar 3 CVs personalizados (arquitecta, finanzas, consultoría)", "Generación de ingresos inmediata", "2-3 horas"],
    ["Alta", "Instalar librerías IA Fase 2-4 (langchain, crewai)", "Diferenciación en el mercado", "30 minutos"],
    ["Alta", "Diseñar primer agente de síntesis ejecutiva", "Portafolio vendible", "4-6 horas"],
    ["Media", "Crear sistema de seguimiento de clientes/proyectos", "Organización del negocio", "2 horas"],
    ["Media", "Primer proyecto real de BI con datos propios", "Portafolio tangible", "3-4 horas"],
    ["Baja", "Explorar automatización industrial (simulación)", "Diversificación", "5-10 horas"],
]
tabla_pasos = Table(pasos, colWidths=[2*cm, 6*cm, 3*cm, 3*cm])
tabla_pasos.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_pasos)
contenido.append(Spacer(1, 0.5*cm))

contenido.append(Paragraph("<b>Recomendación inmediata:</b> Empezar con los CVs personalizados. Es la herramienta que más rápido te va a generar flujo de caja. Usa python-docx para crear plantillas profesionales que puedas adaptar a diferentes tipos de cliente.", negrita))
contenido.append(Spacer(1, 1*cm))

contenido.append(Paragraph("<i>Documento generado el 5 de diciembre de 2026.</i>", texto))
contenido.append(Paragraph("<i>Este es un documento vivo. Actualízalo cada vez que aprendas algo nuevo.</i>", texto))

# Generar
doc.build(contenido)
print(f"✅ PDF generado: {salida}")