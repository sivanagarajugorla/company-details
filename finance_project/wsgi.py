import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SECRET_KEY", os.getenv("DJANGO_SECRET_KEY", "development-only-secret-key"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "finance_project.settings")

application = get_wsgi_application()
