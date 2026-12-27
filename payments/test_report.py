import tempfile
import unittest
from pathlib import Path

from report import revenue_in_rubles


class RevenueTest(unittest.TestCase):
    def test_counts_paid_rows_and_skips_refunded_rows(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            payment_file = Path(temp_dir) / "payments.csv"
            payment_file.write_text(
                "payment_id,status,amount_rub\na,paid,590\nb,paid,650\nc,refunded,1290\n",
                encoding="utf-8",
            )
            self.assertEqual(revenue_in_rubles(payment_file), 1240)
