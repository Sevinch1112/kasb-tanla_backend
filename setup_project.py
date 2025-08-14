#!/usr/bin/env python
"""
Loyihani to'liq sozlash uchun script
"""
import os
import sys
import django
from django.core.management import execute_from_command_line

def setup_project():
    """Loyihani sozlash"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_platform.settings')
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    
    print("🚀 Kasb tanlash platformasi sozlanmoqda...\n")
    
    # 1. Migrationlar yaratish
    print("1️⃣ Ma'lumotlar bazasi yaratilmoqda...")
    execute_from_command_line(['manage.py', 'makemigrations'])
    execute_from_command_line(['manage.py', 'migrate'])
    print("✅ Ma'lumotlar bazasi tayyor!\n")
    
    # 2. Superuser yaratish
    print("2️⃣ Admin foydalanuvchi yaratilmoqda...")
    django.setup()
    from django.contrib.auth import get_user_model
    User = get_user_model()
    
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@jobplatform.uz',
            password='admin123'
        )
        print("✅ Admin yaratildi: admin / admin123\n")
    else:
        print("ℹ️ Admin allaqachon mavjud\n")
    
    # 3. Namunaviy ma'lumotlar
    print("3️⃣ Namunaviy kasblar yaratilmoqda...")
    execute_from_command_line(['manage.py', 'create_sample_jobs', '--count=10'])
    print("✅ Namunaviy ma'lumotlar tayyor!\n")
    
    # 4. Testlarni ishga tushirish
    print("4️⃣ Testlar tekshirilmoqda...")
    try:
        execute_from_command_line(['manage.py', 'test', 'jobs.tests', '--verbosity=0'])
        print("✅ Barcha testlar muvaffaqiyatli!\n")
    except:
        print("⚠️ Ba'zi testlarda muammolar bor\n")
    
    print("🎉 Loyiha tayyor!")
    print("\n📋 Keyingi qadamlar:")
    print("1. python manage.py runserver - serverni ishga tushirish")
    print("2. http://127.0.0.1:8000/api/jobs/ - API ni sinab ko'rish")
    print("3. http://127.0.0.1:8000/admin/ - Admin panelga kirish")

if __name__ == '__main__':
    setup_project()
