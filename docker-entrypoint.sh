#!/bin/sh
set -e

echo "Menunggu database..."
python manage.py wait_for_db

echo "Menjalankan migrasi database..."
python manage.py migrate --noinput

echo "Menjalankan seeder events..."
python manage.py seed_events

echo "Menjalankan events service di port 8002..."
exec python manage.py runserver 0.0.0.0:8002
