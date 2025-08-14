"""
Jobs app uchun filterlar
"""
import django_filters
from .models import Job


class JobFilter(django_filters.FilterSet):
    """
    Job modeli uchun filterlash
    """
    name = django_filters.CharFilter(lookup_expr='icontains', label='Kasb nomi')
    category = django_filters.CharFilter(lookup_expr='icontains', label='Kategoriya')
    
    # Maosh oralig'i
    min_salary = django_filters.NumberFilter(
        field_name='average_salary', 
        lookup_expr='gte',
        label='Minimal maosh'
    )
    max_salary = django_filters.NumberFilter(
        field_name='average_salary', 
        lookup_expr='lte',
        label='Maksimal maosh'
    )
    
    # Kelajakdagi istiqbol
    min_outlook = django_filters.NumberFilter(
        field_name='future_outlook',
        lookup_expr='gte',
        label='Minimal istiqbol'
    )
    max_outlook = django_filters.NumberFilter(
        field_name='future_outlook',
        lookup_expr='lte',
        label='Maksimal istiqbol'
    )
    
    # Ish imkoniyatlari
    min_opportunities = django_filters.NumberFilter(
        field_name='job_opportunities',
        lookup_expr='gte',
        label='Minimal ish imkoniyatlari'
    )
    
    # Yaratilgan vaqt oralig'i
    created_after = django_filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='gte',
        label='Qachondan keyin yaratilgan'
    )
    created_before = django_filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='lte',
        label='Qachongacha yaratilgan'
    )
    
    class Meta:
        model = Job
        fields = [
            'name', 'category', 'experience_level', 'is_active',
            'min_salary', 'max_salary', 'min_outlook', 'max_outlook',
            'min_opportunities', 'created_after', 'created_before'
        ]
