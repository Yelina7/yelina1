def copy_bin(src_path, dst_path):
    with open(src_path, "rb") as f1:
        buf = f1.read()
    with open(dst_path, "wb") as f2:
        f2.write(buf)
    print(f"源大小:{len(buf)} bytes，复制完成")

# 改成你自己图片路径
copy_bin("test.jpg", "test_copy.jpg")
