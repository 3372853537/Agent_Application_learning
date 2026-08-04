"""Week 1 · Day 3 示例：函数、参数、返回值和作用域。"""


def greet(name: str) -> str:
    """根据姓名生成欢迎语。"""
    return f"你好，{name}！"


def calculate_total_hours(
    hours_per_day: float,
    days_per_week: int = 6,
    weeks: int = 12,
) -> float:
    """计算整个学习周期的总小时数。"""
    return hours_per_day * days_per_week * weeks


def get_study_level(hours: float) -> str:
    """根据当天学习时间返回学习等级。"""
    if hours < 0:
        return "无效时间"

    if hours >= 4:
        return "达标"

    if hours >= 2:
        return "部分达标"

    return "需要补学"


def get_progress(total: int, completed: int) -> tuple[int, float]:
    """返回剩余任务数和完成百分比。"""
    if total <= 0:
        return 0, 0.0

    remaining = total - completed
    percentage = completed / total * 100
    return remaining, percentage


def add_topic(topics: list[str], topic: str) -> bool:
    """向列表添加不重复的非空主题，成功时返回 True。"""
    clean_topic = topic.strip()
    if not clean_topic or clean_topic in topics:
        return False

    topics.append(clean_topic)
    return True


def main() -> None:
    """运行本文件的示例。"""
    print("=== 欢迎函数 ===")
    message = greet("小明")
    print(message)

    print("\n=== 默认参数与关键字参数 ===")
    default_total = calculate_total_hours(5.0)
    custom_total = calculate_total_hours(hours_per_day=3.0, weeks=8)
    print(f"默认计划：{default_total} 小时")
    print(f"自定义计划：{custom_total} 小时")

    print("\n=== 提前返回 ===")
    for hours in [5.0, 3.0, 1.0, -2.0]:
        print(f"{hours} 小时：{get_study_level(hours)}")

    print("\n=== 返回多个值 ===")
    remaining, percentage = get_progress(total=10, completed=4)
    print(f"剩余 {remaining} 个，完成率 {percentage:.1f}%")

    print("\n=== 修改传入的列表 ===")
    topics: list[str] = ["Python", "Git"]
    print(add_topic(topics, "Linux"))
    print(add_topic(topics, "Python"))
    print(topics)


if __name__ == "__main__":
    main()

