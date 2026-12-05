"""Дополнительные операции (участник B)."""
import math


def mod(a, b):
    """Остаток от деления."""
    if b == 0:
        raise ZeroDivisionError("Деление на ноль")
    return a % b


def power(a, b):
    """Возведение a в степень b."""
    return math.pow(a, b)


def sqrt(a):
    """Квадратный корень. Для отрицательных чисел - ошибка ValueError."""
    if a < 0:
        raise ValueError("Корень из отрицательного числа")
    return math.sqrt(a)


def floor(a):
    """Округление в меньшую сторону."""
    return math.floor(a)


def ceil(a):
    """Округление в большую сторону."""
    return math.ceil(a)
