import unittest

from uptime import online_minutes


class SessionChecks(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(online_minutes([(0, 20), (10, 30)]), 30)

    def test_nested_and_unsorted(self):
        data = [(42, 45), (2, 8), (1, 20), (4, 6), (18, 30)]
        self.assertEqual(online_minutes(data), 32)

    def test_empty_and_zero(self):
        self.assertEqual(online_minutes([]), 0)
        self.assertEqual(online_minutes([(3, 3)]), 0)

    def test_touching_preserves_input(self):
        data = [(5, 8), (2, 5), (8, 13)]
        self.assertEqual(online_minutes(data), 11)
        self.assertEqual(data, [(5, 8), (2, 5), (8, 13)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
