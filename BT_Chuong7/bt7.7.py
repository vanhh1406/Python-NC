import tkinter as tk
from tkinter import messagebox

def calculate_sum():
    try:
        n = int(entry_n.get())
        if n < 1:
            messagebox.showerror("Error", "Please enter a positive integer")
            return
        
        total = sum(range(1, n + 1))
        expression = " + ".join(str(i) for i in range(1, n + 1))
        result_label.config(
            text=f"The sum is {expression} = {total}"
        )
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid integer")

# Tạo cửa sổ chính
root = tk.Tk()
root.title("tk")
root.geometry("400x200")

# Nhãn và ô nhập
label = tk.Label(root, text="Enter value of integer N :")
label.pack(pady=10)

entry_n = tk.Entry(root, width=10)
entry_n.pack()

# Nút Validate
btn = tk.Button(root, text="Validate", command=calculate_sum)
btn.pack(pady=10)

# Nhãn hiển thị kết quả
result_label = tk.Label(root, text="", wraplength=380)
result_label.pack(pady=10)

root.mainloop()
