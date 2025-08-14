"""
Job modeli uchun testlar
"""
from django.test import TestCase
from django.core.exceptions import ValidationError
from decimal import Decimal
from jobs.models import Job


class JobModelTest(TestCase):
    """Job modeli testlari"""
    
    def setUp(self):
        """Test uchun dastlabki ma'lumotlar"""
        self.job_data = {
            'name': 'Test Dasturchi',
            'description': 'Test kasb tavsifi',
            'category': 'IT',
            'average_salary': Decimal('50000.00'),
            'advantages': 'Test afzalliklar',
            'disadvantages': 'Test kamchiliklar',
            'required_education': 'Oliy ta\'lim',
            'experience_level': 'middle',
            'job_opportunities': 100,
            'future_outlook': 8
        }
    
    def test_job_creation(self):
        """Kasb yaratish testi"""
        job = Job.objects.create(**self.job_data)
        self.assertEqual(job.name, 'Test Dasturchi')
        self.assertEqual(job.category, 'IT')
        self.assertEqual(job.average_salary, Decimal('50000.00'))
        self.assertTrue(job.is_active)
    
    def test_job_str_method(self):
        """__str__ metodi testi"""
        job = Job.objects.create(**self.job_data)
        self.assertEqual(str(job), 'Test Dasturchi')
    
    def test_monthly_salary_property(self):
        """Oylik maosh hisoblash testi"""
        job = Job.objects.create(**self.job_data)
        expected_monthly = self.job_data['average_salary'] / 12
        self.assertEqual(job.monthly_salary, expected_monthly)
    
    def test_salary_range_property(self):
        """Maosh oralig'i hisoblash testi"""
        job = Job.objects.create(**self.job_data)
        salary_range = job.salary_range
        expected_min = self.job_data['average_salary'] * Decimal('0.8')
        expected_max = self.job_data['average_salary'] * Decimal('1.2')
        
        self.assertEqual(salary_range['min'], expected_min)
        self.assertEqual(salary_range['max'], expected_max)
    
    def test_job_validation(self):
        """Kasb validatsiya testlari"""
        # Bo'sh nom
        invalid_data = self.job_data.copy()
        invalid_data['name'] = ''
        
        with self.assertRaises(ValidationError):
            job = Job(**invalid_data)
            job.full_clean()
        
        # Manfiy maosh
        invalid_data = self.job_data.copy()
        invalid_data['average_salary'] = Decimal('-1000')
        
        with self.assertRaises(ValidationError):
            job = Job(**invalid_data)
            job.full_clean()
    
    def test_experience_level_choices(self):
        """Tajriba darajasi tanlovlari testi"""
        valid_levels = ['entry', 'junior', 'middle', 'senior', 'expert']
        
        for level in valid_levels:
            job_data = self.job_data.copy()
            job_data['experience_level'] = level
            job = Job.objects.create(**job_data)
            self.assertEqual(job.experience_level, level)
    
    def test_future_outlook_validation(self):
        """Kelajakdagi istiqbol validatsiya testi"""
        # 1-10 oralig'idan tashqari qiymat
        invalid_data = self.job_data.copy()
        invalid_data['future_outlook'] = 15
        
        with self.assertRaises(ValidationError):
            job = Job(**invalid_data)
            job.full_clean()
