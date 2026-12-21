import unittest

def add(a, b):
    return a + b

class TestAdd(unittest.TestCase):
    def test_positive(self):
        # 测试两个正数相加
        self.assertEqual(add(2, 3), 5)

    def test_negative(self):
        # 测试负数相加
        self.assertEqual(add(-1, -2), -3)

    def test_zero(self):
        # 测试含0相加
        self.assertEqual(add(0, 5), 5)

if __name__ == "__main__":
    unittest.main()
