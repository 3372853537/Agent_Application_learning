# Week 1 · Day 2：容器类型、条件判断与循环

## 今日目标

完成今天的学习后，你应该能够：

1. 使用 `list`、`tuple`、`dict`、`set` 保存一组数据。
2. 根据业务含义选择合适的数据结构。
3. 使用 `if / elif / else` 控制程序分支。
4. 使用 `for` 和 `while` 重复处理数据。
5. 使用 `range()`、`enumerate()`、`break`、`continue`。
6. 完成一个命令行学习任务统计器。

建议用时：4～5 小时。

---

## 0. Day 1 热身检查（约 30 分钟）

先补完 `week01/day01` 中尚未完成的内容：

- `exercises.py` 练习 2：输出全部 4 个变量的类型。
- `exercises.py` 练习 4：使用 `//` 和 `%` 完成 137 分钟换算。
- `exercises.py` 练习 5：输出“明年的年龄”，不是当前年龄。
- `exercises.py` 练习 6：把已完成任务从 3 增加到 5 并输出。
- `study_card.py`：计算每周、12 周总时间并输出完整卡片。

完成后分别运行：

```bash
cd "/Users/xiaodezaidemacbook/Desktop/研0/研0---agent开发学习/Agent_Application_learning"
source week01/day01/.venv/bin/activate
python week01/day01/exercises.py
python week01/day01/study_card.py
```

提示：今天不需要重新创建虚拟环境，同一个学习项目可以继续使用 Day 1 的 `.venv`。

---

## 1. 容器类型解决什么问题

昨天的变量一次只能表达一个值：

```python
task_1 = "学习 list"
task_2 = "学习 dict"
task_3 = "完成练习"
```

当数据变多时，需要容器统一保存：

```python
tasks = ["学习 list", "学习 dict", "完成练习"]
```

Python 最常见的四种容器：

| 类型 | 特点 | 典型用途 |
|---|---|---|
| `list` | 有顺序、可修改、允许重复 | 任务列表、聊天消息 |
| `tuple` | 有顺序、通常不修改 | 坐标、固定配置 |
| `dict` | 通过键查找值、可修改 | 用户信息、JSON 对象 |
| `set` | 无重复元素 | 去重、权限集合 |

选择方法：

```text
一组有顺序的数据 → list
固定的一组值 → tuple
每个字段有明确名称 → dict
只关心是否存在、需要去重 → set
```

---

## 2. list：有顺序的可变序列

```python
tasks: list[str] = ["学习 Python", "完成练习", "提交 Git"]

print(tasks[0])       # 第一个元素
print(tasks[-1])      # 最后一个元素
print(tasks[0:2])     # 切片，不包含结束位置 2
print(len(tasks))     # 元素数量
```

常用修改操作：

```python
tasks.append("写复盘")
tasks.insert(1, "阅读文档")
tasks.remove("完成练习")
last_task = tasks.pop()
```

检查元素是否存在：

```python
if "学习 Python" in tasks:
    print("今天有 Python 任务")
```

注意：索引从 `0` 开始。列表有 3 个元素时，有效索引为 `0`、`1`、`2`。

---

## 3. tuple：固定序列

```python
study_period: tuple[str, str] = ("09:00", "12:00")
start_time, end_time = study_period

print(start_time)
print(end_time)
```

Tuple 创建后不能像 list 一样替换元素：

```python
# study_period[0] = "10:00"  # 会报 TypeError
```

今天只需理解用途，不需要深入 tuple 的高级用法。

---

## 4. dict：带字段名的数据

```python
task: dict[str, object] = {
    "id": 1,
    "title": "学习 Python",
    "completed": False,
    "hours": 2.5,
}

print(task["title"])
print(task.get("completed"))

task["completed"] = True
task["difficulty"] = "medium"
```

访问方式的区别：

- `task["missing"]`：键不存在时抛出 `KeyError`。
- `task.get("missing")`：键不存在时返回 `None`。
- `task.get("missing", "默认值")`：不存在时返回指定默认值。

遍历字典：

```python
for key, value in task.items():
    print(f"{key} = {value}")
```

字典和 JSON 对象非常相似，后面的 FastAPI、模型 API、Tool Calling 都会大量使用。

---

## 5. set：去重与成员检查

```python
learned_topics: set[str] = {"Python", "Git", "Python"}
print(learned_topics)  # Python 只保留一份

learned_topics.add("Linux")
learned_topics.discard("Git")

if "Python" in learned_topics:
    print("已经学习 Python")
```

集合运算：

```python
required = {"Python", "Git", "Linux"}
learned = {"Python", "Git"}

missing = required - learned
common = required & learned
all_topics = required | learned
```

---

## 6. 条件判断

```python
score = 82

if score >= 90:
    level = "优秀"
elif score >= 60:
    level = "通过"
else:
    level = "需要复习"

print(level)
```

常用比较运算符：

| 运算符 | 含义 |
|---|---|
| `==` | 相等 |
| `!=` | 不相等 |
| `>`、`>=` | 大于、大于等于 |
| `<`、`<=` | 小于、小于等于 |
| `in` | 是否属于容器 |
| `not in` | 是否不属于容器 |

逻辑运算符：

```python
hours = 5
completed = True

if hours >= 4 and completed:
    print("今日学习达标")

if hours >= 4 or completed:
    print("至少满足一个条件")

if not completed:
    print("任务尚未完成")
```

常见错误：判断相等应该使用 `==`，赋值才使用 `=`。

---

## 7. for 循环

遍历列表：

```python
tasks = ["Python", "Git", "Linux"]

for task in tasks:
    print(f"正在学习：{task}")
```

同时获得序号：

```python
for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")
```

使用 `range()`：

```python
for day in range(1, 7):
    print(f"第 {day} 天")
```

`range(1, 7)` 包含 1，不包含 7。

---

## 8. while 循环、break 与 continue

```python
count = 1

while count <= 3:
    print(count)
    count += 1
```

菜单程序经常使用无限循环，并在满足条件时退出：

```python
while True:
    command = input("输入 q 退出：").strip().lower()

    if command == "q":
        break

    if not command:
        continue

    print(f"收到命令：{command}")
```

- `break`：立即结束当前循环。
- `continue`：跳过本轮剩余代码，进入下一轮。

写 `while` 时必须确认某个条件能够让循环结束，否则会出现死循环。

---

## 9. 运行示例

先阅读 `examples.py`，预测每一段的输出，再运行：

```bash
python week01/day02/examples.py
```

不要只看运行结果。建议修改元素、条件和循环范围，观察输出如何变化。

---

## 10. 基础练习

打开 `exercises.py`，依次完成 8 道练习：

```bash
python week01/day02/exercises.py
```

要求：

- 不直接把预期答案写进 `print()`。
- 尽量使用当天学习的数据结构和循环。
- 每完成两题运行一次，避免最后一起调试。

---

## 11. 今日项目：学习任务统计器

打开 `study_tracker.py`，完成一个命令行任务管理程序。

每个任务使用字典表示：

```python
{
    "title": "学习 list",
    "category": "Python",
    "hours": 1.5,
    "completed": True,
}
```

所有任务保存在列表中：

```python
tasks = [task_1, task_2, task_3]
```

程序菜单：

```text
===== 学习任务统计器 =====
1. 查看全部任务
2. 添加任务
3. 标记任务完成
4. 查看统计信息
0. 退出
```

统计信息至少包含：

- 总任务数。
- 已完成任务数。
- 未完成任务数。
- 计划总学习时间。
- 已完成任务对应的学习时间。
- 所有不重复的学习分类。

今天的数据只保存在内存中，退出程序后消失是正常的。Day 4 学习文件与 JSON 后再做持久化。

---

## 12. Git 提交

完成后运行：

```bash
git status
git diff
git add week01/day01 week01/day02 大模型Agent开发实习-12周学习计划.md
git status
git commit -m "learn: complete Python day 2 containers and loops"
git log --oneline -5
```

提交前先检查：

- `.venv` 和 `__pycache__` 没有进入暂存区。
- Day 1 的补充内容已经保存。
- `study_tracker.py` 能正常退出，不存在死循环。

---

## 13. 今日自测

不查资料回答：

1. list、tuple、dict、set 各自适合保存什么数据？
2. `tasks[0]` 为什么表示第一个任务？
3. `dict.get()` 和 `dict[key]` 的主要区别是什么？
4. 如何从一个列表中去掉重复元素？
5. `=` 和 `==` 有什么区别？
6. `and` 和 `or` 有什么区别？
7. `range(1, 6)` 会生成哪些数字？
8. `break` 和 `continue` 的区别是什么？
9. 为什么 `while True` 可能造成问题？
10. 表示一个包含标题、时长和完成状态的任务，为什么 dict 比 list 更合适？

至少能清楚回答 8 题，再进入 Day 3。

---

## 今日完成清单

- [ ] 补完 Day 1 的 5 个缺口。
- [ ] 阅读并运行 `examples.py`。
- [ ] 完成 `exercises.py` 的 8 道练习。
- [ ] 完成 `study_tracker.py` 菜单程序。
- [ ] 处理无效菜单、无效序号和空标题。
- [ ] 完成一次 Git 提交。
- [ ] 回答 10 道自测题。

