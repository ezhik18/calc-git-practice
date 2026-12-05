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
