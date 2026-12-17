# Employee

Employee Management System built with Django, Django REST Framework, MySQL / PostgreSQL, and HTML/CSS.

## Features

- **Web UI (`/`)**: Employee and department directory with search, department filtering, payroll/headcount KPIs, and create/edit/delete workflows.
- **REST API (`/api/`)**: CRUD endpoints for `/api/employees/` and `/api/departments/` with `?search=` and `?department=` query filtering.
- **Django Admin (`/admin/`)**: Configured `ModelAdmin` views for departments and employees.

## Local Setup & Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Update .env with your MySQL credentials and DJANGO_SECRET_KEY
python employee_project\manage.py migrate
python employee_project\manage.py runserver 127.0.0.1:8000
```

## Deploying on Vercel

1. Push this repository to GitHub and import it in [Vercel](https://vercel.com/new) with the repository root (`.`).
2. Add **Environment Variables** in Vercel **Project Settings -> Environment Variables**:
   - `DJANGO_SECRET_KEY` — a random secret string
   - `DJANGO_DEBUG` — `False`
   - `DATABASE_URL` *(recommended for persistent data)* — connection string for Cloud PostgreSQL (e.g. Neon, Supabase, Vercel Postgres) or Cloud MySQL (uses pure-Python `PyMySQL`).  
     *(If `DATABASE_URL` is omitted on Vercel, the app boots with an ephemeral `/tmp/db.sqlite3` preview database for quick testing.)*
3. Deploy (or push to `main` to trigger auto-deploy).
4. If using an external `DATABASE_URL`, run migrations once against it from your local machine:

```powershell
$env:DATABASE_URL="your-cloud-database-url"
.\.venv\Scripts\python.exe employee_project\manage.py migrate
```

## Tests

```powershell
.\.venv\Scripts\python.exe employee_project\manage.py test employeesApi -v 2
```
