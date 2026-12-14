import unittest
from decimal import Decimal
from fee_schedule import annual_fees, minimum_dues


class FeeScheduleTests(unittest.TestCase):
    def test_actual_headcount_without_minimum(self):
        for n in (1, 20, 30, 34, 35, 36, 50):
            with self.subTest(brothers=n):
                f = annual_fees(n)
                self.assertEqual(f['liability'] + f['undergraduate_dues'] + f['education'],
                                 Decimal(245 * n + 2000))
                self.assertEqual(f['philanthropy'], Decimal('10.34') * n)

    def test_periodic_fees(self):
        f = annual_fees(20, 2, 1)
        self.assertEqual(f['pledge_fees'] + f['pledge_insurance'] + f['initiation'], 340)

    def test_round_up(self):
        self.assertEqual(minimum_dues(Decimal('100'), 3, 2), Decimal('16.67'))

    def test_invalid_counts(self):
        for n in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                annual_fees(n)
        with self.assertRaises(ValueError):
            minimum_dues(Decimal('100'), 0)


if __name__ == '__main__':
    unittest.main()
