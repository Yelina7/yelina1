import csv

def main():
    header = ["学号", "姓名", "语文", "数学", "英语"]
    rows = [
        ["202601", "张三", 88, 76, 90],
        ["202602", "李四", 55, 60, 65],
        ["202603", "王五", 92, 95, 87],
    ]
    # 写入
    with open("student_score.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

    total_stu = 0
    sum_chinese = 0
    pass_math = []
    with open("student_score.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            total_stu += 1
            sum_chinese += int(r["语文"])
            if int(r["数学"]) >= 60:
                pass_math.append(r["姓名"])

    print("学生总数：", total_stu)
    print("语文平均分：", sum_chinese / total_stu)
    print("数学及格名单：", pass_math)

if __name__ == "__main__":
    main()
