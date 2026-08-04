"""Week 1 · Day 3 函数练习。

完成 TODO 后运行：python week01/day03/exercises.py
"""


# 练习 1：欢迎函数
def create_greeting(name: str) -> str:
    """TODO：返回“你好，name，欢迎学习 Python！”。"""
    pass


# 练习 2：计算学习时间
def calculate_weekly_hours(hours_per_day: float, days_per_week: int) -> float:
    """TODO：返回每周学习总小时数。"""
    pass


# 练习 3：默认参数
def calculate_total_hours(
    hours_per_day: float,
    days_per_week: int = 6,
    weeks: int = 12,
) -> float:
    """TODO：返回整个周期的总学习小时数。"""
    pass


# 练习 4：条件与提前返回
def get_score_level(score: int) -> str:
    """根据分数返回等级。

    TODO：实现以下规则：
    - 小于 0 或大于 100：无效分数
    - 大于等于 90：优秀
    - 大于等于 60：通过
    - 其他：需要复习
    """
    pass


# 练习 5：处理列表
def get_completed_titles(tasks: list[dict[str, object]]) -> list[str]:
    """TODO：返回所有已完成任务的标题列表。"""
    pass


# 练习 6：统计字典
def calculate_task_statistics(tasks: list[dict[str, object]]) -> dict[str, object]:
    """TODO：返回 total、completed、remaining 和 completed_hours。"""
    pass


# 练习 7：返回多个值
def get_min_and_max(numbers: list[int]) -> tuple[int | None, int | None]:
    """TODO：返回最小值和最大值；空列表返回 (None, None)。

    第一遍请使用循环实现，不使用 min() 和 max()。
    """
    pass


# 练习 8：修改可变对象
def add_unique_topic(topics: list[str], topic: str) -> bool:
    """TODO：添加非空且不重复的主题。

    添加成功返回 True，否则返回 False。
    添加前后空格需要使用 strip() 清理。
    """
    pass


def main() -> None:
    """调用所有练习函数并输出结果。"""
    print("练习 1：", create_greeting("小明"))
    print("练习 2：", calculate_weekly_hours(5.0, 6))
    print("练习 3：", calculate_total_hours(5.0))

    print("练习 4：")
    for score in [95, 75, 45, 120]:
        print(score, get_score_level(score))

    tasks: list[dict[str, object]] = [
        {"title": "Python", "hours": 2.0, "completed": True},
        {"title": "Git", "hours": 1.0, "completed": False},
        {"title": "Linux", "hours": 1.5, "completed": True},
    ]
    print("练习 5：", get_completed_titles(tasks))
    print("练习 6：", calculate_task_statistics(tasks))
    print("练习 7：", get_min_and_max([8, 3, 12, 1, 9]))

    topics = ["Python", "Git"]
    print("练习 8 第一次：", add_unique_topic(topics, " Linux "), topics)
    print("练习 8 第二次：", add_unique_topic(topics, "Python"), topics)


if __name__ == "__main__":
    main()

