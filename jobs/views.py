from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from .models import Job
from .serializers import (
    JobListSerializer,
    JobDetailSerializer,
    JobCreateUpdateSerializer,
    JobSearchSerializer,
    JobStatsSerializer
)
from .utils import get_job_statistics
from .filters import JobFilter


class JobViewSet(viewsets.ModelViewSet):
    """
    Kasblar uchun ViewSet - barcha CRUD operatsiyalar
    """
    queryset = Job.objects.filter(is_active=True)
    permission_classes = [AllowAny]  # Hozircha barcha uchun ochiq
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = JobFilter
    search_fields = ['name', 'description', 'category', 'advantages', 'disadvantages']
    ordering_fields = ['name', 'average_salary', 'future_outlook', 'created_at', 'job_opportunities']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """
        Action ga qarab serializer tanlash
        """
        if self.action == 'list':
            return JobListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return JobCreateUpdateSerializer
        else:
            return JobDetailSerializer
    
    def get_queryset(self):
        """
        QuerySet ni sozlash
        """
        queryset = Job.objects.all()
        
        # Faqat faol kasblarni ko'rsatish (admin emas bo'lsa)
        if not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True)
        
        return queryset.select_related().prefetch_related()
    
    @method_decorator(cache_page(60 * 15))  # 15 daqiqa kesh
    def list(self, request, *args, **kwargs):
        """
        Kasblar ro'yxatini olish
        """
        return super().list(request, *args, **kwargs)
    
    @method_decorator(cache_page(60 * 30))  # 30 daqiqa kesh
    def retrieve(self, request, *args, **kwargs):
        """
        Bitta kasb haqida batafsil ma'lumot
        """
        return super().retrieve(request, *args, **kwargs)
    
    def create(self, request, *args, **kwargs):
        """
        Yangi kasb yaratish
        """
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            job = serializer.save()
            return Response(
                JobDetailSerializer(job).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def update(self, request, *args, **kwargs):
        """
        Kasbni yangilash (PUT)
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        
        if serializer.is_valid():
            job = serializer.save()
            return Response(JobDetailSerializer(job).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, *args, **kwargs):
        """
        Kasbni o'chirish (soft delete)
        """
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        
        return Response(
            {'message': 'Kasb muvaffaqiyatli o\'chirildi'},
            status=status.HTTP_204_NO_CONTENT
        )
    
    @action(detail=False, methods=['get'])
    @method_decorator(cache_page(60 * 60))  # 1 soat kesh
    def stats(self, request):
        """
        Kasblar statistikasi
        GET /api/jobs/stats/
        """
        stats_data = get_job_statistics()
        serializer = JobStatsSerializer(stats_data)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """
        Kengaytirilgan qidiruv
        GET /api/jobs/search/?search=dasturchi&min_salary=1000
        """
        serializer = JobSearchSerializer(data=request.query_params)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        queryset = self.get_queryset()
        data = serializer.validated_data
        
        # Qidiruv
        if data.get('search'):
            search_term = data['search']
            queryset = queryset.filter(
                Q(name__icontains=search_term) |
                Q(description__icontains=search_term) |
                Q(category__icontains=search_term)
            )
        
        # Kategoriya bo'yicha filterlash
        if data.get('category'):
            queryset = queryset.filter(category__icontains=data['category'])
        
        # Maosh oralig'i
        if data.get('min_salary'):
            queryset = queryset.filter(average_salary__gte=data['min_salary'])
        if data.get('max_salary'):
            queryset = queryset.filter(average_salary__lte=data['max_salary'])
        
        # Tajriba darajasi
        if data.get('experience_level'):
            queryset = queryset.filter(experience_level=data['experience_level'])
        
        # Kelajakdagi istiqbol
        if data.get('min_outlook'):
            queryset = queryset.filter(future_outlook__gte=data['min_outlook'])
        
        # Saralash
        ordering = data.get('ordering', '-created_at')
        queryset = queryset.order_by(ordering)
        
        # Pagination
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = JobListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = JobListSerializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def categories(self, request):
        """
        Barcha kategoriyalar ro'yxati
        GET /api/jobs/categories/
        """
        categories = Job.objects.values_list('category', flat=True).distinct()
        categories = [cat for cat in categories if cat]  # Bo'sh qiymatlarni olib tashlash
        
        return Response({
            'categories': sorted(categories),
            'count': len(categories)
        })
    
    @action(detail=False, methods=['get'])
    def experience_levels(self, request):
        """
        Tajriba darajalari ro'yxati
        GET /api/jobs/experience_levels/
        """
        levels = [
            {'value': choice[0], 'label': choice[1]}
            for choice in Job._meta.get_field('experience_level').choices
        ]
        
        return Response({
            'experience_levels': levels
        })
    
    @action(detail=True, methods=['post'])
    def toggle_active(self, request, pk=None):
        """
        Kasbni faol/nofaol qilish
        POST /api/jobs/{id}/toggle_active/
        """
        job = self.get_object()
        job.is_active = not job.is_active
        job.save()
        
        return Response({
            'message': f'Kasb {"faollashtirildi" if job.is_active else "nofaol qilindi"}',
            'is_active': job.is_active
        })
    
    @action(detail=False, methods=['get'])
    def popular(self, request):
        """
        Mashhur kasblar (ko'p ko'rilgan)
        GET /api/jobs/popular/
        """
        popular_jobs = self.get_queryset().order_by('-job_opportunities', '-future_outlook')[:10]
        serializer = JobListSerializer(popular_jobs, many=True)
        
        return Response({
            'popular_jobs': serializer.data,
            'count': len(serializer.data)
        })
    
    @action(detail=False, methods=['get'])
    def high_salary(self, request):
        """
        Yuqori maoshli kasblar
        GET /api/jobs/high_salary/
        """
        high_salary_jobs = self.get_queryset().order_by('-average_salary')[:10]
        serializer = JobListSerializer(high_salary_jobs, many=True)
        
        return Response({
            'high_salary_jobs': serializer.data,
            'count': len(serializer.data)
        })
