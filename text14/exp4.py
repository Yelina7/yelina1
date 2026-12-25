import tkinter as tk

def c_to_f():
    try:
        c = float(entry.get())
        f = c * 9 / 5 + 32
        result_label.config(text=f"{c:.2f} ℃ = {f:.2f} ℉")
    except ValueError:
        result_label.config(text="请输入合法数字！")

root = tk.Tk()
root.title("摄氏转华氏温度")
root.geometry("360x200")

tip_label = tk.Label(root, text="输入摄氏温度：")
entry = tk.Entry(root, width=20)
btn = tk.Button(root, text="转换", command=c_to_f)
result_label = tk.Label(root, text="结果显示区")

tip_label.pack(pady=10)
entry.pack(pady=5)
btn.pack(pady=5)
result_label.pack(pady=10)

root.mainloop()
