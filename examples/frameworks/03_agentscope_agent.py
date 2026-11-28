"""AgentScope 2.x：用 Agent + Toolkit 装配异步工具调用。

运行（需要先安装 examples/frameworks/requirements.txt）：
    python examples/frameworks/03_agentscope_agent.py

AgentScope 默认会就有副作用的工具向用户请求权限；示例里用
PermissionDecision(ALLOW) 显式放行，便于无人值守运行。
"""

from __future__ import annotations

import asyncio
import json
from typing import Any

try:
    from agentscope.agent import Agent
    from agentscope.credential import CredentialBase
    from agentscope.formatter import OpenAIChatFormatter
    from agentscope.message import Msg, TextBlock, ToolCallBlock, ToolResultBlock
    from agentscope.model import ChatModelBase, ChatResponse
    from agentscope.permission import PermissionBehavior, PermissionDecision
    from agentscope.tool import FunctionTool, ToolChunk, Toolkit
except ImportError as exc:  # pragma: no cover - 仅在未安装依赖时触发
    print(f"SKIP: 未安装 AgentScope 依赖（{exc}）。请先安装 examples/frameworks/requirements.txt")
    raise SystemExit(0) from None


class DummyCredential(CredentialBase):
    """本地脚本模型不需要真实凭证，但 ChatModelBase 要求一个凭证对象。"""

    @classmethod
    def get_chat_model_class(cls):
        return ScriptedChatModel


class DummyParameters(ChatModelBase.Parameters):
    """使用框架默认参数。"""


class ScriptedChatModel(ChatModelBase):
    """第一次返回工具调用，看到工具结果后返回最终文本。"""

    def __init__(self) -> None:
        super().__init__(
            credential=DummyCredential(),
            model="scripted",
            parameters=DummyParameters(),
            stream=False,
        )
        self.formatter = OpenAIChatFormatter()
        self.calls = 0

    async def _call_api(
        self,
        model_name: str,
        messages: list[Msg],
        tools: list[dict[str, Any]] | None = None,
        tool_choice: str | None = None,
        **kwargs: Any,
    ) -> ChatResponse:
        del model_name, tools, tool_choice, kwargs
        self.calls += 1

        blocks = [block for message in messages for block in message.content]
        if any(isinstance(block, ToolResultBlock) for block in blocks):
            return ChatResponse(
                content=[TextBlock(text="北京今天晴，6~15°C，北风 3 级。")],
                is_last=True,
            )

        return ChatResponse(
            content=[
                ToolCallBlock(
                    id="call_weather_1",
                    name="get_weather",
                    input=json.dumps({"city": "北京"}, ensure_ascii=False),
                )
            ],
            is_last=True,
        )


def get_weather(city: str) -> ToolChunk:
    """查询指定城市的当日天气。"""
    table = {
        "北京": "晴，6~15°C，北风 3 级",
        "上海": "多云，9~17°C，东南风 2 级",
    }
    return ToolChunk(content=[TextBlock(text=table.get(city, f"暂未收录 {city} 的天气数据。"))])


async def build_agent() -> tuple[Agent, ScriptedChatModel]:
    toolkit = Toolkit()
    await toolkit.add_tool(
        FunctionTool(
            func=get_weather,
            name="get_weather",
            description="查询指定城市的当日天气。",
            permission=PermissionDecision(
                behavior=PermissionBehavior.ALLOW,
                message="示例工具只读，允许直接执行。",
            ),
        )
    )
    model = ScriptedChatModel()
    agent = Agent(
        name="weather_assistant",
        system_prompt="先调用工具查天气，再根据工具结果回答。",
        model=model,
        toolkit=toolkit,
    )
    return agent, model


async def main() -> None:
    agent, model = await build_agent()
    reply = await agent.reply(
        Msg(name="user", content=[TextBlock(text="北京天气怎么样？")], role="user")
    )

    text = reply.get_text_content()
    print(f"最终回答：{text}")
    print(f"模型调用次数：{model.calls}")

    assert "晴" in text
    assert model.calls == 2


if __name__ == "__main__":
    asyncio.run(main())
