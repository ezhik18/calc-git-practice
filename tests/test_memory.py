"""Тесты памяти калькулятора (участник C)."""
import unittest

from calculator.memory import Memory


class TestMemory(unittest.TestCase):

    def setUp(self):
        # выполняется перед КАЖДЫМ тестом - создаёт новую пустую память
        self.mem = Memory()

    def test_initial_value_is_zero(self):
        self.assertEqual(self.mem.recall(), 0)

    def test_store_and_recall(self):
        self.mem.store(42)
        self.assertEqual(self.mem.recall(), 42)

    def test_add(self):
        self.mem.add(5)
        self.mem.add(3)
        self.assertEqual(self.mem.recall(), 8)

    def test_subtract(self):
        self.mem.store(10)
        self.mem.subtract(4)
        self.assertEqual(self.mem.recall(), 6)

    def test_clear(self):
        self.mem.store(99)
        self.mem.clear()
        self.assertEqual(self.mem.recall(), 0)


if __name__ == "__main__":
    unittest.main()
