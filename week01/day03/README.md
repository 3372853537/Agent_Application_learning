# Week 1 · Day 3：函数、作用域与模块

## 今日目标

完成今天的学习后，你应该能够：

1. 使用 `def` 定义函数。
2. 正确区分参数、实参和返回值。
3. 使用位置参数、关键字参数和默认参数。
4. 为函数添加类型注解和 docstring。
5. 理解局部变量、全局变量和作用域。
6. 将一个长程序拆分成多个模块。
7. 使用 `if __name__ == "__main__"` 控制程序入口。
8. 把 Day 2 的任务统计器重构成函数化项目。

建议用时：4～5 小时。

---

## 0. Day 2 代码反馈

你的 Day 2 基础练习整体正确，说明已经掌握了容器、判断和循环的基本用法。

练习 7 中有一段可以优化：

```python
for score in scores:
    total = sum(scores)
```

`sum(scores)` 已经会遍历整个列表，因此外层 `for` 会让相同计算重复执行。改成：

```python
total = sum(scores)
average = total / len(scores)
```

今天开始要有意识地区分：

- “让程序跑通”。
- “让程序结构清楚、没有无效工作”。

---

## 1. 为什么需要函数

没有函数时，相同逻辑往往会重复出现：

```python
hours = 5
days = 6
print(hours * days)

hours = 3
days = 7
print(hours * days)
```

把计算封装成函数：

```python
def calculate_weekly_hours(hours_per_day: float, days_per_week: int) -> float:
    return hours_per_day * days_per_week


print(calculate_weekly_hours(5, 6))
print(calculate_weekly_hours(3, 7))
```

函数的价值：

- 给一段逻辑起名字。
- 避免重复代码。
- 把复杂问题拆成小问题。
- 方便单独测试和复用。
- 让主程序只表达业务流程。

判断是否应该提取函数，可以问：

1. 这段代码是否会重复？
2. 这段代码能否用一句话描述？
3. 这段代码是否可以独立测试？
4. 当前函数是否同时做了太多事情？

---

## 2. 函数的基本结构

```python
def greet(name: str) -> str:
    """根据姓名生成欢迎语。"""
    message = f"你好，{name}！"
    return message
```

各部分含义：

| 部分 | 示例 | 含义 |
|---|---|---|
| 函数名 | `greet` | 这段逻辑的名字 |
| 参数 | `name` | 函数接收的数据 |
| 参数类型 | `str` | 期望接收字符串 |
| 返回类型 | `-> str` | 期望返回字符串 |
| docstring | 三引号文本 | 描述用途、输入或输出 |
| `return` | `return message` | 将结果返回调用者 |

调用函数：

```python
result = greet("小明")
print(result)
```

注意：定义函数时不会执行函数体，只有调用时才会执行。

---

## 3. 参数与实参

函数定义中的名称叫参数：

```python
def calculate_total(hours: float, days: int) -> float:
    return hours * days
```

调用时传入的值叫实参：

```python
total = calculate_total(5.0, 6)
```

### 位置参数

根据位置匹配：

```python
calculate_total(5.0, 6)
```

### 关键字参数

根据名称匹配，可读性更高：

```python
calculate_total(hours=5.0, days=6)
```

### 默认参数

```python
def calculate_plan(hours: float, days: int = 6, weeks: int = 12) -> float:
    return hours * days * weeks
```

调用时可以省略有默认值的参数：

```python
print(calculate_plan(5.0))
print(calculate_plan(5.0, weeks=8))
```

没有默认值的参数必须放在有默认值参数之前。

---

## 4. return 与 print 的区别

只打印结果：

```python
def add_bad(a: int, b: int) -> None:
    print(a + b)
```

返回结果：

```python
def add(a: int, b: int) -> int:
    return a + b
```

返回值可以继续计算：

```python
result = add(2, 3)
double_result = result * 2
```

经验规则：

- 负责计算的函数优先 `return` 数据。
- 负责展示的函数才使用 `print()`。
- 不要让一个函数同时负责输入、计算、修改数据和展示全部工作。

函数没有显式 `return` 时，默认返回 `None`。

---

## 5. 提前返回

提前返回可以减少嵌套：

```python
def get_level(score: int) -> str:
    if score < 0 or score > 100:
        return "无效分数"

    if score >= 90:
        return "优秀"

    if score >= 60:
        return "通过"

    return "需要复习"
```

函数遇到 `return` 后立即结束，后面的代码不会继续执行。

---

## 6. 返回多个值

Python 可以返回多个值，实际返回的是 tuple：

```python
def get_progress(total: int, completed: int) -> tuple[int, float]:
    if total == 0:
        return 0, 0.0

    percentage = completed / total * 100
    return total - completed, percentage


remaining, percentage = get_progress(10, 4)
print(remaining)
print(percentage)
```

---

## 7. 作用域

函数内部创建的变量通常是局部变量：

```python
def calculate() -> int:
    local_result = 10 + 20
    return local_result


# print(local_result)  # NameError
```

函数外部的变量是全局变量：

```python
course_name = "Python"


def show_course() -> None:
    print(course_name)
```

函数可以读取全局变量，但不要依赖函数偷偷修改全局状态：

```python
# 不推荐
total = 0


def add_total(value: int) -> None:
    global total
    total += value
```

更清楚的方式：

```python
def add_total(current_total: int, value: int) -> int:
    return current_total + value
```

这样函数的输入和输出都很明确，更容易测试。

---

## 8. 可变对象作为参数

list 和 dict 是可变对象。函数可以直接修改传入的对象：

```python
def add_task(tasks: list[str], title: str) -> None:
    tasks.append(title)


task_list: list[str] = []
add_task(task_list, "学习函数")
print(task_list)
```

这种修改有时是有意的，但函数名和 docstring 必须说明行为。

不要把可变对象直接写成默认值：

```python
# 不推荐：多次调用会共用同一个列表
def add_bad(title: str, tasks: list[str] = []) -> list[str]:
    tasks.append(title)
    return tasks
```

今天只需记住：默认参数优先使用字符串、数字、布尔值或 `None`，暂时不要使用 `[]`、`{}`。

---

## 9. 模块与 import

一个 `.py` 文件就是一个 Python 模块。

例如：

```text
task_tracker/
├── __init__.py
├── main.py
├── operations.py
└── seed_data.py
```

在 `main.py` 中导入其他模块的函数：

```python
from task_tracker.operations import list_tasks
from task_tracker.seed_data import create_initial_tasks
```

从项目根目录使用 `-m` 运行包中的模块：

```bash
python -m week01.day03.task_tracker.main
```

相比直接运行 `python main.py`，`python -m` 能让 Python 按包结构正确处理导入路径。

---

## 10. 程序入口

```python
def main() -> None:
    print("程序开始")


if __name__ == "__main__":
    main()
```

含义：

- 直接运行当前模块时，调用 `main()`。
- 当前模块被其他模块导入时，不自动运行 `main()`。

这样其他文件可以安全导入函数，不会意外启动交互式菜单。

---

## 11. 第一阶段：运行函数示例

先阅读 `examples.py`，预测输出，再运行：

```bash
cd "/Users/xiaodezaidemacbook/Desktop/研0/研0---agent开发学习/Agent_Application_learning"
source week01/day01/.venv/bin/activate
python week01/day03/examples.py
```

修改参数和输入值，观察返回结果如何变化。

---

## 12. 第二阶段：完成 8 道函数练习

打开 `exercises.py`，完成所有 `TODO`：

```bash
python week01/day03/exercises.py
```

要求：

- 每个函数都写参数类型和返回类型。
- 计算函数应返回结果，不直接打印。
- 函数名使用动词开头，如 `calculate_`、`get_`、`filter_`。
- 不在函数中修改无关的全局变量。

---

## 13. 第三阶段：重构任务统计器

项目目录：

```text
week01/day03/task_tracker/
├── __init__.py
├── main.py
├── operations.py
└── seed_data.py
```

模块职责：

| 模块 | 职责 |
|---|---|
| `seed_data.py` | 创建初始任务数据 |
| `operations.py` | 查看、添加、完成和统计任务 |
| `main.py` | 显示菜单、获取选择、调用对应函数 |

运行：

```bash
python -m week01.day03.task_tracker.main
```

### 必须实现的函数

```python
display_tasks(tasks) -> None
add_task(tasks, title, category, hours) -> bool
mark_task_completed(tasks, task_number) -> bool
calculate_statistics(tasks) -> dict[str, object]
display_statistics(statistics) -> None
```

### 设计要求

- `main.py` 中不直接编写统计循环。
- `calculate_statistics()` 不使用 `print()`，只返回数据。
- `display_statistics()` 只展示，不修改数据。
- 添加空标题时返回 `False`。
- 任务序号不存在时返回 `False`。
- 空任务列表不能导致除零或索引错误。

---

## 14. Git 提交

完成后运行：

```bash
git status
git diff
git add week01/day02 week01/day03 大模型Agent开发实习-12周学习计划.md
git status
git commit -m "learn: practice Python functions and modules"
git log --oneline -5
```

提交前确认 `.venv` 和 `__pycache__` 没有进入暂存区。

---

## 15. 今日自测

不查资料回答：

1. 参数和实参有什么区别？
2. `return` 和 `print()` 有什么区别？
3. 没有 `return` 的函数返回什么？
4. 位置参数和关键字参数有什么区别？
5. 默认参数有什么作用？
6. 为什么不建议使用 `[]` 作为默认参数？
7. 局部变量和全局变量有什么区别？
8. 一个函数直接修改传入的 list 后，调用者的 list 会变化吗？
9. 一个 `.py` 文件为什么可以叫模块？
10. `if __name__ == "__main__"` 解决什么问题？
11. `python -m package.module` 与直接运行文件有什么区别？
12. 为什么计算和展示最好拆成两个函数？

至少清楚回答 10 题，再进入 Day 4。

---

## 今日完成清单

- [ ] 修正 Day 2 练习 7 的重复计算。
- [ ] 阅读并运行 `examples.py`。
- [ ] 完成 `exercises.py` 的 8 道函数练习。
- [ ] 完成模块化任务统计器。
- [ ] 可以从项目根目录使用 `python -m` 启动。
- [ ] 无效标题和序号不会破坏任务数据。
- [ ] 完成 Git 提交。
- [ ] 回答 12 道自测题。

