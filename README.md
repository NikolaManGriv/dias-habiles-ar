# dias-habiles-ar

**Cálculo de días hábiles en Argentina / Business days calculation in Argentina**

<a id="indice"></a>

**Índice / Index**

- [Español](#espanol)
- [English](#english)

---

<a id="espanol"></a>

## Español

Aplicación de Python con Streamlit que permite calcular, a partir de una fecha de inicio y un plazo de días hábiles, el día hábil de finalización del trámite. No se consulta el trámite en cuestión, solo la fecha de inicio y la ventana de días hábiles.

### ¿Por qué existe este repo?

Para no complicarse contando a mano los días hábiles de un trámite. Está pensado para plazos de trámites, por eso los días no laborables también se cuentan como no hábiles. Ingresás el día de inicio del trámite, cuántos días hábiles tarda y tu provincia, y la app te dice cuándo termina, salteando fines de semana, días no laborables y feriados, tanto nacionales como provinciales. Es para todo aquel que no quiera sufrir la burocracia argentina.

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

   La app se abre en http://localhost:8501. Necesita conexión a internet para consultar los feriados y días no laborables en [calendariosnacionales.com](https://calendariosnacionales.com).

[↑ Volver al índice](#indice)

---

<a id="english"></a>

## English

Python app built with Streamlit that calculates, from a start date and a term in business days, the business day on which the procedure ends. The procedure itself is not looked up, only the start date and the business-day window.

### Why does this repo exist?

So you don't have to count the business days of a procedure by hand. It's meant for procedure deadlines, which is why non-working days also count as non-business days. Enter the start date of the procedure, how many business days it takes and your province, and the app tells you when it ends, skipping weekends, non-working days and holidays, both national and provincial. It's for anyone who doesn't want to suffer Argentine bureaucracy.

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

   The app opens at http://localhost:8501. It needs an internet connection to fetch the holidays and non-working days from [calendariosnacionales.com](https://calendariosnacionales.com).

[↑ Back to index](#indice)
