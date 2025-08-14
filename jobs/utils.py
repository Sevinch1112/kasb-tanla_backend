"""
Jobs app uchun yordamchi funksiyalar
"""
from django.db.models import Count, Avg, Min, Max
from .models import Job


def get_job_statistics():
    """
    Kasblar haqida statistik ma'lumotlarni olish
    """
    total_jobs = Job.objects.count()
    active_jobs = Job.objects.filter(is_active=True).count()
    
    # Kategoriyalar soni
    categories_count = Job.objects.values('category').distinct().count()
    
    # O'rtacha maosh
    avg_salary = Job.objects.aggregate(
        avg=Avg('average_salary')
    )['avg'] or 0
    
    # Top kategoriyalar
    top_categories = list(
        Job.objects.values('category')
        .annotate(count=Count('id'))
        .order_by('-count')[:5]
    )
    
    # Maosh oralig'i
    salary_stats = Job.objects.aggregate(
        min_salary=Min('average_salary'),
        max_salary=Max('average_salary'),
        avg_salary=Avg('average_salary')
    )
    
    return {
        'total_jobs': total_jobs,
        'active_jobs': active_jobs,
        'categories_count': categories_count,
        'average_salary_overall': avg_salary,
        'top_categories': top_categories,
        'salary_ranges': salary_stats
    }


def format_salary(salary):
    """
    Maoshni formatlash
    """
    if salary >= 1000000:
        return f"${salary/1000000:.1f}M"
    elif salary >= 1000:
        return f"${salary/1000:.0f}K"
    else:
        return f"${salary:.0f}"


def get_experience_level_choices():
    """
    Tajriba darajasi tanlovlarini olish
    """
    return Job._meta.get_field('experience_level').choices


def validate_job_data(data):
    """
    Kasb ma'lumotlarini validatsiya qilish
    """
    errors = {}
    
    # Majburiy maydonlarni tekshirish
    required_fields = ['name', 'description', 'average_salary', 'advantages', 'disadvantages']
    for field in required_fields:
        if not data.get(field):
            errors[field] = f"{field} maydoni majburiy"
    
    # Maosh validatsiyasi
    salary = data.get('average_salary')
    if salary and (salary <= 0 or salary > 1000000):
        errors['average_salary'] = "Maosh 0 dan katta va 1,000,000 dan kichik bo'lishi kerak"
    
    return errors
