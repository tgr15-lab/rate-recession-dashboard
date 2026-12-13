"""JSON API route for the latest yield curve status."""

from datetime import date, timedelta

from flask import Blueprint, jsonify

from app.fred import fetch_series
from app.indicators import inversion_status
from web_app.routes.home_routes import UNAVAILABLE_MESSAGE

api_routes = Blueprint("api_routes", __name__)


@api_routes.route("/api/status.json")
def status_json():
    """
    Returns the latest inversion status for both spreads as JSON.

    Example response:
        {"T10Y2Y": {"series_id": "T10Y2Y", "date": "2026-12-11", "value": 0.14, "inverted": false},
         "T10Y3M": {...}}
    """
    start = (date.today() - timedelta(days=30)).isoformat()
    result = {}
    for series_id in ["T10Y2Y", "T10Y3M"]:
        status = inversion_status(series_id, fetch_series(series_id, start) or [])
        if status is None:
            return jsonify({"error": UNAVAILABLE_MESSAGE}), 503
        result[series_id] = status
    return jsonify(result)