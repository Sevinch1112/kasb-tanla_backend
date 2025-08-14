"""
Jobs app uchun qidiruv funksiyalari
"""
from django.db.models import Q, Count, Avg
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
from .models import Job


class JobSearchEngine:
    """
    Kasblar uchun qidiruv mexanizmi
    """
    
    def __init__(self, queryset=None):
        self.queryset = queryset or Job.objects.filter(is_active=True)
    
    def search(self, query, search_fields=None):
        """
        Asosiy qidiruv funksiyasi
        """
        if not query:
            return self.queryset
        
        search_fields = search_fields or [
            'name', 'description', 'category', 
            'advantages', 'disadvantages', 'required_education'
        ]
        
        # Q obyektlarini yaratish
        search_queries = Q()
        for field in search_fields:
            search_queries |= Q(**{f"{field}__icontains": query})
        
        return self.queryset.filter(search_queries).distinct()
    
    def advanced_search(self, filters):
        """
        Kengaytirilgan qidiruv
        """
        queryset = self.queryset
        
        # Matn qidirish
        if filters.get('search'):
            queryset = self.search(filters['search'])
        
        # Kategoriya
        if filters.get('category'):
            queryset = queryset.filter(category__icontains=filters['category'])
        
        # Maosh oralig'i
        if filters.get('min_salary'):
            queryset = queryset.filter(average_salary__gte=filters['min_salary'])
        if filters.get('max_salary'):
            queryset = queryset.filter(average_salary__lte=filters['max_salary'])
        
        # Tajriba darajasi
        if filters.get('experience_level'):
            queryset = queryset.filter(experience_level=filters['experience_level'])
        
        # Kelajakdagi istiqbol
        if filters.get('min_outlook'):
            queryset = queryset.filter(future_outlook__gte=filters['min_outlook'])
        if filters.get('max_outlook'):
            queryset = queryset.filter(future_outlook__lte=filters['max_outlook'])
        
        # Ish imkoniyatlari
        if filters.get('min_opportunities'):
            queryset = queryset.filter(job_opportunities__gte=filters['min_opportunities'])
        
        # Ta'lim darajasi
        if filters.get('education'):
            queryset = queryset.filter(required_education__icontains=filters['education'])
        
        return queryset
    
    def get_suggestions(self, query, limit=5):
        """
        Qidiruv taklifi
        """
        if not query or len(query) < 2:
            return []
        
        # Kasb nomlari bo'yicha taklif
        name_suggestions = list(
            self.queryset.filter(name__icontains=query)
            .values_list('name', flat=True)[:limit]
        )
        
        # Kategoriyalar bo'yicha taklif
        category_suggestions = list(
            self.queryset.filter(category__icontains=query)
            .values_list('category', flat=True)
            .distinct()[:limit]
        )
        
        return {
            'jobs': name_suggestions,
            'categories': category_suggestions
        }
    
    def get_popular_searches(self, limit=10):
        """
        Mashhur qidiruvlar (kategoriyalar bo'yicha)
        """
        return list(
            self.queryset.values('category')
            .annotate(count=Count('id'))
            .order_by('-count')[:limit]
        )


def get_search_filters():
    """
    Qidiruv filterlari uchun ma'lumotlar
    """
    return {
        'categories': list(
            Job.objects.values_list('category', flat=True)
            .distinct()
            .exclude(category='')
        ),
        'experience_levels': [
            {'value': choice[0], 'label': choice[1]}
            for choice in Job._meta.get_field('experience_level').choices
        ],
        'salary_ranges': [
            {'label': '0 - 20,000', 'min': 0, 'max': 20000},
            {'label': '20,000 - 50,000', 'min': 20000, 'max': 50000},
            {'label': '50,000 - 100,000', 'min': 50000, 'max': 100000},
            {'label': '100,000+', 'min': 100000, 'max': None},
        ],
        'outlook_ranges': [
            {'label': 'Past (1-3)', 'min': 1, 'max': 3},
            {'label': 'O\'rta (4-6)', 'min': 4, 'max': 6},
            {'label': 'Yuqori (7-10)', 'min': 7, 'max': 10},
        ]
    }


def get_trending_jobs(limit=10):
    """
    Trend kasblar (oxirgi vaqtda ko'p qidirilgan)
    """
    return Job.objects.filter(is_active=True).order_by(
        '-job_opportunities', 
        '-future_outlook',
        '-created_at'
    )[:limit]
