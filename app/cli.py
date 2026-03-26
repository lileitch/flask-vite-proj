from flask import current_app
from flask.cli import with_appcontext
import click
from . import db
from .models import Item

def register_cli(app):
    @app.cli.command("seed-db")
    @with_appcontext
    def seed_db():
        """Insert dummy data into Postgres (items table)."""
        click.echo("Seeding database...")

        # Ensure table exists in dev (not for prod):
        with current_app.app_context():
            db.create_all()  # remove in prod if you use migrations

        dummy_items = [
            Item(name="Alpha", description="First item"),
            Item(name="Beta", description="Second item"),
            Item(name="Gamma", description="Third item")
        ]
        db.session.add_all(dummy_items)
        db.session.commit()
        click.echo("Database seeded.")
