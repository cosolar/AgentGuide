"""05 | 最小 RAG：先检索，再回答。

运行：
    python examples/05_rag_minimal.py

这里没有向量数据库，也没有 embedding。BM25 只做一件事：
把查询和文档按词重叠打分，先让读者看清「检索」这一层。
真实系统可以换向量、混合检索或重排，但「先找证据，再组织答案」不变。
"""

from agentlearn_demo import Agent, BM25Retriever, DEFAULT_DOCUMENTS, RuleBasedModel, make_knowledge_tool


def main() -> None:
    retriever = BM25Retriever(DEFAULT_DOCUMENTS)

    print("检索演示：")
    for hit in retriever.search("订单超过 7 天还能退款吗", k=2):
        print(f"  {hit.document.id}  score={hit.score:.3f}  {hit.document.title}")

    agent = Agent(
        model=RuleBasedModel(),
        tools=[make_knowledge_tool(retriever)],
        system_prompt="回答前必须先查知识库；答案要带来源编号，找不到就说找不到。",
        max_steps=5,
    )

    result = agent.run("订单签收 10 天，还能退款吗？")

    print("\n回答：")
    print(result.answer)

    assert "kb-refund" in result.answer
    assert "人工审核" in result.answer
    assert any(event.kind == "tool_call" for event in result.trace)


if __name__ == "__main__":
    main()
