from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
import os

# Configuración
salida = os.path.expanduser("~/Desarrollo/Documentacion/Guia_Rapida_GitHub_Lecciones_05Dic2026.pdf")
doc = SimpleDocTemplate(salida, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)

# Estilos
styles = getSampleStyleSheet()
titulo = ParagraphStyle('Titulo', parent=styles['Title'], fontSize=18, textColor=HexColor('#1e3a8a'), spaceAfter=0.5*cm, alignment=TA_CENTER, fontName='Helvetica-Bold')
subtitulo = ParagraphStyle('Subtitulo', parent=styles['Heading2'], fontSize=12, textColor=HexColor('#2563eb'), spaceAfter=0.3*cm, spaceBefore=0.4*cm, fontName='Helvetica-Bold')
subtitulo2 = ParagraphStyle('Subtitulo2', parent=styles['Heading3'], fontSize=10, textColor=HexColor('#475569'), spaceAfter=0.2*cm, spaceBefore=0.3*cm, fontName='Helvetica-Bold')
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
contenido.append(Paragraph("📘 Guía Rápida: Lecciones Aprendidas & GitHub", titulo))
contenido.append(Paragraph("Manual de Consulta para el Día a Día", styles['Normal']))
contenido.append(Spacer(1, 1*cm))
contenido.append(Paragraph("Fecha: 5 de diciembre de 2026", texto))
contenido.append(Paragraph("Autor: Seoane", texto))
contenido.append(Spacer(1, 2*cm))
contenido.append(Paragraph("<i>Este documento es tu referencia rápida. Úsalo cuando olvides un comando, necesites hacer un respaldo, o quieras entender por qué hicimos algo de cierta manera.</i>", texto))
contenido.append(PageBreak())

# SECCIÓN 1: ANALOGÍAS CLAVE
contenido.append(Paragraph("1. Analogías Clave (Para Entender el Proceso)", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Estas analogías te ayudarán a recordar cómo funciona todo:", texto))
contenido.append(Spacer(1, 0.3*cm))

analogias = [
    ["Concepto", "Analogía", "Qué significa en la práctica"],
    [".venv (entorno virtual)", "Cocina independiente", "Cada proyecto tiene sus propios ingredientes (librerías). No mezcles cocinas o se arruinan los platos."],
    ["requirements.txt", "Receta de cocina", "Lista exacta de ingredientes. Con esto puedes reconstruir la cocina en otra computadora."],
    ["pwd", "GPS de la terminal", "Te dice exactamente dónde estás parado. Úsalo antes de crear archivos."],
    ["git commit", "Foto del estado actual", "Captura el momento de tu trabajo. Puedes volver a esta foto si algo se rompe."],
    ["GitHub", "Bóveda en la nube", "Respaldo de tus fotos (commits). Si tu Mac falla, todo está seguro aquí."],
    [".gitignore", "Lista de 'no subir'", "Le dice a GitHub qué archivos ignorar (como .venv que pesa mucho)."],
    ["git add .", "Seleccionar archivos para la foto", "Prepara los archivos que van en el próximo commit."],
    ["git push", "Subir fotos a la nube", "Envía tus commits locales a GitHub."],
]
tabla_analogias = Table(analogias, colWidths=[3*cm, 3*cm, 8*cm])
tabla_analogias.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_analogias)
contenido.append(Spacer(1, 0.5*cm))

contenido.append(Paragraph("<b>Regla mental:</b> Trabajar en Python es como cocinar. Activas la cocina (.venv), cocinas (código), guardas la receta (requirements.txt), tomas foto (commit), y subes a la nube (push).", negrita))
contenido.append(PageBreak())

# SECCIÓN 2: COMANDOS ESENCIALES
contenido.append(Paragraph("2. Comandos Esenciales (Cheat Sheet)", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Estos son los comandos que usarás todos los días. Tenlos a la mano:", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>2.1 Navegación básica</b>", subtitulo2))
comandos_nav = [
    ["Comando", "Qué hace", "Ejemplo"],
    ["cd [ruta]", "Cambiar de carpeta", "cd ~/Desarrollo/proyecto_bi"],
    ["cd ..", "Subir un nivel (salir)", "cd .. (siempre con espacio)"],
    ["pwd", "Ver dónde estoy", "pwd → /Users/seoane/Desarrollo"],
    ["ls", "Listar archivos visibles", "ls"],
    ["ls -la", "Listar TODO (incluidos ocultos)", "ls -la (para ver .venv)"],
]
tabla_nav = Table(comandos_nav, colWidths=[3*cm, 4*cm, 7*cm])
tabla_nav.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_nav)
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>2.2 Entornos virtuales (.venv)</b>", subtitulo2))
comandos_venv = [
    ["Comando", "Qué hace", "Cuándo usarlo"],
    ["python3 -m venv .venv", "Crear entorno virtual", "Al crear un nuevo proyecto"],
    ["source .venv/bin/activate", "Activar entorno", "Antes de trabajar o instalar"],
    ["deactivate", "Desactivar entorno", "Al terminar de trabajar"],
    ["which python", "Ver qué Python uso", "Para verificar que estás en el correcto"],
    ["pip install [lib]", "Instalar librería", "Con el .venv activado"],
    ["pip freeze > requirements.txt", "Guardar receta", "Después de instalar librerías"],
]
tabla_venv = Table(comandos_venv, colWidths=[4*cm, 4*cm, 6*cm])
tabla_venv.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_venv)
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>2.3 Git y GitHub (respaldos)</b>", subtitulo2))
comandos_git = [
    ["Comando", "Qué hace", "Cuándo usarlo"],
    ["git add .", "Preparar archivos para commit", "Antes de cada commit"],
    ["git commit -m 'mensaje'", "Tomar foto del estado", "Después de cambios importantes"],
    ["git push", "Subir a GitHub", "Después de cada commit"],
    ["git pull", "Bajar cambios de GitHub", "Antes de trabajar si usas otra Mac"],
    ["git status", "Ver qué cambió", "Para revisar antes de commit"],
    ["git log --oneline", "Ver historial de fotos", "Para ver commits anteriores"],
]
tabla_git = Table(comandos_git, colWidths=[4*cm, 4*cm, 6*cm])
tabla_git.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_git)
contenido.append(PageBreak())

# SECCIÓN 3: GITHUB PASO A PASO
contenido.append(Paragraph("3. GitHub: Configuración Completa (Paso a Paso)", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Este es el proceso que seguimos para conectar tu Mac con GitHub. Úsalo como referencia si necesitas configurarlo en otra computadora:", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Paso 1: Crear cuenta en GitHub</b>", subtitulo2))
contenido.append(Paragraph("1. Ve a https://github.com", texto))
contenido.append(Paragraph("2. Haz clic en 'Sign up' o 'Continue with Google' (recomendado)", texto))
contenido.append(Paragraph("3. Usa tu correo Gmail (seoaneespinoza0@gmail.com)", texto))
contenido.append(Paragraph("4. Confirma tu correo electrónico", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Paso 2: Instalar GitHub CLI en Mac</b>", subtitulo2))
contenido.append(Paragraph("Abre Terminal y ejecuta:", texto))
contenido.append(Paragraph("brew install gh", codigo))
contenido.append(Paragraph("Esto instala la herramienta oficial de GitHub para trabajar desde la terminal.", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Paso 3: Configurar identidad Git</b>", subtitulo2))
contenido.append(Paragraph("Git necesita saber quién hace los cambios:", texto))
contenido.append(Paragraph("git config --global user.name 'Seoane'", codigo))
contenido.append(Paragraph("git config --global user.email 'seoaneespinoza0@gmail.com'", codigo))
contenido.append(Paragraph("Verifica con:", texto))
contenido.append(Paragraph("git config --list", codigo))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Paso 4: Login con GitHub CLI</b>", subtitulo2))
contenido.append(Paragraph("Ejecuta:", texto))
contenido.append(Paragraph("gh auth login", codigo))
contenido.append(Paragraph("Selecciona en orden:", texto))
contenido.append(Paragraph("1. GitHub.com", texto))
contenido.append(Paragraph("2. HTTPS", texto))
contenido.append(Paragraph("3. Yes (autenticar Git con credenciales)", texto))
contenido.append(Paragraph("4. Login with a web browser", texto))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Se abrirá el navegador. Si usaste Google para crear la cuenta, haz clic en 'Continue with Google'. Autoriza el acceso. Vuelve a la terminal y verás:", texto))
contenido.append(Paragraph("✓ Logged in as seoaneespinoza0", codigo))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Paso 5: Crear .gitignore (CRÍTICO)</b>", subtitulo2))
contenido.append(Paragraph("Antes de subir algo, crea el archivo que dice qué NO subir:", texto))
contenido.append(Paragraph("cd ~/Desarrollo", codigo))
contenido.append(Paragraph("nano .gitignore", codigo))
contenido.append(Paragraph("Escribe esto:", texto))
contenido.append(Paragraph(".venv/\nvenv/\nenv/\n__pycache__/\n*.py[cod]\n.DS_Store", codigo))
contenido.append(Paragraph("Guarda: Ctrl+O, Enter. Sale: Ctrl+X", texto))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>¿Por qué es crítico?</b> Sin esto, subirías carpetas .venv de cientos de MB que no sirven en otra computadora. Solo subes el código y el requirements.txt.", negrita))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Paso 6: Inicializar Git y primer commit</b>", subtitulo2))
contenido.append(Paragraph("cd ~/Desarrollo", codigo))
contenido.append(Paragraph("git init", codigo))
contenido.append(Paragraph("git add .", codigo))
contenido.append(Paragraph("git commit -m 'Primer commit: Ecosistema Python Mac M4 configurado'", codigo))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Paso 7: Crear repositorio en GitHub y subir</b>", subtitulo2))
contenido.append(Paragraph("gh repo create ecosistema-python --source=. --remote=origin --push --public --description 'Ecosistema de desarrollo Python en Mac M4'", codigo))
contenido.append(Paragraph("Esto crea el repositorio en GitHub y sube todo automáticamente.", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Paso 8: Verificar en el navegador</b>", subtitulo2))
contenido.append(Paragraph("open https://github.com/seoaneespinoza0/ecosistema-python", codigo))
contenido.append(Paragraph("Deberías ver todos tus archivos (excepto los .venv que el .gitignore protegió).", texto))
contenido.append(PageBreak())

# SECCIÓN 4: SINCRONIZACIÓN CON GITHUB (RITUAL DIARIO)
contenido.append(Paragraph("4. Sincronización con GitHub: Ritual Diario de Respaldos", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Esta es la sección más importante. Cada vez que trabajes en un proyecto, sigue este ritual para respaldar tu trabajo:", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>4.1 El Ritual de 3 Comandos (Después de trabajar)</b>", subtitulo2))
contenido.append(Paragraph("Cuando termines una sesión de trabajo (o hagas un cambio importante), ejecuta:", texto))
contenido.append(Spacer(1, 0.2*cm))

ritual = [
    ["Paso", "Comando", "Qué hace", "Analogía"],
    ["1", "git add .", "Prepara todos los archivos cambiados", "Seleccionar archivos para la foto"],
    ["2", "git commit -m 'mensaje'", "Crea una foto del estado actual", "Tomar la foto con descripción"],
    ["3", "git push", "Sube la foto a GitHub", "Subir la foto a la nube"],
]
tabla_ritual = Table(ritual, colWidths=[1.5*cm, 3.5*cm, 4*cm, 5*cm])
tabla_ritual.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_ritual)
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>Ejemplo real:</b>", negrita))
contenido.append(Paragraph("# Después de crear el script de CV personalizado", codigo))
contenido.append(Paragraph("cd ~/Desarrollo", codigo))
contenido.append(Paragraph("git add .", codigo))
contenido.append(Paragraph("git commit -m 'Agregado script generador de CV personalizado'", codigo))
contenido.append(Paragraph("git push", codigo))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>4.2 ¿Cuándo hacer commit?</b>", subtitulo2))
contenido.append(Paragraph("No esperes a que todo esté perfecto. Haz commit:", texto))
contenido.append(Paragraph("• Después de terminar una funcionalidad (ej: script de CV)", texto))
contenido.append(Paragraph("• Antes de hacer cambios grandes (para tener punto de retorno)", texto))
contenido.append(Paragraph("• Al final del día (respaldo diario)", texto))
contenido.append(Paragraph("• Cuando algo funcione por primera vez (celebra y respalda)", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>4.3 Mensajes de commit efectivos</b>", subtitulo2))
contenido.append(Paragraph("Usa mensajes descriptivos. Ejemplos:", texto))
contenido.append(Paragraph("# ✅ Buenos mensajes", codigo))
contenido.append(Paragraph("git commit -m 'Agregado análisis financiero con pandas'", codigo))
contenido.append(Paragraph("git commit -m 'Corregido error en generación de PDF'", codigo))
contenido.append(Paragraph("git commit -m 'Instaladas librerías de IA: langchain, crewai'", codigo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("# ❌ Malos mensajes", codigo))
contenido.append(Paragraph("git commit -m 'cambios'", codigo))
contenido.append(Paragraph("git commit -m 'fix'", codigo))
contenido.append(Paragraph("git commit -m 'actualización'", codigo))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>4.4 Verificar el estado antes de commit</b>", subtitulo2))
contenido.append(Paragraph("Antes de hacer commit, revisa qué cambió:", texto))
contenido.append(Paragraph("git status", codigo))
contenido.append(Paragraph("Te mostrará archivos en rojo (cambiados) y verde (preparados para commit).", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>4.5 Ver historial de commits</b>", subtitulo2))
contenido.append(Paragraph("Para ver todas las fotos que has tomado:", texto))
contenido.append(Paragraph("git log --oneline", codigo))
contenido.append(Paragraph("Verás algo como:", texto))
contenido.append(Paragraph("abc1234 Agregado script generador de CV personalizado", codigo))
contenido.append(Paragraph("def5678 Primer commit: Ecosistema Python Mac M4 configurado", codigo))
contenido.append(PageBreak())

# SECCIÓN 5: PECULIARIDADES DE LOS BACKUPS
contenido.append(Paragraph("5. Peculiaridades de los Respaldos en GitHub", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Estas son las cosas importantes que debes saber sobre cómo funciona GitHub:", texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>5.1 Qué SÍ se sube a GitHub</b>", subtitulo2))
si_sube = [
    "✅ Tu código Python (.py files)",
    "✅ Archivos requirements.txt (recetas de librerías)",
    "✅ Documentación (PDFs, Markdown)",
    "✅ Archivos de configuración (.gitignore, .vscode)",
    "✅ Scripts de automatización",
    "✅ Notebooks de Jupyter (.ipynb)",
]
for item in si_sube:
    contenido.append(Paragraph(item, texto))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>5.2 Qué NO se sube a GitHub (y por qué)</b>", subtitulo2))
no_sube = [
    ["Archivo/Carpeta", "Por qué no se sube", "Cómo se reconstruye"],
    [".venv/", "Pesa cientos de MB. Contiene rutas específicas de tu Mac.", "pip install -r requirements.txt"],
    ["__pycache__/", "Archivos compilados temporales de Python.", "Se regeneran automáticamente al ejecutar código."],
    [".DS_Store", "Archivo de sistema de Mac (metadatos de carpetas).", "No es necesario. Cada Mac tiene el suyo."],
    ["Archivos .env", "Contienen claves secretas (API keys, passwords).", "Se crean manualmente con las claves reales."],
    ["Datos sensibles", "Información de clientes, UltraVal, etc.", "Nunca subir datos reales. Usar datos ficticios."],
]
tabla_no_sube = Table(no_sube, colWidths=[3*cm, 5*cm, 6*cm])
tabla_no_sube.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_no_sube)
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>5.3 El poder de requirements.txt</b>", subtitulo2))
contenido.append(Paragraph("Este archivo es la clave de la portabilidad. Con él, puedes reconstruir tu entorno en cualquier computadora:", texto))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("# En una Mac nueva, después de clonar el repositorio:", codigo))
contenido.append(Paragraph("git clone https://github.com/seoaneespinoza0/ecosistema-python.git", codigo))
contenido.append(Paragraph("cd ecosistema-python/proyecto_documentos", codigo))
contenido.append(Paragraph("python3 -m venv .venv", codigo))
contenido.append(Paragraph("source .venv/bin/activate", codigo))
contenido.append(Paragraph("pip install -r requirements.txt", codigo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("En 2 minutos tienes el mismo entorno que en tu Mac actual.", negrita))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>5.4 Repositorios públicos vs privados</b>", subtitulo2))
contenido.append(Paragraph("<b>Público:</b> Cualquiera puede ver tu código. Bueno para portafolio profesional.", texto))
contenido.append(Paragraph("<b>Privado:</b> Solo tú (y quien autorices) pueden verlo. Bueno para código con datos sensibles.", texto))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("<b>Recomendación:</b> Usa repositorio público para proyectos de portafolio (sin datos reales). Usa privado para proyectos con información de clientes o UltraVal.", negrita))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>5.5 ¿Qué pasa si rompo algo?</b>", subtitulo2))
contenido.append(Paragraph("Si haces un cambio que rompe tu código, puedes volver a un commit anterior:", texto))
contenido.append(Paragraph("# Ver historial de commits", codigo))
contenido.append(Paragraph("git log --oneline", codigo))
contenido.append(Paragraph("# Volver a un commit específico (reemplaza abc1234 con el ID real)", codigo))
contenido.append(Paragraph("git checkout abc1234", codigo))
contenido.append(Paragraph("# Esto pone tu código en el estado de ese commit. Puedes copiar lo que necesites y volver al presente con:", codigo))
contenido.append(Paragraph("git checkout main", codigo))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>5.6 Trabajar desde otra computadora</b>", subtitulo2))
contenido.append(Paragraph("Si usas otra Mac o computadora:", texto))
contenido.append(Paragraph("# 1. Clonar el repositorio", codigo))
contenido.append(Paragraph("git clone https://github.com/seoaneespinoza0/ecosistema-python.git", codigo))
contenido.append(Paragraph("# 2. Entrar al proyecto", codigo))
contenido.append(Paragraph("cd ecosistema-python/proyecto_documentos", codigo))
contenido.append(Paragraph("# 3. Crear entorno virtual", codigo))
contenido.append(Paragraph("python3 -m venv .venv", codigo))
contenido.append(Paragraph("# 4. Activar", codigo))
contenido.append(Paragraph("source .venv/bin/activate", codigo))
contenido.append(Paragraph("# 5. Instalar librerías", codigo))
contenido.append(Paragraph("pip install -r requirements.txt", codigo))
contenido.append(Paragraph("# 6. Trabajar normalmente", codigo))
contenido.append(Spacer(1, 0.3*cm))

contenido.append(Paragraph("<b>5.7 Sincronizar cambios entre computadoras</b>", subtitulo2))
contenido.append(Paragraph("Si trabajaste en otra Mac y quieres traer esos cambios a tu Mac principal:", texto))
contenido.append(Paragraph("cd ~/Desarrollo", codigo))
contenido.append(Paragraph("git pull origin main", codigo))
contenido.append(Paragraph("Esto baja los últimos cambios de GitHub a tu Mac.", texto))
contenido.append(PageBreak())

# SECCIÓN 6: LECCIONES APRENDIDAS DE ERRORES
contenido.append(Paragraph("6. Lecciones Aprendidas de Errores Comunes", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Estos son los errores que cometimos durante la configuración. Léelos para no repetirlos:", texto))
contenido.append(Spacer(1, 0.3*cm))

errores = [
    {
        "titulo": "Error 1: 'command not found: cd..'",
        "causa": "Falta de espacio entre comando y argumento",
        "solucion": "Usar 'cd ..' (con espacio)",
        "leccion": "La terminal es literal. No interpreta intenciones."
    },
    {
        "titulo": "Error 2: 'ModuleNotFoundError: No module named reportlab'",
        "causa": "Ejecutar script con Python de otro proyecto",
        "solucion": "Activar .venv del proyecto correcto antes de ejecutar",
        "leccion": "Cada .venv tiene sus propias librerías. No se comparten."
    },
    {
        "titulo": "Error 3: 'brew: command not found' después de instalar",
        "causa": "PATH no configurado correctamente",
        "solucion": "Agregar Homebrew a .zprofile",
        "leccion": "Instalar no es suficiente. Debes decirle al sistema dónde encontrarlo."
    },
    {
        "titulo": "Error 4: Python 3.9.6 en lugar de 3.15.2",
        "causa": "PATH prioriza Python antiguo de Apple",
        "solucion": "Modificar PATH para priorizar Homebrew",
        "leccion": "Mac tiene su propio Python. No lo toques. Usa el de Homebrew."
    },
    {
        "titulo": "Error 5: Carpetas creadas en lugar equivocado",
        "causa": "No verificar ruta actual antes de crear",
        "solucion": "Usar 'pwd' antes de crear archivos",
        "leccion": "La terminal no tiene GPS automático. Tú debes saber dónde estás."
    },
    {
        "titulo": "Error 6: VS Code en Restricted Mode",
        "causa": "No confiar en la carpeta",
        "solucion": "Manage → Trust en el banner azul",
        "leccion": "VS Code bloquea ejecución por seguridad hasta que confíes."
    },
    {
        "titulo": "Error 7: GitHub login con contraseña falla",
        "causa": "Cuenta creada con Google/Apple no permite password",
        "solucion": "Usar 'Continue with Google' en el navegador",
        "leccion": "GitHub eliminó login por password para cuentas OAuth."
    },
]

for err in errores:
    bloque = []
    bloque.append(Paragraph(f"<b>{err['titulo']}</b>", subtitulo2))
    bloque.append(Paragraph(f"<b>Causa:</b> {err['causa']}", texto))
    bloque.append(Paragraph(f"<b>Solución:</b> {err['solucion']}", texto))
    bloque.append(Paragraph(f"<b>Lección:</b> {err['leccion']}", texto))
    bloque.append(Spacer(1, 0.2*cm))
    contenido.append(KeepTogether(bloque))

contenido.append(Spacer(1, 0.5*cm))
contenido.append(Paragraph("<b>Meta-regla:</b> Si algo no funciona, no intentes 10 veces lo mismo. Detente, verifica con 'pwd', 'which python', 'ls -la', y entiende qué está pasando antes de seguir.", negrita))
contenido.append(PageBreak())

# SECCIÓN 7: CHECKLIST DIARIO
contenido.append(Paragraph("7. Checklist Diario de Trabajo", subtitulo))
contenido.append(Spacer(1, 0.2*cm))
contenido.append(Paragraph("Usa este checklist cada vez que te sientes a trabajar:", texto))
contenido.append(Spacer(1, 0.3*cm))

checklist = [
    ["#", "Acción", "Comando", "Verificación"],
    ["1", "Abrir VS Code", "code ~/Desarrollo", "Ver carpetas de proyectos"],
    ["2", "Abrir terminal", "Terminal → New Terminal", "Ver prompt de terminal"],
    ["3", "Ir al proyecto", "cd proyecto_X", "pwd para verificar ruta"],
    ["4", "Activar entorno", "source .venv/bin/activate", "Ver (.venv) al inicio"],
    ["5", "Verificar Python", "which python", "Debe mostrar ruta de .venv"],
    ["6", "Trabajar", "python script.py", "Ejecutar código"],
    ["7", "Desactivar", "deactivate", "Desaparece (.venv)"],
    ["8", "Respaldar", "git add . && git commit -m '...' && git push", "Ver en GitHub"],
]
tabla_checklist = Table(checklist, colWidths=[1*cm, 3*cm, 5*cm, 5*cm])
tabla_checklist.setStyle(TableStyle(ESTILO_TABLA))
contenido.append(tabla_checklist)
contenido.append(Spacer(1, 0.5*cm))

contenido.append(Paragraph("<b>Recuerda:</b> Este documento es tu guía de consulta rápida. Cada vez que olvides algo, ábrelo y busca la sección correspondiente. Con el tiempo, estos comandos se volverán naturales.", negrita))
contenido.append(Spacer(1, 1*cm))

contenido.append(Paragraph("<i>Documento generado el 5 de diciembre de 2026.</i>", texto))
contenido.append(Paragraph("<i>Actualiza este documento cada vez que aprendas algo nuevo o cometas un error interesante.</i>", texto))

# Generar
doc.build(contenido)
print(f"✅ PDF generado: {salida}")