import tkinter as tk
from tkinter import messagebox

def show_divisors():
    try:
        n = int(entry_n.get())
        if n <= 0:
            messagebox.showerror("Error", "Please enter a positive integer")
            return
        
        divisors = [str(i) for i in range(1, n + 1) if n % i == 0]
        result_label.config(
            text="The divisors of N :  " + "  ".join(divisors)
        )
    except ValueError:
        messagebox.showerror("Error", "Invalid integer")

root = tk.Tk()
root.title("tk")
root.geometry("400x200")

label = tk.Label(root, text="Enter value of N")
label.pack(pady=10)

entry_n = tk.Entry(root, width=10)
entry_n.pack()

btn = tk.Button(root, text="Validate", command=show_divisors)
btn.pack(pady=10)

result_label = tk.Label(root, text="", wraplength=380)
result_label.pack(pady=10)

root.mainloop()
