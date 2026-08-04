"""任务 JSON 文件的加载、校验和保存。"""

import json
from pathlib import Path

from week01.day04.task_manager.models import Task


DATA_FILE = Path(__file__).parent.parent / "data" / "tasks.json"


def validate_tasks(data: object) -> list[Task]:
    """验证 JSON 顶层结构和每个任务的必要字段。"""
    # TODO：顶层不是 list 时抛出 ValueError("任务数据必须是列表。")
    # TODO：遍历列表；元素不是 dict 时抛出 ValueError
    # TODO：检查每个任务是否包含 id、title、completed、created_at
    # TODO：全部有效时返回 data
    pass


def load_tasks(path: Path = DATA_FILE) -> list[Task]:
    """从 JSON 文件加载任务；文件不存在时返回空列表。"""
    # TODO：使用 try / except FileNotFoundError
    # TODO：以 UTF-8 打开文件并使用 json.load(file)
    # TODO：把读取结果交给 validate_tasks() 后返回
    # 不要捕获 JSONDecodeError，让 main.py 决定如何向用户报告
    pass


def save_tasks(tasks: list[Task], path: Path = DATA_FILE) -> None:
    """将任务保存为 UTF-8 JSON 文件。"""
    # TODO：确保父目录存在
    # TODO：使用 json.dump()，设置 ensure_ascii=False、indent=2
    pass

