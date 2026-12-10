"""Tests for the Flask routes (PRD tests T-10, T-11)."""

import os

import pytest

from web_app import create_app

# GitHub Actions sets CI to "true", so tests that need the internet are skipped there.
CI_ENV = os.getenv("CI") == "true"


def test_about_page():
    """T-10: the About page loads without any FRED request."""
    client = create_app().test_client()
    response = client.get("/about")
    assert response.status_code == 200
    assert b"yield curve" in response.data


@pytest.mark.skipif(CI_ENV, reason="avoids live requests on the CI server")
def test_dashboard_live():
    """T-11: the dashboard shows a verdict, and a bad date shows a message instead of an error."""
    client = create_app().test_client()

    response = client.get("/")
    assert response.status_code == 200
    assert b"INVERTED" in response.data

    response = client.get("/?start_date=bad")
    assert response.status_code == 200
    assert b"YYYY-MM-DD" in response.data


@pytest.mark.skipif(CI_ENV, reason="avoids live requests on the CI server")
def test_indicators_live():
    """US-4: the Indicators page loads both charts."""
    client = create_app().test_client()
    response = client.get("/indicators")
    assert response.status_code == 200
    assert b"Unemployment Rate" in response.data