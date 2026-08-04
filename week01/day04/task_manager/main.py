"""持久化命令行任务管理器的程序入口。"""

import json

from week01.day04.task_manager.models import Task
from week01.day04.task_manager.operations import (
    add_task,
    complete_task,
    delete_task,
)
from week01.day04.task_manager.storage import DATA_FILE, load_tasks, save_tasks


def display_menu() -> None:
    """显示主菜单。"""
    print("\n===== JSON 任务管理器 =====")
    print("1. 查看任务")
    print("2. 添加任务")
    print("3. 完成任务")
    print("4. 删除任务")
    print("0. 退出")


def display_tasks(tasks: list[Task]) -> None:
    """显示全部任务。"""
    if not tasks:
        print("暂无任务。")
        return

    for task in tasks:
        status = "已完成" if task["completed"] else "未完成"
        print(
            f"[{task['id']}] {task['title']} | {status} | "
            f"创建于 {task['created_at']}"
        )


def read_task_id(prompt: str) -> int | None:
    """读取整数任务 ID，输入无效时返回 None。"""
    raw_value = input(prompt).strip()
    try:
        return int(raw_value)
    except ValueError:
        print("任务 ID 必须是整数。")
        return None


def save_after_change(tasks: list[Task]) -> None:
    """保存任务并提示数据文件位置。"""
    save_tasks(tasks)
    print(f"已保存到 {DATA_FILE}。")


def run_menu(tasks: list[Task]) -> None:
    """运行交互菜单。"""
    while True:
        display_menu()
        choice = input("请选择功能：").strip()

        if choice == "0":
            print("任务管理器已退出。")
            return

        if choice == "1":
            display_tasks(tasks)

        elif choice == "2":
            title = input("任务标题：")
            try:
                task = add_task(tasks, title)
            except ValueError as error:
                print(error)
                continue

            print(f"任务 {task['id']} 添加成功。")
            save_after_change(tasks)

        elif choice in {"3", "4"}:
            task_id = read_task_id("任务 ID：")
            if task_id is None:
                continue

            changed = (
                complete_task(tasks, task_id)
                if choice == "3"
                else delete_task(tasks, task_id)
            )
            if not changed:
                print("没有找到该任务。")
                continue

            print("任务已完成。" if choice == "3" else "任务已删除。")
            save_after_change(tasks)

        else:
            print("无效选项，请输入 0～4。")


def main() -> None:
    """加载任务并启动菜单。"""
    try:
        tasks = load_tasks()
    except json.JSONDecodeError as error:
        print(f"数据文件不是有效 JSON：第 {error.lineno} 行第 {error.colno} 列。")
        print("请修复或备份数据文件后再启动，原文件不会被覆盖。")
        return
    except ValueError as error:
        print(f"任务数据结构无效：{error}")
        print("请修复或备份数据文件后再启动，原文件不会被覆盖。")
        return

    run_menu(tasks)


if __name__ == "__main__":
    main()

