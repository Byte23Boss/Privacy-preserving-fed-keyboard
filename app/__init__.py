import os

from flask import Flask

from .config import config_by_name
from .db import db
from .extensions import ma, migrate
from .routes.device_routes import device_bp
from .routes.model_routes import model_bp
from .celery_app import init_celery


def create_app(config_name=None):
    config_name = config_name or os.getenv("FLASK_ENV", "development")
    app = Flask(__name__)
    app.config.from_object(config_by_name.get(config_name, config_by_name["development"]))
    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app, db)
    app.celery = init_celery(app)
    app.register_blueprint(device_bp)
    app.register_blueprint(model_bp)
    return app
