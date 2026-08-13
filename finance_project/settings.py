import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


def _load_dotenv(path):
    """Read KEY=VALUE lines from .env so local runs need no manual env setup."""
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_dotenv(BASE_DIR / ".env")

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "development-only-secret-key")
DEBUG = os.getenv("DJANGO_DEBUG", "True").lower() == "true"

# Host / CSRF settings
# Render sets RENDER_EXTERNAL_HOSTNAME automatically (hostname only, no scheme).
# CSRF_TRUSTED_ORIGINS must use full origins: https://...
RENDER_HOST = os.environ.get("RENDER_EXTERNAL_HOSTNAME")

if RENDER_HOST:
    ALLOWED_HOSTS = [RENDER_HOST, ".onrender.com"]
    CSRF_TRUSTED_ORIGINS = [f"https://{RENDER_HOST}"]
else:
    # Local / non-Render: allow env overrides, but enforce https:// or http:// on CSRF
    _allowed = os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").strip()
    ALLOWED_HOSTS = [h.strip() for h in _allowed.split(",") if h.strip()] or [
        "localhost",
        "127.0.0.1",
    ]

    _csrf = os.getenv("DJANGO_CSRF_TRUSTED_ORIGINS", "").strip()
    CSRF_TRUSTED_ORIGINS = []
    for origin in (o.strip() for o in _csrf.split(",") if o.strip()):
        if origin.startswith(("http://", "https://")):
            CSRF_TRUSTED_ORIGINS.append(origin)
        else:
            # Hostname-only values (common Render mistake) get https://
            CSRF_TRUSTED_ORIGINS.append(f"https://{origin.lstrip('.')}")

# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------
# Local machines run MySQL by default. Render cannot reach a laptop's MySQL,
# so it only uses MySQL when given a publicly reachable DB_HOST.
if RENDER_HOST:
    USE_MYSQL = bool(os.getenv("DB_HOST"))
else:
    USE_MYSQL = os.getenv("USE_SQLITE", "false").strip().lower() not in ("true", "1", "yes")
# ---------------------------------------------------------------------------

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "companies",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "finance_project.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "finance_project.wsgi.application"

if USE_MYSQL:
    try:
        import pymysql

        pymysql.install_as_MySQLdb()
    except ImportError:
        # mysqlclient is installed instead; Django uses it directly.
        pass

    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.mysql",
            "NAME": os.getenv("DB_NAME", "financ_db"),
            "USER": os.getenv("DB_USER", "root"),
            "PASSWORD": os.getenv("DB_PASSWORD", ""),
            "HOST": os.getenv("DB_HOST", "localhost"),
            "PORT": os.getenv("DB_PORT", "3306"),
            "OPTIONS": {
                "charset": "utf8mb4",
            },
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

AUTH_PASSWORD_VALIDATORS = []
STORAGES = {
    "staticfiles": {
        # Non-manifest storage avoids runtime 500s if a static file hash drifts
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
