"""Тесты тригонометрии (участник C)."""
import math
import unittest

from calculator import scientific


class TestScientific(unittest.TestCase):

    def test_sin_radians(self):
        self.assertAlmostEqual(scientific.sin(0), 0)
        self.assertAlmostEqual(scientific.sin(math.pi / 2), 1)

    def test_sin_degrees(self):
        self.assertAlmostEqual(scientific.sin(30, degrees=True), 0.5)
        self.assertAlmostEqual(scientific.sin(180, degrees=True), 0)

    def test_cos_radians(self):
        self.assertAlmostEqual(scientific.cos(0), 1)
        self.assertAlmostEqual(scientific.cos(math.pi), -1)

    def test_cos_degrees(self):
        self.assertAlmostEqual(scientific.cos(60, degrees=True), 0.5)
        self.assertAlmostEqual(scientific.cos(90, degrees=True), 0)


if __name__ == "__main__":
    unittest.main()
