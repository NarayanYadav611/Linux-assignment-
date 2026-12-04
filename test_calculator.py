"""Unit tests for the calculator module."""

import unittest

from calculator import add, subtract


class TestCalculator(unittest.TestCase):
    """Test cases for add and subtract functions."""

    def test_add_positive_numbers(self):
        self.assertEqual(add(5, 3), 8)

    def test_add_zero_values(self):
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(5, 0), 5)
        self.assertEqual(add(0, -4), -4)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-5, -3), -8)
        self.assertEqual(add(-5, 3), -2)

    def test_add_decimal_numbers(self):
        self.assertAlmostEqual(add(2.5, 1.5), 4.0)
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)

    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_subtract_zero_values(self):
        self.assertEqual(subtract(0, 0), 0)
        self.assertEqual(subtract(5, 0), 5)
        self.assertEqual(subtract(0, 5), -5)

    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-5, -3), -2)
        self.assertEqual(subtract(-5, 3), -8)

    def test_subtract_decimal_numbers(self):
        self.assertAlmostEqual(subtract(5.5, 2.2), 3.3)
        self.assertAlmostEqual(subtract(0.3, 0.1), 0.2)


if __name__ == "__main__":
    unittest.main()
