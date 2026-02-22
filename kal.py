import tkinter as tk
from tkinter import messagebox


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("400x500")
        self.root.resizable(False, False)

        # Переменная для отображения
        self.display_var = tk.StringVar(value="0")

        # Экран дисплея
        display = tk.Entry(
            root,
            textvar=self.display_var,
            font=("Arial", 24),
            justify="right",
            bd=2,
            relief="solid",
        )
        display.pack(fill="both", padx=10, pady=10, ipady=10)

        # Фрейм для кнопок
        button_frame = tk.Frame(root)
        button_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Макет кнопок
        buttons = [
            ("7", 0, 0),
            ("8", 0, 1),
            ("9", 0, 2),
            ("/", 0, 3),
            ("4", 1, 0),
            ("5", 1, 1),
            ("6", 1, 2),
            ("*", 1, 3),
            ("1", 2, 0),
            ("2", 2, 1),
            ("3", 2, 2),
            ("-", 2, 3),
            ("0", 3, 0),
            (".", 3, 1),
            ("=", 3, 2),
            ("+", 3, 3),
            ("C", 4, 0),
            ("Del", 4, 1),
            ("√", 4, 2),
            ("%", 4, 3),
        ]

        for text, row, col in buttons:
            self.create_button(button_frame, text, row, col)

    def create_button(self, parent, text, row, col):
        btn = tk.Button(
            parent,
            text=text,
            font=("Arial", 18),
            command=lambda: self.on_button_click(text),
        )
        btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)

    def on_button_click(self, char):
        current = self.display_var.get()

        if char == "C":
            self.display_var.set("0")
        elif char == "Del":
            self.display_var.set(current[:-1] if len(current) > 1 else "0")
        elif char == "=":
            try:
                result = eval(current)
                self.display_var.set(str(result))
            except:
                messagebox.showerror("Ошибка", "Некорректное выражение!")
                self.display_var.set("0")
        elif char == "√":
            try:
                result = float(current) ** 0.5
                self.display_var.set(str(result))
            except:
                messagebox.showerror(
                    "Ошибка", "Невозможно вычислить квадратный корень!"
                )
        else:
            if current == "0":
                self.display_var.set(char)
            else:
                self.display_var.set(current + char)


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
