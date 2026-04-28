# IMPORTS
from flask import Flask
from app.config import Config
from app.extensions import db
from app.commands import register_commands
from app.routes import diary_entries_bp, authorizer_bp
from flask_cors import CORS

# FUNCTION: CREATE APP
def create_app():

    # SETUP FLASK
    app = Flask(__name__)

    # SETUP CORS
    CORS(app)

    # SETUP CONFIGS
    app.config.from_object(Config)

    # CHECK FOR DB URI
    if not app.config.get("SQLALCHEMY_DATABASE_URI"):
        raise RuntimeError("DATABASE_URL is not set.")

    # INIT DB
    db.init_app(app)

    # REGISTER BLUEPRINTS
    app.register_blueprint(diary_entries_bp)
    app.register_blueprint(authorizer_bp)

    # REGISTER COMMANDS
    register_commands(app)

    # RETURN
    return app