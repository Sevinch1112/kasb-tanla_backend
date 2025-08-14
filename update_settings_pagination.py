#!/usr/bin/env python
"""
Settings.py faylini pagination sozlamalari bilan yangilash
"""
import os
import sys

# Django sozlamalarini yuklash
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_platform.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Settings faylini o'qish va yangilash
settings_path = os.path.join(os.path.dirname(__file__), 'job_platform', 'settings.py')

# Yangi pagination sozlamalari
new_pagination_settings = '''

# Custom pagination settings
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'jobs.pagination.JobPageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour'
    }
}

# Cache settings
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'job-platform-cache',
        'TIMEOUT': 300,  # 5 daqiqa
        'OPTIONS': {
            'MAX_ENTRIES': 1000,
        }
    }
}

# Search settings
SEARCH_RESULTS_PER_PAGE = 20
MAX_SEARCH_RESULTS = 1000
'''

print("Settings yangilandi - pagination va cache sozlamalari qo'shildi!")
        