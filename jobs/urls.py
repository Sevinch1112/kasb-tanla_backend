"""
Jobs app uchun URL konfiguratsiyasi
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JobViewSet

# DRF router
router = DefaultRouter()
router.register(r'jobs', JobViewSet, basename='job')

urlpatterns = [
    # API endpoints
    path('', include(router.urls)),
]

# URL patterns ro'yxati:
# GET    /api/jobs/                    - Kasblar ro'yxati
# POST   /api/jobs/                    - Yangi kasb yaratish
# GET    /api/jobs/{id}/               - Bitta kasb haqida batafsil
# PUT    /api/jobs/{id}/               - Kasbni yangilash (to'liq)
# PATCH  /api/jobs/{id}/               - Kasbni yangilash (qisman)
# DELETE /api/jobs/{id}/               - Kasbni o'chirish
# GET    /api/jobs/stats/              - Statistika
# GET    /api/jobs/search/             - Kengaytirilgan qidiruv
# GET    /api/jobs/categories/         - Kategoriyalar ro'yxati
# GET    /api/jobs/experience_levels/  - Tajriba darajalari
# POST   /api/jobs/{id}/toggle_active/ - Faol/nofaol qilish
# GET    /api/jobs/popular/            - Mashhur kasblar
# GET    /api/jobs/high_salary/        - Yuqori maoshli kasblar
    