import os
import tkinter as tk
from tkinter import messagebox

# ====== Bảng Can - Chi ======
CAN = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
CHI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]

# Map chi -> tên file ảnh (trong thư mục zodiac)
CHI_TO_FILE = {
    "Tý": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\ty.png",
    "Sửu": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\suu.png",
    "Dần": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\dan.png",
    "Mão": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\mao.png",
    "Thìn": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\thin.png",
    "Tỵ": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\tyj.png",
    "Ngọ": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\ngo.png",
    "Mùi": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\mui.png",
    "Thân": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\than.png",
    "Dậu": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\dau.png",
    "Tuất": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\tuat.png",
    "Hợi": "D:\\18a1pync\\Python-NC\\BT_Chuong7\\hoi.png",
}

# ====== Tính Can Chi từ năm dương lịch ======
def can_chi_from_year(year: int) -> str:
    can_idx = (year + 6) % 10   # 2024 -> Giáp (đúng)
    chi_idx = (year + 8) % 12   # 2024 -> Thìn (đúng)
    return f"{CAN[can_idx]} {CHI[chi_idx]}"

def chi_from_year(year: int) -> str:
    chi_idx = (year + 8) % 12
    return CHI[chi_idx]

# ====== GUI ======
root = tk.Tk()
root.title("Chuyển đổi năm Dương lịch -> Âm lịch (Can Chi)")
root.geometry("520x550")

title = tk.Label(root, text="Nhập năm Dương lịch", font=("Arial", 14, "bold"))
title.pack(pady=10)

frame_in = tk.Frame(root)
frame_in.pack(pady=5)

tk.Label(frame_in, text="Năm:", font=("Arial", 12)).grid(row=0, column=0, padx=8)
entry_year = tk.Entry(frame_in, width=15, font=("Arial", 12))
entry_year.grid(row=0, column=1, padx=8)

result_label = tk.Label(root, text="", font=("Arial", 13))
result_label.pack(pady=10)

img_label = tk.Label(root)  # nơi hiển thị ảnh con giáp
img_label.pack(pady=10)

# Giữ tham chiếu ảnh để không bị garbage-collected
current_img = None

def convert():
    global current_img

    y_text = entry_year.get().strip()
    if not y_text:
        messagebox.showerror("Lỗi", "Bạn chưa nhập năm.")
        return

    try:
        year = int(y_text)
        if year <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Lỗi", "Vui lòng nhập một số nguyên dương (ví dụ: 2024).")
        return

    # Tính can chi
    canchi = can_chi_from_year(year)
    chi = chi_from_year(year)

    # Thông báo kết quả
    messagebox.showinfo("Kết quả", f"Năm {year} âm lịch là: {canchi}")

    # Hiển thị text + ảnh
    result_label.config(text=f"Năm âm lịch: {canchi}  (Con giáp: {chi})")

    # Load ảnh con giáp
    img_path = os.path.join("zodiac", CHI_TO_FILE[chi])
    if not os.path.exists(img_path):
        img_label.config(image="", text=f"Không tìm thấy ảnh: {img_path}")
        current_img = None
        return

    try:
        # Tkinter PhotoImage hỗ trợ PNG/GIF (tùy hệ)
        current_img = tk.PhotoImage(file=img_path)
        img_label.config(image=current_img, text="")
    except Exception:
        img_label.config(image="", text="Không load được ảnh. Hãy dùng PNG/GIF phù hợp Tkinter.")
        current_img = None

btn = tk.Button(root, text="Chuyển đổi", font=("Arial", 12, "bold"), command=convert)
btn.pack(pady=5)

hint = tk.Label(
    root,
    text="Gợi ý: đặt ảnh trong thư mục zodiac/ và đặt tên file đúng (ty.png, suu.png, ...).",
    font=("Arial", 9),
    fg="gray"
)
hint.pack(side="bottom", pady=8)

root.mainloop()
