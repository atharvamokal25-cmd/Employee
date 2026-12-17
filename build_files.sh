#!/usr/bin/env bash
set -euo pipefail

echo "BUILD START"
python3 employee_project/manage.py collectstatic --noinput
echo "BUILD END"
