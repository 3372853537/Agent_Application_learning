"""Week 1 · Day 2 基础练习。

完成所有 TODO 后运行：python week01/day02/exercises.py
"""


print("练习 1：访问和修改列表")
topics: list[str] = ["Python", "Git", "Linux"]
# TODO：在末尾添加 Docker
topics.append("Docker")
# TODO：把 Git 修改为 Git 基础
topics[1] = "Git 基础"
# TODO：输出第一个、最后一个元素以及列表长度 
print(topics[0], topics[-1], len(topics))

print("\n练习 2：切片")
week_days: list[str] = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
# TODO：使用切片输出工作日（周一到周五）
print(week_days[:5])
# TODO：使用切片输出周末
print(week_days[5:])


print("\n练习 3：字典")
student: dict[str, object] = {
    "name": "小明",
    "goal": "Agent 开发实习",
    "week": 1,
}
# TODO：添加 hours_per_day，值为 5
student["hours_per_day"] = 5
# TODO：把 week 更新为 2
student["week"] = 2
# TODO：使用 f-string 输出姓名、目标、周次和每天学习时间
print(f"{student['name']} 的目标是 {student['goal']}，第 {student['week']} 周，每天学习 {student['hours_per_day']} 小时")


print("\n练习 4：集合去重")
raw_skills: list[str] = ["Python", "Git", "Python", "Linux", "Git", "Docker"]
# TODO：将列表转换为集合并输出不重复的技能
unique_skills = set(raw_skills)
print(unique_skills)
# TODO：输出不重复技能的数量
print(len(unique_skills))


print("\n练习 5：条件判断")
study_hours: float = 3.5
completed_exercises: bool = True
# TODO：按以下规则输出结果
if study_hours >= 4 and completed_exercises:
    print("今日达标")
elif study_hours >= 2:
    print("部分达标")
else:
    print("需要补学")


print("\n练习 6：for 与 enumerate")
tasks: list[str] = ["补完 Day 1", "学习容器", "完成统计器", "提交 Git"]
# TODO：使用 enumerate 从 1 开始编号，逐行输出所有任务
# 示例：1. 补完 Day 1
for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")


print("\n练习 7：统计")
scores: list[int] = [85, 59, 92, 76, 48, 100]
# TODO：使用循环统计大于等于 60 分的数量
numbers=0
for score in scores:
    if score >= 60:
        numbers+=1
# TODO：使用循环计算总分，并用总分 / len(scores) 得到平均分
total=0
for score in scores:
    total+=score
average = total / len(scores)

# TODO：输出通过数量和平均分
print(numbers)
print(average)




print("\n练习 8：字典列表")
study_tasks: list[dict[str, object]] = [
    {"title": "Python", "hours": 2.0, "completed": True},
    {"title": "Git", "hours": 1.0, "completed": False},
    {"title": "Linux", "hours": 1.5, "completed": True},
]
# TODO：遍历任务，只输出已经完成的任务标题
for task in study_tasks:
    if task["completed"]:
        print(task["title"])
# TODO：计算已经完成的任务总时长
completed_hours: float = 0.0
for task in study_tasks:
    if task["completed"]:
        completed_hours += task["hours"]
print(completed_hours)


print("\n完成后检查输出，并尝试口头解释每段代码。")

