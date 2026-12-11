# 任务4：__str__ 特殊方法
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        # 打印对象时自动调用
        return f"《{self.title}》，作者：{self.author}"


b = Book("Python程序设计", "某某")
print(b)
