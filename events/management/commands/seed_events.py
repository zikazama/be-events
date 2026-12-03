from datetime import timedelta
from zoneinfo import ZoneInfo

from django.core.management.base import BaseCommand
from django.utils import timezone
from events.models import CulturalEvent


class Command(BaseCommand):
    help = 'Mengisi data contoh agenda budaya secara idempotent.'

    def handle(self, *args, **options):
        now = timezone.now().astimezone(ZoneInfo('Asia/Jakarta'))

        def at(days, hour, minute=0):
            value = now + timedelta(days=days)
            return value.replace(hour=hour, minute=minute, second=0, microsecond=0)

        events = [
            {
                'title': 'Festival Harmoni Nusantara',
                'summary': 'Pentas lintas budaya, pasar komunitas, dan pertunjukan musik tradisi-kontemporer.',
                'category': 'Festival',
                'location': 'Jakarta',
                'mode': CulturalEvent.Mode.HYBRID,
                'start_at': at(7, 9),
                'end_at': at(7, 21),
                'featured': True,
                'order': 1,
            },
            {
                'title': 'Lokakarya Digitalisasi Koleksi Museum',
                'summary': 'Pelatihan praktik dokumentasi, metadata, dan publikasi digital untuk pengelola museum.',
                'category': 'Pelatihan',
                'location': 'Yogyakarta',
                'mode': CulturalEvent.Mode.OFFLINE,
                'start_at': at(12, 8, 30),
                'end_at': at(12, 16),
                'featured': False,
                'order': 2,
            },
            {
                'title': 'Dialog Publik: Bahasa Ibu di Ruang Digital',
                'summary': 'Diskusi terbuka bersama pegiat bahasa, komunitas, dan akademisi tentang pelindungan bahasa daerah.',
                'category': 'Dialog',
                'location': 'Zoom dan kanal streaming',
                'mode': CulturalEvent.Mode.ONLINE,
                'start_at': at(18, 18, 30),
                'end_at': at(18, 20, 30),
                'featured': False,
                'order': 3,
            },
            {
                'title': 'Residensi Seniman Muda Nusantara',
                'summary': 'Program pengembangan karya kolaboratif yang mempertemukan seniman muda dari berbagai daerah.',
                'category': 'Residensi',
                'location': 'Ubud, Bali',
                'mode': CulturalEvent.Mode.OFFLINE,
                'start_at': at(25, 10),
                'end_at': at(28, 17),
                'featured': True,
                'order': 4,
            },
        ]

        for item in events:
            CulturalEvent.objects.update_or_create(
                title=item['title'],
                defaults=item,
            )

        self.stdout.write(self.style.SUCCESS('Data events berhasil disiapkan.'))
