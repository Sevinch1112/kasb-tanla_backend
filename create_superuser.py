#!/usr/bin/env python
"""
Django superuser yaratish uchun script
"""
import os
import sys
import django
from django.contrib.auth import get_user_model

# Django sozlamalarini yuklash
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_platform.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

django.setup()

User = get_user_model()

def create_superuser():
    """Superuser yaratish"""
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@jobplatform.uz',
            password='admin123'
        )
        print("Superuser yaratildi:")
        print("Username: admin")
        print("Password: admin123")
        print("Email: admin@jobplatform.uz")
    else:
        print("Superuser allaqachon mavjud!")

if __name__ == '__main__':
    create_superuser()
