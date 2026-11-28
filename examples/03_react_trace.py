"""03 | ReAct 轨迹：思考 -> 行动 -> 观察 -> 再思考。

运行：
    python examples/03_react_trace.py

这里的「模型」是一个手写策略函数，故意不隐藏任何东西：
你能看到每一步为什么选这个工具、拿到什么观察、下一步怎么变。
"""

from agentlearn_demo import Agent, Message, ModelReply, ScriptedModel, ToolCall, calculator, search_notes


def react_policy(messages: list[Message], tools) -> ModelReply:
    del tools
    last = messages[-1]

    if last.role == "user":
        return ModelReply(
            "先查部署笔记，看看发布前要确认什么。",
            [ToolCall("search_notes", {"query": "部署检查"})],
        )

    if last.role == "tool" and last.name == "search_notes":
        return ModelReply(
            "笔记提到了检查项。接下来算一下 3*(4+5)，验证工具链是否能连续工作。",
            [ToolCall("calculator", {"expression": "3*(4+5)"})],
        )

    if last.role == "tool" and last.name == "calculator":
        notes = next(
            message.content
            for message in reversed(messages)
            if message.name == "search_notes"
        )
        return ModelReply(
            "结论分两部分：\n"
            f"1. 部署检查：{notes}\n"
            f"2. 计算结果：{last.content}"
        )

    return ModelReply("没有更多可执行的步骤。")


def main() -> None:
    agent = Agent(
        model=ScriptedModel(react_policy),
        tools=[search_notes, calculator],
        system_prompt="每一步只做一个动作；拿到观察后再决定下一步。",
        max_steps=6,
    )

    result = agent.run("查一下部署检查笔记，然后计算 3*(4+5)。")

    print("最终回答：")
    print(result.answer)
    print("\n完整轨迹：")
    for event in result.trace:
        print(f"  [{event.step}] {event.kind}: {event.detail}")

    assert "健康检查" in result.answer
    assert "27" in result.answer
    assert any(event.kind == "tool_call" for event in result.trace)


if __name__ == "__main__":
    main()
