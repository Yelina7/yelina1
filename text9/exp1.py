def get_max(a, b):
    return a if a > b else b

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def fact(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

def fib_list(count):
    seq = []
    a, b = 0, 1
    for _ in range(count):
        seq.append(a)
        a, b = b, a + b
    return seq

# 测试
if __name__ == "__main__":
    print("最大值：", get_max(99, 66))
    print("7是素数？", is_prime(7))
    print("10是素数？", is_prime(10))
    print("5的阶乘：", fact(5))
    print("斐波那契前10项：", fib_list(10))
