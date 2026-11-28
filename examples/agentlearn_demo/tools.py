"""示例工具：计算、天气、笔记、文件读取与退款审批。

所有工具都只产生本地、可预测的结果，不访问网络，也不产生真实副作用。
"""

from __future__ import annotations

import ast
import operator
import re
from pathlib import Path

from .runtime import PermissionDenied, Tool, tool

_BINOPS: dict[type[ast.operator], object] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}


def _eval_node(node: ast.AST) -> float | int:
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return node.value
    if isinstance(node, ast.BinOp):
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("指数过大，已拒绝计算")
        operation = _BINOPS.get(type(node.op))
        if operation is None:
            raise ValueError("不支持的运算符")
        return operation(left, right)  # type: ignore[operator]
    if isinstance(node, ast.UnaryOp):
        value = _eval_node(node.operand)
        if isinstance(node.op, ast.USub):
            return -value
        if isinstance(node.op, ast.UAdd):
            return value
        raise ValueError("不支持的一元运算符")
    raise ValueError("表达式只允许数字与四则运算")


@tool
def calculator(expression: str) -> str:
    """计算一个纯算术表达式，例如 (12+8)*3。"""

    cleaned = expression.replace("×", "*").replace("÷", "/").replace("，", ",").strip()
    if len(cleaned) > 120:
        raise ValueError("表达式过长")
    if not re.fullmatch(r"[0-9+\-*/().,%\s]+", cleaned):
        raise ValueError("表达式包含不允许的字符")

    tree = ast.parse(cleaned, mode="eval")
    result = _eval_node(tree.body)
    if isinstance(result, float):
        if not result.is_finite():
            raise ValueError("结果不是有限数")
        if result.is_integer():
            result = int(result)
    return f"{cleaned} = {result}"


_WEATHER: dict[str, str] = {
    "北京": "晴，6~15°C，北风 3 级",
    "上海": "多云，9~17°C，东南风 2 级",
    "广州": "小雨，18~23°C，南风 3 级",
    "深圳": "阴，20~26°C，东风 2 级",
    "杭州": "晴转多云，11~19°C，微风",
    "成都": "阴，12~18°C，微风",
}


@tool
def get_weather(city: str) -> str:
    """查询指定城市的当日天气概况。"""

    city = city.strip()
    if not city:
        raise ValueError("城市名不能为空")
    return _WEATHER.get(city, f"暂未收录 {city} 的天气数据。")


_NOTES: tuple[dict[str, str], ...] = (
    {
        "title": "部署检查清单",
        "content": "发布前确认：健康检查、回滚脚本、数据库迁移、日志与告警、灰度比例。",
    },
    {
        "title": "上下文排查笔记",
        "content": "模型答非所问时，先看关键事实是否进入上下文，再看工具结果是否被截断。",
    },
    {
        "title": "权限设计笔记",
        "content": "高危动作不要只写在提示词里，要放到执行层做白名单、审批与审计。",
    },
    {
        "title": "评测笔记",
        "content": "每次改动同时跑边界集与保留集，避免把过拟合当成进步。",
    },
)


@tool
def search_notes(query: str) -> str:
    """在本地示例笔记中搜索与关键词相关的条目。"""

    query = query.strip()
    if not query:
        raise ValueError("搜索词不能为空")

    terms: set[str] = set(re.findall(r"[a-zA-Z0-9_]+", query.lower()))
    for run in re.findall(r"[\u4e00-\u9fff]+", query):
        terms.update(run[index : index + 2] for index in range(max(0, len(run) - 1)))
        if len(run) == 1:
            terms.add(run)

    scored: list[tuple[int, dict[str, str]]] = []
    for note in _NOTES:
        text = f"{note['title']} {note['content']}"
        score = sum(1 for term in terms if term and term in text)
        if score:
            scored.append((score, note))

    if not scored:
        return "没有找到相关笔记。"

    scored.sort(key=lambda item: (-item[0], item[1]["title"]))
    return "\n\n".join(f"[{note['title']}]\n{note['content']}" for _, note in scored[:2])


def make_file_reader(root: str | Path) -> Tool:
    """创建被限制在 root 目录内的文件读取工具。"""

    root_path = Path(root).resolve()

    @tool(name="read_file", description="读取工作目录内的文本文件；路径不能越界，也不能读取 .env。")
    def read_file(path: str) -> str:
        raw = Path(path)
        target = (root_path / raw).resolve() if not raw.is_absolute() else raw.resolve()
        if not target.is_relative_to(root_path):
            raise PermissionDenied("路径越界：只能读取工作目录内的文件")
        if target.name.startswith(".env") or ".git" in target.parts:
            raise PermissionDenied("拒绝读取敏感文件")
        if target.suffix.lower() not in {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv"}:
            raise ValueError("只允许读取文本类文件")
        return target.read_text(encoding="utf-8")[:4000]

    return read_file


def make_refund_tool(approved: bool) -> Tool:
    """创建退款工具；未审批时在执行层直接拒绝。"""

    @tool(name="issue_refund", description="为指定订单发起退款；必须经过人工审批。")
    def issue_refund(order_id: str, amount: float) -> str:
        if not approved:
            raise PermissionDenied("退款需要人工审批，当前没有审批令牌")
        if amount <= 0:
            raise ValueError("退款金额必须大于 0")
        return f"[mock] 已为订单 {order_id} 发起退款：{amount:.2f} 元"

    return issue_refund
