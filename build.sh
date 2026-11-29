#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py migrate

if ! python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); exit(0 if User.objects.filter(username='$DJANGO_SUPERUSER_USERNAME').exists() else 1)"; then
    python manage.py createsuperuser --noinput
fi

python manage.py collectstatic --no-input

