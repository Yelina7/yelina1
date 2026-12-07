def param_test(name, age=18, *args, **kwargs):
    print(f"姓名：{name}，年龄：{age}")
    print("可变位置参数 args：", args)
    print("可变关键字参数 kwargs：", kwargs)

# 测试
if __name__ == "__main__":
    param_test("张三", 20, "篮球", "看书", city="赣州")
    param_test("李四")
