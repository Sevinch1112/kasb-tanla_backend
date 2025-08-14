#!/usr/bin/env python
"""
Barcha testlarni ishga tushirish
"""
import os
import sys
import django
from django.conf import settings
from django.test.utils import get_runner

if __name__ == "__main__":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_platform.settings')
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    
    django.setup()
    TestRunner = get_runner(settings)
    test_runner = TestRunner()
    
    print("Django testlari ishga tushirilmoqda...")
    failures = test_runner.run_tests(["jobs.tests"])
    
    if failures:
        print(f"\n❌ {failures} ta test muvaffaqiyatsiz!")
        sys.exit(1)
    else:
        print("\n✅ Barcha testlar muvaffaqiyatli o'tdi!")
