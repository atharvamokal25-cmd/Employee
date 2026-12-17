"""
WSGI config for employee_project project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os
import sys
from pathlib import Path

from django.core.wsgi import get_wsgi_application

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

# If imported via outer namespace package (employee_project.employee_project.wsgi),
# clear the shadowed outer entry so employee_project.* resolves to the inner project.
if __package__ == 'employee_project.employee_project':
    sys.modules.pop('employee_project', None)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employee_project.settings')

application = get_wsgi_application()

# Initialize ephemeral /tmp SQLite tables automatically when running on Vercel without DATABASE_URL.
from django.conf import settings as django_settings  # noqa: E402

if getattr(django_settings, 'USE_VERCEL_SQLITE_FALLBACK', False):
    from django.core.management import call_command
    from django.db import connection

    with connection.cursor() as cursor:
        existing_tables = connection.introspection.table_names(cursor)
    if 'employeesApi_department' not in existing_tables:
        call_command('migrate', interactive=False, verbosity=0)

app = application
