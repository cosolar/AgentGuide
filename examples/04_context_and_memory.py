"""04 | 上下文与记忆：记住，不等于把历史无限堆进窗口。

运行：
    python examples/04_context_and_memory.py

前两轮保留完整轨迹；第三轮之前做一次摘要压缩，观察「关键事实还在，
但上下文变短」之后，Agent 还能不能答对。
"""

from agentlearn_demo import Agent, MemoryModel, Message


def context_chars(history: list[Message]) -> int:
    return sum(len(message.content) for message in history)


def compact(history: list[Message], keep_last: int = 2) -> list[Message]:
    """把较早的消息压成「关键事实 + 最近原文」。

    摘要不是把旧消息截短，而是保住后续决策还需要的事实：
    姓名、偏好、已确认的决定。丢失这些，压缩就只是遗忘。
    """
    if len(history) <= keep_last:
        return list(history)

    old = history[:-keep_last]
    facts = [
        message.content.strip()
        for message in old
        if "我叫" in message.content or "我喜欢" in message.content or "偏好" in message.content
    ]
    summary = "；".join(facts) if facts else f"早期 {len(old)} 条消息已省略"
    return [Message("system", f"关键事实：{summary}")] + list(history[-keep_last:])


def main() -> None:
    agent = Agent(
        model=MemoryModel(),
        system_prompt="你只能依据当前上下文回答；上下文没有的信息，不要编。",
        max_steps=3,
    )

    history: list[Message] = []
    questions = [
        "我叫林舟，我喜欢先看结论再读细节。",
        "我叫什么？",
        "请复述我的名字和偏好。",
        "再复述一次，确认压缩上下文后你还记得。",
    ]

    for index, question in enumerate(questions, start=1):
        before = context_chars(history)
        result = agent.run(question, history=history)
        history = result.messages[1:]  # 去掉每轮重新注入的 system prompt

        print(f"\n第 {index} 轮 | 上下文 {before} 字符 -> {context_chars(history)} 字符")
        print(f"Q: {question}")
        print(f"A: {result.answer}")

        if index == 3:
            history = compact(history)
            print(f"  [压缩] 压缩后上下文：{context_chars(history)} 字符")

    joined = "".join(item.content for item in history)
    assert "林舟" in joined
    assert "先看结论" in joined


if __name__ == "__main__":
    main()
