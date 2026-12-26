import time

from django.db import connections
from django.db.utils import OperationalError
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    """Django command to wait for database availability."""

    def handle(self, *args, **options):
        self.stdout.write("Waiting for database...")

        database_ready = False

        while not database_ready:
            try:
                connections["default"].ensure_connection()
                database_ready = True
            except OperationalError:
                self.stdout.write("Database unavailable, waiting 1 second...")
                time.sleep(1)

        self.stdout.write(self.style.SUCCESS("Database available!"))
