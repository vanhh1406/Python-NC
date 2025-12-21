import tkinter as tk
from PIL import Image, ImageTk

# Tạo cửa sổ
window = tk.Tk()
window.title("Chương trình xem ảnh")

# Mở ảnh
image = Image.open("D:\\18a1pync\\Python-NC\\BT_Chuong7\\otto.png")

# Resize ảnh
new_size = (700, 400)
image = image.resize(new_size, Image.Resampling.LANCZOS)

# Chuyển sang dạng Tkinter
img = ImageTk.PhotoImage(image)

# Hiển thị ảnh bằng Label
label = tk.Label(window, image=img)
label.image = img  # giữ tham chiếu để tránh bị mất ảnh
label.pack()

# Chạy chương trình
window.mainloop()