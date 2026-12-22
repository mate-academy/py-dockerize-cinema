import time

from django.core.management.base import BaseCommand, CommandError
from django.db import connection, OperationalError


class Command(BaseCommand):
    help = "Wait until the database is available"  # noqa: VNE003

    def handle(self, *args, **options):
        self.stdout.write("Waiting for database...")
        for _ in range(30):
            try:
                connection.ensure_connection()
                break
            except OperationalError:
                self.stdout.write("Database unavailable, trying again...")
                time.sleep(1)
        else:
            raise CommandError("Database is not available")
        self.stdout.write(self.style.SUCCESS("Database ready"))
