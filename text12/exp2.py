import json

info = {
    "class": "大数据2班",
    "students": ["Alice", "Bob"],
    "count": 2
}

# 保存
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(info, f, ensure_ascii=False, indent=2)

# 读取
with open("data.json", "r", encoding="utf-8") as f:
    obj = json.load(f)
print(type(obj), obj)
