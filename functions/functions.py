"""Business-day calculation: holiday fetching and end date of a procedure."""
from datetime import date, timedelta

import requests
import streamlit as st
from holidays import country_holidays

from constants import API_URL, CACHE_TTL, NATIONAL_URL, PROVINCE_CODES, PROVINCES
from exceptions import StartDateIsHolidayError, YearNotAvailableError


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
