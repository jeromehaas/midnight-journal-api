# IMPORTS
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

# CLASS: BASE
class Base(DeclarativeBase):
    pass

# SETUP DB
db = SQLAlchemy(model_class=Base)