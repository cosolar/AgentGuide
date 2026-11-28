# AgentLearn 示例代码

`01`—`10` 的核心示例只依赖 Python 标准库，不需要 API Key，也不访问网络。默认使用确定性的 `RuleBasedModel` / `ScriptedModel`，目的是把 Agent 的循环、工具、上下文、权限、评测与状态图完整跑通，而不是让模型「看起来很聪明」。

`frameworks/` 另外提供三份真实框架用例，分别装配 LangChain、LangGraph 与 AgentScope。它们用脚本模型代替真实 API，重点展示框架自己的 Agent 装配、状态图和工具调用写法；安装依赖后可以直接运行。

真实模型适配只需要实现一个方法：

```python
def complete(messages, tools) -> ModelReply:
    ...
```

然后把它传给 `Agent(model=...)`。其余的工具执行、轨迹记录、权限钩子与验证逻辑不变。

## 运行

```bash
# 一次跑完 10 个核心示例
python examples/run_all.py

# 跑单元测试
python -m unittest discover -s examples/tests -v

# 单独运行某个示例
python examples/01_hello_agent.py
```

要求 Python 3.12+。

## 示例地图

| 文件 | 对应教程 | 你会看到什么 |
|:--|:--|:--|
| `01_hello_agent.py` | 1.1—1.3 | 最小 Agent 循环：系统提示、用户消息、模型回复、轨迹 |
| `02_tool_calling.py` | 2.1 | 模型选工具、传参数，工具在模型之外执行 |
| `03_react_trace.py` | 1.4、5.1 | 思考—行动—观察—再思考，以及完整的 ReAct 轨迹 |
| `04_context_and_memory.py` | 5.2—5.3 | 上下文追加、关键事实摘要、压缩后仍能答对 |
| `05_rag_minimal.py` | 7.1—7.4 | BM25 检索、来源编号、先找证据再回答 |
| `06_multi_agent.py` | 8.1—8.3 | 协调者分派、子 Agent 隔离、产物汇总 |
| `07_guardrails.py` | 6.1—6.3 | 提示注入、路径沙箱、外部权限钩子、答案验证 |
| `08_state_graph.py` | 5.1、5.4 | 节点、条件边、循环、检查点 |
| `09_evaluation.py` | 6.5 | 边界集与保留集，避免「修好一个、弄坏一个」 |
| `10_capstone_assistant.py` | 10.1 | 知识库 + 计算 + 审批 + 轨迹的综合最小系统 |

## 框架示例（可选依赖）

| 文件 | 框架 | 你会看到什么 |
|:--|:--|:--|
| `frameworks/01_langchain_agent.py` | LangChain 1.5 | `create_agent` 装配模型与工具，`AIMessage.tool_calls` → `ToolMessage` → 最终回答的完整消息链 |
| `frameworks/02_langgraph_state.py` | LangGraph 1.2 | `StateGraph`、条件边、循环、`InMemorySaver` 检查点与状态历史 |
| `frameworks/03_agentscope_agent.py` | AgentScope 2.0 | 异步 `Agent.reply()`、`Toolkit`/`FunctionTool` 注册、工具权限决策与工具结果回填 |

```bash
# 建议单独建虚拟环境，避免污染核心示例
python -m venv .venv-frameworks
# Windows
.venv-frameworks\Scripts\activate
# macOS / Linux
source .venv-frameworks/bin/activate

pip install -r examples/frameworks/requirements.txt

# 一次跑完三份框架用例
python examples/run_frameworks.py

# 只跑其中一份
python examples/frameworks/01_langchain_agent.py
```

未安装框架依赖时，这些脚本会打印 `SKIP` 并以 0 退出；`run_frameworks.py` 会分别统计通过、跳过和失败，不会把「跳过」算成「通过」。

## 共享运行时

`agentlearn_demo/` 不是教程正文，而是示例共用的一套最小骨架：

- `types.py`：消息、工具调用、模型回复、轨迹事件
- `runtime.py`：Agent 循环、工具执行、错误回填、步数上限
- `llm.py`：确定性的规则模型与脚本模型
- `tools.py`：计算器、天气、笔记、文件读取、退款审批
- `rag.py`：BM25 检索与知识库工具
- `graph.py`：节点、条件边、检查点

它刻意不追求生产级完备：没有重试、并发、持久化存储和真实模型接入。这些属于教程第 4—9 章讨论的 Harness 机制，示例只保留理解主线所需的最小实现。
