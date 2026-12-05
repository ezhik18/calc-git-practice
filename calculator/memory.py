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
