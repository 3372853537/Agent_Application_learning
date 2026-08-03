"""Week 1 · Day 1 基础练习。

完成所有 TODO 后，运行：python exercises.py
"""


print("练习 1：变量与输出")
# TODO：创建 name 和 city 两个字符串变量，并用一条 f-string 输出：我是...，来自...
name="张露德"
city="湖北"
print(f"我是{name},来自{city}.")



print("\n练习 2：类型")
course_name: str = "Python Agent 开发"
course_weeks: int = 12
daily_hours: float = 5.0
is_beginner: bool = True
# TODO：分别使用 type() 输出以上四个变量的类型
print(type(course_name))


print("\n练习 3：计算总学习时间")
days_per_week: int = 6
# TODO：使用 course_weeks、daily_hours、days_per_week 计算 total_hours
total_hours = course_weeks * daily_hours * days_per_week
print(f"总时间：{total_hours}小时")
# TODO：输出“预计总学习时间：xxx 小时”


print("\n练习 4：除法、整除与余数")
video_minutes: int = 137
# TODO：计算它等于多少个完整小时以及剩余多少分钟
# 预期输出：137 分钟等于 2 小时 17 分钟


print("\n练习 5：字符串与数字转换")
age_text: str = "20"
# TODO：将 age_text 转成整数，计算并输出明年的年龄
age=int(age_text)
print(f"age:{age}")


print("\n练习 6：修改变量")
completed_tasks: int = 3
# TODO：表示又完成了 2 个任务，然后输出最终完成数量


print("\n完成全部练习后，检查每个输出是否符合预期。")

