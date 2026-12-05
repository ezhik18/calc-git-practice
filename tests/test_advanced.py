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


if __name__ == "__main__":
    unittest.main()
