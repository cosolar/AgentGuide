"""一个最小但完整的 Agent 运行时。

它只实现四件事：模型决策、工具执行、轨迹记录、步数上限。
权限校验与结果验证以钩子形式接入，方便在示例里演示 Harness 的边界。
"""

from __future__ import annotations

import inspect
import json
from dataclasses import dataclass
from typing import Any, Callable, Iterable

from .types import Message, ModelReply, RunResult, ToolCall, ToolSpec, TraceEvent


class ToolNotFoundError(RuntimeError):
    """模型调用了未声明的工具。"""


class PermissionDenied(RuntimeError):
    """工具调用被外部策略拒绝。"""


class MaxStepsExceeded(RuntimeError):
    """循环超过上限，防止 Agent 原地打转。"""


class VerificationError(RuntimeError):
    """最终答案没有通过外部验证。"""


_TYPE_MAP: dict[type, str] = {
    str: "string",
    int: "integer",
    float: "number",
    bool: "boolean",
}


def _type_schema(annotation: Any) -> dict[str, Any]:
    """把常见 Python 类型注解转成够用的 JSON Schema。"""
    if annotation is inspect.Parameter.empty:
        return {"type": "string"}

    origin = getattr(annotation, "__origin__", None)
    if origin in (list, tuple, set):
        args = getattr(annotation, "__args__", ())
        item = _type_schema(args[0]) if args else {"type": "string"}
        return {"type": "array", "items": item}

    return {"type": _TYPE_MAP.get(annotation, "string")}


def _build_parameters(func: Callable[..., Any]) -> dict[str, Any]:
    signature = inspect.signature(func)
    properties: dict[str, Any] = {}
    required: list[str] = []

    for name, parameter in signature.parameters.items():
        if name in {"self", "cls"}:
            continue
        properties[name] = _type_schema(parameter.annotation)
        if parameter.default is inspect.Parameter.empty:
            required.append(name)

    return {"type": "object", "properties": properties, "required": required}


@dataclass
class Tool:
    """模型可调用的一项能力。"""

    name: str
    description: str
    func: Callable[..., Any]
    parameters: dict[str, Any]

    @property
    def spec(self) -> ToolSpec:
        return ToolSpec(self.name, self.description, self.parameters)

    def invoke(self, arguments: dict[str, Any]) -> str:
        missing = [key for key in self.parameters.get("required", []) if key not in arguments]
        if missing:
            raise ValueError(f"缺少参数：{', '.join(missing)}")
        unexpected = [key for key in arguments if key not in self.parameters.get("properties", {})]
        if unexpected:
            raise ValueError(f"未知参数：{', '.join(unexpected)}")
        return str(self.func(**arguments))


def tool(
    _func: Callable[..., Any] | None = None,
    *,
    name: str | None = None,
    description: str | None = None,
) -> Tool | Callable[[Callable[..., Any]], Tool]:
    """把普通函数包装成工具，参数声明由类型注解自动生成。"""

    def decorate(func: Callable[..., Any]) -> Tool:
        tool_name = name or func.__name__
        tool_description = description or (inspect.getdoc(func) or "").strip()
        if not tool_description:
            raise ValueError(f"工具 {tool_name} 缺少描述")
        return Tool(tool_name, tool_description, func, _build_parameters(func))

    if _func is not None:
        return decorate(_func)
    return decorate


class Agent:
    """最小 Agent 循环。

    模型负责「下一步做什么」，Harness 负责「允许做什么、做完怎么记」。
    """

    def __init__(
        self,
        model: Any,
        tools: Iterable[Tool] | None = None,
        system_prompt: str = "",
        max_steps: int = 8,
        before_tool: Callable[[ToolCall], None] | None = None,
        verifier: Callable[[str, list[Message]], str | None] | None = None,
    ) -> None:
        self.model = model
        self.tools = {item.name: item for item in (tools or [])}
        self.system_prompt = system_prompt
        self.max_steps = max_steps
        self.before_tool = before_tool
        self.verifier = verifier

    def run(self, question: str, history: list[Message] | None = None) -> RunResult:
        messages: list[Message] = []
        if self.system_prompt:
            messages.append(Message("system", self.system_prompt))
        messages.extend(history or [])
        messages.append(Message("user", question))

        trace: list[TraceEvent] = []

        for step in range(1, self.max_steps + 1):
            reply = self.model.complete(messages, [item.spec for item in self.tools.values()])
            if not isinstance(reply, ModelReply):
                raise TypeError("model.complete 必须返回 ModelReply")

            assistant = Message(
                role="assistant",
                content=reply.content,
                tool_calls=list(reply.tool_calls),
            )
            messages.append(assistant)

            call_names = [call.name for call in reply.tool_calls]
            trace.append(
                TraceEvent(
                    step,
                    "model",
                    f"content={reply.content!r}; tools={call_names}",
                )
            )

            if not reply.tool_calls:
                answer = reply.content.strip()
                if self.verifier is not None:
                    issue = self.verifier(answer, messages)
                    if issue:
                        trace.append(TraceEvent(step, "verify", f"rejected: {issue}"))
                        messages.append(
                            Message("user", f"上一轮答案未通过校验：{issue}。请修正后重新回答。")
                        )
                        continue

                return RunResult(answer, messages, trace)

            for offset, raw_call in enumerate(reply.tool_calls, start=1):
                call = ToolCall(
                    name=raw_call.name,
                    arguments=dict(raw_call.arguments),
                    id=raw_call.id or f"call_{step}_{offset}",
                )
                trace.append(
                    TraceEvent(
                        step,
                        "tool_call",
                        f"{call.name} {json.dumps(call.arguments, ensure_ascii=False)}",
                    )
                )

                try:
                    if self.before_tool is not None:
                        self.before_tool(call)
                    selected = self.tools.get(call.name)
                    if selected is None:
                        raise ToolNotFoundError(f"未声明工具：{call.name}")
                    result = selected.invoke(call.arguments)
                except Exception as exc:  # 工具错误要回填给模型，而不是让循环崩掉
                    result = f"[tool-error] {type(exc).__name__}: {exc}"
                    trace.append(TraceEvent(step, "tool_error", result))

                messages.append(
                    Message(
                        role="tool",
                        content=result,
                        tool_call_id=call.id,
                        name=call.name,
                    )
                )
                trace.append(TraceEvent(step, "tool_result", f"{call.name}: {result}"))

        raise MaxStepsExceeded(f"超过最大步数 {self.max_steps}，已停止")
