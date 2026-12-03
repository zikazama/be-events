import time

from django.core.management.base import BaseCommand, CommandError
from django.db import connections


class Command(BaseCommand):
    help = 'Menunggu database siap sebelum migrasi dijalankan.'

    def handle(self, *args, **options):
        for _ in range(30):
            try:
                connections['default'].ensure_connection()
                self.stdout.write(self.style.SUCCESS('Database siap.'))
                return
            except Exception:
                connections['default'].close()
                time.sleep(1)
        raise CommandError('Database tidak siap setelah 30 detik.')
