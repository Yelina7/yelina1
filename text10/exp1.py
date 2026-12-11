# 任务1：定义Student类
class Student:
    def __init__(self, name, id, score):
        # 实例属性
        self.name = name
        self.id = id
        self.score = score

    def show_info(self):
        print(f"姓名：{self.name}，学号：{self.id}，成绩：{self.score}")


# 创建对象测试
s1 = Student("张三", "2026001", 88)
s1.show_info()
