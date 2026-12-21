from pathlib import Path

def stat_dir(folder):
    p = Path(folder)
    ext_count = {}
    file_cnt = 0
    for f in p.iterdir():
        if f.is_file():
            file_cnt += 1
            ext = f.suffix.lower()
            ext_count[ext] = ext_count.get(ext, 0) + 1
    print(f"总文件数：{file_cnt}")
    print("后缀统计：", ext_count)

stat_dir(".")
