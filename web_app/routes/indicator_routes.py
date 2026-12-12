"""Route for the Indicators page."""

from datetime import date

from flask import Blueprint, render_template, request, flash

from app.fred import SERIES, fetch_series
from app.dates import parse_start_date
from app.charts import line_chart
from web_app.routes.home_routes import UNAVAILABLE_MESSAGE, get_recessions

indicator_routes = Blueprint("indicator_routes", __name__)


@indicator_routes.route("/indicators")
def indicators():
    """Indicators page: unemployment and inflation charts from the chosen start date."""
    start_date, error = parse_start_date(request.args.get("start_date"), date.today())
    if error:
        flash(error, "warning")

    unemployment = fetch_series("UNRATE", start_date)
    inflation = fetch_series("CPIAUCSL", start_date, units="pc1")

    if not unemployment or not inflation:
        flash(UNAVAILABLE_MESSAGE, "danger")
        return render_template("indicators.html", start_date=start_date, charts=[])

    recessions = get_recessions(start_date)
    charts = [
        line_chart(unemployment, SERIES["UNRATE"]["title"], "Percent", recessions=recessions),
        line_chart(inflation, SERIES["CPIAUCSL"]["title"], "Percent change from a year ago", recessions=recessions),
    ]
    return render_template("indicators.html", start_date=start_date, charts=charts)