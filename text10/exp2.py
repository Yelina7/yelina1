# 任务2：继承、方法重写
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"我是 {self.name}")


# 子类Student继承Person
class Student(Person):
    def __init__(self, name, stu_id):
        super().__init__(name)
        self.stu_id = stu_id

    # 重写父类方法
    def introduce(self):
        print(f"我是学生 {self.name}，学号：{self.stu_id}")


stu = Student("李四", "2026002")
stu.introduce()
