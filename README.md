# dias-habiles-ar

**Cálculo de días hábiles en Argentina / Business days calculation in Argentina**

[link](https://calculadora-dias-habiles-argentina.streamlit.app/)

<a id="indice"></a>

**Índice / Index**

- [Español](#espanol)
- [English](#english)

---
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

2. Entra a la carpeta del proyecto (donde están `main.py` y `pyproject.toml`):

   ```bash
   cd dias-habiles-ar
   ```

3. Crea el entorno virtual e instala las dependencias:

   ```bash
   uv sync
   ```

4. Corre la app:

   ```bash
   uv run streamlit run main.py
   ```

   La app se abre en http://localhost:8501. Necesita conexión a internet para consultar los feriados y días no laborables en [calendariosnacionales.com](https://calendariosnacionales.com).

### Estructura del proyecto

```text
dias-habiles-ar/
├── main.py              # interfaz de Streamlit (punto de entrada)
├── constants/           # valores finales (URLs, provincias, límites, TTL de caché)
├── exceptions/          # errores propios (StartDateIsHolidayError, YearNotAvailableError)
├── functions/           # lógica: consulta de feriados y cálculo de la fecha de fin
├── tests/               # tests con pytest
├── check_api.py         # script para revisar la API de calendariosnacionales.com
└── pyproject.toml
```

---

### Aclaraciones

**Fuentes consultadas**

- [calendariosnacionales.com](https://calendariosnacionales.com): feriados nacionales y provinciales, y días no laborables nacionales.
- La librería [holidays](https://pypi.org/project/holidays/) de Python: complementa los feriados provinciales que la API no incluye.

Si una fecha figura en cualquiera de las dos fuentes, se toma como no hábil.

Algunos feriados o asuetos locales, de nivel provincial o municipal, pueden no estar contemplados porque no hay una API oficial del gobierno de donde obtener esos datos. Aún así, sucede en la menor cantidad de casos.

---

### Cómo correr los tests

Desde la carpeta del proyecto (necesita conexión a internet):

```bash
uv run pytest -v
```

`pyproject.toml` ya indica que los tests están en `tests/` y que la raíz del proyecto va en el `PYTHONPATH`, así que no hace falta pasar rutas.

[↑ Volver al índice](#indice)

---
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

2. Go to the project folder (where `main.py` and `pyproject.toml` are):

   ```bash
   cd dias-habiles-ar
   ```

3. Create the virtual environment and install the dependencies:

   ```bash
   uv sync
   ```

4. Run the app:

   ```bash
   uv run streamlit run main.py
   ```

   The app opens at http://localhost:8501. It needs an internet connection to fetch the holidays and non-working days from [calendariosnacionales.com](https://calendariosnacionales.com).

---

### Project structure

```text
dias-habiles-ar/
├── main.py              # Streamlit interface (entry point)
├── constants/           # final values (URLs, provinces, limits, cache TTL)
├── exceptions/          # custom errors (StartDateIsHolidayError, YearNotAvailableError)
├── functions/           # logic: holiday fetching and end date calculation
├── tests/               # pytest tests
├── check_api.py         # script to check the calendariosnacionales.com API
└── pyproject.toml
```
---

### Notes

**Sources**

- [calendariosnacionales.com](https://calendariosnacionales.com): national and provincial holidays, and national non-working days.
- The Python [holidays](https://pypi.org/project/holidays/) library: fills in provincial holidays the API does not list.

A date listed by either source is treated as a non-business day.

Some local holidays or days off, at provincial or municipal level, may not be included because there is no official government API to get that data from. However, this only happens very few cases.

---

### How to run the tests

From the project folder (needs an internet connection):

```bash
uv run pytest -v
```

`pyproject.toml` already sets `tests/` as the test folder and puts the project root on the `PYTHONPATH`, so no paths are needed.

[↑ Back to index](#indice)
