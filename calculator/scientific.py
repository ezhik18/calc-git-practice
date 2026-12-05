"""Тригонометрия (участник C)."""
import math


def sin(x, degrees=False):
    """Синус. Если degrees=True, x задан в градусах."""
    if degrees:
        x = math.radians(x)
    return math.sin(x)


def cos(x, degrees=False):
    """Косинус. Если degrees=True, x задан в градусах."""
    if degrees:
        x = math.radians(x)
    return math.cos(x)
