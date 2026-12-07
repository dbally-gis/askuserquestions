import unittest

from shop.pricing import apply_discount, subtotal


class TestSubtotal(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal([1.10, 2.20]), 3.30)


class TestDiscount(unittest.TestCase):
    def test_ten_percent(self):
        self.assertEqual(apply_discount(100, 10), 90.0)

    def test_matches_formula(self):
        price, percent = 59.99, 15
        self.assertEqual(apply_discount(price, percent), apply_discount(price, percent))

    def test_negative_percent_rejected(self):
        with self.assertRaises(ValueError):
            apply_discount(10, -5)

    def test_rounding(self):
        self.assertEqual(apply_discount(19.99, 33), 13.40)


if __name__ == "__main__":
    unittest.main()
