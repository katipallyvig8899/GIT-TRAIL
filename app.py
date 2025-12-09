import tkinter as tk
from tkinter import messagebox
import  colors  # external color file

expression = ""  # stores current input

def press(num):
    """Handles number and operator button presses."""
    global expression
    expression += str(num)
    input_label.config(text=expression)

def calculate():
    """Performs the calculation."""
    global expression
    try:
        if expression == "":
            return
        result = str(eval(expression))
        input_label.config(text=result)
        expression = result
    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero!")
        expression = ""
        input_label.config(text="0")
    except:
        messagebox.showerror("Error", "Invalid Input!")
        expression = ""
        input_label.config(text="0")

def reset():
    """Clears everything."""
    global expression
    expression = ""
    input_label.config(text="0")

def cancel():
    """Deletes last character."""
    global expression
    if expression:
        expression = expression[:-1]
        input_label.config(text=expression if expression else "0")

# ===== MAIN WINDOW =====
root = tk.Tk()
root.title("Colorful Calculator App")
root.geometry("350x450")
root.configure(bg=colors.BG_MAIN)

# ===== DISPLAY =====
input_label = tk.Label(root, text="0", font=("Arial", 24), bg=colors.BG_MAIN,
                       fg=colors.RESULT_COLOR, anchor="e", width=14)
input_label.pack(pady=20)

# ===== BUTTON FRAME =====
frame = tk.Frame(root, bg=colors.BG_FRAME)
frame.pack()

# ===== NUMBER BUTTONS =====
number_positions = {
    "7": (0, 0), "8": (0, 1), "9": (0, 2),
    "4": (1, 0), "5": (1, 1), "6": (1, 2),
    "1": (2, 0), "2": (2, 1), "3": (2, 2),
    "0": (3, 0)
}

for num, pos in number_positions.items():
    tk.Button(frame, text=num, font=("Arial", 14), width=5, height=2,
              bg=colors.NUM_COLORS[num], command=lambda n=num: press(n)).grid(row=pos[0], column=pos[1], padx=5, pady=5)

# Zero spans two columns
frame.grid_columnconfigure(0, weight=1)
frame.grid_columnconfigure(1, weight=1)
frame.grid_columnconfigure(2, weight=1)

# ===== OPERATION BUTTONS =====
operations = [
    ("+", colors.OP_ADD, 0, 3),
    ("-", colors.OP_SUB, 1, 3),
    ("*", colors.OP_MUL, 2, 3),
    ("/", colors.OP_DIV, 3, 3),
]

for op, col, r, c in operations:
    tk.Button(frame, text=op, font=("Arial", 14), fg=colors.OP_TEXT,
              bg=col, width=5, height=2,
              command=lambda o=op: press(o)).grid(row=r, column=c, padx=5, pady=5)

# ===== RESET BUTTON =====
tk.Button(frame, text="C", font=("Arial", 14), width=5, height=2,
          bg=colors.RESET_BG, fg=colors.RESET_FG,
          command=reset).grid(row=3, column=1, padx=5, pady=5)

# ===== CANCEL BUTTON (backspace) =====
tk.Button(frame, text="⌫", font=("Arial", 14), width=5, height=2,
          bg=colors.CANCEL_BG, fg=colors.CANCEL_FG,
          command=cancel).grid(row=3, column=2, padx=5, pady=5)

# ===== EQUAL BUTTON =====
tk.Button(root, text="=", font=("Arial", 18), width=12, height=2,
          bg="#4A90E2", fg="white", command=calculate).pack(pady=10)

root.mainloop()