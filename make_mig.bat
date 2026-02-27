@echo off
echo 1 | python manage.py makemigrations
echo timezone.now | python manage.py makemigrations
