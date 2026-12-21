def task3():
    score = int(input("输入成绩："))
    # 断言：成绩范围必须在 0~100，否则触发 AssertionError
    assert 0 <= score <= 100, "成绩必须在 0～100 之间！"
    print(f"成绩 {score} 合法")

if __name__ == "__main__":
    task3()
