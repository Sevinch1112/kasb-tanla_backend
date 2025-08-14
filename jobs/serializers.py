from rest_framework import serializers
from .models import Job


class JobListSerializer(serializers.ModelSerializer):
    """
    Kasblar ro'yxati uchun serializer (qisqacha ma'lumotlar)
    """
    monthly_salary = serializers.ReadOnlyField()
    salary_range = serializers.ReadOnlyField()
    
    class Meta:
        model = Job
        fields = [
            'id',
            'name',
            'category',
            'average_salary',
            'monthly_salary',
            'salary_range',
            'experience_level',
            'future_outlook',
            'job_opportunities',
            'is_active',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class JobDetailSerializer(serializers.ModelSerializer):
    """
    Kasb haqida batafsil ma'lumot uchun serializer
    """
    monthly_salary = serializers.ReadOnlyField()
    salary_range = serializers.ReadOnlyField()
    experience_level_display = serializers.CharField(
        source='get_experience_level_display', 
        read_only=True
    )
    
    class Meta:
        model = Job
        fields = [
            'id',
            'name',
            'description',
            'category',
            'average_salary',
            'monthly_salary',
            'salary_range',
            'advantages',
            'disadvantages',
            'required_education',
            'experience_level',
            'experience_level_display',
            'job_opportunities',
            'future_outlook',
            'is_active',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class JobCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Kasb yaratish va yangilash uchun serializer
    """
    
    class Meta:
        model = Job
        fields = [
            'name',
            'description',
            'category',
            'average_salary',
            'advantages',
            'disadvantages',
            'required_education',
            'experience_level',
            'job_opportunities',
            'future_outlook',
            'is_active'
        ]
    
    def validate_name(self, value):
        """Kasb nomini validatsiya qilish"""
        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "Kasb nomi kamida 2 ta belgidan iborat bo'lishi kerak."
            )
        return value.strip().title()
    
    def validate_description(self, value):
        """Kasb tavsifini validatsiya qilish"""
        if len(value.strip()) < 10:
            raise serializers.ValidationError(
                "Kasb tavsifi kamida 10 ta belgidan iborat bo'lishi kerak."
            )
        return value.strip()
    
    def validate_average_salary(self, value):
        """Maoshni validatsiya qilish"""
        if value <= 0:
            raise serializers.ValidationError(
                "Maosh musbat son bo'lishi kerak."
            )
        if value > 1000000:
            raise serializers.ValidationError(
                "Maosh 1,000,000 USD dan oshmasligi kerak."
            )
        return value
    
    def validate_advantages(self, value):
        """Afzalliklarni validatsiya qilish"""
        if len(value.strip()) < 5:
            raise serializers.ValidationError(
                "Kasb afzalliklari kamida 5 ta belgidan iborat bo'lishi kerak."
            )
        return value.strip()
    
    def validate_disadvantages(self, value):
        """Kamchiliklarni validatsiya qilish"""
        if len(value.strip()) < 5:
            raise serializers.ValidationError(
                "Kasb kamchiliklari kamida 5 ta belgidan iborat bo'lishi kerak."
            )
        return value.strip()
    
    def validate_job_opportunities(self, value):
        """Ish imkoniyatlarini validatsiya qilish"""
        if value < 0:
            raise serializers.ValidationError(
                "Ish imkoniyatlari soni manfiy bo'lishi mumkin emas."
            )
        return value
    
    def validate_future_outlook(self, value):
        """Kelajakdagi istiqbolni validatsiya qilish"""
        if not (1 <= value <= 10):
            raise serializers.ValidationError(
                "Kelajakdagi istiqbol 1 dan 10 gacha bo'lishi kerak."
            )
        return value
    
    def validate(self, data):
        """Umumiy validatsiya"""
        # Kasb nomining takrorlanishini tekshirish (yangilashda hozirgi obyektni hisobga olish)
        name = data.get('name')
        if name:
            queryset = Job.objects.filter(name__iexact=name)
            if self.instance:
                queryset = queryset.exclude(pk=self.instance.pk)
            
            if queryset.exists():
                raise serializers.ValidationError({
                    'name': 'Bu nomli kasb allaqachon mavjud.'
                })
        
        return data


class JobSearchSerializer(serializers.Serializer):
    """
    Kasb qidirish uchun serializer
    """
    search = serializers.CharField(
        required=False,
        help_text="Kasb nomi yoki tavsifi bo'yicha qidirish"
    )
    category = serializers.CharField(
        required=False,
        help_text="Kasb kategoriyasi bo'yicha filterlash"
    )
    min_salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        required=False,
        help_text="Minimal maosh"
    )
    max_salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        required=False,
        help_text="Maksimal maosh"
    )
    experience_level = serializers.ChoiceField(
        choices=Job._meta.get_field('experience_level').choices,
        required=False,
        help_text="Tajriba darajasi"
    )
    min_outlook = serializers.IntegerField(
        min_value=1,
        max_value=10,
        required=False,
        help_text="Minimal kelajakdagi istiqbol"
    )
    ordering = serializers.ChoiceField(
        choices=[
            'name', '-name',
            'average_salary', '-average_salary',
            'future_outlook', '-future_outlook',
            'created_at', '-created_at'
        ],
        required=False,
        default='-created_at',
        help_text="Saralash tartibi"
    )


class JobStatsSerializer(serializers.Serializer):
    """
    Kasb statistikasi uchun serializer
    """
    total_jobs = serializers.IntegerField(read_only=True)
    active_jobs = serializers.IntegerField(read_only=True)
    categories_count = serializers.IntegerField(read_only=True)
    average_salary_overall = serializers.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        read_only=True
    )
    top_categories = serializers.ListField(
        child=serializers.DictField(),
        read_only=True
    )
    salary_ranges = serializers.DictField(read_only=True)
