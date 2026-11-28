# 附录 D 论文与阅读地图

> 这不是一份穷举清单，而是一条按主题阅读的路线。每篇只写「为什么读、读完拿走什么」，不摘抄摘要。

## D.1 先读五篇：建立 Agent 的基本盘

| 论文 | 一句话价值 | 对应章节 |
|:--|:--|:--|
| ReAct: Synergizing Reasoning and Acting | 推理与行动交替，是多数 Agent 循环的原型 | 6、9 |
| Chain-of-Thought Prompting | 让模型把中间步骤写出来，复杂任务更稳 | 5、6 |
| Toolformer | 模型自学何时调用工具，理解工具调用的由来 | 10 |
| Reflexion | 用语言化反思替代梯度更新，把失败变成下次的经验 | 6、39 |
| Lost in the Middle | 长上下文中间段最容易被忽略，解释为什么要检索与重排 | 11、26 |

## D.2 规划与推理

| 论文 | 一句话价值 |
|:--|:--|
| Plan-and-Solve Prompting | 先计划再执行，减少一步错步步错 |
| Tree of Thoughts | 把推理变成搜索，适合有明确评估标准的任务 |
| Self-Refine | 同一模型自评自改，成本低但要防「护短」 |
| Least-to-Most Prompting | 把难题拆成由易到难的子问题 |

读这组时带着一个问题：**什么时候规划反而有害？** 答案是环境变化快、计划成本高、验证弱的时候。

## D.3 记忆与上下文

| 论文 | 一句话价值 |
|:--|:--|
| MemGPT | 把上下文当内存管理，分层与换入换出 |
| Generative Agents | 记忆流、反思、计划三件套，长期行为更像人 |
| Lost in the Middle | 证据放中间会被忽略，装配顺序影响结果 |
| Cache-Augmented Generation | 长上下文缓存能省成本，但有失效边界 |

## D.4 检索与知识

| 论文 | 一句话价值 |
|:--|:--|
| Dense Passage Retrieval | 双塔稠密检索的基础，理解 embedding 检索从哪来 |
| ColBERT | 迟交互，兼顾精度与效率，适合重排 |
| Self-RAG | 模型自己决定何时检索、检索结果是否可用 |
| GraphRAG | 用图结构组织实体关系，回答「全局性问题」 |
| RAGAS | 把 RAG 评测拆成忠实度、相关性、上下文质量 |

## D.5 多 Agent 与协作

| 论文 | 一句话价值 |
|:--|:--|
| AutoGen | 多 Agent 对话式协作的工程化起点 |
| Voyager | 终身学习 + 技能库，展示程序性记忆 |
| Society of Minds | 多角色辩论提升推理，但成本与收敛要管 |
| AgentBench | 用环境任务评测 Agent，而不是只评聊天 |

## D.6 安全与评测

| 论文 | 一句话价值 |
|:--|:--|
| Indirect Prompt Injection | 不可信内容里的指令会劫持 Agent，解释为什么要隔离数据与指令 |
| Constitutional AI | 用原则约束输出，理解「规则层」与「模型层」的分工 |
| HELM | 多维度评测框架，提醒单一指标会误导 |
| Trustworthy LLM Evaluation | 评测的可重复性、污染与偏差问题 |

## D.7 协议与工程

| 文档 | 一句话价值 |
|:--|:--|
| MCP Specification | 工具/资源/提示的标准接入方式 |
| A2A Specification | Agent 发现、任务委派、跨系统协作 |
| OpenTelemetry GenAI SemConv | Agent/LLM 的 trace 字段约定，做观测时对照 |

## D.8 阅读顺序建议

```text
第一遍（建立直觉）：ReAct → CoT → Toolformer → Reflexion → Lost in the Middle
第二遍（做 RAG）：DPR → ColBERT → Self-RAG → GraphRAG → RAGAS
第三遍（做多 Agent）：AutoGen → Society of Minds → AgentBench
第四遍（上线）：Indirect Prompt Injection → HELM → MCP/A2A 规范
```

读论文的方法：先读摘要与图，回答「它解决什么问题、用什么办法、在什么条件下失效」，再决定要不要读实验。**不要为了引用而读，要为了做决策而读。**