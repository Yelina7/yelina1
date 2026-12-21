import csv

# 写入csv
data = [
    ["name", "score"],
    ["Alice", 85],
    ["Bob", 59],
    ["Cindy", 92],
    ["David", 76]
]
with open("score.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

# 读取 + 统计 + 筛选
scores = []
pass_list = []
with open("score.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        s = int(row["score"])
        scores.append(s)
        if s >= 60:
            pass_list.append(row)

print("平均分：", sum(scores)/len(scores))
print("及格记录：", pass_list)
