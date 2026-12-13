"""Tests for app/indicators.py (PRD tests T-3, T-4, T-5, T-8, T-9)."""

from app.indicators import latest_observation, is_inverted, inversion_status, inversion_periods, recession_periods

SAMPLE = [
    {"date": "2026-11-25", "value": 0.24},
    {"date": "2026-11-27", "value": 0.25},
]


def test_latest_observation():
    """T-3: returns the last observation, or None for an empty list."""
    assert latest_observation(SAMPLE) == {"date": "2026-11-27", "value": 0.25}
    assert latest_observation([]) is None


def test_is_inverted():
    """T-4: only values below zero count as inverted."""
    assert is_inverted(-0.01) is True
    assert is_inverted(0.0) is False
    assert is_inverted(0.25) is False


def test_inversion_status():
    """T-5: builds the dashboard verdict from the latest observation."""
    assert inversion_status("T10Y2Y", SAMPLE) == {
        "series_id": "T10Y2Y",
        "date": "2026-11-27",
        "value": 0.25,
        "inverted": False,
    }
    assert inversion_status("T10Y2Y", []) is None


def test_inversion_periods():
    """T-8: finds each run below zero, newest first, and marks an ongoing run."""
    spread = [
        {"date": "2022-07-01", "value": 0.10},
        {"date": "2022-07-02", "value": -0.20},
        {"date": "2022-07-03", "value": -0.10},
        {"date": "2022-07-04", "value": 0.30},
        {"date": "2022-07-05", "value": -0.05},
    ]
    assert inversion_periods(spread, min_days=1) == [
        {"start": "2022-07-05", "end": None, "days": 1},
        {"start": "2022-07-02", "end": "2022-07-03", "days": 2},
    ]
    # With the default 10-day minimum, these short dips are left out.
    assert inversion_periods(spread) == []
    # All positive values mean no inversions.
    assert inversion_periods([{"date": "2026-12-11", "value": 0.14}]) == []


def test_recession_periods():
    """T-9: finds each run of 1s; a band ends at the first month back in expansion."""
    usrec = [
        {"date": "2020-01-01", "value": 0.0},
        {"date": "2020-02-01", "value": 1.0},
        {"date": "2020-03-01", "value": 1.0},
        {"date": "2020-04-01", "value": 0.0},
    ]
    assert recession_periods(usrec) == [{"start": "2020-02-01", "end": "2020-04-01"}]
    # A series that ends during a recession closes the band at its last date.
    assert recession_periods(usrec[:3]) == [{"start": "2020-02-01", "end": "2020-03-01"}]
    # No recession means no bands.
    assert recession_periods([{"date": "2026-01-01", "value": 0.0}]) == []