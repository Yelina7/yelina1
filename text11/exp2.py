f = open("test.txt", "r", encoding="utf-8")
lines = f.readlines()
line_count = len(lines)
char_count = sum(len(line) for line in lines)
word_count = 0
for line in lines:
    word_count += len(line.split())
f.close()

print(f"行数：{line_count}")
print(f"字符数：{char_count}")
print(f"单词数：{word_count}")
