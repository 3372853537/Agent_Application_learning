"""Week 1 · Day 2 示例：容器、判断和循环。"""


print("=== 1. list ===")
topics: list[str] = ["Python", "Git", "Linux"]
topics.append("Docker")

print(f"第一个主题：{topics[0]}")
print(f"最后一个主题：{topics[-1]}")
print(f"主题数量：{len(topics)}")

for index, topic in enumerate(topics, start=1):
    print(f"{index}. {topic}")


print("\n=== 2. tuple ===")
study_period: tuple[str, str] = ("09:00", "12:00")
start_time, end_time = study_period
print(f"学习时段：{start_time} - {end_time}")


print("\n=== 3. dict ===")
task: dict[str, object] = {
    "title": "完成 Day 2",
    "category": "Python",
    "hours": 4.0,
    "completed": False,
}

task["completed"] = True

for key, value in task.items():
    print(f"{key}: {value}")


print("\n=== 4. set ===")
required_topics: set[str] = {"Python", "Git", "Linux", "Docker"}
learned_topics: set[str] = {"Python", "Git", "Python"}

print(f"已学内容：{learned_topics}")
print(f"尚未学习：{required_topics - learned_topics}")


print("\n=== 5. 条件判断 ===")
study_hours: float = 4.5
task_completed: bool = True

if study_hours >= 4 and task_completed:
    print("今日学习达标")
elif study_hours >= 2:
    print("完成了部分计划")
else:
    print("今天需要补充学习")


print("\n=== 6. 循环中的判断 ===")
scores: list[int] = [88, 45, 92, 60]

for score in scores:
    if score < 60:
        print(f"{score}：需要复习")
        continue

    print(f"{score}：通过")

