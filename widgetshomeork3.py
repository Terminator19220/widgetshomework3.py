import tkinter as tk
from tkinter import messagebox

def convert_to_cm():
    try:
        inches = float(inches_entry.get())
        centimeters = inches * 2.54
        result_label.config(text=f"{inches} inches = {centimeters:.2f} cm")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Create main window
root = tk.Tk()
root.title("Length Converter App")

# Layout using grid geometry manager
tk.Label(root, text="Enter length in inches:").grid(row=0, column=0, padx=10, pady=10)
inches_entry = tk.Entry(root)
inches_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Button(root, text="Convert to Centimeters", command=convert_to_cm).grid(row=1, column=0, columnspan=2, pady=10)

result_label = tk.Label(root, text="")
result_label.grid(row=2, column=0, columnspan=2)

root.mainloop()
