"""
Namunaviy kasblar yaratish uchun management command
"""
from django.core.management.base import BaseCommand
from jobs.models import Job


class Command(BaseCommand):
    help = 'Namunaviy kasblar ma\'lumotlarini yaratish'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--count',
            type=int,
            default=50,
            help='Yaratilishi kerak bo\'lgan kasblar soni'
        )
    
    def handle(self, *args, **options):
        count = options['count']
        
        # Namunaviy kasblar ma'lumotlari
        sample_jobs = [
            {
                'name': 'Dasturchi (Python)',
                'description': 'Python dasturlash tilida veb-ilovalar, ma\'lumotlar tahlili va sun\'iy intellekt loyihalarini yaratish. Django, Flask kabi frameworklar bilan ishlash.',
                'category': 'Axborot Texnologiyalari',
                'average_salary': 45000,
                'advantages': 'Yuqori daromad, masofaviy ish imkoniyati, doimiy rivojlanish, keng ish bozori, ijodiy ish',
                'disadvantages': 'Doimiy o\'rganish zarur, ko\'z charchashi, uzoq vaqt kompyuter oldida o\'tirish',
                'required_education': 'Oliy ta\'lim (Kompyuter fanlari)',
                'experience_level': 'middle',
                'job_opportunities': 1500,
                'future_outlook': 9
            },
            {
                'name': 'Shifokor (Umumiy amaliyot)',
                'description': 'Bemorlarni davolash, diagnostika qo\'yish, profilaktik choralar ko\'rish. Umumiy tibbiy yordam ko\'rsatish.',
                'category': 'Tibbiyot',
                'average_salary': 35000,
                'advantages': 'Insonlarga yordam berish, hurmat, barqaror ish, ijtimoiy ahamiyat',
                'disadvantages': 'Yuqori mas\'uliyat, stress, uzoq ish soatlari, doimiy ta\'lim',
                'required_education': 'Tibbiyot oliy ta\'limi',
                'experience_level': 'senior',
                'job_opportunities': 800,
                'future_outlook': 8
            },
            {
                'name': 'O\'qituvchi (Boshlang\'ich sinf)',
                'description': 'Boshlang\'ich sinf o\'quvchilarini o\'qitish, tarbiyalash, bilim berish. Dars rejalarini tayyorlash.',
                'category': 'Ta\'lim',
                'average_salary': 18000,
                'advantages': 'Bolalar bilan ishlash, ta\'til kunlari, ijtimoiy ahamiyat, barqaror ish',
                'disadvantages': 'Past maosh, ko\'p ish yuki, stress, ota-onalar bilan muammolar',
                'required_education': 'Pedagogik oliy ta\'lim',
                'experience_level': 'middle',
                'job_opportunities': 2000,
                'future_outlook': 6
            },
            {
                'name': 'Moliyaviy tahlilchi',
                'description': 'Kompaniya moliyaviy holatini tahlil qilish, hisobotlar tayyorlash, investitsiya tavsiyalari berish.',
                'category': 'Moliya',
                'average_salary': 40000,
                'advantages': 'Yuqori maosh, karyera o\'sishi, analitik ish, prestijli kasb',
                'disadvantages': 'Yuqori stress, ko\'p ma\'suliyat, raqamlar bilan doimiy ish',
                'required_education': 'Iqtisodiyot yoki Moliya bo\'yicha oliy ta\'lim',
                'experience_level': 'middle',
                'job_opportunities': 600,
                'future_outlook': 7
            },
            {
                'name': 'Grafik dizayner',
                'description': 'Vizual dizayn yaratish, logotiplar, reklama materiallari, veb-dizayn. Kreativ loyihalar ustida ishlash.',
                'category': 'Dizayn va San\'at',
                'average_salary': 25000,
                'advantages': 'Ijodiy ish, portfolio yaratish, turli loyihalar, masofaviy ish',
                'disadvantages': 'Noaniq daromad, mijozlar bilan muammolar, raqobat',
                'required_education': 'Dizayn bo\'yicha ta\'lim',
                'experience_level': 'junior',
                'job_opportunities': 900,
                'future_outlook': 7
            },
            {
                'name': 'Qurilish muhandisi',
                'description': 'Qurilish loyihalarini rejalashtirish, nazorat qilish, texnik hujjatlar tayyorlash.',
                'category': 'Muhandislik',
                'average_salary': 38000,
                'advantages': 'Barqaror ish, yaxshi maosh, amaliy natijalar ko\'rish',
                'disadvantages': 'Xavfli ish sharoitlari, mas\'uliyat, ob-havo ta\'siri',
                'required_education': 'Qurilish muhandisligi',
                'experience_level': 'middle',
                'job_opportunities': 700,
                'future_outlook': 6
            },
            {
                'name': 'Marketing menejeri',
                'description': 'Marketing strategiyalarini ishlab chiqish, reklama kampaniyalarini boshqarish, bozor tahlili.',
                'category': 'Marketing va Sotish',
                'average_salary': 35000,
                'advantages': 'Ijodiy ish, odamlar bilan muloqot, karyera o\'sishi',
                'disadvantages': 'Yuqori stress, natijaga bog\'liq ish, raqobat',
                'required_education': 'Marketing yoki Biznes bo\'yicha ta\'lim',
                'experience_level': 'middle',
                'job_opportunities': 800,
                'future_outlook': 7
            },
            {
                'name': 'Psixolog',
                'description': 'Odamlarning ruhiy holatini o\'rganish, maslahat berish, terapiya o\'tkazish.',
                'category': 'Sog\'liqni saqlash',
                'average_salary': 30000,
                'advantages': 'Insonlarga yordam, qiziqarli ish, ijtimoiy ahamiyat',
                'disadvantages': 'Hissiy yuk, murakkab holatlar, past boshlang\'ich maosh',
                'required_education': 'Psixologiya bo\'yicha oliy ta\'lim',
                'experience_level': 'middle',
                'job_opportunities': 400,
                'future_outlook': 8
            },
            {
                'name': 'Oshpaz',
                'description': 'Ovqat tayyorlash, menyu ishlab chiqish, oshxona boshqaruvi, yangi retseptlar yaratish.',
                'category': 'Restoran va Ovqatlanish',
                'average_salary': 22000,
                'advantages': 'Ijodiy ish, odamlarni xursand qilish, turli taomlar',
                'disadvantages': 'Og\'ir jismoniy ish, issiq muhit, noaniq ish vaqti',
                'required_education': 'Kulinariya kurslari',
                'experience_level': 'junior',
                'job_opportunities': 1200,
                'future_outlook': 5
            },
            {
                'name': 'Data Scientist',
                'description': 'Katta ma\'lumotlarni tahlil qilish, machine learning modellari yaratish, ma\'lumotlardan xulosalar chiqarish.',
                'category': 'Axborot Texnologiyalari',
                'average_salary': 65000,
                'advantages': 'Juda yuqori maosh, qiziqarli ish, kelajakdagi kasb',
                'disadvantages': 'Murakkab matematik bilim kerak, doimiy o\'rganish',
                'required_education': 'Matematika, Statistika yoki Kompyuter fanlari',
                'experience_level': 'senior',
                'job_opportunities': 500,
                'future_outlook': 10
            }
        ]
        
        created_count = 0
        for job_data in sample_jobs[:count]:
            job, created = Job.objects.get_or_create(
                name=job_data['name'],
                defaults=job_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ {job.name} yaratildi')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'- {job.name} allaqachon mavjud')
                )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'\nJami {created_count} ta yangi kasb yaratildi!'
            )
        )
