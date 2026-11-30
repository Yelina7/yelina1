s = input("请输入原始字符串：")
sub = input("请输入要查找的子串：")
new_sub = input("请输入用来替换的新子串：")

# 查找
pos = s.find(sub)
if pos != -1:
    print(f"子串【{sub}】首次出现位置：{pos}")
else:
    print(f"未找到子串【{sub}】")

# 替换
s_replace = s.replace(sub, new_sub)
print(f"替换之后字符串：{s_replace}")

# 分割 + 连接
split_list = s.split()
print(f"按空格分割得到列表：{split_list}")
join_str = "-".join(split_list)
print(f"用'-'重新连接：{join_str}")
