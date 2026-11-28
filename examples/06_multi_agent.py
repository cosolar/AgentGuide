"""06 | 多 Agent：协作不是多开几个模型，而是把职责与上下文分开。

运行：
    python examples/06_multi_agent.py

协调者只做两件事：把研究任务交给 researcher，把写作任务交给 writer。
每个子 Agent 有自己的系统提示、工具与轨迹；协调者只看它们返回的产物。
"""

from agentlearn_demo import Agent, Message, ModelReply, ScriptedModel, Tool, ToolCall, search_notes, tool


def researcher_policy(messages: list[Message], tools) -> ModelReply:
    del tools
    last = messages[-1]
    if last.role == "user":
        return ModelReply("先查部署笔记。", [ToolCall("search_notes", {"query": "部署检查"})])
    if last.role == "tool":
        return ModelReply(f"研究结果：\n{last.content}")
    return ModelReply("研究结束。")


def writer_policy(messages: list[Message], tools) -> ModelReply:
    del tools
    last = messages[-1]
    if last.role == "user":
        source = last.content.split("素材：", 1)[-1].strip()
        return ModelReply(
            "发布说明（草稿）：\n"
            "1. 发布前完成健康检查、数据库迁移与回滚脚本确认；\n"
            "2. 先灰度再放量，观察错误率与延迟；\n"
            f"3. 本次写作依据：{source[:120]}"
        )
    return ModelReply("写作结束。")


def make_delegate(agents: dict[str, Agent]) -> Tool:
    @tool(name="delegate", description="把子任务交给指定角色，并返回该角色的最终答复。")
    def delegate(role: str, task: str) -> str:
        if role not in agents:
            raise ValueError(f"未知角色：{role}")
        return agents[role].run(task).answer

    return delegate


def main() -> None:
    researcher = Agent(
        model=ScriptedModel(researcher_policy),
        tools=[search_notes],
        system_prompt="你只负责查资料，不负责写最终文案。",
        max_steps=4,
    )
    writer = Agent(
        model=ScriptedModel(writer_policy),
        system_prompt="你只负责把素材写成可读的发布说明，不新增事实。",
        max_steps=3,
    )

    delegate_tool = make_delegate({"researcher": researcher, "writer": writer})

    def coordinator_policy(messages: list[Message], tools) -> ModelReply:
        del tools
        last = messages[-1]
        if last.role == "user":
            return ModelReply(
                "先让 researcher 整理部署检查要点。",
                [ToolCall("delegate", {"role": "researcher", "task": "整理部署检查要点"})],
            )
        if last.role == "tool" and last.name == "delegate":
            if last.content.startswith("研究结果"):
                return ModelReply(
                    "研究完成，交给 writer 写成发布说明。",
                    [
                        ToolCall(
                            "delegate",
                            {"role": "writer", "task": f"根据素材写发布说明。素材：{last.content}"},
                        )
                    ],
                )
            return ModelReply(f"最终交付：\n{last.content}")
        return ModelReply("协调结束。")

    coordinator = Agent(
        model=ScriptedModel(coordinator_policy),
        tools=[delegate_tool],
        system_prompt="你只负责分派任务与汇总，不直接查资料，也不直接写文案。",
        max_steps=6,
    )

    result = coordinator.run("给一次生产发布写一份简短说明。")

    print("协调者轨迹：")
    for event in result.trace:
        print(f"  [{event.step}] {event.kind}: {event.detail}")

    print("\n协调者最终回答：")
    print(result.answer)

    assert "发布说明" in result.answer
    assert "灰度" in result.answer
    assert len(result.trace) >= 2


if __name__ == "__main__":
    main()
