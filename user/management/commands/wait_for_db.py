"""Wait until the PostgreSQL database is ready to accept connections."""

import time
from typing import Any

from django.core.management.base import BaseCommand
from django.db import connections
from django.db.utils import OperationalError


RETRY_DELAY_SECONDS = 1


class Command(BaseCommand):
    """Provide the ``wait_for_db`` management command."""

    def handle(self, *args: Any, **options: Any) -> None:
        """Poll the default database until a connection can be opened."""
        self.stdout.write("Waiting for database...")

        while True:
            try:
                with connections["default"].cursor():
                    break
            except OperationalError:
                self.stdout.write("Database unavailable; retrying...")
                time.sleep(RETRY_DELAY_SECONDS)

        self.stdout.write(self.style.SUCCESS("Database is available."))
