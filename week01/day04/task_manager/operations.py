"""任务列表的业务操作，不负责文件读写或终端输入。"""

from week01.day04.task_manager.models import Task, create_task


def get_next_id(tasks: list[Task]) -> int:
    """返回下一个任务 ID，空列表从 1 开始。"""
    # TODO：使用循环找出当前最大 id，然后返回最大值 + 1
    pass


def add_task(tasks: list[Task], title: str) -> Task:
    """创建任务、添加到列表并返回新任务。"""
    # TODO：调用 get_next_id() 和 create_task()
    # TODO：把新任务添加到 tasks 后返回
    pass


def find_task(tasks: list[Task], task_id: int) -> Task | None:
    """根据 ID 查找任务，找不到时返回 None。"""
    # TODO：遍历 tasks 并比较 id
    pass


def complete_task(tasks: list[Task], task_id: int) -> bool:
    """将指定任务标记完成，成功返回 True。"""
    # TODO：使用 find_task()；找不到返回 False
    # TODO：找到后把 completed 改成 True 并返回 True
    pass


def delete_task(tasks: list[Task], task_id: int) -> bool:
    """删除指定任务，成功返回 True。"""
    # TODO：使用 enumerate() 找到位置后 pop()
    # TODO：找不到时返回 False
    pass

