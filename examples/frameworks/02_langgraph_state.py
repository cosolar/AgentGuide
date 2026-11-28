"""LangGraph 1.x：用 StateGraph 表达带条件边和循环的状态机。

运行（需要先安装 examples/frameworks/requirements.txt）：
    python examples/frameworks/02_langgraph_state.py

这个例子把“写作—审阅—修订”做成图：
review 根据 revisions 决定继续 revise，还是进入 publish。
"""

from __future__ import annotations

from typing import TypedDict

try:
    from langgraph.checkpoint.memory import InMemorySaver
    from langgraph.graph import END, START, StateGraph
except ImportError as exc:  # pragma: no cover - 仅在未安装依赖时触发
    print(f"SKIP: 未安装 LangGraph 依赖（{exc}）。请先安装 examples/frameworks/requirements.txt")
    raise SystemExit(0) from None


class WritingState(TypedDict):
    draft: str
    revisions: int
    published: bool
    notes: list[str]


def draft_node(state: WritingState) -> dict:
    return {"draft": "Agent 是能感知环境并采取行动的系统。", "revisions": 0, "notes": []}


def review_node(state: WritingState) -> dict:
    revisions = state["revisions"] + 1
    notes = [
        *state["notes"],
        f"第 {revisions} 轮审阅：当前正文 {len(state['draft'])} 字，补充例证。",
    ]
    return {"revisions": revisions, "notes": notes}


def revise_node(state: WritingState) -> dict:
    return {"draft": state["draft"] + " 例如：它可以根据工具返回结果决定下一步。"}


def publish_node(state: WritingState) -> dict:
    return {"published": True}


def route_after_review(state: WritingState) -> str:
    return "publish" if state["revisions"] >= 2 else "revise"


def build_graph():
    graph = StateGraph(WritingState)
    graph.add_node("draft", draft_node)
    graph.add_node("review", review_node)
    graph.add_node("revise", revise_node)
    graph.add_node("publish", publish_node)

    graph.add_edge(START, "draft")
    graph.add_edge("draft", "review")
    graph.add_edge("revise", "review")
    graph.add_edge("publish", END)
    graph.add_conditional_edges(
        "review",
        route_after_review,
        {"revise": "revise", "publish": "publish"},
    )
    return graph.compile(checkpointer=InMemorySaver())


def main() -> None:
    app = build_graph()
    config = {"configurable": {"thread_id": "writing-demo"}}

    result = app.invoke(
        {"draft": "", "revisions": 0, "published": False, "notes": []},
        config,
    )

    print("最终状态：")
    for key, value in result.items():
        print(f"  {key}: {value!r}")

    snapshot = app.get_state(config)
    print(f"\n是否还有待执行节点：{snapshot.next}")

    history = list(app.get_state_history(config))
    print(f"检查点数量：{len(history)}")

    assert result["revisions"] == 2
    assert result["published"] is True
    assert result["draft"].endswith("决定下一步。")
    assert snapshot.next == ()
    assert len(history) >= 5


if __name__ == "__main__":
    main()
