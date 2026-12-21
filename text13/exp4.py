def calc_avg(num_list):
    # 逻辑错误：直接用 len，没有判断列表为空，会除以0
    total = 0
    for n in num_list:
        total += n
    avg = total / len(num_list)
    return avg

def task4():
    import pdb
    pdb.set_trace()  # 开启pdb调试，也可以在IDE打断点
    data = []
    res = calc_avg(data)
    print("平均值：", res)

if __name__ == "__main__":
    task4()
