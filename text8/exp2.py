import re

print("==========【实验二：文本提取】==========")
exp2_text = """
竞赛通知：报名截止2024-03-05 23:59，参赛同学邮箱student@school.com，QQ群123456789。
学号示例20230012，联系电话13812345678。
比赛时间：2024年4月8日 19:00，也可写成2024A或2024-6-1。
本次通过率1.2，Please submit your report before deadline.
"""

# 正则
RE_NUM = re.compile(r"(?<![0-9.])\d+(?:\.\d+)?")       # 数字：整数+小数
RE_WORD = re.compile(r"[A-Za-z]+")                     # 英文单词
RE_DATE = re.compile(r"(\d{4})[-/.年](\d{1,2})[-/.月](\d{1,2})日?") # 兼容多种日期格式
RE_TIME = re.compile(r"\d{1,2}:\d{2}")                # 时间 HH:MM

# 原始直接提取
all_nums = RE_NUM.findall(exp2_text)
all_words = RE_WORD.findall(exp2_text)
date_match_iter = RE_DATE.finditer(exp2_text)
raw_dates = [m.group(0) for m in date_match_iter]
times = RE_TIME.findall(exp2_text)

print(f"【全部数字】：{all_nums}")
print(f"【全部英文单词】：{all_words}")
print(f"【原始提取日期】：{raw_dates}")
print(f"【提取时间】：{times}")

# 日期归一化为 yyyy‑mm‑dd
print("\n----- 日期归一化输出 -----")
for m in RE_DATE.finditer(exp2_text):
    y,mo,d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    ori = m.group(0)
    norm = f"{y:04d}-{mo:02d}-{d:02d}"
    print(f"{ori:<15} → {norm}")

# 净化版：先把日期、时间替换成空格，再提取数字，消除日期碎片
mask_text = RE_DATE.sub(lambda x:" "*len(x.group(0)), exp2_text)
mask_text = RE_TIME.sub(lambda x:" "*len(x.group(0)), mask_text)
clean_nums = RE_NUM.findall(mask_text)
print(f"\n【净化后数字（去除日期时间碎片）】：{clean_nums}")
