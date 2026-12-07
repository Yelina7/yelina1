from functools import reduce

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    map_res = list(map(lambda x: x * x, nums))
    filter_res = list(filter(lambda x: x % 2 == 0, nums))
    reduce_res = reduce(lambda x, y: x + y, nums)

    print("map 平方结果：", map_res)
    print("filter 筛选偶数：", filter_res)
    print("reduce 列表求和：", reduce_res)
