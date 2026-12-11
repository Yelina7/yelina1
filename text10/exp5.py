# 任务5：综合面向对象：学生成绩管理
class StuManager:
    def __init__(self):
        self.stu_list = []

    def add_stu(self, name, sid, score):
        self.stu_list.append({"name": name, "id": sid, "score": score})

    def show_all(self):
        for s in self.stu_list:
            print(f"学号:{s['id']} 姓名:{s['name']} 成绩:{s['score']}")


# 测试
mgr = StuManager()
mgr.add_stu("王五", "2026003", 90)
mgr.add_stu("赵六", "2026004", 76)
mgr.show_all()
