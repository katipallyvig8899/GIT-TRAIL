import tkinter as tk
from tkinter import messagebox
import colors  # Importing the external color file

def calculate(operation):
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero!")
                return
            result = num1 / num2

        result_label.config(text="Result: " + str(result))

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

root = tk.Tk()
root.title("Calculator App")
root.geometry("300x320")
root.configure(bg=colors.BG_MAIN)

# Title
tk.Label(root, text="Calculator", bg=colors.BG_MAIN, fg=colors.TEXT_COLOR, font=("Arial", 16)).pack(pady=10)

tk.Label(root, text="Enter first number:", bg=colors.BG_MAIN).pack()
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Enter second number:", bg=colors.BG_MAIN).pack()
entry2 = tk.Entry(root)
entry2.pack()

frame = tk.Frame(root, bg=colors.BG_FRAME)
frame.pack(pady=15)

tk.Button(frame, text="+", width=5, bg=colors.BTN_BG, fg=colors.BTN_FG,
          command=lambda: calculate("+")).grid(row=0, column=0, padx=5)

tk.Button(frame, text="-", width=5, bg=colors.BTN_BG2, fg=colors.BTN_FG,
          command=lambda: calculate("-")).grid(row=0, column=1, padx=5)

tk.Button(frame, text="*", width=5, bg=colors.BTN_BG3, fg=colors.BTN_FG,
          command=lambda: calculate("*")).grid(row=1, column=0, padx=5)

tk.Button(frame, text="/", width=5, bg=colors.BTN_BG4, fg=colors.BTN_FG,
          command=lambda: calculate("/")).grid(row=1, column=1, padx=5)

result_label = tk.Label(root, text="Result: ", font=("Arial", 14),
                        bg=colors.BG_MAIN, fg=colors.RESULT_COLOR)
result_label.pack(pady=10)

root.mainloop()