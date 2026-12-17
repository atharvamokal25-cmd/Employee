"""Vercel root WSGI entrypoint forwarding to employee_project.wsgi."""

import sys
from pathlib import Path

BASE_PROJECT_DIR = Path(__file__).resolve().parent / 'employee_project'
if str(BASE_PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_PROJECT_DIR))

from employee_project.wsgi import app, application  # noqa: E402, F401
