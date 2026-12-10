"""Tests for app/indicators.py (PRD tests T-3, T-4, T-5)."""

from app.indicators import latest_observation, is_inverted, inversion_status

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