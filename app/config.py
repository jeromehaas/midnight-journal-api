# IMPORTS
import os
from urllib.parse import quote_plus

# CLASS: CONFIG
class Config:

    # GET ENVS
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")

    # DEFINE DB URI
    SQLALCHEMY_DATABASE_URI = (f"postgresql://{DB_USER}:{quote_plus(DB_PASSWORD)}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

    # MODIFICATIONS CONFIG
    SQLALCHEMY_TRACK_MODIFICATIONS = False
