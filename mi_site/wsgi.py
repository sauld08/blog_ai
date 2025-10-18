"""WSGI config for mi_site project."""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mi_site.settings')

application = get_wsgi_application()
