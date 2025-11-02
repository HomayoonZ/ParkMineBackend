from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from mines.models import Mine
from dashboard.models import FuelConsumption, DailyReport
from datetime import datetime, timedelta
import random

User = get_user_model()


class Command(BaseCommand):
    help = 'پر کردن دیتابیس با داده‌های نمونه'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('🚀 شروع پر کردن داده‌های نمونه...\n'))

        # 1. ساخت کاربران
        self.stdout.write('👤 ساخت کاربران...')
        
        # SuperUser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@mine.com',
                password='admin123',
                first_name='مدیر',
                last_name='سیستم'
            )
            self.stdout.write(self.style.SUCCESS('  ✓ Admin (admin/admin123)'))
        
        # کاربران عادی
        users_data = [
            {'username': 'engineer1', 'password': 'eng123', 'first_name': 'علی', 'last_name': 'احمدی'},
            {'username': 'engineer2', 'password': 'eng123', 'first_name': 'محمد', 'last_name': 'رضایی'},
            {'username': 'manager1', 'password': 'mgr123', 'first_name': 'حسین', 'last_name': 'کریمی'},
        ]
        
        created_users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': f"{user_data['username']}@mine.com",
                    'first_name': user_data['first_name'],
                    'last_name': user_data['last_name'],
                }
            )
            if created:
                user.set_password(user_data['password'])
                user.save()
                self.stdout.write(self.style.SUCCESS(f"  ✓ {user.get_full_name()} ({user.username})"))
            created_users.append(user)

        # 2. ساخت معادن
        self.stdout.write('\n⛏️  ساخت معادن...')
        
        mines_data = [
            {
                'name': 'معدن چاه گز',
                'mine_type': 'open_pit',
                'status': 'active',
                'latitude': 32.089935,
                'longitude': 55.486528,
                'area_hectares': 1200,
                'owner_company': 'شرکت چادرملو',
                'description': 'بزرگترین معدن سنگ‌آهن خاورمیانه'
            },
            {
                'name': 'معدن گل‌گهر',
                'mine_type': 'open_pit',
                'status': 'active',
                'latitude': 29.8964,
                'longitude': 57.1983,
                'area_hectares': 850,
                'owner_company': 'شرکت گل‌گهر',
                'description': 'معدن سنگ‌آهن کرمان'
            },
            {
                'name': 'معدن سونگون',
                'mine_type': 'open_pit',
                'status': 'development',
                'latitude': 38.5858,
                'longitude': 46.2619,
                'area_hectares': 600,
                'owner_company': 'شرکت ملی مس',
                'description': 'معدن مس پورفیری'
            },
            {
                'name': 'معدن سرچشمه',
                'mine_type': 'open_pit',
                'status': 'active',
                'latitude': 29.4572,
                'longitude': 55.8703,
                'area_hectares': 450,
                'owner_company': 'شرکت ملی مس',
                'description': 'قدیمی‌ترین معدن مس ایران'
            },
            {
                'name': 'معدن طلای زرشوران',
                'mine_type': 'underground',
                'status': 'active',
                'latitude': 34.0672,
                'longitude': 48.2106,
                'area_hectares': 150,
                'owner_company': 'شرکت زرماکان',
                'description': 'معدن طلای زیرزمینی'
            },
        ]
        
        created_mines = []
        for i, mine_data in enumerate(mines_data):
            mine, created = Mine.objects.get_or_create(
                name=mine_data['name'],
                defaults={
                    **mine_data,
                    'owner': created_users[i % len(created_users)]
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"  ✓ {mine.name}"))
            created_mines.append(mine)

        # 3. داده‌های مصرف سوخت
        self.stdout.write('\n⛽ ساخت داده‌های سوخت...')
        
        fuel_count = 0
        for mine in created_mines:
            for i in range(30):
                date = datetime.now().date() - timedelta(days=i)
                fuel_amount = random.uniform(5000, 15000)
                
                FuelConsumption.objects.get_or_create(
                    mine=mine,
                    date=date,
                    defaults={
                        'fuel_amount': round(fuel_amount, 2),
                        'notes': f'مصرف روز {date}'
                    }
                )
                fuel_count += 1
        
        self.stdout.write(self.style.SUCCESS(f"  ✓ {fuel_count} رکورد"))


        # 4. گزارش‌های روزانه
        self.stdout.write('\n📊 ساخت گزارش‌های روزانه...')
        
        report_count = 0
        for mine in created_mines:
            for i in range(30):
                date = datetime.now().date() - timedelta(days=i)
                
                DailyReport.objects.get_or_create(
                    mine=mine,
                    date=date,
                    defaults={
                        'ore_extracted': round(random.uniform(1000, 5000), 2),
                        'waste_removed': round(random.uniform(2000, 8000), 2),
                        'working_hours': round(random.uniform(16, 24), 2),
                        'equipment_downtime': round(random.uniform(0, 4), 2),
                        'incidents': random.randint(0, 2),
                    }
                )
                report_count += 1
        
        self.stdout.write(self.style.SUCCESS(f"  ✓ {report_count} گزارش"))

        # خلاصه
        self.stdout.write('\n' + '='*60)
        self.stdout.write(self.style.SUCCESS('✅ پر کردن داده‌ها با موفقیت انجام شد!'))
        self.stdout.write('='*60)
        self.stdout.write(f'\n📊 آمار:')
        self.stdout.write(f'  • کاربران: {User.objects.count()}')
        self.stdout.write(f'  • معادن: {Mine.objects.count()}')
        self.stdout.write(f'  • مصرف سوخت: {FuelConsumption.objects.count()}')
        self.stdout.write(f'  • گزارش‌های روزانه: {DailyReport.objects.count()}')
        
        self.stdout.write('\n🔐 اطلاعات ورود:')
        self.stdout.write('  • Admin: admin / admin123')
        self.stdout.write('  • Engineer 1: engineer1 / eng123')
        self.stdout.write('  • Engineer 2: engineer2 / eng123')
        self.stdout.write('  • Manager: manager1 / mgr123\n')
