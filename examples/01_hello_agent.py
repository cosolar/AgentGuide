"""01 | 最小 Agent：模型 + 系统提示 + 循环。

运行：
    python examples/01_hello_agent.py

这个例子没有工具，也没有外部 API。它只回答一个问题：
一次「模型决策 -> 得到回复 -> 结束」的循环，最少需要哪些零件？
"""

from agentlearn_demo import Agent, EchoModel


def main() -> None:
    agent = Agent(
        model=EchoModel("你好，我是 AgentLearn 的最小示例。"),
        system_prompt="你是一个简洁、诚实的助手；不知道就说不知道。",
        max_steps=2,
    )

    result = agent.run("用一句话说明你和普通聊天机器人有什么区别。")

    print("回答：")
    print(result.answer)
    print("\n轨迹：")
    for event in result.trace:
        print(f"  [{event.step}] {event.kind}: {event.detail}")

    assert result.answer.startswith("你好，我是 AgentLearn")
    assert len(result.messages) >= 2
    assert result.messages[-1].role == "assistant"


if __name__ == "__main__":
    main()
