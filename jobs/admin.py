from django.contrib import admin
from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    """
    Job modeli uchun admin interface
    """
    list_display = [
        'name', 
        'category', 
        'average_salary', 
        'experience_level', 
        'future_outlook',
        'is_active',
        'created_at'
    ]
    
    list_filter = [
        'category',
        'experience_level', 
        'is_active',
        'future_outlook',
        'created_at'
    ]
    
    search_fields = ['name', 'description', 'category']
    
    list_editable = ['is_active']
    
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('name', 'description', 'category')
        }),
        ('Moliyaviy ma\'lumotlar', {
            'fields': ('average_salary',)
        }),
        ('Kasb haqida batafsil', {
            'fields': ('advantages', 'disadvantages')
        }),
        ('Qo\'shimcha ma\'lumotlar', {
            'fields': (
                'required_education', 
                'experience_level', 
                'job_opportunities', 
                'future_outlook'
            )
        }),
        ('Holat va vaqt', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )
    
    ordering = ['name']
    
    def get_queryset(self, request):
        return super().get_queryset(request)
