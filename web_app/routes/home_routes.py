"""Routes for the Dashboard and About pages."""

from datetime import date

from flask import Blueprint, render_template, request, flash

from app.fred import SERIES, fetch_series
from app.indicators import latest_observation, inversion_status, inversion_periods, recession_periods
from app.dates import parse_start_date, default_start_date, format_date
from app.charts import line_chart

home_routes = Blueprint("home_routes", __name__)

UNAVAILABLE_MESSAGE = "Economic data is temporarily unavailable. Please try again in a few minutes."


def get_recessions(start_date):
    """Fetches USREC and returns its recession periods, or an empty list if it is unavailable."""
    return recession_periods(fetch_series("USREC", start_date) or [])


def build_reading(series_id, observations):
    """Turns a series' latest observation into one row of the Latest Readings table, or None."""
    latest = latest_observation(observations or [])
    if latest is None:
        return None
    info = SERIES[series_id]
    return {
        "title": info["title"],
        "value": latest["value"],
        "units": info["units"],
        "date": format_date(latest["date"], info["frequency"]),
    }


@home_routes.route("/")
def dashboard():
    """Dashboard: inversion status, spread chart, date form, latest readings, and inversion history."""
    today = date.today()
    start_date, error = parse_start_date(request.args.get("start_date"), today)
    if error:
        flash(error, "warning")

    spread = fetch_series("T10Y2Y", start_date)
    if not spread:
        flash(UNAVAILABLE_MESSAGE, "danger")
        return render_template(
            "dashboard.html",
            start_date=start_date,
            status=None,
            status_3m=None,
            chart=None,
            readings=[],
            inversions=[],
        )

    spread_3m = fetch_series("T10Y3M", start_date) or []

    status = inversion_status("T10Y2Y", spread)
    status_3m = inversion_status("T10Y3M", spread_3m)

    chart = line_chart(
        spread,
        "Treasury Yield Spreads",
        "Percentage points",
        zero_line=True,
        recessions=get_recessions(start_date),
        line_name="10-Year minus 2-Year",
        extra_lines=[{"name": "10-Year minus 3-Month", "observations": spread_3m}],
    )

    # The readings table always uses the last five years, so monthly series have data
    # even if the user picks a very recent start date.
    recent = default_start_date(today)
    readings = [
        build_reading("T10Y2Y", spread),
        build_reading("T10Y3M", spread_3m),
        build_reading("UNRATE", fetch_series("UNRATE", recent)),
        build_reading("CPIAUCSL", fetch_series("CPIAUCSL", recent, units="pc1")),
    ]
    readings = [row for row in readings if row is not None]

    inversions = inversion_periods(spread)

    return render_template(
        "dashboard.html",
        start_date=start_date,
        status=status,
        status_3m=status_3m,
        chart=chart,
        readings=readings,
        inversions=inversions,
    )


@home_routes.route("/about")
def about():
    """About page with plain-language explanations of each indicator."""
    return render_template("about.html")