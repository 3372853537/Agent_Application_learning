"""创建任务统计器使用的初始数据。"""


Task = dict[str, object]


def create_initial_tasks() -> list[Task]:
    """返回一份新的初始任务列表。"""
    return [
        {
            "title": "学习函数",
            "category": "Python",
            "hours": 1.5,
            "completed": True,
        },
        {
            "title": "完成函数练习",
            "category": "Python",
            "hours": 2.0,
            "completed": False,
        },
    ]

