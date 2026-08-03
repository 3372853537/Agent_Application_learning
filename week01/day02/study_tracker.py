"""Day 2 项目：命令行学习任务统计器。

今天只使用变量、容器、条件和循环。Day 3 学习函数后会重构本项目。
"""


tasks: list[dict[str, object]] = [
    {
        "title": "补完 Day 1",
        "category": "Python",
        "hours": 0.5,
        "completed": False,
    },
    {
        "title": "阅读 Day 2 讲义",
        "category": "Python",
        "hours": 1.0,
        "completed": True,
    },
]


while True:
    print("\n===== 学习任务统计器 =====")
    print("1. 查看全部任务")
    print("2. 添加任务")
    print("3. 标记任务完成")
    print("4. 查看统计信息")
    print("0. 退出")

    choice: str = input("请选择功能：").strip()

    if choice == "0":
        print("学习记录已结束。")
        break

    if choice == "1":
        # TODO：如果 tasks 为空，输出“暂无任务”并使用 continue
        # TODO：使用 enumerate 输出序号、标题、分类、时长和完成状态
        # 完成状态建议显示为“已完成”或“未完成”，不要直接显示 True/False
        pass

    elif choice == "2":
        # TODO：依次获取标题、分类和计划时长
        # TODO：标题为空时给出提示，本轮不添加任务
        # TODO：把新任务字典 append 到 tasks；completed 初始为 False
        pass

    elif choice == "3":
        # TODO：先输出任务序号和标题
        # TODO：获取用户输入的任务序号并转换为 int
        # TODO：判断序号是否有效，再把对应任务的 completed 修改为 True
        # 额外挑战：输入非数字时不要让程序崩溃
        pass

    elif choice == "4":
        # TODO：使用循环计算以下数据
        # 1. 总任务数
        # 2. 已完成任务数
        # 3. 未完成任务数
        # 4. 计划总时长
        # 5. 已完成任务的总时长
        # 6. 使用 set 保存所有不重复分类
        pass

    else:
        print("无效选项，请输入 0～4。")

