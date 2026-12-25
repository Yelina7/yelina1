import tkinter as tk
from datetime import datetime

def callback():
    # 打印回调执行时间
    now = datetime.now().strftime("%H:%M:%S")
    content = entry.get()
    print(f"[{now}] 回调函数被执行，输入内容：{content}")
    result_label.config(text=f"已执行，内容：{content}")

root = tk.Tk()
root.title("回调执行记录")
root.geometry("360x200")

tk.Label(root, text="输入内容：").pack(pady=10)
entry = tk.Entry(root, width=20)
entry.pack(pady=5)

btn = tk.Button(root, text="点击触发回调", command=callback)
btn.pack(pady=5)

result_label = tk.Label(root, text="等待点击")
result_label.pack(pady=10)

root.mainloop()
