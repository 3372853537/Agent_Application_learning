"""Week 1 · Day 4 示例：文件、JSON 与异常处理。"""

import json
from pathlib import Path


DATA_DIR = Path(__file__).parent / "data"
EXAMPLE_FILE = DATA_DIR / "example_tasks.json"


def save_example_tasks(tasks: list[dict[str, object]], path: Path) -> None:
    """将任务以易读的 JSON 格式保存到指定路径。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def load_example_tasks(path: Path) -> list[dict[str, object]]:
    """读取任务；文件不存在时返回空列表，其他数据错误继续抛出。"""
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []

    if not isinstance(data, list):
        raise ValueError("JSON 顶层必须是列表。")

    return data


def parse_positive_hours(raw_value: str) -> float:
    """把字符串转换为正数时长，无效时抛出 ValueError。"""
    hours = float(raw_value)
    if hours <= 0:
        raise ValueError("学习时长必须大于 0。")
    return hours


def main() -> None:
    """运行 Day 4 最小示例。"""
    print("=== Python 对象与 JSON 字符串 ===")
    task = {"id": 1, "title": "学习 JSON", "completed": False}
    json_text = json.dumps(task, ensure_ascii=False, indent=2)
    print(json_text)
    print(json.loads(json_text)["title"])

    print("\n=== JSON 文件读写 ===")
    tasks = [
        {"id": 1, "title": "学习文件读写", "completed": True},
        {"id": 2, "title": "完成 JSON 练习", "completed": False},
    ]
    save_example_tasks(tasks, EXAMPLE_FILE)
    loaded_tasks = load_example_tasks(EXAMPLE_FILE)
    print(f"已从 {EXAMPLE_FILE} 读取 {len(loaded_tasks)} 个任务。")

    print("\n=== 捕获具体异常 ===")
    for raw_value in ["2.5", "abc", "-1"]:
        try:
            hours = parse_positive_hours(raw_value)
        except ValueError as error:
            print(f"输入 {raw_value!r} 失败：{error}")
        else:
            print(f"输入 {raw_value!r} 成功：{hours} 小时")


if __name__ == "__main__":
    main()

