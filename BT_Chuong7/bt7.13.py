import tkinter as tk
from tkinter import messagebox

APP_TITLE = "Hệ thống bài tập nâng cao Python"

def on_exercise_click(chapter: int, exercise: int):
    # Demo đúng yêu cầu cho bài 1.1
    if chapter == 1 and exercise == 1:
        messagebox.showinfo("Lập trình hướng đối tượng", "Giải phương trình bậc 2")
    else:
        messagebox.showinfo("Thông báo", f"Bạn đã chọn bài {chapter}.{exercise}")

def build_menu(root: tk.Tk):
    menubar = tk.Menu(root)

    # Tạo menu Chương 1 -> Chương 7
    for m in range(1, 8):
        chapter_menu = tk.Menu(menubar, tearoff=0)

        # Mỗi chương có 9 bài m.1 -> m.9
        for n in range(1, 10):
            label = f"{m}.{n}"
            chapter_menu.add_command(
                label=label,
                command=lambda mm=m, nn=n: on_exercise_click(mm, nn)
            )

        menubar.add_cascade(label=f"Chương {m}", menu=chapter_menu)

    # Exit
    menubar.add_command(label="Exit", command=root.quit)

    root.config(menu=menubar)

def main():
    root = tk.Tk()
    root.title(APP_TITLE)
    root.geometry("900x500")

    # Chỉ để giống demo (khung trống)
    tk.Label(
        root,
        text="Chọn bài tập từ menu (Chương 1 → Chương 7)",
        font=("Arial", 14)
    ).pack(pady=20)

    build_menu(root)
    root.mainloop()

if __name__ == "__main__":
    main()
