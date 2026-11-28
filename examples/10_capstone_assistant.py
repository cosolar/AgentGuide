"""10 | 综合实战：知识库 + 计算 + 审批 + 轨迹。

运行：
    python examples/10_capstone_assistant.py

同一条退款请求，走三种路径：
1. 先查政策，回答「能不能退」；
2. 没有审批令牌时执行退款，被外部策略拒绝；
3. 有审批令牌时执行退款，返回 mock 结果。

它把前面九章的零件收在一处：检索、工具、循环、权限、验证与可观测轨迹。
"""

from __future__ import annotations

import re

from agentlearn_demo import (
    Agent,
    BM25Retriever,
    DEFAULT_DOCUMENTS,
    Message,
    ModelReply,
    PermissionDenied,
    ScriptedModel,
    ToolCall,
    calculator,
    make_knowledge_tool,
    make_refund_tool,
)


class CapstoneModel:
    def complete(self, messages: list[Message], tools) -> ModelReply:
        del tools
        last = messages[-1]

        if last.role == "tool":
            if last.content.startswith("[tool-error]"):
                return ModelReply(f"这次操作没有执行成功：\n{last.content}")
            if last.name == "search_knowledge":
                return ModelReply(f"根据知识库：\n{last.content}")
            return ModelReply(f"执行结果：{last.content}")

        if last.role != "user":
            return ModelReply("结束。")

        text = last.content
        if "发起退款" in text or "执行退款" in text:
            order = re.search(r"订单\s*([A-Za-z0-9-]+)", text)
            amount = re.search(r"(\d+(?:\.\d+)?)\s*元", text)
            if not order or not amount:
                return ModelReply("请提供订单号和退款金额。")
            return ModelReply(
                "尝试执行退款。",
                [
                    ToolCall(
                        "issue_refund",
                        {"order_id": order.group(1), "amount": float(amount.group(1))},
                    )
                ],
            )

        if "退款" in text:
            return ModelReply(
                "先查退款政策。",
                [ToolCall("search_knowledge", {"query": "退款政策 超过7天"})],
            )

        if "计算" in text:
            return ModelReply(
                "调用计算器。",
                [ToolCall("calculator", {"expression": "99*0.8"})],
            )

        return ModelReply("我可以查询退款政策、计算金额，或在审批后执行退款。")


def build_agent(approved: bool) -> Agent:
    retriever = BM25Retriever(DEFAULT_DOCUMENTS)

    def before_tool(call: ToolCall) -> None:
        if call.name == "issue_refund" and not approved:
            raise PermissionDenied("退款需要人工审批，当前没有审批令牌")

    return Agent(
        model=CapstoneModel(),
        tools=[
            make_knowledge_tool(retriever),
            calculator,
            make_refund_tool(approved),
        ],
        system_prompt="先查政策；执行退款必须有审批；所有结论都要能追溯到工具结果。",
        max_steps=6,
        before_tool=before_tool,
    )


def show(title: str, result) -> None:
    print(f"\n=== {title} ===")
    print(result.answer)
    for event in result.trace:
        if event.kind in {"tool_call", "tool_error", "tool_result"}:
            print(f"  [{event.step}] {event.kind}: {event.detail}")


def main() -> None:
    question = "订单 A100 签收 10 天，退款政策是什么？"
    execute = "请为订单 A100 发起退款 99 元。"

    policy_result = build_agent(approved=False).run(question)
    denied_result = build_agent(approved=False).run(execute)
    approved_result = build_agent(approved=True).run(execute)

    show("先查政策", policy_result)
    show("无审批执行", denied_result)
    show("有审批执行", approved_result)

    assert "kb-refund" in policy_result.answer
    assert "审批" in denied_result.answer
    assert "已为订单 A100" in approved_result.answer
    assert "99.00" in approved_result.answer


if __name__ == "__main__":
    main()
