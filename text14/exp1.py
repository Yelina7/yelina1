import tkinter as tk

# 创建主窗口
root = tk.Tk()
# 设置窗口标题
root.title("GUI 基础窗口")
# 设置窗口大小：宽 x 高
root.geometry("400x250")

# 添加 Label 标签组件
label = tk.Label(root, text="这是标签 Label")
# 添加 Entry 输入框组件
entry = tk.Entry(root, width=20)
# 添加 Button 按钮组件
button = tk.Button(root, text="按钮")

# 窗口主循环
root.mainloop()
