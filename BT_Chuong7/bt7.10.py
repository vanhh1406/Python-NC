import tkinter as tk
from tkinter import simpledialog, messagebox

root = tk.Tk()
root.withdraw()

# Hộp thoại nhập tên
name = simpledialog.askstring("Input", "Nhập tên của bạn:")
if name is None:
    exit()

# Hộp thoại nhập tuổi
try:
    age = int(simpledialog.askstring("Input", "Nhập tuổi của bạn:"))
except (TypeError, ValueError):
    messagebox.showerror("Error", "Invalid age")
    exit()

# Xử lý và hiển thị kết quả
if age >= 18:
    message = f"Xin chào {name}\nBạn đã trưởng thành!"
else:
    message = f"Xin chào {name}\nBạn còn nhỏ tuổi!"

messagebox.showinfo("Result", message)
