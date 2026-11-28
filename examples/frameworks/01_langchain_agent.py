"""LangChain 1.x：用 create_agent 装配单 Agent。

运行（需要先安装 examples/frameworks/requirements.txt）：
    python examples/frameworks/01_langchain_agent.py

这里用自定义的 ScriptedChatModel 代替真实模型，避免 API Key：
第一次返回 tool_call，第二次根据 ToolMessage 组织最终回答。
"""

from __future__ import annotations

from typing import Any, Sequence

try:
    from langchain.agents import create_agent
    from langchain_core.language_models.chat_models import BaseChatModel
    from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
    from langchain_core.outputs import ChatGeneration, ChatResult
    from langchain_core.tools import tool
except ImportError as exc:  # pragma: no cover - 仅在未安装依赖时触发
    print(f"SKIP: 未安装 LangChain 依赖（{exc}）。请先安装 examples/frameworks/requirements.txt")
    raise SystemExit(0) from None


class ScriptedChatModel(BaseChatModel):
    """按顺序吐出预设 AIMessage 的假模型，用来演示真实 Agent 装配。"""

    responses: list[AIMessage]
    cursor: int = 0

    @property
    def _llm_type(self) -> str:
        return "scripted"

    def bind_tools(self, tools: Sequence[Any], **kwargs: Any) -> "ScriptedChatModel":
        del tools, kwargs
        return self

    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: Any = None,
        **kwargs: Any,
    ) -> ChatResult:
        del messages, stop, run_manager, kwargs
        if self.cursor >= len(self.responses):
            raise RuntimeError("ScriptedChatModel 的预设响应已用完")
        response = self.responses[self.cursor]
        self.cursor += 1
        return ChatResult(generations=[ChatGeneration(message=response)])


@tool
def get_weather(city: str) -> str:
    """查询指定城市的当日天气。"""
    table = {
        "北京": "晴，6~15°C，北风 3 级",
        "上海": "多云，9~17°C，东南风 2 级",
    }
    return table.get(city, f"暂未收录 {city} 的天气数据。")


def build_agent() -> Any:
    model = ScriptedChatModel(
        responses=[
            AIMessage(
                content="",
                tool_calls=[
                    {
                        "name": "get_weather",
                        "args": {"city": "北京"},
                        "id": "call_weather_1",
                        "type": "tool_call",
                    }
                ],
            ),
            AIMessage(content="北京今天晴，6~15°C，北风 3 级。"),
        ]
    )
    return create_agent(
        model=model,
        tools=[get_weather],
        system_prompt="先调用工具查天气，再根据工具结果回答。",
    )


def main() -> None:
    agent = build_agent()
    result = agent.invoke({"messages": [HumanMessage(content="北京天气怎么样？")]})

    print("消息轨迹：")
    for message in result["messages"]:
        name = type(message).__name__
        tool_calls = getattr(message, "tool_calls", None) or []
        print(f"  {name}: {message.content!r} tool_calls={len(tool_calls)}")

    final = result["messages"][-1].content
    print(f"\n最终回答：{final}")

    assert "晴" in final
    assert any(type(message).__name__ == "ToolMessage" for message in result["messages"])


if __name__ == "__main__":
    main()
