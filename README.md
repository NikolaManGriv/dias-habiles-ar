# dias-habiles-ar
Aplicacion de python con Streamlit que permite calcular, a partir de una fecha de inicio y un plazo de dias habiles, el día habil de finalizacion del trámite. No se consulta el tramite en cuestion, solo la fecha de inicio y la ventana de dias habiles.
## Cálculo de días hábiles en Argentina / Business days calculation in Argentina

<a id="indice"></a>

**Índice / Index**

- [Español](#espanol)
- [English](#english)

---

<a id="espanol"></a>

## Español

### Cómo correr la app en local con uv

1. Instala uv (si no lo tienes):

   ```bash
   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. Entra a la carpeta del proyecto (donde están `main.py` y `requirements.txt`):

   ```bash
   cd dias-habiles-ar
   ```

3. Crea el entorno virtual:

   ```bash
   uv venv
   ```

4. Instala las dependencias:

   ```bash
   uv pip install -r requirements.txt
   ```

5. Corre la app:

   ```bash
   uv run streamlit run main.py
   ```

   La app se abre en http://localhost:8501. Necesita conexión a internet para consultar los feriados en [calendariosnacionales.com](https://calendariosnacionales.com).

[↑ Volver al índice](#indice)

---

<a id="english"></a>

## English

### How to run the app locally with uv

1. Install uv (if you don't have it):

   ```bash
   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. Go to the project folder (where `main.py` and `requirements.txt` are):

   ```bash
   cd dias-habiles-ar
   ```

3. Create the virtual environment:

   ```bash
   uv venv
   ```

4. Install the dependencies:

   ```bash
   uv pip install -r requirements.txt
   ```

5. Run the app:

   ```bash
   uv run streamlit run main.py
   ```

   The app opens at http://localhost:8501. It needs an internet connection to fetch the holidays from [calendariosnacionales.com](https://calendariosnacionales.com).

[↑ Back to index](#indice)
