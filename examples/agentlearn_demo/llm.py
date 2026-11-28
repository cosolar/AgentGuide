"""确定性的示例模型。

这些类不是要模拟真实 LLM 的智能，而是把「模型在每一步如何决策」
变成可读、可测试的代码。换成真实模型时，只要实现同样的 `complete` 接口。
"""

from __future__ import annotations

import ast
import re
from typing import Any, Callable

from .types import Message, ModelReply, ToolCall, ToolSpec


class EchoModel:
    """最小模型：只复述用户输入。"""

    def __init__(self, greeting: str = "你好，我是最小 Agent。") -> None:
        self.greeting = greeting

    def complete(self, messages: list[Message], tools: list[ToolSpec]) -> ModelReply:
        del tools
        last = messages[-1] if messages else None
        if last is None or last.role != "user":
            return ModelReply(self.greeting)
        return ModelReply(f"{self.greeting} 你刚才说：{last.content}")


class ScriptedModel:
    """把决策写成函数，适合演示多步 ReAct 或多 Agent 编排。"""

    def __init__(self, policy: Callable[[list[Message], list[ToolSpec]], ModelReply]) -> None:
        self.policy = policy

    def complete(self, messages: list[Message], tools: list[ToolSpec]) -> ModelReply:
        return self.policy(messages, tools)


class RuleBasedModel:
    """按关键词选择工具，再根据工具结果组织回答。

    它只覆盖示例需要的场景：天气、计算、笔记、知识库。
    规则越简单，读者越容易看清「模型决策」与「工具执行」的边界。
    """

    CITIES = ("北京", "上海", "广州", "深圳", "杭州", "成都")

    def complete(self, messages: list[Message], tools: list[ToolSpec]) -> ModelReply:
        available = {item.name for item in tools}
        last = messages[-1] if messages else None

        if last is None:
            return ModelReply("没有输入。")

        if last.role == "tool":
            return self._answer_from_tool(last)

        if last.role != "user":
            return ModelReply("我在等待下一步输入。")

        text = last.content.strip()

        if "天气" in text and "get_weather" in available:
            city = next((item for item in self.CITIES if item in text), "北京")
            return ModelReply("", [ToolCall("get_weather", {"city": city})])

        expression = self._extract_expression(text)
        if expression and "calculator" in available:
            return ModelReply("", [ToolCall("calculator", {"expression": expression})])

        if "笔记" in text and "search_notes" in available:
            return ModelReply("", [ToolCall("search_notes", {"query": text})])

        if any(key in text for key in ("知识库", "退款", "发票", "保修")) and "search_knowledge" in available:
            return ModelReply("", [ToolCall("search_knowledge", {"query": text})])

        return ModelReply(f"我听到了：{text.rstrip('。！？!?')}。这个示例没有匹配到工具，所以只做文本回复。")

    @staticmethod
    def _extract_expression(text: str) -> str | None:
        """从自然语言里找出一个能解析的算术片段。"""
        candidates = [
            match.group(0).strip()
            for match in re.finditer(r"[0-9()][0-9\s+\-*/().%]*", text)
        ]
        for candidate in sorted(candidates, key=len, reverse=True):
            if not any(op in candidate for op in "+-*/%"):
                continue
            try:
                ast.parse(candidate, mode="eval")
            except SyntaxError:
                continue
            return candidate
        return None

    @staticmethod
    def _answer_from_tool(last: Message) -> ModelReply:
        if last.content.startswith("[tool-error]"):
            return ModelReply(f"工具执行失败，不能据此下结论。\n{last.content}")
        if last.name == "search_knowledge":
            return ModelReply(f"根据知识库结果：\n{last.content}")
        return ModelReply(f"根据工具结果：{last.content}")


class MemoryModel(RuleBasedModel):
    """在上下文里找事实，演示「记忆首先是上下文问题」。"""

    def complete(self, messages: list[Message], tools: list[ToolSpec]) -> ModelReply:
        last = messages[-1] if messages else None
        if last is None or last.role != "user":
            return super().complete(messages, tools)

        text = last.content
        if "我叫什么" in text or "复述" in text:
            name = self._find_name(messages)
            preference = self._find_preference(messages)
            if name and preference:
                return ModelReply(f"你叫{name}；你提到过：{preference}")
            if name:
                return ModelReply(f"你叫{name}。")
            return ModelReply("你还没有在本次对话里告诉我名字。")

        if "记住" in text:
            return ModelReply("记住了。我会在后续对话里继续使用这条信息。")

        return super().complete(messages, tools)

    @staticmethod
    def _find_name(messages: list[Message]) -> str | None:
        for message in reversed(messages):
            match = re.search(r"我叫([\u4e00-\u9fffA-Za-z0-9_]+)", message.content)
            if not match:
                continue
            name = match.group(1)
            if name.startswith("什么") or name in {"啥", "谁"}:
                continue
            return name
        return None

    @staticmethod
    def _find_preference(messages: list[Message]) -> str | None:
        for message in reversed(messages):
            match = re.search(r"我(?:喜欢|偏好)([^。！？\n]+)", message.content)
            if match:
                return f"喜欢{match.group(1).strip()}"
        return None


def tool_names(tools: list[ToolSpec]) -> list[str]:
    """小工具：打印或断言当前可用工具。"""
    return [item.name for item in tools]


def as_text(value: Any) -> str:
    """把任意工具返回值变成模型可读文本。"""
    return value if isinstance(value, str) else repr(value)
