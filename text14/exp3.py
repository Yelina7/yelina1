import tkinter as tk

# 回调函数
def show_content():
    # 读取输入框内容
    text = entry.get()
    # 将内容显示到标签
    result_label.config(text=f"你输入的内容：{text}")

root = tk.Tk()
root.title("读取输入框")
root.geometry("350x200")

label = tk.Label(root, text="请输入：")
entry = tk.Entry(root, width=20)
button = tk.Button(root, text="提交", command=show_content)
result_label = tk.Label(root, text="等待输入")

label.pack(pady=10)
entry.pack(pady=5)
button.pack(pady=5)
result_label.pack(pady=10)

root.mainloop()
