import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-only")
os.environ.setdefault("DB_PASSWORD", "test-db-password")

from .settings import *

ELASTIC_APM = {**ELASTIC_APM, "ENABLED": False}

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "test_db.sqlite3",
    }
}
