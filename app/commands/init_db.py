# IMPORTS
import click
from sqlalchemy import inspect
from app.extensions import db

# FUNCTION: REGISTER INIT DB COMMAND
def register_init_db_command(app):

    # INIT DB
    @app.cli.command("init-db")
    def init_db():

        # CREATE ALL TABLES
        db.create_all()

        # GET TABLES
        tables = inspect(db.engine).get_table_names()

        # PRINT MESSAGE
        click.echo(f"Database initialized. Tables: {tables}")