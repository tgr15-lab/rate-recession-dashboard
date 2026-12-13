"""Creates the Flask app."""

import os

from dotenv import load_dotenv
from flask import Flask

from web_app.routes.home_routes import home_routes
from web_app.routes.indicator_routes import indicator_routes
from web_app.routes.api_routes import api_routes

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", default="dev-only-secret")


def create_app():
    """Builds and returns the Flask app, with every route registered."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY
    app.register_blueprint(home_routes)
    app.register_blueprint(indicator_routes)
    app.register_blueprint(api_routes)
    return app


if __name__ == "__main__":
    my_app = create_app()
    my_app.run(debug=True)