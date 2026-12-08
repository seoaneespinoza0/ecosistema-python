# Executive English Accelerator — Ecosistema Local (Python + Nano Banana)

Este paquete separa tus **datos (`data.json`)**, tus **imágenes generadas con Nano Banana (`assets/chunks/*.png`)** y la **interfaz ligera (`index.html`)** para escalar a 300+ chunks sin límites de tamaño.

## Inicio Rápido (en tu PC)

1. **Descomprime esta carpeta** e instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configura tu API Key de Gemini** (para Nano Banana):
   - **Windows PowerShell:** `$env:GEMINI_API_KEY="tu_api_key"`
   - **Mac / Linux:** `export GEMINI_API_KEY="tu_api_key"`

3. **Genera imágenes por chunk con Nano Banana** (con caché local para no repetir los ya generados):
   ```bash
   python generate_assets.py --limit 10   # Prueba primero con 10
   python generate_assets.py              # Luego genera los restantes
   ```

4. **Abre la aplicación en tu navegador** (sirviendo desde Python):
   ```bash
   python -m http.server 8000
   ```
   Luego abre **http://localhost:8000** en tu navegador.

## Cómo actualizar con nuevos chunks del Google Sheet
Exporta o publica como CSV las pestañas `Chunk Bank` y `Error Table` de tu Google Sheet y ejecuta:
```bash
python sync_sheet.py --chunks-csv "tu_url_o_archivo_chunks.csv" --errors-csv "tu_url_o_archivo_errores.csv"
python generate_assets.py
```
