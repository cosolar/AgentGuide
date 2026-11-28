"""08 | 状态图：把「循环 + 分支 + 检查点」画出来。

运行：
    python examples/08_state_graph.py

示例流程：起草 -> 评审 -> （未通过）修改 -> 再评审 -> 发布。
每次节点执行后都留下一个检查点，所以出问题时能回答：
当时在哪个节点、状态是什么、下一步要去哪。
"""

from agentlearn_demo import END, StateGraph


def draft(state: dict) -> None:
    state["draft"] = "初稿：发布前需要健康检查。"
    state["revisions"] = 0


def review(state: dict) -> None:
    state["revisions"] += 1
    if state["revisions"] < 2:
        state["review"] = "缺少回滚脚本，退回修改。"
    else:
        state["review"] = "通过：检查项完整。"


def revise(state: dict) -> None:
    state["draft"] = state["draft"] + " 已补充回滚脚本与灰度比例。"


def publish(state: dict) -> None:
    state["published"] = True


def main() -> None:
    graph = StateGraph()
    graph.add_node("draft", draft)
    graph.add_node("review", review)
    graph.add_node("revise", revise)
    graph.add_node("publish", publish)

    graph.set_entry("draft")
    graph.add_edge("draft", "review")
    graph.add_edge("revise", "review")
    graph.add_edge("publish", END)
    graph.add_conditional_edges(
        "review",
        lambda state: "publish" if state["revisions"] >= 2 else "revise",
        {"publish": "publish", "revise": "revise"},
    )

    compiled = graph.compile()
    result = compiled.run({"topic": "生产发布"})

    print("检查点：")
    for checkpoint in result.checkpoints:
        print(
            f"  step={checkpoint['step']} node={checkpoint['node']} "
            f"revisions={checkpoint['state'].get('revisions')} "
            f"published={checkpoint['state'].get('published', False)}"
        )

    print("\n最终状态：")
    for key, value in result.state.items():
        print(f"  {key}: {value}")

    assert result.status == "completed"
    assert result.state["published"] is True
    assert result.state["revisions"] == 2
    assert len(result.checkpoints) == 5


if __name__ == "__main__":
    main()
