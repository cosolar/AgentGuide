"""示例代码共享的消息与工具类型。

这些类型刻意保持很小：它们只描述 Agent 循环真正需要的东西，
不依赖任何第三方框架，方便读者把注意力放在机制上。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

Role = Literal["system", "user", "assistant", "tool"]


@dataclass(frozen=True)
class ToolCall:
    """模型发起的一次工具调用。"""

    name: str
    arguments: dict[str, Any] = field(default_factory=dict)
    id: str = ""


@dataclass
class Message:
    """轨迹中的一条消息。"""

    role: Role
    content: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    tool_call_id: str | None = None
    name: str | None = None


@dataclass
class ModelReply:
    """模型一轮输出的最小表示。"""

    content: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)


@dataclass(frozen=True)
class ToolSpec:
    """暴露给模型的工具声明。"""

    name: str
    description: str
    parameters: dict[str, Any]


@dataclass
class TraceEvent:
    """一条可打印、可断言的运行轨迹。"""

    step: int
    kind: str
    detail: str


@dataclass
class RunResult:
    """一次 Agent 运行的完整结果。"""

    answer: str
    messages: list[Message]
    trace: list[TraceEvent]
    stopped_reason: str = "final"
