import tkinter as tk
from tkinter import messagebox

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

# Create main window
root = tk.Tk()
root.title("Calculator App")
root.geometry("300x300")
root.configure(bg="#eeeeee")

# Input fields
tk.Label(root, text="Enter first number:", bg="#eeeeee").pack()
entry1 = tk.Entry(root, width=20)
entry1.pack()

tk.Label(root, text="Enter second number:", bg="#eeeeee").pack()
entry2 = tk.Entry(root, width=20)
entry2.pack()

# Buttons
frame = tk.Frame(root, bg="#eeeeee")
frame.pack(pady=15)

tk.Button(frame, text="+", width=5, command=lambda: calculate("+")).grid(row=0, column=0, padx=5)
tk.Button(frame, text="-", width=5, command=lambda: calculate("-")).grid(row=0, column=1, padx=5)
tk.Button(frame, text="", width=5, command=lambda: calculate("")).grid(row=1, column=0, padx=5)
tk.Button(frame, text="/", width=5, command=lambda: calculate("/")).grid(row=1, column=1, padx=5)

# Result label
result_label = tk.Label(root, text="Result: ", font=("Arial", 14), bg="#eeeeee")
result_label.pack(pady=10)

# Run app
root.mainloop()