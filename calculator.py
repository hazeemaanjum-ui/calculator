import tkinter as tk
from math import pi

# -------------------------------
# Calculator Class
# -------------------------------
class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.configure(bg="#f0f8ff")  # light background

        # Header
        header = tk.Label(root, text="Product developed by: Anjum",
                          font=("Arial", 14, "bold"), bg="#4682b4", fg="white", pady=8)
        header.pack(fill=tk.X)

        # Entry field for calculations
        self.entry = tk.Entry(root, width=28, font=("Arial", 18), borderwidth=4, relief="ridge", justify="right")
        self.entry.pack(pady=10, padx=10)

        # History box
        history_label = tk.Label(root, text="History", font=("Arial", 12, "bold"), bg="#f0f8ff")
        history_label.pack()
        self.history = tk.Text(root, height=7, width=40, font=("Arial", 10), state="disabled", bg="#e6f2ff")
        self.history.pack(pady=5)

        # Buttons frame
        btn_frame = tk.Frame(root, bg="#f0f8ff")
        btn_frame.pack()

        # Button layout
        buttons = [
            ("7", 0, 0, "#ffffff"), ("8", 0, 1, "#ffffff"), ("9", 0, 2, "#ffffff"), ("/", 0, 3, "#ffcccb"),
            ("4", 1, 0, "#ffffff"), ("5", 1, 1, "#ffffff"), ("6", 1, 2, "#ffffff"), ("*", 1, 3, "#ffcccb"),
            ("1", 2, 0, "#ffffff"), ("2", 2, 1, "#ffffff"), ("3", 2, 2, "#ffffff"), ("-", 2, 3, "#ffcccb"),
            ("0", 3, 0, "#ffffff"), (".", 3, 1, "#ffffff"), ("%", 3, 2, "#ffcccb"), ("+", 3, 3, "#ffcccb"),
            ("π", 4, 0, "#c2f0c2"), ("C", 4, 1, "#ff9999"), ("=", 4, 2, "#90ee90"), ("Clear History", 4, 3, "#d1c4e9")
        ]

        for (text, row, col, color) in buttons:
            action = lambda x=text: self.click(x)
            tk.Button(btn_frame, text=text, width=8, height=2,
                      font=("Arial", 12, "bold"), bg=color, relief="raised",
                      command=action).grid(row=row, column=col, padx=5, pady=5)

    def click(self, key):
        if key == "=":
            try:
                expr = self.entry.get()
                result = str(eval(expr))
                self.update_history(expr + " = " + result)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, result)
            except Exception:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")
        elif key == "C":
            self.entry.delete(0, tk.END)
        elif key == "Clear History":
            self.history.config(state="normal")
            self.history.delete("1.0", tk.END)
            self.history.config(state="disabled")
        elif key == "π":
            self.entry.insert(tk.END, str(pi))
        else:
            self.entry.insert(tk.END, key)

    def update_history(self, text):
        self.history.config(state="normal")
        self.history.insert(tk.END, text + "\n")
        self.history.config(state="disabled")

# -------------------------------
# Run App
# -------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
