def task1():
    # 除零异常 ZeroDivisionError
    try:
        a = 10 / 0
    except ZeroDivisionError as e:
        print(f"捕获除零异常：{e}")

    # 类型转换异常 ValueError
    try:
        num = int("abc")
    except ValueError as e:
        print(f"捕获类型转换异常：{e}")

    # 文件不存在异常 FileNotFoundError
    try:
        with open("not_exist.txt", "r") as f:
            f.read()
    except FileNotFoundError as e:
        print(f"捕获文件不存在异常：{e}")

if __name__ == "__main__":
    task1()
