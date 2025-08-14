from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Job(models.Model):
    """
    Kasb modeli - har bir kasb haqida to'liq ma'lumotni saqlaydi
    """
    
    # Kasb nomi
    name = models.CharField(
        max_length=200,
        verbose_name="Kasb nomi",
        help_text="Kasb nomini kiriting (masalan: Dasturchi, Shifokor)"
    )
    
    # Kasb tavsifi
    description = models.TextField(
        verbose_name="Kasb tavsifi",
        help_text="Kasb haqida batafsil ma'lumot va asosiy vazifalar"
    )
    
    # O'rtacha daromad (yiliga USD da)
    average_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="O'rtacha daromad (yiliga USD)",
        help_text="Yillik o'rtacha daromad USD da"
    )
    
    # Kasb afzalliklari
    advantages = models.TextField(
        verbose_name="Kasb afzalliklari",
        help_text="Kasbning ijobiy tomonlari va imkoniyatlari"
    )
    
    # Kasb kamchiliklari
    disadvantages = models.TextField(
        verbose_name="Kasb kamchiliklari",
        help_text="Kasbning salbiy tomonlari va qiyinchiliklari"
    )
    
    # Qo'shimcha maydonlar
    required_education = models.CharField(
        max_length=100,
        verbose_name="Talab qilinadigan ta'lim",
        help_text="Minimal ta'lim darajasi",
        blank=True
    )
    
    experience_level = models.CharField(
        max_length=50,
        choices=[
            ('entry', 'Boshlang\'ich'),
            ('junior', 'Kichik'),
            ('middle', 'O\'rta'),
            ('senior', 'Katta'),
            ('expert', 'Ekspert'),
        ],
        default='entry',
        verbose_name="Tajriba darajasi"
    )
    
    # Kasb kategoriyasi
    category = models.CharField(
        max_length=100,
        verbose_name="Kasb kategoriyasi",
        help_text="Kasb qaysi sohaga tegishli (IT, Tibbiyot, Ta'lim va h.k.)",
        blank=True
    )
    
    # Ish joylari soni (taxminiy)
    job_opportunities = models.IntegerField(
        validators=[MinValueValidator(0)],
        verbose_name="Ish imkoniyatlari",
        help_text="Bozorda mavjud ish joylari soni (taxminiy)",
        default=0
    )
    
    # Kelajakdagi istiqbol (1-10 ball)
    future_outlook = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        verbose_name="Kelajakdagi istiqbol",
        help_text="Kasbning kelajakdagi rivojlanish istiqboli (1-10 ball)",
        default=5
    )
    
    # Yaratilgan va yangilangan vaqt
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")
    
    # Faol/nofaol holati
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    
    class Meta:
        verbose_name = "Kasb"
        verbose_name_plural = "Kasblar"
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['category']),
            models.Index(fields=['average_salary']),
            models.Index(fields=['experience_level']),
        ]
    
    def __str__(self):
        return self.name
    
    @property
    def monthly_salary(self):
        """Oylik maoshni hisoblash"""
        return self.average_salary / 12
    
    @property
    def salary_range(self):
        """Maosh oralig'ini hisoblash (±20%)"""
        min_salary = self.average_salary * 0.8
        max_salary = self.average_salary * 1.2
        return {
            'min': min_salary,
            'max': max_salary
        }
