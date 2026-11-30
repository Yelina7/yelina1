print("===== 任务5 凯撒加密解密程序 =====")
def caesar_encrypt(text, offset=3):
    res = ""
    for c in text:
        if c.islower():
            res += chr((ord(c)-ord('a') + offset) % 26 + ord('a'))
        elif c.isupper():
            res += chr((ord(c)-ord('A') + offset) % 26 + ord('A'))
        else:
            res += c
    return res

def caesar_decrypt(text, offset=3):
    return caesar_encrypt(text, -offset)

msg = input("输入需要加密的内容：")
enc = caesar_encrypt(msg)
dec = caesar_decrypt(enc)
print(f"加密结果：{enc}")
print(f"解密结果：{dec}")
