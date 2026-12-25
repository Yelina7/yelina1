import tkinter as tk

root = tk.Tk()
root.title("三种布局方式")
root.geometry("400x300")

# 顶部按钮区域，先固定在窗口最上方
frame_btn = tk.Frame(root)
frame_btn.pack(side="top", fill="x")

btn_pack = tk.Button(frame_btn, text="pack", command=lambda: use_pack())
btn_grid = tk.Button(frame_btn, text="grid", command=lambda: use_grid())
btn_place = tk.Button(frame_btn, text="place", command=lambda: use_place())

btn_pack.pack(side="left", padx=20, pady=10)
btn_grid.pack(side="left", padx=20, pady=10)
btn_place.pack(side="left", padx=20, pady=10)

# 内容区域容器，用来放布局组件
content_frame = tk.Frame(root)
content_frame.pack(fill="both", expand=True)

def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()

def use_pack():
    clear_content()
    label = tk.Label(content_frame, text="pack 布局：从上到下排列")
    entry = tk.Entry(content_frame, width=20)
    button = tk.Button(content_frame, text="按钮")

    label.pack(pady=10)
    entry.pack(pady=5)
    button.pack(pady=10)

def use_grid():
    clear_content()
    label = tk.Label(content_frame, text="grid 布局：行列网格排列")
    entry = tk.Entry(content_frame, width=20)
    button = tk.Button(content_frame, text="按钮")

    label.grid(row=0, column=0, padx=10, pady=10)
    entry.grid(row=0, column=1, padx=10, pady=10)
    button.grid(row=1, column=0, columnspan=2, pady=10)

def use_place():
    clear_content()
    label = tk.Label(content_frame, text="place 布局：坐标定位")
    entry = tk.Entry(content_frame, width=20)
    button = tk.Button(content_frame, text="按钮")

    label.place(x=30, y=50)
    entry.place(x=160, y=50)
    button.place(x=160, y=100)

# 默认显示 pack
use_pack()

root.mainloop()
