from datetime import date, timedelta
from typing import Final

import requests
import streamlit as st
from holidays import country_holidays

MAX_DAY: Final = 31
MIN_DAY: Final = 0
YEAR: Final = 2027
CACHE_TTL: Final = 60 * 60 * 24 * 7
API_URL: Final = "https://calendariosnacionales.com/ar/v1/{year}/provincias/{province}.json"
NATIONAL_URL: Final = "https://calendariosnacionales.com/ar/v1/{year}/nacionales.json"

PROVINCES: Final = {
    "Buenos Aires": "buenos-aires",
    "Ciudad Autónoma de Buenos Aires": "caba",
    "Catamarca": "catamarca",
    "Chaco": "chaco",
    "Chubut": "chubut",
    "Córdoba": "cordoba",
    "Corrientes": "corrientes",
    "Entre Ríos": "entre-rios",
    "Formosa": "formosa",
    "Jujuy": "jujuy",
    "La Pampa": "la-pampa",
    "La Rioja": "la-rioja",
    "Mendoza": "mendoza",
    "Misiones": "misiones",
    "Neuquén": "neuquen",
    "Río Negro": "rio-negro",
    "Salta": "salta",
    "San Juan": "san-juan",
    "San Luis": "san-luis",
    "Santa Cruz": "santa-cruz",
    "Santa Fe": "santa-fe",
    "Santiago del Estero": "santiago-del-estero",
    "Tierra del Fuego": "tierra-del-fuego",
    "Tucumán": "tucuman",
}

# ISO 3166-2 codes used by the holidays library for each province, keyed by API id.
PROVINCE_CODES: Final = {
    "buenos-aires": "B",
    "caba": "C",
    "catamarca": "K",
    "chaco": "H",
    "chubut": "U",
    "cordoba": "X",
    "corrientes": "W",
    "entre-rios": "E",
    "formosa": "P",
    "jujuy": "Y",
    "la-pampa": "L",
    "la-rioja": "F",
    "mendoza": "M",
    "misiones": "N",
    "neuquen": "Q",
    "rio-negro": "R",
    "salta": "A",
    "san-juan": "J",
    "san-luis": "D",
    "santa-cruz": "Z",
    "santa-fe": "S",
    "santiago-del-estero": "G",
    "tierra-del-fuego": "V",
    "tucuman": "T",
}


class StartDateIsHolidayError(Exception):
    """Raised when the start date of a procedure is a holiday or a non-working day."""


class YearNotAvailableError(Exception):
    """Raised when the API has no holiday data for a year."""


def is_weekday(day):
    """Return True if the day falls Monday to Friday.

    Args:
        day: Date to check.

    Returns:
        True for Monday to Friday, False for Saturday and Sunday.
    """
    return day.weekday() < 5


@st.cache_data(ttl=CACHE_TTL, show_spinner=False)
def fetch_holidays(year, province_id):
    """Fetch the national and provincial holidays of a year.

    Combines the API with the holidays library, since the API does not list
    every provincial holiday. A day listed by either one is returned.
    The result is cached for CACHE_TTL seconds.

    Args:
        year: Year to query.
        province_id: Province identifier used by the API (e.g. "jujuy").

    Returns:
        List of holidays (national and provincial) as returned by the API,
        plus the library's holidays as {"date": "YYYY-MM-DD", "name": ...}.

    Raises:
        YearNotAvailableError: If the API has no data for that year.
    """
    url = API_URL.format(year=year, province=province_id)
    response = requests.get(url, timeout=10)
    if response.status_code == 404:  # year not available in the API
        raise YearNotAvailableError(year)
    response.raise_for_status()
    holidays = response.json()["holidays"]["calendar"]
    library = country_holidays("AR", subdiv=PROVINCE_CODES[province_id], years=year)
    for day, name in library.items():
        holidays.append({"date": day.isoformat(), "name": name})
    return holidays


@st.cache_data(ttl=CACHE_TTL, show_spinner=False)
def fetch_non_working_days(year):
    """Fetch the national non-working days of a year from the API.

    The result is cached for CACHE_TTL seconds.

    Args:
        year: Year to query.

    Returns:
        List of non-working days as returned by the API.

    Raises:
        YearNotAvailableError: If the API has no data for that year.
    """
    url = NATIONAL_URL.format(year=year)
    response = requests.get(url, timeout=10)
    if response.status_code == 404:  # year not available in the API
        raise YearNotAvailableError(year)
    response.raise_for_status()
    return response.json()["nonWorkingDays"]


def consider_holidays(start_date, end_date, province):
    """Push the end date forward to account for holidays and non-working days.

    Non-working days are treated the same as holidays. Counts the weekday
    holidays between start_date (exclusive) and
    end_date (inclusive), then moves end_date forward one business day
    per holiday, skipping weekends and holidays.

    Args:
        start_date: Start date of the procedure.
        end_date: End date counting weekends only.
        province: Province name, as a key of PROVINCES.

    Returns:
        The end date taking holidays into account.

    Raises:
        StartDateIsHolidayError: If start_date is a weekend, a holiday or a
            non-working day.
        YearNotAvailableError: If the API has no data for the start year.
    """
    if not is_weekday(start_date):
        raise StartDateIsHolidayError(start_date)

    # Window: from the first day of the start month up to the end of the
    # month after the end month, years included (e.g. Dec 2027 to Feb 2028).
    window_start = start_date.replace(day=1)
    month_after_end = (end_date.replace(day=28) + timedelta(days=4)).replace(day=1)
    window_end = (month_after_end.replace(day=28) + timedelta(days=4)).replace(day=1)  # exclusive
    last_day = window_end - timedelta(days=1)

    holiday_dates = set()
    for year in range(window_start.year, last_day.year + 1):
        try:
            holidays = fetch_holidays(year, PROVINCES[province]) + fetch_non_working_days(year)
        except YearNotAvailableError:
            if year == start_date.year:
                raise
            holidays = []  # missing data for the following year is tolerated
        for holiday in holidays:
            day = date.fromisoformat(holiday["date"])
            if window_start <= day < window_end:
                holiday_dates.add(day)

    if start_date in holiday_dates:
        raise StartDateIsHolidayError(start_date)

    holiday_count = 0
    for day in holiday_dates:
        if start_date < day <= end_date and is_weekday(day):
            holiday_count += 1

    day = end_date
    while holiday_count > 0:
        day += timedelta(days=1)
        if is_weekday(day) and day not in holiday_dates:
            holiday_count -= 1
    return day


def calculate(start_date, business_days, province):
    """Calculate the end date of a procedure.

    Jumps whole weeks (5 business days = 7 calendar days), walks the
    remaining days skipping weekends, then adjusts for holidays.

    Args:
        start_date: Start date of the procedure (must be a weekday).
        business_days: Number of business days the procedure takes.
        province: Province name, as a key of PROVINCES.

    Returns:
        The end date of the procedure.

    Raises:
        StartDateIsHolidayError: If start_date is a holiday or a
            non-working day.
        YearNotAvailableError: If the API has no data for the start year.
    """
    quotient = business_days // 5
    remainder = business_days % 5
    temp = start_date + timedelta(days=quotient * 7)  # weekly jumps
    i = 0
    while i < remainder:  # offset jumps
        temp += timedelta(days=1)
        if is_weekday(temp):
            i += 1
    end_date = consider_holidays(start_date, temp, province)
    return end_date


def main():
    st.title("calculo de finalizacion tramite")

    start_date = st.date_input(
        "dia de inicio del trámite",
        value=date(YEAR, 1, 1),
        min_value=date(YEAR, 1, 1),
        max_value=date(YEAR, 12, 31),
    )
    business_days = st.number_input(
        "cantidad de dias hábiles hasta completar",
        step=1,
        value=1,
    )
    province = st.selectbox(
        "provincia",
        PROVINCES.keys(),
        index=list(PROVINCES).index("Jujuy"),
    )

    if st.button("calcular"):
        if not isinstance(business_days, int):
            st.error("debes introducir al menos 1")
        elif not MIN_DAY < business_days < MAX_DAY:
            st.error(f"La cantidad de días debe ser mayor que {MIN_DAY} y menor que {MAX_DAY}")
        elif not is_weekday(start_date):
            st.error("el dia de inicio del trámite no puede ser fin de semana")
        else:
            try:
                with st.spinner("Calculando..."):
                    end_date = calculate(start_date, business_days, province)
            except StartDateIsHolidayError:
                st.error("el dia de inicio del trámite no puede ser feriado ni día no laborable")
            except YearNotAvailableError as error:
                st.error(f"no hay datos de feriados para el año {error.args[0]}")
            else:
                st.success(f"El trámite finaliza el {end_date:%d/%m/%Y}")

    st.divider()
    st.caption(
        "Datos de feriados: [calendariosnacionales.com](https://calendariosnacionales.com) "
        "y la librería [holidays](https://pypi.org/project/holidays/)"
    )
    st.caption(
        "Tomar esta fecha con cuidado: a priori es tentativa debido a que muchas fechas no son
        accesibles automáticamente. "
        "Verificá los feriados con la fuente oficial de tu provincia."
    )


if __name__ == "__main__":
    main()
