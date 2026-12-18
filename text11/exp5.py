# with 写入
with open("test_with.txt", "w", encoding="utf-8") as f:
    f.write("with 测试第一行\n")
    f.write("with 测试第二行\n")

# with 读取
with open("test_with.txt", "r", encoding="utf-8") as f:
    print(f.read())
