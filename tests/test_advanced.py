"""Тесты дополнительных операций (участник B)."""
import unittest

from calculator import advanced


class TestAdvanced(unittest.TestCase):

    def test_mod(self):
        self.assertEqual(advanced.mod(7, 3), 1)
        self.assertEqual(advanced.mod(6, 3), 0)
        with self.assertRaises(ZeroDivisionError):
            advanced.mod(5, 0)

    def test_power(self):
        self.assertEqual(advanced.power(2, 3), 8)
        self.assertEqual(advanced.power(2, -1), 0.5)
        self.assertEqual(advanced.power(4, 0.5), 2)
        self.assertEqual(advanced.power(5, 0), 1)

    def test_sqrt(self):
        self.assertEqual(advanced.sqrt(9), 3)
        self.assertEqual(advanced.sqrt(0), 0)
        self.assertAlmostEqual(advanced.sqrt(2), 1.41421356, places=6)

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError):
            advanced.sqrt(-1)

    def test_floor(self):
        self.assertEqual(advanced.floor(2.7), 2)
        self.assertEqual(advanced.floor(-2.1), -3)
        self.assertEqual(advanced.floor(5), 5)

    def test_ceil(self):
        self.assertEqual(advanced.ceil(2.1), 3)
        self.assertEqual(advanced.ceil(-2.7), -2)
        self.assertEqual(advanced.ceil(5), 5)


if __name__ == "__main__":
    unittest.main()
