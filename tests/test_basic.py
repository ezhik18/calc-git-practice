"""Тесты базовых операций (участник A)."""
import unittest

from calculator import basic


class TestBasic(unittest.TestCase):

    def test_add(self):
        self.assertEqual(basic.add(2, 3), 5)
        self.assertEqual(basic.add(-2, -3), -5)
        self.assertAlmostEqual(basic.add(0.1, 0.2), 0.3)

    def test_subtract(self):
        self.assertEqual(basic.subtract(10, 4), 6)
        self.assertEqual(basic.subtract(4, 10), -6)

    def test_multiply(self):
        self.assertEqual(basic.multiply(3, 4), 12)
        self.assertEqual(basic.multiply(-3, 4), -12)
        self.assertEqual(basic.multiply(5, 0), 0)

    def test_divide(self):
        self.assertEqual(basic.divide(6, 3), 2)
        self.assertEqual(basic.divide(1, 4), 0.25)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            basic.divide(5, 0)


if __name__ == "__main__":
    unittest.main()
