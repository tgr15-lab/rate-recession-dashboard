"""Tests for app/fred.py (PRD tests T-1, T-2, T-12)."""

import os

import pytest

from app.fred import parse_observations, fetch_series

# GitHub Actions sets CI to "true", so tests that need the internet are skipped there.
CI_ENV = os.getenv("CI") == "true"

# Real values from the Investigation notebook, including the Thanksgiving gap.
SAMPLE_RESPONSE = {
    "observations": [
        {"date": "2026-11-25", "value": "0.24"},
        {"date": "2026-11-26", "value": "."},
        {"date": "2026-11-27", "value": "0.25"},
    ]
}


def test_parse_observations_drops_missing_values():
    """T-1: text values become numbers, and "." rows are dropped."""
    result = parse_observations(SAMPLE_RESPONSE)
    assert result == [
        {"date": "2026-11-25", "value": 0.24},
        {"date": "2026-11-27", "value": 0.25},
    ]


def test_parse_observations_handles_empty_data():
    """T-2: empty or missing observations return an empty list."""
    assert parse_observations({"observations": []}) == []
    assert parse_observations({}) == []


@pytest.mark.skipif(CI_ENV, reason="avoids live requests on the CI server")
def test_fetch_series_bad_id_returns_none():
    """T-12: a series that does not exist returns None instead of crashing."""
    assert fetch_series("NOT_A_SERIES", "2020-01-01") is None