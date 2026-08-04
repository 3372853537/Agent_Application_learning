# Week 1 · Day 1：运行环境、变量与基本数据类型

## 今日目标

完成今天的学习后，你应该能够：

1. 创建并激活 Python 虚拟环境。
2. 运行一个 `.py` 文件。
3. 理解变量以及 `str`、`int`、`float`、`bool` 四种基本类型。
4. 使用 `print()`、`input()`、类型转换和 f-string。
5. 使用 Git 保存第一个学习版本。

建议用时：3～4 小时。

---

## 任务 1：创建虚拟环境

打开终端并进入本目录：

```bash
cd "/Users/xiaodezaidemacbook/Desktop/研0/研0---agent开发学习/Agent_Application_learning/week01/day01"
```

创建虚拟环境：

```bash
python3.12 -m venv .venv
```

激活虚拟环境：

```bash
source .venv/bin/activate
```

检查当前 Python：

```bash
python --version
which python
```

预期结果：

- Python 版本以 `3.12` 开头。
- Python 路径中包含 `day01/.venv/bin/python`。

退出虚拟环境使用：

```bash
deactivate
```

### 为什么需要虚拟环境

不同项目可能依赖不同版本的第三方库。虚拟环境为每个项目提供独立的 Python 和依赖目录，避免项目之间相互影响。

---

## 任务 2：运行第一个 Python 程序

激活虚拟环境后运行：

```bash
python hello.py
```

然后打开 `hello.py`，修改姓名、目标和每天学习时间，再次运行。

重点观察：

- 文本需要使用引号。
- 整数不需要引号。
- `=` 表示把右侧的值赋给左侧变量。
- f-string 可以把变量插入字符串。

---

## 核心知识 1：变量

变量可以理解为“带名字的数据容器”：

```python
name = "小明"
age = 20
hours_per_day = 5.0
is_beginner = True
```

变量命名建议：

- 使用有意义的英文小写名称。
- 多个单词用下划线连接，如 `hours_per_day`。
- 不要使用 `list`、`str`、`print` 等内置名称作为变量名。
- Python 变量名区分大小写，`name` 和 `Name` 是两个变量。

---

## 核心知识 2：基本数据类型

| 类型 | 含义 | 示例 |
|---|---|---|
| `str` | 字符串/文本 | `"Agent"` |
| `int` | 整数 | `12` |
| `float` | 小数 | `3.5` |
| `bool` | 布尔值 | `True`、`False` |

使用 `type()` 可以查看值的类型：

```python
print(type("Agent"))
print(type(12))
print(type(3.5))
print(type(True))
```

注意：

```python
age = 20       # int
age = "20"     # str
```

它们看起来相似，但类型和可执行的操作不同。

---

## 核心知识 3：输入与类型转换

`input()` 得到的结果永远是字符串：

```python
age_text = input("请输入年龄：")
print(type(age_text))
```

需要计算时，先做类型转换：

```python
age = int(age_text)
next_year_age = age + 1
```

常用类型转换：

```python
int("12")
float("3.5")
str(100)
bool(1)
```

思考：如果执行 `int("十二")` 会发生什么？运行一次并阅读报错。

---

## 核心知识 4：运算与 f-string

```python
weeks = 12
hours_per_day = 5
days_per_week = 6
total_hours = weeks * hours_per_day * days_per_week

print(f"预计总学习时间：{total_hours} 小时")
```

常用运算符：

| 运算符 | 含义 |
|---|---|
| `+` | 加法或拼接字符串 |
| `-` | 减法 |
| `*` | 乘法 |
| `/` | 普通除法，结果通常为 `float` |
| `//` | 整除 |
| `%` | 取余数 |
| `**` | 幂运算 |

---

## 任务 3：完成练习

打开 `exercises.py`，完成标记为 `TODO` 的 6 道练习。

运行：

```bash
python exercises.py
```

完成标准：

- 程序能够正常运行到最后。
- 所有输出都使用变量计算，不能直接把答案写进 `print()`。
- 能解释每个变量的数据类型。

---

## 任务 4：完成今日小项目

打开 `study_card.py`，实现一个交互式学习计划卡片。

程序需要询问：

- 姓名。
- 学习目标。
- 每天学习小时数。
- 每周学习天数。

程序需要计算：

- 每周总学习时间。
- 12 周总学习时间。

预期交互示例：

```text
请输入姓名：小明
请输入学习目标：Agent 开发实习
每天学习几小时：5
每周学习几天：6

===== 12 周学习卡 =====
姓名：小明
目标：Agent 开发实习
每周投入：30.0 小时
12 周预计投入：360.0 小时
=======================
```

额外挑战：当用户输入的小时数不是数字时，给出友好提示，而不是显示一大段报错。异常处理将在本周后面系统学习，今天可以先查资料尝试。

---

## 任务 5：第一次 Git 提交

回到课程工作区根目录：

```bash
cd "/Users/xiaodezaidemacbook/Desktop/研0/研0---agent开发学习/Agent_Application_learning"
```

如果当前目录还不是 Git 仓库，初始化仓库：

```bash
git init
```

查看当前状态：

```bash
git status
```

虚拟环境不应该提交。确认项目根目录存在 `.gitignore`，且包含：

```gitignore
.venv/
__pycache__/
*.pyc
.env
```

然后提交 Day 1 内容：

```bash
git add .gitignore week01/day01
git status
git commit -m "learn: complete Python day 1 basics"
git log --oneline -5
```

执行 `git add` 后一定先运行 `git status`，确认没有密钥、虚拟环境或无关文件被加入。

---

## 今日自测

不查资料，口头回答：

1. `=` 在 Python 中表示什么？
    赋予的含义
2. `"12"` 和 `12` 有什么区别？  

3. `input()` 返回什么类型？
    str类型
4. 为什么 `int(input())` 可能报错？

5. f-string 解决了什么问题？
    可以让数据放在print中
6. 为什么不同 Python 项目要使用独立虚拟环境？
    因为为了防止各个包的版本混乱
7. `git add` 和 `git commit` 分别做什么？
    git add 是把文件加入暂存区，git commit 是把暂存区的内容提交到本地仓库。
    git push是更新github，git pull是更新本地仓库。
    git init是初始化仓库，git clone是克隆仓库git clone "仓库地址"。
    git status是查看状态，git log是查看提交记录，git diff是查看修改内容，git reset是撤销修改，git checkout是切换分支。
    git diff --staged是查看暂存区和上次提交的差异，git diff --cached是查看暂存区和工作区的差异。
    git branch是查看分支，git merge是合并分支，git rebase是变基，git stash是暂存修改，git tag是打标签，git switch是选择分支
    最常见的指令：
                git status
                git diff
                git add "文件名"
                git commit -m "说明"
                git pull
                git push
    q是退出

如果有 5 题以上能清楚回答，即可进入 Day 2。

---

## 今日完成清单

- [ ] 使用 Python 3.12 创建并激活 `.venv`。
- [ ] 成功运行并修改 `hello.py`。
- [ ] 完成 `exercises.py` 的 6 道练习。
- [ ] 完成 `study_card.py`。
- [ ] 阅读一次故意制造的类型转换报错。
- [ ] 检查 `.gitignore`。
- [ ] 完成第一次 Git 提交。
- [ ] 回答今日 7 道自测题。
