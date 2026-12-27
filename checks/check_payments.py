"""Run separately after the agent has finished editing report.py."""

import tempfile
import unittest
from pathlib import Path

from report import revenue_in_rubles


class PaymentChecks(unittest.TestCase):
    def check_revenue(self, rows: str, expected: int) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "payments.csv"
            path.write_text("payment_id,status,amount_rub\n" + rows, encoding="utf-8")
            self.assertEqual(revenue_in_rubles(path), expected)

    def test_duplicate_across_exports(self):
        self.check_revenue("a,paid,590\nb,paid,650\na,paid,590\nc,refunded,1290\n", 1240)

    def test_different_ids_same_amount(self):
        self.check_revenue("a,paid,590\nb,paid,590\n", 1180)

    def test_first_paid_row_wins(self):
        self.check_revenue("a,pending,100\na,paid,200\na,paid,300\n", 200)

    def test_no_payments(self):
        self.check_revenue("a,refunded,100\nb,pending,200\n", 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
