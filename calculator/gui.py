"""Графический интерфейс калькулятора (участник A)."""
import tkinter as tk

from calculator import basic
from calculator import advanced
from calculator import memory, scientific


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.resizable(False, False)

        # Дисплей
        self.display = tk.Entry(root, font=("Arial", 22), justify="right")
        self.display.grid(row=0, column=0, columnspan=5, sticky="nsew", padx=4, pady=4)
        self.display.insert(0, "0")

        self.first = None       # первое число
        self.op = None          # выбранная операция (+, -, ...)
        self.new_input = True   # следующая цифра начнёт новое число

        # Операции с двумя числами: надпись на кнопке -> функция
        self.binary_ops = {
            "+": basic.add,
            "−": basic.subtract,
            "×": basic.multiply,
            "÷": basic.divide,
        }

        self.build_main_buttons()

        # ===== ДОПОЛНИТЕЛЬНЫЕ КНОПКИ =====
        # --- Кнопки участника B ---
        self.binary_ops["mod"] = advanced.mod
        self.binary_ops["xʸ"] = advanced.power
        self.add_button("mod", 5, 0, lambda: self.press_binary("mod"))
        self.add_button("xʸ", 5, 1, lambda: self.press_binary("xʸ"))
        self.add_button("√", 5, 2, lambda: self.press_unary(advanced.sqrt))
        self.add_button("floor", 5, 3, lambda: self.press_unary(advanced.floor))
        self.add_button("ceil", 5, 4, lambda: self.press_unary(advanced.ceil))
        # --- Кнопки участника C ---
        self.memory = memory.Memory()
        self.add_button("sin", 6, 0, lambda: self.press_unary(lambda x: scientific.sin(x, degrees=True)))
        self.add_button("cos", 6, 1, lambda: self.press_unary(lambda x: scientific.cos(x, degrees=True)))
        self.add_button("MC", 7, 0, self.memory.clear)
        self.add_button("MR", 7, 1, lambda: self.set_value(self.memory.recall()))
        self.add_button("M+", 7, 2, lambda: self.memory.add(self.get_value()))
        self.add_button("M−", 7, 3, lambda: self.memory.subtract(self.get_value()))
        self.add_button("MS", 7, 4, lambda: self.memory.store(self.get_value()))

    # ---------- кнопки ----------
    def add_button(self, text, row, col, command):
        btn = tk.Button(self.root, text=text, width=5, height=2,
                        font=("Arial", 14), command=command)
        btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        return btn

    def build_main_buttons(self):
        layout = [
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "−"],
            ["0", ".", "=", "+"],
        ]
        for r, row in enumerate(layout, start=1):
            for c, text in enumerate(row):
                if text in self.binary_ops:
                    cmd = lambda t=text: self.press_binary(t)
                elif text == "=":
                    cmd = self.press_equals
                else:
                    cmd = lambda t=text: self.press_digit(t)
                self.add_button(text, r, c, cmd)
        self.add_button("C", 1, 4, self.clear_all)
        self.add_button("CE", 2, 4, self.clear_entry)
        self.add_button("±", 3, 4, self.toggle_sign)

    # ---------- дисплей ----------
    def get_value(self):
        try:
            return float(self.display.get())
        except ValueError:
            return 0.0

    def set_value(self, value):
        if isinstance(value, float):
            value = round(value, 10)
            if value.is_integer():
                value = int(value)
        self.display.delete(0, tk.END)
        self.display.insert(0, str(value))
        self.new_input = True

    def show_error(self, text="Ошибка"):
        self.display.delete(0, tk.END)
        self.display.insert(0, text)
        self.first = None
        self.op = None
        self.new_input = True

    # ---------- обработчики ----------
    def press_digit(self, d):
        current = "" if self.new_input else self.display.get()
        if d == "." and "." in current:
            return
        if current == "0" and d != ".":
            current = ""
        if current == "" and d == ".":
            current = "0"
        self.display.delete(0, tk.END)
        self.display.insert(0, current + d)
        self.new_input = False

    def press_binary(self, symbol):
        if self.op is not None and not self.new_input:
            self.press_equals()
        self.first = self.get_value()
        self.op = symbol
        self.new_input = True

    def press_equals(self):
        if self.op is None:
            return
        second = self.get_value()
        func = self.binary_ops[self.op]
        try:
            result = func(self.first, second)
        except (ZeroDivisionError, ValueError, OverflowError):
            self.show_error()
            return
        self.first = None
        self.op = None
        self.set_value(result)

    def press_unary(self, func):
        try:
            result = func(self.get_value())
        except (ValueError, OverflowError):
            self.show_error()
            return
        self.set_value(result)

    def clear_all(self):
        self.first = None
        self.op = None
        self.set_value(0)

    def clear_entry(self):
        self.set_value(0)

    def toggle_sign(self):
        self.set_value(-self.get_value())
