import re

log_text = """
2024-03-05 08:12:33 192.168.1.24 GET https://campus.edu.cn/course/detail?id=1024&tab=comm
2024-03-05 08:12:35 192.168.1.24 GET https://campus.edu.cn/static/app.js 200 0.004
2024-03-05 08:13:02 10.12.7.88 POST https://campus.edu.cn/api/login 200 0.152
2024-03-05 08:13:40 10.12.7.88 GET http://mirror.campus.edu.cn/python/re.html 200 0.008
2024-03-05 08:14:11 172.16.32.5 GET https://campus.edu.cn/course/list?page=2&size=20 200
2024-03-05 08:15:00 172.16.32.5 GET https://campus.edu.cn/course/detail?id=2051 404 0.002
2024-03-05 08:16:27 192.168.1.90 GET https://campus.edu.cn/user/profile?id=7 302 0.005
2024-03-05 08:17:45 10.12.7.88 GET https://campus.edu.cn/api/score?term=2024-2025-1 500 0.003
2024-03-05 08:18:09 192.168.1.24 GET https://campus.edu.cn/static/logo.png 200 0.003
2024-03-05 08:19:52 10.12.7.88 POST https://campus.edu.cn/api/upload 413 1.204
2024-03-05 08:21:16 172.16.32.5 GET https://docs.python.org/zh-cn/library/re.html 200
2024-03-05 08:22:38 192.168.1.90 GET https://github.com/psf/requests/issues 200 0.477
2024-03-05 08:23:01 192.168.1.24 GET https://campus.edu.cn/course/detail?id=1024&tab=home
2024-03-05 08:24:44 10.12.7.88 GET http://10.0.0.8:8080/health 200 0.001
2024-03-05 08:25:19 172.16.32.5 POST https://campus.edu.cn/api/submit?course=8&round=2 20
2024-03-05 08:26:57 192.168.1.90 GET https://campus.edu.cn/notice?keyword=regex&page=1 200
2024-03-05 08:28:03 192.168.1.24 GET https://campus.edu.cn/notice?keyword=正则&page=1 200
2024-03-05 08:29:30 10.12.7.88 GET https://campus.edu.cn/api/user/avatar?id=88 304 0.006
2024-03-05 08:31:12 172.16.32.5 GET https://cdn.static.edu.cn/lib/jquery.min.js 200 0.011
2024-03-05 08:32:48 192.168.1.24 GET https://campus.edu.cn/course/list?page=3&size=50&sor
2024-03-05 08:34:20 10.12.7.88 GET https://campus.edu.cn/api/score?term=2024-2025-1 200
2024-03-05 08:35:51 192.168.1.90 DELETE https://campus.edu.cn/api/comment?id=331 403 0.004
2024-03-05 08:37:06 172.16.32.5 GET https://campus.edu.cn/ 200 0.012
2024-03-05 08:38:39 192.168.1.24 GET https://campus.edu.cn/course/detail?id=9999 404 0.002
2024-03-05 08:40:15 10.12.7.88 GET http://mirror.campus.edu.cn/python/re.html 200 0.007
"""

# 分组正则：提取 时间、IP、请求方法、URL、状态码
pattern = re.compile(
    r'(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+'
    r'(\d+\.\d+\.\d+\.\d+)\s+'
    r'(GET|POST|DELETE)\s+'
    r'(https?://\S+)\s*'
    r'(\d{3})?'
)

print("===== 实验四：日志分组提取结果 =====")
for line in log_text.splitlines():
    match = pattern.search(line)
    if match:
        time_str, ip, method, url, status = match.groups()
        status = status if status else "无"
        print(f"时间：{time_str}，IP：{ip}，方法：{method}，URL：{url}，状态码：{status}")
