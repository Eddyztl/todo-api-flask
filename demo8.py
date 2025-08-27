# 生成今日待办清单
tasks=["写日记","健身","学习Python","亲子活动"]
with open("tasks.txt","w",encoding="utf-8") as f:
    f.write("今日待办清单：\n")
    for task in tasks:
        f.write(f"-{task}\n")

print("今日待办清单已生成")

