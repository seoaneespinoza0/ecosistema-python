from fpdf import FPDF
from fpdf.enums import XPos, YPos

class ExecutivePDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(30, 58, 95)
        self.cell(0, 10, 'Lecciones Aprendidas: Executive English Accelerator', new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        self.set_font('Helvetica', '', 10)
        self.set_text_color(100, 116, 139)
        self.cell(0, 5, '8 de Diciembre de 2026 | Miguel Seoane | MacBook Air M4', new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        self.ln(4)
        self.set_draw_color(13, 148, 136)
        self.set_line_width(0.8)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(6)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(148, 163, 184)
        self.cell(0, 10, f'Pagina {self.page_no()}/{{nb}} | Ecosistema Python Profesional', align='C')

    def section_title(self, title, icon="[::]"):
        self.set_font('Helvetica', 'B', 13)
        self.set_text_color(13, 148, 136)
        self.cell(0, 8, f'{icon} {title}', new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='L')
        self.set_draw_color(226, 232, 240)
        self.set_line_width(0.3)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)

    def body_text(self, text):
        self.set_font('Helvetica', '', 10.5)
        self.set_text_color(51, 65, 85)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def bullet_point(self, text, bold_part=""):
        self.set_font('Helvetica', '', 10.5)
        self.set_text_color(51, 65, 85)
        self.cell(5, 5.5, '->')
        if bold_part:
            self.set_font('Helvetica', 'B', 10.5)
            self.cell(self.get_string_width(bold_part) + 1, 5.5, bold_part)
            self.set_font('Helvetica', '', 10.5)
            self.multi_cell(0, 5.5, text)
        else:
            self.multi_cell(0, 5.5, text)
        self.ln(1)

    def code_block(self, text):
        self.set_font('Courier', '', 9.5)
        self.set_text_color(30, 58, 95)
        self.set_fill_color(248, 250, 252)
        self.multi_cell(0, 5, text, align='L', fill=True)
        self.ln(3)

    def add_table(self, headers, data):
        col_widths = [90, 100]
        self.set_font('Helvetica', 'B', 10)
        self.set_fill_color(30, 58, 95)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 7, h, 1, 0, 'C', True)
        self.ln()
        self.set_font('Helvetica', '', 9.5)
        self.set_text_color(51, 65, 85)
        fill = False
        for row in data:
            self.set_fill_color(248, 250, 252) if fill else self.set_fill_color(255, 255, 255)
            max_h = 7
            for i, cell in enumerate(row):
                lines = self.multi_cell(col_widths[i], 5, cell, split_only=True)
                h = len(lines) * 5
                if h > max_h: max_h = h
            x_start = self.get_x()
            y_start = self.get_y()
            for i, cell in enumerate(row):
                self.set_xy(x_start + sum(col_widths[:i]), y_start)
                self.multi_cell(col_widths[i], 5, cell, 1, 'L', fill)
            self.set_y(y_start + max_h)
            fill = not fill
        self.ln(4)

# --- GENERACION DEL PDF ---
pdf = ExecutivePDF()
pdf.alias_nb_pages()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

pdf.section_title("1. Resumen Ejecutivo", "[OK]")
pdf.body_text("Este documento captura los hitos tecnicos, bloqueos resueltos y la arquitectura final del proyecto 'Executive English Accelerator' desarrollado el 8 de diciembre de 2026. El proyecto transforma una base de datos de 76 chunks de vocabulario ejecutivo y 43 errores recurrentes en una aplicacion web interactiva con anclas visuales mnemotecnicas.")

pdf.section_title("2. Logros del Dia (8 Dic)", "[STAR]")
logros = [
    ("App Web Funcional: ", "Servidor local en http://localhost:8000 con 76 tarjetas interactivas y sistema de Error Guardrails."),
    ("Sistema Visual Hibrido: ", "6 ilustraciones de dominio (fallback) + 10 ilustraciones unicas generadas por IA (Nano Banana)."),
    ("Motor de Sembrado: ", "Script seed_chunk_images.py que mapea automaticamente dominios a chunks para garantizar cobertura visual del 100%."),
    ("Backup en la Nube: ", "Repositorio GitHub actualizado con 89 archivos (35.15 MB), incluyendo codigo, datos y assets."),
    ("Modos de Estudio: ", "Implementacion de Modo Estudio (con imagen) y Modo Evaluacion (memoria pura sin imagen).")
]
for bold, text in logros:
    pdf.bullet_point(text, bold)

pdf.section_title("3. Bloqueos Tecnicos y Soluciones", "[!]")
pdf.body_text("A continuacion, los errores criticos encontrados durante la sesion y las soluciones aplicadas:")
bloqueos = [
    ("API Key Formato AQ vs AIza: ", "Google migro a claves AQ, pero el endpoint de Nano Banana las rechazaba (API_KEY_INVALID). Solucion: Implementar fallback con imagenes de dominio y generacion manual de lotes."),
    ("Comentarios (#) en Terminal: ", "Pegar bloques de codigo con comentarios '#' causaba 'command not found'. Solucion: Ejecutar linea por linea o usar scripts .py."),
    ("Imagenes Duplicadas: ", "El seed inicial asignaba 1 imagen por dominio a todos los chunks. Solucion: Script de sembrado + generacion progresiva de imagenes unicas por chunk."),
    ("Visor de PowerPoint: ", "Mac no tenia app asociada a .pptx. Solucion: Migrar documentacion a PDF nativo con fpdf2.")
]
for bold, text in bloqueos:
    pdf.bullet_point(text, bold)

pdf.section_title("4. Arquitectura Final del Proyecto", "[ARCH]")
pdf.body_text("Estructura de carpetas y archivos del ecosistema proyecto_ingles:")
arquitectura = """proyecto_ingles/
+-- index.html              (App web interactiva - 76 chunks)
+-- data.json               (Base de datos: chunks + errores)
+-- generate_assets.py      (Generador de imagenes con Nano Banana)
+-- seed_chunk_images.py    (Mapeador de fallback por dominio)
+-- sync_sheet.py           (Sincronizacion con Google Sheets)
+-- assets/
|   +-- domains/            (6 ilustraciones de dominio .jpg)
|   +-- chunks/             (76 imagenes .png: 10 unicas + 66 fallback)
+-- .venv/                  (Entorno virtual Python 3.15.2)"""
pdf.code_block(arquitectura)

pdf.section_title("5. Comandos Clave (Ritual Diario)", "[CMD]")
comandos = [
    "cd ~/Desarrollo/proyecto_ingles          # Entrar al proyecto",
    "source .venv/bin/activate                # Activar entorno virtual",
    "python generate_assets.py --limit 10     # Generar 10 imagenes unicas",
    "python seed_chunk_images.py              # Asignar fallback de dominio",
    "python -m http.server 8000               # Levantar app web",
    "git add . && git commit -m '...' && git push  # Backup a GitHub"
]
pdf.code_block("\n".join(comandos))

pdf.section_title("6. Metricas del Proyecto", "[DATA]")
metricas = [
    ["Total de Chunks", "76 chunks de vocabulario ejecutivo C1/C2"],
    ["Errores Registrados", "43 errores recurrentes (Error Guardrails)"],
    ["Dominios Cubiertos", "6 (Strategy, Data, Framing, Governance, EA, Leadership)"],
    ["Imagenes Unicas", "10 (13%) - Generadas por Nano Banana"],
    ["Imagenes de Dominio", "66 (87%) - Fallback visual por categoria"],
    ["Tamano del Repo", "35.15 MB subidos a GitHub"]
]
pdf.add_table(["Metrica", "Valor / Descripcion"], metricas)

pdf.section_title("7. Proximos Pasos Estrategicos", "[NEXT]")
pendientes = [
    "Resolver la incompatibilidad de API Key AQ para reactivar Nano Banana.",
    "Generar imagenes unicas para los 66 chunks restantes (lotes de 10/dia).",
    "Integrar daily_brain_eater.py para ingesta automatica desde CSV diario.",
    "Implementar algoritmo de repeticion espaciada (SM-2/FSRS) en la app.",
    "Conectar el Speaking Gym con correccion automatica de errores de audio."
]
for p in pendientes:
    pdf.bullet_point(p)

output_path = 'Lecciones_Aprendidas_08Dic2026.pdf'
pdf.output(output_path)
print(f'PDF Ejecutivo generado: {output_path}')
