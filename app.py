import tkinter as tk
from tkinter import messagebox

from utils import add, subtract, multiply, divide, modulus, power


def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        operation = operation_var.get()

        if operation == "Addition":
            result = add(num1, num2)

        elif operation == "Subtraction":
            result = subtract(num1, num2)

        elif operation == "Multiplication":
            result = multiply(num1, num2)

        elif operation == "Division":
            result = divide(num1, num2)

        elif operation == "Modulus":
            result = modulus(num1, num2)

        elif operation == "Power":
            result = power(num1, num2)

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter numeric values"
        )


# Main window
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("350x400")


# Heading
title = tk.Label(
    window,
    text="Simple Calculator",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)


# Input fields

entry1 = tk.Entry(
    window,
    font=("Arial", 14)
)
entry1.pack(pady=5)


entry2 = tk.Entry(
    window,
    font=("Arial", 14)
)
entry2.pack(pady=5)


# Operation selection

operation_var = tk.StringVar()

operation_var.set("Addition")


operations = [
    "Addition",
    "Subtraction",
    "Multiplication",
    "Division",
    "Modulus",
    "Power"
]


dropdown = tk.OptionMenu(
    window,
    operation_var,
    *operations
)

dropdown.pack(pady=10)


# Calculate button

calculate_button = tk.Button(
    window,
    text="Calculate",
    command=calculate,
    font=("Arial", 12)
)

calculate_button.pack(pady=10)


# Result

result_label = tk.Label(
    window,
    text="Result:",
    font=("Arial", 14)
)

result_label.pack(pady=20)


window.mainloop()