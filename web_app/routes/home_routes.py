"""Routes for the Dashboard and About pages."""

from flask import Blueprint, render_template

home_routes = Blueprint("home_routes", __name__)


@home_routes.route("/")
def dashboard():
    """Dashboard page. Placeholder until Milestone 5."""
    return render_template("dashboard.html")


@home_routes.route("/about")
def about():
    """About page with plain-language explanations of each indicator."""
    return render_template("about.html")