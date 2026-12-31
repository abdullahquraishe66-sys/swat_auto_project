from django.core.management.base import BaseCommand
from cars.models import Location


LOCATIONS = [
    # (name, tehsil, area, latitude, longitude)
    ('Saidu Sharif', 'Babuzai', 'Saidu Sharif', 34.7506, 72.3572),
    ('Mingora', 'Babuzai', 'Mingora City', 34.7717, 72.3600),
    ('Khwazakhela', 'Khwazakhela', 'Main Bazaar', 34.9236, 72.4661),
    ('Matta', 'Matta', 'Matta Bazaar', 34.9333, 72.2667),
    ('Bahrain', 'Bahrain', 'Bahrain Bazaar', 35.2119, 72.5461),
    ('Kalam', 'Kalam', 'Kalam Bazaar', 35.4906, 72.5794),
    ('Barikot', 'Barikot', 'Barikot Bazaar', 34.6772, 72.2169),
    ('Charbagh', 'Charbagh', 'Charbagh Bazaar', 34.8500, 72.4500),
    ('Kabal', 'Kabal', 'Kabal Bazaar', 34.8333, 72.2833),
    ('Green Chowk', 'Babuzai', 'Mingora', 34.7800, 72.3650),
    ('Fizagat', 'Babuzai', 'Mingora', 34.7667, 72.3500),
    ('Airport Road Mingora', 'Babuzai', 'Mingora', 34.7750, 72.3700),
    ('Nishat Chowk', 'Babuzai', 'Mingora', 34.7790, 72.3620),
    ('New Road Mingora', 'Babuzai', 'Mingora', 34.7780, 72.3610),
    ('GT Road Mingora', 'Babuzai', 'Mingora', 34.7720, 72.3590),
    ('Kanju', 'Babuzai', 'Kanju', 34.7300, 72.3400),
    ('Amankot', 'Babuzai', 'Amankot', 34.7600, 72.3550),
    ('Haji Baba', 'Babuzai', 'Haji Baba', 34.7550, 72.3520),
    ('Odigram', 'Babuzai', 'Odigram', 34.7400, 72.3300),
    ('Sangota', 'Babuzai', 'Sangota', 34.7450, 72.3450),
    ('Rahimabad', 'Babuzai', 'Rahimabad', 34.7650, 72.3480),
    ('Shagai', 'Babuzai', 'Shagai', 34.7580, 72.3540),
    ('Guljabba', 'Babuzai', 'Guljabba', 34.7520, 72.3500),
    ('Malam Jabba', 'Charbagh', 'Malam Jabba', 34.8000, 72.5667),
    ('Miandam', 'Khwazakhela', 'Miandam Valley', 35.0500, 72.5333),
    ('Madyan', 'Bahrain', 'Madyan', 35.1500, 72.5333),
    ('Utror', 'Kalam', 'Utror Valley', 35.4000, 72.4667),
    ('Ushu', 'Kalam', 'Ushu Valley', 35.4667, 72.5333),
    ('Gabral', 'Kalam', 'Gabral Valley', 35.4500, 72.5500),
    ('Mahodand', 'Kalam', 'Mahodand Lake Area', 35.5333, 72.6333),
    ('Matiltan', 'Kalam', 'Matiltan', 35.4500, 72.6000),
    ('Marghazar', 'Babuzai', 'Marghazar', 34.7000, 72.4000),
    ('White Palace Marghazar', 'Babuzai', 'Marghazar', 34.7000, 72.4000),
    ('Fizagat Park', 'Babuzai', 'Fizagat', 34.7667, 72.3480),
    ('Bashigram', 'Matta', 'Bashigram Valley', 34.9667, 72.3000),
    ('Jani Khel', 'Matta', 'Jani Khel', 34.9500, 72.2500),
    ('Chuprial', 'Matta', 'Chuprial', 34.9167, 72.3000),
    ('Shinkari', 'Khwazakhela', 'Shinkari', 35.0000, 72.5000),
    ('Fatehpur', 'Khwazakhela', 'Fatehpur', 34.9500, 72.4500),
    ('Shin', 'Khwazakhela', 'Shin', 34.9700, 72.4800),
    ('Bandai', 'Khwazakhela', 'Bandai', 34.9000, 72.4200),
    ('Tutan Banda', 'Matta', 'Tutan Banda', 34.9400, 72.2800),
    ('Sakhra', 'Matta', 'Sakhra', 34.9200, 72.2900),
    ('Asharay', 'Matta', 'Asharay', 34.9100, 72.2700),
    ('Drushkhela', 'Matta', 'Drushkhela', 34.9300, 72.2600),
    ('Totano Bandai', 'Matta', 'Totano Bandai', 34.9500, 72.2900),
    ('Bishigram', 'Matta', 'Bishigram', 34.9600, 72.3100),
    ('Lalkoo', 'Matta', 'Lalkoo', 34.9200, 72.2500),
    ('Koza Bandai', 'Matta', 'Koza Bandai', 34.9700, 72.2900),
    ('Bar Thana', 'Matta', 'Bar Thana', 34.9400, 72.2500),
    ('Kabal Bazaar', 'Kabal', 'Main Bazaar', 34.8333, 72.2833),
    ('Gul Kada', 'Kabal', 'Gul Kada', 34.8200, 72.2900),
    ('Tandodag', 'Kabal', 'Tandodag', 34.8100, 72.2800),
    ('Lakaro', 'Kabal', 'Lakaro', 34.8500, 72.2700),
    ('Shah Dheri', 'Kabal', 'Shah Dheri', 34.8400, 72.2900),
    ('Thana', 'Kabal', 'Thana', 34.8600, 72.2600),
    ('Deolai', 'Kabal', 'Deolai', 34.8300, 72.2750),
    ('Barikot Main', 'Barikot', 'Barikot', 34.6772, 72.2169),
    ('Gumbat', 'Barikot', 'Gumbat', 34.6800, 72.2000),
    ('Nawagai', 'Barikot', 'Nawagai', 34.6700, 72.1900),
    ('Khararai', 'Barikot', 'Khararai', 34.6900, 72.2100),
    ('Ajmera', 'Barikot', 'Ajmera', 34.6850, 72.2050),
    ('Kota', 'Barikot', 'Kota', 34.7000, 72.2200),
    ('Landake', 'Barikot', 'Landake', 34.6750, 72.1950),
    ('Shalpin', 'Barikot', 'Shalpin', 34.6800, 72.2200),
    ('Charbagh Main', 'Charbagh', 'Charbagh', 34.8500, 72.4500),
    ('Gulibagh', 'Charbagh', 'Gulibagh', 34.8300, 72.4300),
    ('Taligram', 'Charbagh', 'Taligram', 34.8200, 72.4400),
    ('Charat', 'Charbagh', 'Charat', 34.8400, 72.4600),
    ('Koz Abakhel', 'Charbagh', 'Abakhel', 34.8100, 72.4500),
    ('Bar Abakhel', 'Charbagh', 'Abakhel', 34.8200, 72.4600),
    ('Balogram', 'Charbagh', 'Balogram', 34.8300, 72.4700),
    ('Ghaligram', 'Charbagh', 'Ghaligram', 34.8400, 72.4800),
    ('Khararai Charbagh', 'Charbagh', 'Khararai', 34.8500, 72.4700),
    ('Shawar', 'Charbagh', 'Shawar', 34.8600, 72.4900),
    ('Bahrain Bazaar', 'Bahrain', 'Bahrain', 35.2119, 72.5461),
    ('Bahrain River Side', 'Bahrain', 'Bahrain', 35.2100, 72.5480),
    ('Madyan Bazaar', 'Bahrain', 'Madyan', 35.1500, 72.5333),
    ('Madyan Riverside', 'Bahrain', 'Madyan', 35.1480, 72.5350),
    ('Fatehpur Bahrain', 'Bahrain', 'Fatehpur', 35.1800, 72.5400),
    ('Kolalai', 'Bahrain', 'Kolalai', 35.2000, 72.5450),
    ('Shangla', 'Bahrain', 'Shangla', 35.2200, 72.5500),
    ('Kalam Bazaar', 'Kalam', 'Kalam', 35.4906, 72.5794),
    ('Kalam Riverside', 'Kalam', 'Kalam', 35.4880, 72.5810),
    ('Kalam Tourist Area', 'Kalam', 'Kalam', 35.4920, 72.5770),
    ('Matiltan Bazaar', 'Kalam', 'Matiltan', 35.4500, 72.6000),
    ('Gabral Bazaar', 'Kalam', 'Gabral', 35.4500, 72.5500),
    ('Utror Bazaar', 'Kalam', 'Utror', 35.4000, 72.4667),
    ('Utror Village', 'Kalam', 'Utror', 35.4020, 72.4680),
    ('Ushu Bazaar', 'Kalam', 'Ushu', 35.4667, 72.5333),
    ('Mahodand Lake', 'Kalam', 'Mahodand', 35.5333, 72.6333),
    ('Gabral Valley', 'Kalam', 'Gabral', 35.4450, 72.5520),
    ('Utror Valley', 'Kalam', 'Utror', 35.4050, 72.4650),
]


class Command(BaseCommand):
    help = 'Seed Swat District locations into the Location table'

    def handle(self, *args, **options):
        created = 0
        skipped = 0

        for name, tehsil, area, lat, lon in LOCATIONS:
            obj, was_created = Location.objects.get_or_create(
                name=name,
                defaults={
                    'district': 'Swat',
                    'tehsil': tehsil,
                    'area': area,
                    'latitude': lat,
                    'longitude': lon,
                    'is_active': True,
                },
            )
            if was_created:
                created += 1
                self.stdout.write(self.style.SUCCESS(f'✓ Created: {name}'))
            else:
                skipped += 1
                self.stdout.write(f'↻ Already exists: {name}')

        self.stdout.write(self.style.SUCCESS(
            f'\n✅ Done. Created: {created}, Skipped: {skipped}'
        ))