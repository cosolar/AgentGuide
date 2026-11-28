# 附录 C 框架 API 对照

> 同一个机制，三个框架的叫法不同。本附录按「机制 → 三框架实现」对照，方便迁移，不替代各框架文档。

## C.1 总表

| 机制 | LangChain 1.x | LangGraph 1.x | AgentScope |
|:--|:--|:--|:--|
| 模型 | `init_chat_model` | 节点内调用模型 | `model` 配置 |
| Agent 入口 | `create_agent` | 自建 `StateGraph` | `ReActAgent` |
| 工具 | `@tool` | 节点内执行 | `Toolkit` 注册 |
| 循环 | 内置循环 | 条件边 + 环 | ReAct 内循环 |
| 状态 | 消息列表 | `State` + reducer | `Memory` / 上下文 |
| 持久化 | checkpointer | `Checkpointer` | 运行时存储 |
| 人工介入 | `HumanInTheLoopMiddleware` | `interrupt` + `Command(resume)` | 消息暂停/人工节点 |
| 多 Agent | 子 Agent 工具化 | 子图 / 多节点 | `MsgHub` + pipeline |
| 流式 | `.stream()` | `.stream()` | 运行时事件 |

## C.2 最小 Agent

**LangChain**

```python
from langchain.agents import create_agent

agent = create_agent(
    model="openai:gpt-4.1-mini",
    tools=[],
    system_prompt="你是简洁的中文助手。",
)
result = agent.invoke({"messages": [{"role": "user", "content": "你好"}]})
```

**LangGraph**

```python
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class State(TypedDict):
    question: str
    answer: str

def answer_node(state: State) -> dict:
    return {"answer": f"收到：{state['question']}"}

g = StateGraph(State)
g.add_node("answer", answer_node)
g.add_edge(START, "answer")
g.add_edge("answer", END)
graph = g.compile()
```

**AgentScope**

```python
from agentscope.agent import ReActAgent
from agentscope.model import OpenAIChatModel
from agentscope.formatter import OpenAIChatFormatter
from agentscope.memory import InMemoryMemory

agent = ReActAgent(
    name="assistant",
    sys_prompt="你是简洁的中文助手。",
    model=OpenAIChatModel(model_name="gpt-4.1-mini"),
    formatter=OpenAIChatFormatter(),
    memory=InMemoryMemory(),
)
```

三者的差别：LangChain 把循环封装好；LangGraph 把循环画出来；AgentScope 把 Agent 作为消息参与者。

## C.3 工具

```python
# LangChain
from langchain_core.tools import tool

@tool
def add(a: int, b: int) -> int:
    """两数相加。"""
    return a + b
```

```python
# AgentScope（概念示意，按官方 Toolkit 文档调整）
from agentscope.tool import Toolkit

toolkit = Toolkit()
toolkit.register_tool_function(add)
```

工具契约的重点不在写法，而在：参数 schema、错误返回、幂等、权限。2.1 节是唯一事实源。

## C.4 状态与持久化

| 能力 | LangGraph | AgentScope |
|:--|:--|:--|
| 状态定义 | `TypedDict` / Pydantic | Memory / 运行时 |
| 保存 | `checkpointer` | 运行时存储 |
| 恢复 | `thread_id` + checkpoint | 会话恢复 |
| 人工暂停 | `interrupt` | 消息/流程暂停 |

LangGraph 的 `thread_id` 是会话主键；没有它，checkpoint 无法定位。

## C.5 多 Agent

- **LangGraph**：子图复用、Supervisor 节点、`Send` 并行。
- **AgentScope**：`MsgHub` 共享消息、`sequential_pipeline` 串行、`fanout_pipeline` 并行。
- **LangChain**：把子 Agent 包成工具，由主 Agent 调用。

选型建议：流程可控优先 LangGraph；角色消息密集优先 AgentScope；单 Agent 扩展优先 LangChain。

## C.6 人工介入

```python
# LangGraph 概念示意
from langgraph.types import interrupt, Command

def approval_node(state):
    decision = interrupt({"question": "是否批准退款？", "order_id": state["order_id"]})
    return {"approved": decision["approved"]}

# 恢复
graph.invoke(Command(resume={"approved": True}), config={"configurable": {"thread_id": "t1"}})
```

LangChain 用 `HumanInTheLoopMiddleware` 在工具调用前拦截；AgentScope 用消息暂停或人工节点。共同点是：**暂停必须可持久化，恢复必须带上下文。**

## C.7 迁移对照的用法

1. 先在第 9–16 章确定机制（循环、工具、上下文、状态）。
2. 再看目标框架对应哪一行。
3. 只迁移机制，不照搬 API 名称。
4. 用同一组评测用例跑迁移前后，确认行为一致。

框架会换，机制不会。把这张表当成词典，不要当成教程。