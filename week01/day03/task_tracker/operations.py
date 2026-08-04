"""任务的查看、添加、完成和统计操作。"""

from week01.day03.task_tracker.seed_data import Task


def display_tasks(tasks: list[Task]) -> None:
    """在终端输出全部任务。"""
    # TODO：空列表时输出“暂无任务”并提前 return
    # TODO：使用 enumerate 输出序号、标题、分类、时长和中文状态
    pass


def add_task(
    tasks: list[Task],
    title: str,
    category: str,
    hours: float,
) -> bool:
    """添加任务，成功返回 True，无效输入返回 False。"""
    # TODO：使用 strip() 清理标题和分类
    # TODO：标题或分类为空、hours <= 0 时返回 False
    # TODO：构造任务字典并添加到 tasks
    pass


def mark_task_completed(tasks: list[Task], task_number: int) -> bool:
    """根据从 1 开始的任务编号标记完成。"""
    # TODO：判断 task_number 是否在 1 到 len(tasks) 之间
    # TODO：有效时将对应任务 completed 改成 True
    pass


def calculate_statistics(tasks: list[Task]) -> dict[str, object]:
    """计算任务数量、时长和分类统计，不负责打印。"""
    completed_count = 0
    total_hours = 0.0
    completed_hours = 0.0
    categories: set[str] = set()

    # TODO：遍历 tasks，更新以上四个变量

    # TODO：返回包含以下键的字典：
    # total、completed、remaining、total_hours、completed_hours、categories
    pass


def display_statistics(statistics: dict[str, object]) -> None:
    """在终端显示统计结果。"""
    # TODO：分别输出统计字典中的六项数据
    # categories 建议使用 ", ".join(...) 形成整齐文本
    pass

