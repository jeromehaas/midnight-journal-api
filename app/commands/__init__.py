# IMPORTS
from app.commands.init_db import register_init_db_command

# FUNCTION: REGISTER COMMANDS
def register_commands(app):

    # INIT DB
    register_init_db_command(app)
