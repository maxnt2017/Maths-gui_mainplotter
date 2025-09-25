import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Створення головного вікна
root = tk.Tk()
root.title("Побудова математичних графіків")
root.geometry("800x600")

# Створення рамки для введення даних
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

# Поле для введення функції
function_label = tk.Label(input_frame, text="Введіть функцію (використовуйте 'x'): f(x) =")
function_label.pack(side=tk.LEFT, padx=5)
function_entry = tk.Entry(input_frame, width=30)
function_entry.pack(side=tk.LEFT)

# Поля для введення діапазону x
x_min_label = tk.Label(input_frame, text="x min:")
x_min_label.pack(side=tk.LEFT, padx=5)
x_min_entry = tk.Entry(input_frame, width=5)
x_min_entry.insert(0, "-10")  # Значення за замовчуванням
x_min_entry.pack(side=tk.LEFT)

x_max_label = tk.Label(input_frame, text="x max:")
x_max_label.pack(side=tk.LEFT, padx=5)
x_max_entry = tk.Entry(input_frame, width=5)
x_max_entry.insert(0, "10")  # Значення за замовчуванням
x_max_entry.pack(side=tk.LEFT)

# Створення фігури та області для графіка Matplotlib
fig, ax = plt.subplots()
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

def plot_graph():
    """
    Функція для побудови графіка на основі введених даних.
    """
    function_str = function_entry.get()
    try:
        x_min = float(x_min_entry.get())
        x_max = float(x_max_entry.get())
        
        if x_min >= x_max:
            messagebox.showerror("Помилка", "Мінімальне значення x має бути меншим за максимальне.")
            return

        x = np.linspace(x_min, x_max, 400)
        
        # Заміна для безпечного обчислення
        safe_dict = {
            'x': x,
            'np': np,
            'sin': np.sin,
            'cos': np.cos,
            'tan': np.tan,
            'log': np.log,
            'log10': np.log10,
            'exp': np.exp,
            'sqrt': np.sqrt,
            'pi': np.pi
        }
        
        y = eval(function_str, {"__builtins__": None}, safe_dict)
        
        ax.clear()
        ax.plot(x, y)
        ax.set_xlabel("x")
        ax.set_ylabel("f(x)")
        ax.set_title(f"Графік функції: f(x) = {function_str}")
        ax.grid(True)
        canvas.draw()
        
    except (SyntaxError, NameError):
        messagebox.showerror("Помилка", "Некоректна функція. Використовуйте 'x' як змінну та стандартні математичні оператори.")
    except ValueError:
        messagebox.showerror("Помилка", "Будь ласка, введіть числові значення для діапазону x.")
    except Exception as e:
        messagebox.showerror("Помилка", f"Виникла помилка: {e}")

def clear_graph():
    """
    Функція для очищення графіка.
    """
    ax.clear()
    ax.grid(True)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Графік функції")
    canvas.draw()
    function_entry.delete(0, tk.END)

# Створення кнопок
button_frame = tk.Frame(root)
button_frame.pack(pady=5)

plot_button = tk.Button(button_frame, text="Побудувати графік", command=plot_graph)
plot_button.pack(side=tk.LEFT, padx=10)

clear_button = tk.Button(button_frame, text="Очистити", command=clear_graph)
clear_button.pack(side=tk.LEFT, padx=10)

# Запуск головного циклу програми
root.mainloop()