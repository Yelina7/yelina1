def my_decorator(func):
    def wrapper(*args, **kw):
        print("====函数执行前====")
        ret = func(*args, **kw)
        print("====函数执行后====")
        return ret
    return wrapper

@my_decorator
def hello(s):
    print(f"hello, {s}")
    return "ok"

# 测试
if __name__ == "__main__":
    hello("Python实验")
