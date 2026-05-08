from pymilvus import connections, utility

# # 连接到 Milvus（默认别名为 "default"）
# connections.connect(host="127.0.0.1", port="19530")
# print("Milvus 版本:", utility.get_server_version())

# # 断开连接时指定别名
# connections.disconnect("default")  # 或保存返回的 connection 对象


import requests
print(requests.get("https://dashscope.aliyuncs.com").status_code)  # 应返回 200