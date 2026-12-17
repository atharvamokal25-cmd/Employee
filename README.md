# Employee

Employee Management System built with Django, Django REST Framework, MySQL, and HTML/CSS.

## Features

- **Web UI (`/`)**: Employee and department directory with search, department filtering, payroll/headcount KPIs, and create/edit/delete workflows.
- **REST API (`/api/`)**: CRUD endpoints for `/api/employees/` and `/api/departments/` with `?search=` and `?department=` query filtering.
- **Django Admin (`/admin/`)**: Configured `ModelAdmin` views for departments and employees.

## Setup & Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Update .env with your MySQL credentials and DJANGO_SECRET_KEY
python employee_project\manage.py migrate
python employee_project\manage.py runserver 127.0.0.1:8000
```

## Tests

```powershell
.\.venv\Scripts\python.exe employee_project\manage.py test employeesApi -v 2
```
