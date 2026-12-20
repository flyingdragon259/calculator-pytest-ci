"""Двухоперандный калькулятор для лабораторной работы № 1."""

import re
import tkinter as tk
from decimal import Decimal, localcontext
from operator import add, mul, sub, truediv
from tkinter import ttk


OPERATIONS = {"+": add, "−": sub, "×": mul, "÷": truediv}


def parse_number(text):
    text = text.strip().replace(",", ".")
    if len(text) > 24 or not re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]+)?", text):
        raise ValueError("Введите два числа (до 24 символов каждое).")
    return Decimal(text)


def calculate(left, symbol, right):
    if symbol == "÷" and right == 0:
        raise ZeroDivisionError("На ноль делить нельзя.")
    with localcontext(prec=28):
        return OPERATIONS[symbol](left, right)


def format_number(number):
    if number == 0:
        return "0"
    text = format(number, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text.replace(".", ",")


def build_window(root):
    root.title("Калькулятор")
    root.resizable(False, False)

    panel = ttk.Frame(root, padding=20)
    panel.grid()
    left = tk.StringVar(master=root)
    right = tk.StringVar(master=root)
    operation = tk.StringVar(master=root, value="+")
    result = tk.StringVar(master=root, value="Результат: —")

    def show_result():
        try:
            value = calculate(parse_number(left.get()), operation.get(),
                              parse_number(right.get()))
        except (ValueError, ZeroDivisionError) as error:
            result.set(str(error))
        else:
            result.set(f"Результат: {format_number(value)}")

    def clear():
        left.set("")
        right.set("")
        operation.set("+")
        result.set("Результат: —")
        first_entry.focus_set()

    ttk.Label(panel, text="Первое число").grid(row=0, column=0, sticky="w")
    ttk.Label(panel, text="Операция").grid(row=0, column=1)
    ttk.Label(panel, text="Второе число").grid(row=0, column=2, sticky="w")
    first_entry = ttk.Entry(panel, textvariable=left, width=19)
    first_entry.grid(row=1, column=0)
    ttk.Combobox(panel, textvariable=operation, values=tuple(OPERATIONS),
                 state="readonly", width=8).grid(row=1, column=1, padx=8)
    ttk.Entry(panel, textvariable=right, width=19).grid(row=1, column=2)

    ttk.Label(panel, textvariable=result, wraplength=310).grid(
        row=2, column=0, columnspan=3, sticky="w", pady=14
    )
    ttk.Button(panel, text="Очистить", command=clear).grid(row=3, column=0)
    ttk.Button(panel, text="Вычислить", command=show_result).grid(
        row=3, column=2
    )
    first_entry.focus_set()


if __name__ == "__main__":
    window = tk.Tk()
    build_window(window)
    window.mainloop()
