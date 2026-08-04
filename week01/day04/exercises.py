"""Week 1 · Day 4 文件、JSON 与异常处理练习。

完成 TODO 后运行：python week01/day04/exercises.py
"""

import json
from pathlib import Path


Task = dict[str, object]
DATA_DIR = Path(__file__).parent / "data"
NOTES_FILE = DATA_DIR / "notes.txt"
TASKS_FILE = DATA_DIR / "exercise_tasks.json"


# 练习 1：JSON 字符串序列化
def task_to_json(task: Task) -> str:
    """TODO：把任务转换为带两格缩进、保留中文的 JSON 字符串。"""
    pass


# 练习 2：JSON 字符串反序列化
def task_from_json(json_text: str) -> Task:
    """TODO：把 JSON 字符串转换为任务字典。"""
    pass


# 练习 3：写入和读取文本文件
def save_note(note: str, path: Path) -> None:
    """TODO：创建父目录，并以 UTF-8 将 note 写入 path。"""
    pass


def load_note(path: Path) -> str:
    """TODO：以 UTF-8 读取并返回文本。"""
    pass


# 练习 4：保存 JSON 文件
def save_tasks(tasks: list[Task], path: Path) -> None:
    """TODO：创建父目录，将任务列表以易读 JSON 格式写入文件。"""
    pass


# 练习 5：处理不存在的文件
def load_tasks_or_empty(path: Path) -> list[Task]:
    """TODO：读取 JSON 任务；文件不存在时返回空列表。"""
    pass


# 练习 6：数字输入校验
def parse_positive_hours(raw_value: str) -> float:
    """TODO：转换为 float；小于等于 0 时主动抛出 ValueError。"""
    pass


# 练习 7：验证 JSON 顶层结构
def ensure_task_list(data: object) -> list[Task]:
    """TODO：data 不是 list 时抛出 ValueError，否则返回 data。"""
    pass


# 练习 8：可能返回 None 的查找函数
def find_task(tasks: list[Task], task_id: int) -> Task | None:
    """TODO：按 id 查找并返回任务，找不到时返回 None。"""
    pass


def main() -> None:
    """调用全部练习函数并输出结果。"""
    sample_task: Task = {
        "id": 1,
        "title": "完成 Day 4 练习",
        "completed": False,
    }

    json_text = task_to_json(sample_task)
    print("练习 1：", json_text)
    print("练习 2：", task_from_json(json_text))

    save_note("文件读写练习完成\n", NOTES_FILE)
    print("练习 3：", load_note(NOTES_FILE).strip())

    sample_tasks = [sample_task]
    save_tasks(sample_tasks, TASKS_FILE)
    print("练习 4、5：", load_tasks_or_empty(TASKS_FILE))

    print("练习 6：")
    for raw_value in ["1.5", "0", "abc"]:
        try:
            print(raw_value, parse_positive_hours(raw_value))
        except ValueError as error:
            print(raw_value, error)

    print("练习 7：", ensure_task_list(sample_tasks))
    print("练习 8：", find_task(sample_tasks, 1), find_task(sample_tasks, 99))


if __name__ == "__main__":
    main()

