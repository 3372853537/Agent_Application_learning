"""任务数据类型和创建函数。"""

from datetime import datetime


Task = dict[str, object]


def create_task(task_id: int, title: str) -> Task:
    """创建结构统一的新任务，无效标题抛出 ValueError。"""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("任务标题不能为空。")

    return {
        "id": task_id,
        "title": clean_title,
        "completed": False,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }

