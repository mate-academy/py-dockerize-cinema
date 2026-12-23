from io import StringIO
from unittest.mock import patch

from django.core.management import call_command
from django.db.utils import OperationalError
from django.test import SimpleTestCase

COMMAND_MODULE = "cinema.management.commands.wait_for_db"


@patch(f"{COMMAND_MODULE}.time.sleep")
@patch(f"{COMMAND_MODULE}.connection")
class WaitForDbTests(SimpleTestCase):
    def test_finishes_when_database_is_ready(self, connection, sleep) -> None:
        output = StringIO()

        call_command("wait_for_db", stdout=output)

        connection.ensure_connection.assert_called_once()
        sleep.assert_not_called()
        self.assertIn("Database available!", output.getvalue())

    def test_waits_until_database_is_ready(self, connection, sleep) -> None:
        connection.ensure_connection.side_effect = [
            OperationalError,
            OperationalError,
            OperationalError,
            None,
        ]
        output = StringIO()

        call_command("wait_for_db", stdout=output)

        self.assertEqual(connection.ensure_connection.call_count, 4)
        self.assertEqual(sleep.call_count, 3)
        sleep.assert_called_with(1)
        self.assertEqual(
            output.getvalue().count("Database unavailable"), 3
        )
