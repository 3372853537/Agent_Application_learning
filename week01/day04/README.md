# Week 1 · Day 4：文件、JSON、异常处理与类型注解

## 今日目标

完成今天的学习后，你应该能够：

1. 使用 `pathlib.Path` 表示和操作文件路径。
2. 使用 `with` 安全地打开、读取和写入文本文件。
3. 理解 Python 对象与 JSON 文本之间的转换。
4. 使用 `json.load()`、`json.dump()`、`json.loads()` 和 `json.dumps()`。
5. 捕获 `FileNotFoundError`、`JSONDecodeError` 和 `ValueError`。
6. 主动使用 `raise` 拒绝无效数据。
7. 使用类型别名、联合类型和 `None` 表达数据结构。
8. 完成一个使用 JSON 持久化的命令行任务管理器。

建议用时：4～5 小时。

> 你选择直接进入 Day 4。遇到函数拆分、参数、返回值或模块导入不熟时，再回看 Day 3 对应章节，不必先把 Day 3 全部做完。

---

## 1. 什么是持久化

Day 2 和 Day 3 的任务都只保存在内存中：

```python
tasks = [{"id": 1, "title": "学习 JSON", "completed": False}]
```

程序退出后，内存中的数据消失。把数据写入磁盘，下次启动时再读取，这叫持久化。

今天的完整数据流：

```text
启动程序
  ↓
读取 tasks.json
  ↓
JSON 文本转换为 Python list / dict
  ↓
添加、查看、完成或删除任务
  ↓
Python list / dict 转换为 JSON 文本
  ↓
写回 tasks.json
```

---

## 2. 使用 pathlib 表示路径

推荐使用 `pathlib.Path`，不要手动拼接 `/`：

```python
from pathlib import Path

data_dir = Path("week01/day04/data")
file_path = data_dir / "notes.txt"

print(file_path.name)      # notes.txt
print(file_path.suffix)    # .txt
print(file_path.exists())  # 文件是否存在
```

创建目录：

```python
data_dir.mkdir(parents=True, exist_ok=True)
```

- `parents=True`：缺少的父目录也一起创建。
- `exist_ok=True`：目录已经存在时不报错。

相对路径取决于运行程序时所在的工作目录。今天统一从仓库根目录运行命令，避免路径混乱。

---

## 3. 文本文件读写

### 写入文件

```python
from pathlib import Path

path = Path("week01/day04/data/message.txt")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text("你好，文件！\n", encoding="utf-8")
```

`write_text()` 会覆盖文件原来的全部内容。

### 读取文件

```python
content = path.read_text(encoding="utf-8")
print(content)
```

显式写出 `encoding="utf-8"`，可以减少不同操作系统上的中文乱码问题。

### 使用 with

```python
with path.open("a", encoding="utf-8") as file:
    file.write("追加一行\n")
```

离开 `with` 代码块后，文件会自动关闭。常见模式：

| 模式 | 用途 | 文件不存在 | 文件已存在 |
|---|---|---|---|
| `"r"` | 读取 | 报错 | 从头读取 |
| `"w"` | 写入 | 创建 | 清空后写入 |
| `"a"` | 追加 | 创建 | 在末尾写入 |

---

## 4. JSON 是文本格式

JSON 常用于配置文件、接口请求和数据存储。它和 Python 对象相似，但不是同一种东西。

```json
[
  {
    "id": 1,
    "title": "学习 JSON",
    "completed": false
  }
]
```

常见类型对应关系：

| JSON | Python |
|---|---|
| object | `dict` |
| array | `list` |
| string | `str` |
| number | `int` / `float` |
| true / false | `True` / `False` |
| null | `None` |

注意 JSON 使用小写的 `true`、`false`、`null`，而 Python 使用 `True`、`False`、`None`。

---

## 5. dumps / loads 与 dump / load

名字中带 `s` 的函数处理字符串：

```python
import json

task = {"title": "学习 JSON", "completed": False}

json_text = json.dumps(task, ensure_ascii=False, indent=2)
restored_task = json.loads(json_text)
```

不带 `s` 的函数处理已打开的文件对象：

```python
from pathlib import Path
import json

path = Path("week01/day04/data/tasks.json")
tasks = [{"id": 1, "title": "学习 JSON", "completed": False}]

with path.open("w", encoding="utf-8") as file:
    json.dump(tasks, file, ensure_ascii=False, indent=2)

with path.open("r", encoding="utf-8") as file:
    loaded_tasks = json.load(file)
```

- `ensure_ascii=False`：JSON 中直接保存中文，而不是 Unicode 转义序列。
- `indent=2`：使用缩进，让文件便于阅读和 Git 对比。

记忆方式：

```text
dumps：Python 对象 → JSON 字符串
loads：JSON 字符串 → Python 对象
dump：Python 对象 → JSON 文件
load：JSON 文件 → Python 对象
```

---

## 6. 异常是什么

异常表示程序运行时出现了不能按正常流程处理的情况：

```python
hours = float("abc")  # ValueError
```

如果不处理，程序会停止并输出 traceback。最基本的捕获方式：

```python
try:
    hours = float(input("计划时长："))
except ValueError:
    print("请输入数字，例如 1.5。")
else:
    print(f"已记录 {hours} 小时。")
finally:
    print("本次输入处理结束。")
```

- `try`：可能出错的最小代码范围。
- `except`：处理指定异常。
- `else`：没有异常时执行。
- `finally`：无论是否异常都会执行。

今天不要求每次都使用 `else` 和 `finally`，但要能解释它们。

不要写下面这种代码：

```python
try:
    ...
except Exception:
    pass
```

它会隐藏真正的程序错误。优先捕获你能够正确处理的具体异常。

---

## 7. 读取 JSON 时的三种正常情况

### 文件第一次还不存在

```python
try:
    text = path.read_text(encoding="utf-8")
except FileNotFoundError:
    tasks = []
```

对于第一次运行任务管理器，“没有数据文件”是正常情况，返回空列表即可。

### 文件存在，但 JSON 已损坏

```python
import json

try:
    tasks = json.loads(path.read_text(encoding="utf-8"))
except json.JSONDecodeError:
    print("数据文件不是有效 JSON。")
```

损坏的数据不应悄悄覆盖。今天的项目会把错误交给程序入口显示，并保持原文件不变。

### JSON 合法，但结构不符合预期

```python
if not isinstance(tasks, list):
    raise ValueError("任务数据必须是列表。")
```

“能够解析”不代表“业务数据有效”，所以解析后仍需要校验结构。

---

## 8. 主动 raise

函数发现调用者给了无效数据时，可以主动抛出异常：

```python
def parse_positive_hours(raw_value: str) -> float:
    hours = float(raw_value)
    if hours <= 0:
        raise ValueError("学习时长必须大于 0。")
    return hours
```

使用者决定如何展示错误：

```python
try:
    hours = parse_positive_hours("-2")
except ValueError as error:
    print(error)
```

这样“校验规则”和“终端展示”仍然保持分离。

---

## 9. 类型注解进阶

类型别名可以减少重复：

```python
Task = dict[str, object]


def load_tasks() -> list[Task]:
    ...
```

可能找不到结果时，可以使用联合类型：

```python
def find_task(tasks: list[Task], task_id: int) -> Task | None:
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None
```

`Task | None` 表示函数可能返回任务，也可能返回 `None`。调用者必须检查：

```python
task = find_task(tasks, 3)
if task is None:
    print("任务不存在")
```

类型注解能帮助阅读和静态检查，但 Python 默认不会在运行时自动阻止错误类型，因此仍需要输入校验。

---

## 10. 第一阶段：运行最小示例

从项目根目录运行：

```bash
cd "/Users/xiaodezaidemacbook/Desktop/研0/研0---agent开发学习/Agent_Application_learning"
source week01/.venv/bin/activate
python week01/day04/examples.py
```

运行后查看：

```bash
cat week01/day04/data/example_tasks.json
```

然后把 JSON 中的一个逗号删除，再运行程序，观察 `JSONDecodeError`。实验结束后恢复文件或删除它重新生成。

---

## 11. 第二阶段：完成 8 道练习

打开 `week01/day04/exercises.py`，完成全部 `TODO`：

```bash
python week01/day04/exercises.py
```

建议顺序：

1. 先完成字符串与 JSON 的互转。
2. 再完成文本文件和 JSON 文件的读写。
3. 最后处理异常、数据校验和查找。

不要用一个大 `try` 包住整个程序，只包住真正可能发生预期异常的语句。

---

## 12. 第三阶段：持久化任务管理器

项目目录：

```text
week01/day04/task_manager/
├── __init__.py
├── main.py        # 菜单、输入与错误展示
├── models.py      # Task 类型与任务创建
├── operations.py  # 添加、查找、完成和删除
└── storage.py     # JSON 加载与保存
```

启动：

```bash
python -m week01.day04.task_manager.main
```

数据默认写入：

```text
week01/day04/data/tasks.json
```

### 功能要求

- 添加任务：自动生成递增 ID，记录标题、状态和创建时间。
- 查看任务：空列表时给出友好提示。
- 完成任务：根据 ID 修改状态。
- 删除任务：根据 ID 删除任务。
- 每次修改成功后保存 JSON。
- 第一次运行没有文件时使用空列表。
- JSON 损坏时提示错误，不覆盖原数据。
- 非数字 ID 和无效菜单输入不会让程序崩溃。

### 模块边界

| 模块 | 可以做什么 | 不应该做什么 |
|---|---|---|
| `models.py` | 创建结构一致的新任务 | 读取终端输入 |
| `operations.py` | 修改内存中的任务列表 | 直接读写 JSON 文件 |
| `storage.py` | 加载、校验和保存数据 | 显示菜单 |
| `main.py` | 组织流程、输入和错误提示 | 重复实现底层循环 |

项目骨架中已写好菜单和部分辅助函数。请完成所有 `TODO`，不要直接改成一个大文件。

---

## 13. 必做错误实验

完成项目后，主动测试：

1. 删除 `tasks.json` 后启动程序。
2. 输入空标题。
3. 输入 `abc` 作为任务 ID。
4. 完成一个不存在的任务 ID。
5. 删除一个不存在的任务 ID。
6. 把 `tasks.json` 改成 `{broken` 后启动程序。
7. 把 `tasks.json` 改成 `{}` 后启动程序。
8. 添加中文任务，确认文件中没有乱码。

每次先预测应该发生什么，再实际运行。

---

## 14. 今日自测

不查资料回答：

1. 为什么程序退出后普通 list 中的数据会消失？
2. `"w"` 和 `"a"` 模式有什么区别？
3. 为什么文件操作推荐使用 `with`？
4. `json.dumps()` 和 `json.dump()` 有什么区别？
5. `json.loads()` 和 `json.load()` 有什么区别？
6. `ensure_ascii=False` 有什么作用？
7. 文件不存在和 JSON 损坏应该使用同一种处理方式吗？为什么？
8. 为什么不建议使用 `except Exception: pass`？
9. `raise ValueError(...)` 有什么作用？
10. `Task | None` 表达什么含义？
11. 为什么 JSON 解析成功后还需要验证顶层是不是 list？
12. 为什么业务操作函数不应该直接保存文件？

至少能清楚回答 10 题，再进入 Day 5。

---

## 今日完成清单

- [ ] 阅读并运行 `examples.py`。
- [ ] 完成 `exercises.py` 的 8 道练习。
- [ ] 完成任务管理器中的全部 `TODO`。
- [ ] 可以添加、查看、完成和删除任务。
- [ ] 退出后重新启动，任务仍然存在。
- [ ] 无效输入不会让程序崩溃。
- [ ] 完成 8 个错误实验。
- [ ] 回答 12 道自测题。
- [ ] 使用 Git 提交 Day 4。

建议提交命令：

```bash
git status
git diff
git add week01/day04
git commit -m "learn: practice files JSON and exceptions"
```

