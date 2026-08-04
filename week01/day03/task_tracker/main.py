"""模块化学习任务统计器的程序入口。"""

from week01.day03.task_tracker.operations import (
    add_task,
    calculate_statistics,
    display_statistics,
    display_tasks,
    mark_task_completed,
)
from week01.day03.task_tracker.seed_data import create_initial_tasks


def display_menu() -> None:
    """显示主菜单。"""
    print("\n===== 学习任务统计器 =====")
    print("1. 查看全部任务")
    print("2. 添加任务")
    print("3. 标记任务完成")
    print("4. 查看统计信息")
    print("0. 退出")


def main() -> None:
    """运行任务统计器交互循环。"""
    tasks = create_initial_tasks()

    while True:
        display_menu()
        choice = input("请选择功能：").strip()

        if choice == "0":
            print("学习记录已结束。")
            break

        if choice == "1":
            display_tasks(tasks)

        elif choice == "2":
            title = input("任务标题：")
            category = input("任务分类：")

            # Day 4 学习异常处理后，将完善非数字输入的处理。
            hours = float(input("计划时长："))
            success = add_task(tasks, title, category, hours)
            print("任务添加成功。" if success else "任务信息无效。")

        elif choice == "3":
            display_tasks(tasks)

            # Day 4 学习异常处理后，将完善非数字输入的处理。
            task_number = int(input("请输入任务序号："))
            success = mark_task_completed(tasks, task_number)
            print("任务已完成。" if success else "任务序号无效。")

        elif choice == "4":
            statistics = calculate_statistics(tasks)
            display_statistics(statistics)

        else:
            print("无效选项，请输入 0～4。")


if __name__ == "__main__":
    main()

