class MyError(Exception):
    """自定义异常类"""
    pass

def task2():
    try:
        x = int(input("输入一个正数："))
        if x < 0:
            raise MyError("数字不能小于0！")
    except MyError as e:
        print("自定义异常：", e)
    except ValueError as e:
        print("输入不是数字：", e)
    else:
        # 没有异常才执行 else
        print(f"输入合法，x = {x}")
    finally:
        # 无论是否出错，一定会执行
        print("===== finally 执行完毕 =====")

if __name__ == "__main__":
    task2()
