"""Базовые операции (участник A)."""


def add(a, b):
    """Сложение."""
    return a + b


def subtract(a, b):
    """Вычитание."""
    return a - b


def multiply(a, b):
    """Умножение."""
    return a * b


def divide(a, b):
    """Деление. При делении на ноль - ошибка ZeroDivisionError."""
    if b == 0:
        raise ZeroDivisionError("Деление на ноль")
    return a / b
