import unittest

from uptime import online_minutes


class UptimeTest(unittest.TestCase):
    def test_disjoint(self):
        self.assertEqual(online_minutes([(0, 10), (15, 20)]), 15)
