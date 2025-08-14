# Kasb Tanlash Platformasi - Django Backend

Bu loyiha Django Rest Framework (DRF) yordamida yaratilgan kasb tanlash platformasining backend qismidir.

## 🚀 Loyihani ishga tushirish

### 1. Talablar
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 2. Avtomatik sozlash
\`\`\`bash
python setup_project.py
\`\`\`

### 3. Qo'lda sozlash
\`\`\`bash
# Ma'lumotlar bazasini yaratish
python manage.py makemigrations
python manage.py migrate

# Admin foydalanuvchi yaratish
python create_superuser.py

# Namunaviy ma'lumotlar
python manage.py create_sample_jobs --count=20

# Serverni ishga tushirish
python manage.py runserver
\`\`\`

## 📡 API Endpoints

### Asosiy endpointlar:
- `GET /api/jobs/` - Kasblar ro'yxati
- `POST /api/jobs/` - Yangi kasb yaratish
- `GET /api/jobs/{id}/` - Bitta kasb haqida batafsil
- `PUT /api/jobs/{id}/` - Kasbni yangilash
- `DELETE /api/jobs/{id}/` - Kasbni o'chirish

### Qo'shimcha endpointlar:
- `GET /api/jobs/stats/` - Statistika
- `GET /api/jobs/search/` - Kengaytirilgan qidiruv
- `GET /api/jobs/categories/` - Kategoriyalar
- `GET /api/jobs/popular/` - Mashhur kasblar
- `GET /api/jobs/high_salary/` - Yuqori maoshli kasblar

## 🔍 Qidiruv va Filterlash

### URL parametrlari:
- `search` - Matn qidirish
- `category` - Kategoriya bo'yicha
- `min_salary`, `max_salary` - Maosh oralig'i
- `experience_level` - Tajriba darajasi
- `ordering` - Saralash

### Misol:
\`\`\`
GET /api/jobs/?search=dasturchi&min_salary=30000&ordering=-average_salary
\`\`\`

## 📊 Sahifalash (Pagination)

Barcha ro'yxatlar sahifalangan:
- `page` - Sahifa raqami
- `page_size` - Sahifadagi elementlar soni (max: 100)

### Javob formati:
\`\`\`json
{
  "count": 150,
  "total_pages": 8,
  "current_page": 1,
  "next": "http://api/jobs/?page=2",
  "previous": null,
  "results": [...]
}
\`\`\`

## 🧪 Testlar

\`\`\`bash
# Barcha testlar
python run_tests.py

# Yoki Django orqali
python manage.py test jobs.tests
\`\`\`

## 📝 Ma'lumotlar modeli

### Job modeli maydonlari:
- `name` - Kasb nomi
- `description` - Kasb tavsifi
- `category` - Kategoriya
- `average_salary` - O'rtacha maosh (yiliga)
- `advantages` - Afzalliklar
- `disadvantages` - Kamchiliklar
- `required_education` - Talab qilinadigan ta'lim
- `experience_level` - Tajriba darajasi
- `job_opportunities` - Ish imkoniyatlari soni
- `future_outlook` - Kelajakdagi istiqbol (1-10)

## 🔧 Sozlamalar

### Environment variables (.env fayl):
\`\`\`
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
\`\`\`

## 📈 Monitoring va Cache

- API so'rovlari keshlanadi (15-30 daqiqa)
- Rate limiting: 100/soat (anonim), 1000/soat (ro'yxatdan o'tgan)
- Logging barcha API so'rovlari uchun

## 🛠 Development

### Yangi kasb qo'shish:
```python
from jobs.models import Job

job = Job.objects.create(
    name="Yangi Kasb",
    description="Kasb haqida ma'lumot",
    category="Kategoriya",
    average_salary=50000,
    advantages="Afzalliklar",
    disadvantages="Kamchiliklar",
    experience_level="middle",
    job_opportunities=100,
    future_outlook=8
)
