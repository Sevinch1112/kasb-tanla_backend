"""
Jobs API uchun testlar
"""
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from decimal import Decimal
from jobs.models import Job


class JobAPITest(TestCase):
    """Job API testlari"""
    
    def setUp(self):
        """Test uchun dastlabki sozlash"""
        self.client = APIClient()
        
        # Test kasblari yaratish
        self.job1 = Job.objects.create(
            name='Python Dasturchi',
            description='Python bilan dasturlash',
            category='IT',
            average_salary=Decimal('50000'),
            advantages='Yuqori maosh',
            disadvantages='Stress',
            experience_level='middle',
            job_opportunities=100,
            future_outlook=9
        )
        
        self.job2 = Job.objects.create(
            name='Dizayner',
            description='Grafik dizayn',
            category='Dizayn',
            average_salary=Decimal('30000'),
            advantages='Ijodiy ish',
            disadvantages='Kam maosh',
            experience_level='junior',
            job_opportunities=50,
            future_outlook=7
        )
    
    def test_get_jobs_list(self):
        """Kasblar ro'yxatini olish testi"""
        url = reverse('job-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
    
    def test_get_job_detail(self):
        """Bitta kasb haqida ma'lumot olish testi"""
        url = reverse('job-detail', kwargs={'pk': self.job1.pk})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Python Dasturchi')
        self.assertEqual(response.data['category'], 'IT')
    
    def test_create_job(self):
        """Yangi kasb yaratish testi"""
        url = reverse('job-list')
        data = {
            'name': 'Test Kasb',
            'description': 'Test tavsifi',
            'category': 'Test',
            'average_salary': '40000',
            'advantages': 'Test afzalliklar',
            'disadvantages': 'Test kamchiliklar',
            'experience_level': 'entry',
            'job_opportunities': 75,
            'future_outlook': 6
        }
        
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Job.objects.count(), 3)
    
    def test_update_job(self):
        """Kasbni yangilash testi"""
        url = reverse('job-detail', kwargs={'pk': self.job1.pk})
        data = {
            'name': 'Senior Python Dasturchi',
            'description': self.job1.description,
            'category': self.job1.category,
            'average_salary': '60000',
            'advantages': self.job1.advantages,
            'disadvantages': self.job1.disadvantages,
            'experience_level': 'senior',
            'job_opportunities': self.job1.job_opportunities,
            'future_outlook': self.job1.future_outlook
        }
        
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        updated_job = Job.objects.get(pk=self.job1.pk)
        self.assertEqual(updated_job.name, 'Senior Python Dasturchi')
        self.assertEqual(updated_job.experience_level, 'senior')
    
    def test_delete_job(self):
        """Kasbni o'chirish testi (soft delete)"""
        url = reverse('job-detail', kwargs={'pk': self.job1.pk})
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        # Soft delete tekshirish
        job = Job.objects.get(pk=self.job1.pk)
        self.assertFalse(job.is_active)
    
    def test_job_search(self):
        """Kasb qidirish testi"""
        url = reverse('job-search')
        response = self.client.get(url, {'search': 'Python'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['name'], 'Python Dasturchi')
    
    def test_job_stats(self):
        """Kasb statistikasi testi"""
        url = reverse('job-stats')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['total_jobs'], 2)
        self.assertEqual(response.data['active_jobs'], 2)
    
    def test_job_filtering(self):
        """Kasb filterlash testi"""
        url = reverse('job-list')
        response = self.client.get(url, {'category': 'IT'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_job_ordering(self):
        """Kasb saralash testi"""
        url = reverse('job-list')
        response = self.client.get(url, {'ordering': '-average_salary'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data['results']
        self.assertEqual(results[0]['name'], 'Python Dasturchi')  # Yuqori maoshli birinchi
