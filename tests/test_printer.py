import subprocess
import unittest
from unittest.mock import patch

from printer import send_to_printer


class SendToPrinterTests(unittest.TestCase):
    @patch("printer.subprocess.run")
    def test_sends_raw_zpl_to_selected_printer(self, run) -> None:
        run.return_value = subprocess.CompletedProcess(
            args=["lp"], returncode=0, stdout=b"request id is Zebra-1\n", stderr=b""
        )

        result = send_to_printer("^XA^XZ", "Zebra")

        run.assert_called_once_with(
            ["lp", "-d", "Zebra", "-o", "raw"],
            input=b"^XA^XZ",
            capture_output=True,
            check=True,
        )
        self.assertEqual(result, "request id is Zebra-1")

    @patch("printer.subprocess.run")
    def test_reports_cups_errors(self, run) -> None:
        run.side_effect = subprocess.CalledProcessError(
            1, ["lp"], stderr=b"printer unavailable"
        )

        with self.assertRaisesRegex(RuntimeError, "printer unavailable"):
            send_to_printer("^XA^XZ", "Zebra")


if __name__ == "__main__":
    unittest.main()
