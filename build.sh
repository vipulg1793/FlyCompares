#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
python manage.py seed_airports
python manage.py ensure_admin
python manage.py create_powerbi_views
