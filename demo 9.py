import requests
from dotenv import load_dotenv
import os
load_dotenv()

api_url = os.getenv("API_URL")
user_id = os.getenv("USER_ID")
try:
    response = requests.get(api_url, params={"user_id": user_id},timeout=10)
    response.raise_for_status()
    todos = response.json()
except requests.RequestException as e:
    print(f"请求失败：{e}")
    exit() # 出错后推出程序，不再执行后面的代码

# 筛选并打印需要的字段
print(f"==== 用户{user_id}的待办事项({len(todos)}条) ====")
for todo in todos:
    simplified_todo = {
        "用户ID": todo["userId"],
        "ID": todo["id"],
        "标题": todo["title"],
        "已完成": todo["completed"]
    }
    print(f"[{simplified_todo['用户ID']}] {simplified_todo['标题']} (ID: {simplified_todo['ID']}) - 已完成: {simplified_todo['已完成']}")
import csv
with open("todos.csv","w",encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["用户ID","ID","标题","已完成"])
    for todo in todos:
        writer.writerow([todo["userId"],todo["id"],todo["title"],todo["completed"]])
print("数据已保存到todos.csv文件中")