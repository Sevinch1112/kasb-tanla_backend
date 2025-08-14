"""
Jobs app uchun saralash (ordering) funksiyalari
"""
from django.db.models import Case, When, IntegerField, F
from models import Job

class JobOrdering:
    """
    Kasblar uchun saralash mexanizmi
    """
    
    ORDERING_CHOICES = [
        ('name', 'Nom bo\'yicha (A-Z)'),
        ('-name', 'Nom bo\'yicha (Z-A)'),
        ('average_salary', 'Maosh bo\'yicha (kam-ko\'p)'),
        ('-average_salary', 'Maosh bo\'yicha (ko\'p-kam)'),
        ('future_outlook', 'Istiqbol bo\'yicha (past-yuqori)'),
        ('-future_outlook', 'Istiqbol bo\'yicha (yuqori-past)'),
        ('job_opportunities', 'Ish imkoniyatlari (kam-ko\'p)'),
        ('-job_opportunities', 'Ish imkoniyatlari (ko\'p-kam)'),
        ('created_at', 'Yaratilgan vaqt (eski-yangi)'),
        ('-created_at', 'Yaratilgan vaqt (yangi-eski)'),
        ('experience_level', 'Tajriba darajasi'),
        ('category', 'Kategoriya bo\'yicha'),
    ]
    
    @classmethod
    def get_ordering_choices(cls):
        """Saralash tanlovlarini olish"""
        return cls.ORDERING_CHOICES
    
    @classmethod
    def apply_ordering(cls, queryset, ordering):
        """Saralashni qo'llash"""
        if not ordering:
            return queryset.order_by('-created_at')
        
        # Maxsus saralash logikasi
        if ordering == 'experience_level':
            # Tajriba darajasi bo'yicha saralash
            return queryset.annotate(
                experience_order=Case(
                    When(experience_level='entry', then=1),
                    When(experience_level='junior', then=2),
                    When(experience_level='middle', then=3),
                    When(experience_level='senior', then=4),
                    When(experience_level='expert', then=5),
                    default=0,
                    output_field=IntegerField()
                )
            ).order_by('experience_order')
        
        elif ordering == 'relevance':
            # Dolzarblik bo'yicha saralash
            return queryset.annotate(
                relevance_score=(
                    F('future_outlook') * 0.4 +
                    F('job_opportunities') / 1000 * 0.3 +
                    F('average_salary') / 10000 * 0.3
                )
            ).order_by('-relevance_score')
        
        else:
            # Oddiy saralash
            return queryset.order_by(ordering)
    
    @classmethod
    def get_smart_ordering(cls, filters):
        """
        Filterlarga qarab aqlli saralash
        """
        # Agar maosh bo'yicha qidirilsa, maosh bo'yicha saralash
        if filters.get('min_salary') or filters.get('max_salary'):
            return '-average_salary'
        
        # Agar istiqbol bo'yicha qidirilsa
        if filters.get('min_outlook'):
            return '-future_outlook'
        
        # Agar kategoriya bo'yicha qidirilsa
        if filters.get('category'):
            return 'name'
        
        # Default
        return '-created_at'


def get_recommended_jobs(job_id, limit=5):
    """
    Tavsiya etilgan kasblar (o'xshash kasblar)
    """
    try:
        current_job = Job.objects.get(id=job_id, is_active=True)
    except Job.DoesNotExist:
        return Job.objects.none()
    
    # O'xshash kategoriya va maosh oralig'idagi kasblar
    similar_jobs = Job.objects.filter(
        is_active=True,
        category=current_job.category
    ).exclude(id=job_id)
    
    # Maosh oralig'i bo'yicha filterlash (±30%)
    min_salary = current_job.average_salary * 0.7
    max_salary = current_job.average_salary * 1.3
    
    similar_jobs = similar_jobs.filter(
        average_salary__gte=min_salary,
        average_salary__lte=max_salary
    )
    
    return similar_jobs.order_by('-future_outlook', '-job_opportunities')[:limit]
