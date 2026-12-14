"""Errors raised while calculating the end date of a procedure."""


class StartDateIsHolidayError(Exception):
    """Raised when the start date of a procedure is a holiday or a non-working day."""


class YearNotAvailableError(Exception):
    """Raised when the API has no holiday data for a year."""
