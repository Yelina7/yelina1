# 复制
f_src = open("test.txt", "r", encoding="utf-8")
data = f_src.read()
f_src.close()

f_dst = open("copy_test.txt", "w", encoding="utf-8")
f_dst.write(data)
f_dst.close()

# 对比
with open("test.txt", "r", encoding="utf-8") as f1, open("copy_test.txt", "r", encoding="utf-8") as f2:
    if f1.read() == f2.read():
        print("两个文件内容一致")
    else:
        print("两个文件内容不一致")
