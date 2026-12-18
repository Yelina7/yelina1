# 写入
f = open("test.txt", "w", encoding="utf-8")
f.write("第一行内容\n")
f.write("第二行内容\n")
f.write("第三行内容\n")
f.close()

# 读取
f = open("test.txt", "r", encoding="utf-8")
content = f.read()
print(content)
f.close()
