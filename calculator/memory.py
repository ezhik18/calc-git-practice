"""Память калькулятора (участник C)."""


class Memory:
    def __init__(self):
        self.value = 0.0

    def store(self, x):
        """MS - записать число в память."""
        self.value = x

    def recall(self):
        """MR - вернуть значение из памяти."""
        return self.value

    def add(self, x):
        """M+ - прибавить число к памяти."""
        self.value += x

    def subtract(self, x):
        """M- - вычесть число из памяти."""
        self.value -= x

    def clear(self):
        """MC - очистить память."""
        self.value = 0.0
