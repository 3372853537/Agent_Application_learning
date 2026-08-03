"""Day 1 的第一个 Python 程序。"""

name: str = "请改成你的名字"
goal: str = "三个月后应聘大模型 Agent 开发实习"
hours_per_day: float = 5.0
days_per_week: int = 6
weeks: int = 12

hours_per_week: float = hours_per_day * days_per_week
total_hours: float = hours_per_week * weeks

print("你好，Python！")
print(f"我是{name}。")
print(f"我的目标是：{goal}")
print(f"每周计划学习 {hours_per_week} 小时。")
print(f"12 周预计学习 {total_hours} 小时。")

