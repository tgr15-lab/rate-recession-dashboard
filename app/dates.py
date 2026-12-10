"""Functions for choosing and checking the chart start date."""

from datetime import date

EARLIEST_START_DATE = "1980-01-01"


def default_start_date(today):
    """
    Returns the date five years before today, as "YYYY-MM-DD".

    Params:
        today (datetime.date): today's date, passed in so tests give the same result any day.
    """
    try:
        start = today.replace(year=today.year - 5)
    except ValueError:
        # Today is February 29, and five years earlier has no February 29.
        start = today.replace(year=today.year - 5, day=28)
    return start.isoformat()


def parse_start_date(text, today):
    """
    Checks the start date a user typed.

    Returns:
        (start_date, error_message). If the input is valid or blank, error_message is None.
        If the input is invalid, start_date is the default and error_message explains why.
    """
    default = default_start_date(today)

    if text is None or text.strip() == "":
        return default, None

    text = text.strip()
    if len(text) != 10:
        return default, "Please enter the start date as YYYY-MM-DD, for example 2019-01-01."

    try:
        chosen = date.fromisoformat(text)
    except ValueError:
        return default, "Please enter the start date as YYYY-MM-DD, for example 2019-01-01."

    if chosen > today:
        return default, "The start date cannot be in the future."

    if chosen < date.fromisoformat(EARLIEST_START_DATE):
        return default, "The start date cannot be earlier than " + EARLIEST_START_DATE + "."

    return chosen.isoformat(), None

    

def format_date(date_text, frequency):
    """
    Formats a FRED date for display.

    Daily dates stay as YYYY-MM-DD. Monthly dates become month and year, like "October 2026".
    """
    if frequency == "monthly":
        return date.fromisoformat(date_text).strftime("%B %Y")
    return date_text