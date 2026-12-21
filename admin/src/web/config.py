from os import environ

from sqlalchemy import URL


def required(name):
    value = environ.get(name)
    if not value:
        raise ValueError(f"Set {name} before starting Flask.")
    return value


class Config:
    SECRET_KEY = required("SECRET_KEY")
    JWT_SECRET_KEY = required("JWT_SECRET_KEY")
    SESSION_TYPE = "filesystem"
    TESTING = False
    SQLALCHEMY_TRACK_MODIFICATIONS = True
    SQLALCHEMY_DATABASE_URI = URL.create(
        "postgresql",
        username=required("DB_USER"),
        password=environ.get("DB_PASS"),
        host=environ.get("DB_HOST", "127.0.0.1"),
        port=int(environ.get("DB_PORT", "5432")),
        database=required("DB_NAME"),
    )
    ADMIN_URL = environ.get("ADMIN_URL", "http://127.0.0.1:5000").rstrip("/")
    PORTAL_URL = environ.get("PORTAL_URL", "http://127.0.0.1:5173").rstrip("/")
    GOOGLE_CLIENT_ID = environ.get("GOOGLE_CLIENT_ID")
    GOOGLE_CLIENT_SECRET = environ.get("GOOGLE_CLIENT_SECRET")
    MAIL_USERNAME = environ.get("MAIL_USERNAME")
    MAIL_PASSWORD = environ.get("MAIL_PASSWORD")


class TestingConfig(Config):
    TESTING = True


config = {"production": Config, "development": Config, "testing": TestingConfig}
