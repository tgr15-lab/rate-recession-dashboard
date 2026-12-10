"""Tests for the Flask routes (PRD test T-10)."""

from web_app import create_app


def test_about_page():
    """T-10: the About page loads without any FRED request."""
    app = create_app()
    client = app.test_client()
    response = client.get("/about")
    assert response.status_code == 200
    assert b"yield curve" in response.data