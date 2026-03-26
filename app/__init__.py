from flask import Flask, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv
import os

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(
        __name__,
        static_folder="../app/static",      # after Vite build we put files here
        static_url_path="/"                 # so /index.html, /assets/... work
    )
    from .config import Config
    load_dotenv()
    app.config.from_object(Config)
    db.init_app(app)
    migrate.init_app(app, db)
    # register routes
    from .views import api_bp
    app.register_blueprint(api_bp, url_prefix="/api")
    # CLI commands (including seeding)
    from .cli import register_cli
    register_cli(app)
    # frontend entry point: serve built index.html from static folder
    @app.route("/")
    def index():
        return send_from_directory(app.static_folder, "index.html")
    return app
