import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-only")
os.environ.setdefault("DB_PASSWORD", "test-db-password")
os.environ.setdefault("API_KEY", "test-api-key")
os.environ.setdefault("ESCOLHAS_API_KEY", "test-api-key-escolhas")
os.environ.setdefault("JWT_SIGNING_KEY", "test-jwt-signing-key")

from .settings import *

ELASTIC_APM = {**ELASTIC_APM, "ENABLED": False}

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "test_db.sqlite3",
    }
}
