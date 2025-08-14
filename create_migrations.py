#!/usr/bin/env python
"""
Django migration yaratish uchun script
"""
import os
import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line

# Django sozlamalarini yuklash
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_platform.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

django.setup()

if __name__ == '__main__':
    print("Django migration yaratilmoqda...")
    
    # Migrationlarni yaratish
    execute_from_command_line(['manage.py', 'makemigrations'])
    
    # Ma'lumotlar bazasini yaratish
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("Migration muvaffaqiyatli yaratildi!")
    print("Endi 'python manage.py runserver' buyrug'i bilan serverni ishga tushiring.")
