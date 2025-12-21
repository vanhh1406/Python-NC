import tkinter as tk
from tkinter import messagebox

def calculate_fare():
    try:
        km = float(entry_km.get())
        wait = int(entry_wait.get())
        car_type = car_var.get()

        if km <= 0 or wait < 0:
            raise ValueError

        # Giá mở cửa
        total = 12000

        # Tính tiền km
        if car_type == "4 chỗ":
            if km > 0.8:
                if km <= 30:
                    total += (km - 0.8) * 15300
                else:
                    total += (30 - 0.8) * 15300
                    total += (km - 30) * 12100
        else:  # 7 chỗ
            if km > 0.8:
                if km <= 30:
                    total += (km - 0.8) * 16100
                else:
                    total += (30 - 0.8) * 16100
                    total += (km - 30) * 13800

        # Tính tiền chờ
        if wait > 5:
            total += (wait - 5) * 750

        messagebox.showinfo(
            "Kết quả",
            f"Tổng tiền taxi là: {int(total):,} đồng"
        )

    except ValueError:
        messagebox.showerror("Lỗi", "Vui lòng nhập dữ liệu hợp lệ")

# ===== GUI =====
root = tk.Tk()
root.title("Tính cước taxi")
root.geometry("350x300")

tk.Label(root, text="TÍNH CƯỚC TAXI", font=("Arial", 14, "bold")).pack(pady=10)

car_var = tk.StringVar(value="4 chỗ")
tk.Radiobutton(root, text="Xe 4 chỗ", variable=car_var, value="4 chỗ").pack()
tk.Radiobutton(root, text="Xe 7 chỗ", variable=car_var, value="7 chỗ").pack()

tk.Label(root, text="Số km đã đi:").pack(pady=5)
entry_km = tk.Entry(root)
entry_km.pack()

tk.Label(root, text="Thời gian chờ (phút):").pack(pady=5)
entry_wait = tk.Entry(root)
entry_wait.pack()

tk.Button(root, text="Tính tiền", command=calculate_fare).pack(pady=15)

root.mainloop()
