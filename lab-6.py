# Хижняк Тарас Володимирович, Курс-3

import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
import numpy as np


# --- варіант 17 ---
def f(x, y):
    return 1 / (2*x - y)


# --- Метод Ейлера ---
def euler(x0, y0, h, xn):
    x_vals = [x0]
    y_vals = [y0]

    x = x0
    y = y0

    while x < xn:
        y = y + h * f(x, y)
        x = x + h
        x_vals.append(x)
        y_vals.append(y)

    return np.array(x_vals), np.array(y_vals)


# --- Метод Рунге–Кутта 4 ---
def runge_kutta(x0, y0, h, xn):
    x_vals = [x0]
    y_vals = [y0]

    x = x0
    y = y0

    while x < xn:
        k1 = f(x, y)
        k2 = f(x + h/2, y + h*k1/2)
        k3 = f(x + h/2, y + h*k2/2)
        k4 = f(x + h, y + h*k3)
        y = y + (h/6)*(k1 + 2*k2 + 2*k3 + k4)
        x = x + h

        x_vals.append(x)
        y_vals.append(y)

    return np.array(x_vals), np.array(y_vals)


# --- Побудова графіку ---
def plot_solution():
    try:
        x0 = float(entry_x0.get())
        y0 = float(entry_y0.get())
        h = float(entry_h.get())
        xn = float(entry_xn.get())
    except:
        return

    xe, ye = euler(x0, y0, h, xn)
    xrk, yrk = runge_kutta(x0, y0, h, xn)

    plt.figure(figsize=(8, 5))
    plt.plot(xe, ye, label="Метод Ейлера", marker="o")
    plt.plot(xrk, yrk, label="Метод Рунге–Кутта 4", marker="x")

    plt.title("Розв’язання ODE: y' = 1/(2x - y)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.legend()
    plt.show()


# --- Графічний інтерфейс ---
root = tk.Tk()
root.title("Розв’язування ODE (варіант 17)")
root.geometry("320x260")

label_title = tk.Label(root, text="y' = 1/(2x - y)", font=("Arial", 14))
label_title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="x₀:").grid(row=0, column=0)
entry_x0 = tk.Entry(frame)
entry_x0.grid(row=0, column=1)
entry_x0.insert(0, "0")

tk.Label(frame, text="y₀:").grid(row=1, column=0)
entry_y0 = tk.Entry(frame)
entry_y0.grid(row=1, column=1)
entry_y0.insert(0, "1")

tk.Label(frame, text="h (крок):").grid(row=2, column=0)
entry_h = tk.Entry(frame)
entry_h.grid(row=2, column=1)
entry_h.insert(0, "0.1")

tk.Label(frame, text="x кінцеве:").grid(row=3, column=0)
entry_xn = tk.Entry(frame)
entry_xn.grid(row=3, column=1)
entry_xn.insert(0, "3")

btn = ttk.Button(root, text="Побудувати графік", command=plot_solution)
btn.pack(pady=15)

root.mainloop()
