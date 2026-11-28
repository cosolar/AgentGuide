"""02 | 工具调用：把「知道」变成「做到」。

运行：
    python examples/02_tool_calling.py

模型只负责选择工具与参数；真正的计算和查询由工具完成。
这是 Agent 与 Chatbot 的第一条分界线：动作在模型之外执行。
"""

from agentlearn_demo import Agent, RuleBasedModel, calculator, get_weather


def show_result(title: str, result) -> None:
    print(f"\n=== {title} ===")
    print(result.answer)
    for event in result.trace:
        if event.kind in {"tool_call", "tool_result"}:
            print(f"  [{event.step}] {event.kind}: {event.detail}")


def main() -> None:
    agent = Agent(
        model=RuleBasedModel(),
        tools=[get_weather, calculator],
        system_prompt="先判断是否需要工具；需要时调用工具，不要凭空编造结果。",
        max_steps=5,
    )

    weather = agent.run("北京今天天气怎么样？")
    math = agent.run("帮我计算 (12+8)*3 等于多少。")

    show_result("天气", weather)
    show_result("计算", math)

    assert "晴" in weather.answer
    assert "60" in math.answer


if __name__ == "__main__":
    main()
