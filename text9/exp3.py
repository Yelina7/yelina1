def fact_recur(n):
    if n <= 1:
        return 1
    return n * fact_recur(n - 1)

def hanoi(n, src, temp, dst):
    if n == 1:
        print(f"盘子 1：{src} -> {dst}")
        return
    hanoi(n - 1, src, dst, temp)
    print(f"盘子 {n}：{src} -> {dst}")
    hanoi(n - 1, temp, src, dst)

# 测试
if __name__ == "__main__":
    print("递归求5的阶乘：", fact_recur(5))
    print("\n====汉诺塔（3个盘子）====")
    hanoi(3, "A", "B", "C")
