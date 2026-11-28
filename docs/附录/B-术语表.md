# 附录 B 术语表

> 术语按首次出现章节排序。英文保留原词，便于对照官方文档。

## B.1 基础概念

| 术语 | 英文 | 含义 | 章节 |
|:--|:--|:--|:--|
| Agent | Agent | 能感知、决策、行动以完成目标的系统 | 1 |
| Harness | Harness | 模型之外的执行框架：循环、上下文、工具、状态、权限、评测 | 1 |
| 轨迹 | trajectory | 一次运行的完整步骤记录 | 1 |
| 自主性 | autonomy | Agent 自主决策的程度，L0–L4 | 1 |
| 工作流 | workflow | 人预先编排的确定性流程 | 1 |
| 工具调用 | tool call | 模型输出结构化动作，由程序执行 | 2 |
| 消息 | message | 模型输入输出的基本单位，含 role/content | 3 |
| 系统提示 | system prompt | 规定角色、边界、输出格式的指令 | 5 |
| 少样本 | few-shot | 在提示中给示例，引导输出格式 | 5 |
| 结构化输出 | structured output | 按 schema 约束模型输出 | 4 |

## B.2 推理与编排

| 术语 | 英文 | 含义 | 章节 |
|:--|:--|:--|:--|
| ReAct | ReAct | 交替推理与行动，边做边看 | 6 |
| Plan-Execute | Plan-Execute | 先计划再执行，可修订 | 6 |
| 反思 | reflection | 执行后自检并重试 | 6 |
| 思维树 | Tree of Thoughts | 多分支探索与评估 | 6 |
| 状态图 | state graph | 用节点与边描述流程 | 18 |
| 条件边 | conditional edge | 按状态选择下一节点 | 18 |
| 检查点 | checkpoint | 某一时刻的完整状态快照 | 13 |
| 子图 | subgraph | 作为节点复用的图 | 18 |
| 中断 | interrupt | 暂停等待人工输入 | 16 |
| 恢复 | resume | 从检查点继续执行 | 13 |

## B.3 上下文与记忆

| 术语 | 英文 | 含义 | 章节 |
|:--|:--|:--|:--|
| 上下文窗口 | context window | 模型单次可见的 token 上限 | 4 |
| 上下文工程 | context engineering | 装配、裁剪、压缩、缓存上下文 | 11 |
| 工作记忆 | working memory | 当前任务内的短期信息 | 12 |
| 情节记忆 | episodic memory | 过去事件与对话的记录 | 12 |
| 语义记忆 | semantic memory | 事实与知识的长期存储 | 12 |
| 程序性记忆 | procedural memory | 可复用的步骤与技能 | 12 |
| 压缩 | compaction | 把长历史压成短摘要 | 11 |
| 缓存 | prompt caching | 复用不变前缀，降低成本 | 11 |
| 检索增强 | RAG | 先检索再生成 | 23 |

## B.4 工具与执行

| 术语 | 英文 | 含义 | 章节 |
|:--|:--|:--|:--|
| 工具契约 | tool contract | 名称、参数、返回、错误的约定 | 10 |
| schema | schema | 参数/输出的结构定义 | 10 |
| 幂等 | idempotency | 重复执行不产生重复副作用 | 10 |
| 超时 | timeout | 单步/整体最长等待 | 9 |
| 取消 | cancellation | 主动终止运行 | 9 |
| 沙箱 | sandbox | 限制代码/网络/文件的执行环境 | 14 |
| 权限 | permission | 某会话可执行的动作集合 | 36 |
| 审批 | approval | 高风险动作需人确认 | 16 |
| HITL | human-in-the-loop | 人在关键节点介入 | 16 |

## B.5 多 Agent 与协议

| 术语 | 英文 | 含义 | 章节 |
|:--|:--|:--|:--|
| 编排 | orchestration | 分派任务、汇总结果 | 32 |
| Supervisor | supervisor | 调度型多 Agent 拓扑 | 30 |
| Handoff | handoff | 把任务与上下文交给另一个 Agent | 32 |
| 共享黑板 | blackboard | 多 Agent 共读共写的状态区 | 31 |
| 上下文隔离 | context isolation | 每个 Agent 只看自己该看的 | 31 |
| MCP | Model Context Protocol | 标准化工具/资源/提示接入 | 21 |
| A2A | Agent-to-Agent | 跨系统 Agent 委派与协作 | 22 |
| Agent Card | agent card | A2A 的能力与端点描述 | 22 |

## B.6 评测与运营

| 术语 | 英文 | 含义 | 章节 |
|:--|:--|:--|:--|
| 能力评测 | capability eval | 任务完成率、质量 | 40 |
| 轨迹评测 | trajectory eval | 步骤是否合理、是否绕路 | 40 |
| 回归集 | regression set | 防退化的固定用例 | 40 |
| LLM-as-judge | LLM judge | 用模型做评分 | 40 |
| 可观测性 | observability | trace、指标、日志、告警 | 41 |
| span | span | 一次可计时/可归属的操作 | 41 |
| 成本工程 | cost engineering | 预算、缓存、路由、批处理 | 46 |
| 数据飞轮 | data flywheel | 日志→反馈→评测集→改进 | 47 |
| 灰度 | canary | 小流量验证新版本 | 45 |
| 熔断 | circuit breaker | 依赖故障时快速失败 | 48 |

## B.7 使用建议

- 读中文文档时，遇到不确定的词，先查本表，再看首次出现章节。
- 写代码时，变量名尽量用英文术语（`checkpoint`、`trajectory`），注释用中文。
- 同一概念不要混用多个译名；本书统一用「上下文」「轨迹」「检查点」「人工介入」。