"""Tests for app/dates.py (PRD tests T-6, T-7)."""

from datetime import date

from app.dates import default_start_date, parse_start_date, format_date

TODAY = date(2026, 12, 9)


def test_default_start_date():
    """T-7: five years back, including the leap day case."""
    assert default_start_date(TODAY) == "2021-12-09"
    assert default_start_date(date(2028, 2, 29)) == "2023-02-28"


def test_parse_start_date_valid_and_blank():
    """T-6: a valid date is kept, and a blank entry uses the default with no error."""
    assert parse_start_date("2019-01-01", TODAY) == ("2019-01-01", None)
    assert parse_start_date("", TODAY) == ("2021-12-09", None)


def test_parse_start_date_invalid():
    """T-6: bad format, future, and too-early dates fall back to the default with a message."""
    for bad_input in ["01/01/2019", "2027-01-01", "1975-06-01"]:
        start_date, error = parse_start_date(bad_input, TODAY)
        assert start_date == "2021-12-09"
        assert error is not None



def test_format_date():
    """FR-6: monthly dates show month and year; daily dates stay YYYY-MM-DD."""
    assert format_date("2026-10-01", "monthly") == "October 2026"
    assert format_date("2026-12-08", "daily") == "2026-12-08"