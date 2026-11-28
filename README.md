<div align="center">

<img src="./assets/agentlearn-logo.png" alt="AgentLearn 智能学习机器人 Logo" width="150" />

# 🤖 AgentLearn

> **AI Agent 从零开始构建智能体 —— 全面、系统的开源学习教程**

<p align="center">
  <a href="https://www.gnu.org/licenses/agpl-3.0.html">
    <img src="https://img.shields.io/badge/license-AGPL--3.0-blue.svg?style=flat-square" alt="License"/>
  </a>
  <a href="https://python.org">
    <img src="https://img.shields.io/badge/python-3.12%2B-green.svg?style=flat-square" alt="Python"/>
  </a>
  <a href="https://docs.langchain.com/oss/python/langchain/overview">
    <img src="https://img.shields.io/badge/langchain-v1.x-orange.svg?style=flat-square" alt="LangChain"/>
  </a>
  <a href="https://docs.langchain.com/oss/python/langgraph/overview">
    <img src="https://img.shields.io/badge/langgraph-v1.2%2B-purple.svg?style=flat-square" alt="LangGraph"/>
  </a>
  <a href="https://modelcontextprotocol.io">
    <img src="https://img.shields.io/badge/MCP-2026--07--28-8A2BE2.svg?style=flat-square" alt="MCP"/>
  </a>
  <a href="https://gitcode.com/mininote/AgentLearn/stars">
    <img src="https://img.shields.io/badge/⭐-Star%20Us-brightgreen?style=flat-square" alt="Stars"/>
  </a>
  <a href="https://gitcode.com/mininote/AgentLearn">
    <img src="https://img.shields.io/badge/📖-54%20sections-ff69b4?style=flat-square" alt="Docs"/>
  </a>
  <a href="https://docs.minims.cn/share/agentlearn" target="_blank">
    <img src="https://img.shields.io/badge/🇨🇳-国内访问-blue?style=flat-square" alt="国内访问"/>
  </a>
</p>

<img src="./assets/agentlearn-blueprint.png" alt="AgentLearn 学习蓝图：从核心原理到工程实战，构建真正可运行的智能体" width="100%" />

</div>

---

## 📖 教程简介

> **不是 API 说明书，而是一本讲清「为什么」的 Agent 工程书。**
>
> 打造你的第一个 AI Agent，从认知到生产，一步到位。
>
> 🌐 国内访问：https://docs.minims.cn/share/agentlearn

AgentLearn 是一本系统性的开源 AI Agent 教程，按 **4 部分、11 章、54 节** 组织。它不急着让你跑通第一个 Demo，而是先讲清 Agent 的行动原理、Harness 的机制边界，再进入知识、多 Agent、交付与综合实战。

> 📐 **先读 [教程大纲](./docs/教程大纲.md)** —— 全书结构、章节关系、阅读路径的总览。

- **先建立认知**：Agent 是什么、靠什么行动、工具与上下文如何接上
- **再拆开机制**：循环、状态、记忆、权限、验证、评测各自解决什么问题
- **最后进入实践**：知识检索、多 Agent、交付规模化、综合项目与选型

```text
🤖 AgentLearn 学习路径：

基础认知  →  Harness 理论  →  Harness 实践  →  选型与未来
  1—3 章        4—6 章           7—10 章          11 章
```

**核心主张：模型决定上限，Harness 决定下限。**

每一章都挂在同一个运行环上：

```text
意图 → 上下文装配 → 模型推理 → 行动（工具 / 子 Agent） → 观察 → 终止 / 记忆
```

---

## 📊 项目仪表盘

<table>
<tr>
<td align="center" width="33%" valign="middle">
📚 <b>教程结构</b><br>
4 部分 · 11 章 · 54 节
</td>
<td align="center" width="33%" valign="middle">
📝 <b>文档规模</b><br>
62 篇教程正文 · 约 134 万字
</td>
<td align="center" width="33%" valign="middle">
💻 <b>代码示例</b><br>
264 个文档代码块 · 13 个可运行示例
</td>
</tr>
<tr>
<td align="center" valign="middle">
🧠 <b>框架覆盖</b><br>
LangChain · LangGraph · AgentScope
</td>
<td align="center" valign="middle">
🔌 <b>协议覆盖</b><br>
MCP · A2A · 工具互操作
</td>
<td align="center" valign="middle">
🐍 <b>运行与许可</b><br>
Python 3.12+ · AGPL-3.0
</td>
</tr>
</table>

### ✨ 项目特色

<table>
<tr>
<td width="50%" valign="top">

**🎯 原理优先**<br>
先回答「为什么需要」，再给 API 与代码。

**🏗️ 架构视角**<br>
每章先给分层、对象关系与一次运行的完整时序。

**🧩 机制对照**<br>
LangChain / LangGraph / AgentScope 放回同一张六层表。

**⚠️ 失败模式**<br>
每个机制都写清症状、根因与定位层。

</td>
<td width="50%" valign="top">

**🚧 边界判断**<br>
明确什么时候该用、什么时候不该用。

**🧪 实验选读**<br>
实验用来验证结论，不替代论证。

**🧭 学习路径**<br>
基础、工程、实战三条路线，按目标选读。

**📐 结构统一**<br>
部分 → 章 → 节 → 小节，最多 3 层目录。

</td>
</tr>
</table>

---

## 📑 目录导航

> 11 章，按「认知 → 理论 → 实践 → 未来」推进。

| 部分 | 章 | 主题 | 入口 |
|:--|:--|:--|:--|
| **第一部分** | 1 | Agent 的行动之源 | [1.1 什么是 Agent](./docs/第一部分-Agent基础认知/第1章-Agent的行动之源/1.1-什么是Agent.md) |
| **第一部分** | 2 | Agent 的武装力量 | [2.1 工具系统](./docs/第一部分-Agent基础认知/第2章-Agent的武装力量/2.1-工具系统.md) |
| **第一部分** | 3 | 框架与运行时 | [3.1 LangChain](./docs/第一部分-Agent基础认知/第3章-框架与运行时/3.1-LangChain-单Agent的装配与运行.md) |
| **第二部分** | 4 | 从模型到 Harness | [4.1 LLM 与上下文](./docs/第二部分-Harness工程理论/第4章-从模型到Harness/4.1-LLM与上下文.md) |
| **第二部分** | 5 | Harness 的机制 | [5.1 循环控制](./docs/第二部分-Harness工程理论/第5章-Harness的机制/5.1-循环控制.md) |
| **第二部分** | 6 | Harness 的方法论 | [6.1 权限模型](./docs/第二部分-Harness工程理论/第6章-Harness的方法论/6.1-权限模型.md) |
| **第三部分** | 7 | 知识与检索 | [7.1 RAG 原理](./docs/第三部分-Harness工程实践/第7章-知识与检索/7.1-RAG原理.md) |
| **第三部分** | 8 | 多 Agent 协作 | [8.1 多 Agent 拓扑](./docs/第三部分-Harness工程实践/第8章-多Agent协作/8.1-多Agent拓扑.md) |
| **第三部分** | 9 | 交付与规模化 | [9.1 服务化](./docs/第三部分-Harness工程实践/第9章-交付与规模化/9.1-服务化.md) |
| **第三部分** | 10 | 综合实战 | [10.1 Capstone：企业知识助手](./docs/第三部分-Harness工程实践/第10章-综合实战/10.1-Capstone企业知识助手.md) |
| **第四部分** | 11 | 选型、产品与未来 | [11.1 选型](./docs/第四部分-未来展望与挑战/第11章-选型产品与未来/11.1-选型.md) |

---

## 🎯 学习目标

完成本教程后，你将能够：

| # | 能力 | 对应部分 |
|:-|:-----|:---------|
| ✅ | 解释 Agent 的行动循环、工具契约与上下文装配 | 第一部分 |
| ✅ | 判断一个任务该用 Workflow、单 Agent 还是多 Agent | 第一、二部分 |
| ✅ | 说清 LangChain、LangGraph、AgentScope 的架构差异与边界 | 第一部分 |
| ✅ | 用 Harness 的机制模型解释循环、记忆、权限与验证 | 第二部分 |
| ✅ | 设计 RAG 系统，并判断检索质量与知识库工程问题 | 第三部分 |
| ✅ | 组织多 Agent 协作，识别拓扑、通信与失败模式 | 第三部分 |
| ✅ | 把 Agent 交付到生产，处理成本、评测、可观测性与应急 | 第三部分 |
| ✅ | 做出有依据的框架选型与产品化判断 | 第四部分 |

---

## 📚 内容大纲

### 🟢 第一部分：Agent 基础认知

> 回答「Agent 靠什么行动」。先把单 Agent 的运行环、工具与框架运行时讲透。

| 章 | 主题 | 节 | 这一章解决什么 |
|:--|:--|:--|:--|
| [第 1 章](./docs/第一部分-Agent基础认知/第1章-Agent的行动之源/1.1-什么是Agent.md) | Agent 的行动之源 | 1.1—1.4 | 定义、第一个 Agent、拆开一次运行、推理架构 |
| [第 2 章](./docs/第一部分-Agent基础认知/第2章-Agent的武装力量/2.1-工具系统.md) | Agent 的武装力量 | 2.1—2.5 | 工具、MCP、任务分解、人机协作、执行环境 |
| [第 3 章](./docs/第一部分-Agent基础认知/第3章-框架与运行时/3.1-LangChain-单Agent的装配与运行.md) | 框架与运行时 | 3.1—3.5 | 三种运行时模型、框架对照、A2A 互操作 |

### 🔵 第二部分：Harness 工程理论

> 回答「为什么光有模型不够」。把 Harness 拆成可解释、可设计的机制。

| 章 | 主题 | 节 | 这一章解决什么 |
|:--|:--|:--|:--|
| [第 4 章](./docs/第二部分-Harness工程理论/第4章-从模型到Harness/4.1-LLM与上下文.md) | 从模型到 Harness | 4.1—4.4 | 模型边界、上下文、提示工程、接入与多模态 |
| [第 5 章](./docs/第二部分-Harness工程理论/第5章-Harness的机制/5.1-循环控制.md) | Harness 的机制 | 5.1—5.4 | 循环控制、上下文工程、记忆、状态与持久化 |
| [第 6 章](./docs/第二部分-Harness工程理论/第6章-Harness的方法论/6.1-权限模型.md) | Harness 的方法论 | 6.1—6.7 | 权限、注入、沙箱、验证、评测、可观测性、合规 |

### 🟠 第三部分：Harness 工程实践

> 回答「怎么把它做出来、交付出去」。从知识到协作，再到规模化。

| 章 | 主题 | 节 | 这一章解决什么 |
|:--|:--|:--|:--|
| [第 7 章](./docs/第三部分-Harness工程实践/第7章-知识与检索/7.1-RAG原理.md) | 知识与检索 | 7.1—7.7 | RAG 原理、切分、向量检索、高级 RAG、知识库工程 |
| [第 8 章](./docs/第三部分-Harness工程实践/第8章-多Agent协作/8.1-多Agent拓扑.md) | 多 Agent 协作 | 8.1—8.6 | 拓扑、通信、编排、角色、失败模式、研究小队 |
| [第 9 章](./docs/第三部分-Harness工程实践/第9章-交付与规模化/9.1-服务化.md) | 交付与规模化 | 9.1—9.6 | 服务化、容量、部署、成本、数据飞轮、应急 |
| [第 10 章](./docs/第三部分-Harness工程实践/第10章-综合实战/10.1-Capstone企业知识助手.md) | 综合实战 | 10.1—10.3 | 企业知识助手、审批型流程、多 Agent 小队 |

### 🟣 第四部分：未来展望与挑战

> 回答「怎么选、怎么产品化、还有什么没解决」。

| 章 | 主题 | 节 | 这一章解决什么 |
|:--|:--|:--|:--|
| [第 11 章](./docs/第四部分-未来展望与挑战/第11章-选型产品与未来/11.1-选型.md) | 选型、产品与未来 | 11.1—11.3 | 框架选型、从原型到产品、未解问题 |

---

## 🚀 三条阅读路径

| 路径 | 路线 | 适合谁 |
|:--|:--|:--|
| 🟢 **新手线** | 1.1—1.4 → 2.1 → 3.1 → 5.1—5.3 → 7.1—7.2 → 8.1 → 10.1 | 第一次系统学习 Agent |
| 🔵 **工程师线** | 5.1—5.4 → 3.1—3.3 → 7 → 6 → 9 | 有后端经验，想补 Harness 与交付 |
| 🟣 **架构师线** | 1.4 → 3 → 8 → 6 → 9 → 11 | 要做技术选型、平台设计或团队方案 |

> 不确定从哪开始？先读 [教程大纲](./docs/教程大纲.md)，再回到这里选路径。

---

## 🧭 每章怎么读

1. **先看章首的问题**：这一章要解决什么，不解决什么。
2. **再读原理与架构**：核心对象、分层、一次运行的完整生命周期。
3. **重点看失败模式**：每个机制至少有一个「怎么坏」的案例。
4. **最后看边界**：什么时候该用、什么时候不该用。
5. **实验按需做**：实验用来验证结论，不替代论证；读完原理再动手。

---

## 🛠️ 技术栈

| 类别 | 技术 | 版本 / 说明 |
|:----|:-----|:-----|
| 🐍 **语言** | [Python](https://python.org) | 3.12+ |
| 🧠 **核心框架** | [LangChain](https://docs.langchain.com/oss/python/langchain/overview) | v1.x（`create_agent` / 中间件 / 内容块） |
| 🔄 **工作流** | [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | v1.2+（状态图 / 检查点 / 中断） |
| 🤖 **Agent 运行时** | [AgentScope](https://github.com/agentscope-ai/agentscope) | 2.x（事件循环 / AgentState / 管道） |
| 🔌 **工具协议** | [MCP](https://modelcontextprotocol.io) / A2A | MCP 2026-07-28 / A2A v1.0 |
| 🗄️ **检索** | Chroma / FAISS / Qdrant / Milvus | 按项目需要选择 |
| 🔭 **可观测性** | LangSmith / Langfuse / OpenTelemetry | 轨迹、评测与线上观测 |
| 📦 **工程化** | uv / Ruff / Mypy / Pytest | 依赖、风格、类型与测试 |

---

## 🚀 运行示例

示例代码在 [`examples/`](./examples/README.md)。其中 `01`—`10` 是核心示例，**只依赖 Python 标准库，不需要 API Key，也不访问网络**；默认用确定性模型把循环、工具、上下文、权限、评测与状态图完整跑通，换成真实模型时只需要替换 `complete(messages, tools)` 这一层适配。

```bash
# 核心示例（零依赖）
python examples/run_all.py
python -m unittest discover -s examples/tests -v
```

`examples/frameworks/` 另有三份真实框架用例：LangChain 的 `create_agent`、LangGraph 的 `StateGraph` + 条件边 + 检查点、AgentScope 的异步 `Agent` + `Toolkit`。它们需要额外安装依赖：

```bash
python -m venv .venv-frameworks
.venv-frameworks\Scripts\activate        # Windows
# source .venv-frameworks/bin/activate   # macOS / Linux
pip install -r examples/frameworks/requirements.txt
python examples/run_frameworks.py
```

13 个示例从「最小循环」递进到「框架装配」与「综合助手」，每个文件都能单独运行，例如 `python examples/01_hello_agent.py`。框架用例在依赖缺失时会打印 `SKIP`，不会被误算为通过。

---

## 📁 项目结构

<details>
<summary><b>展开查看目录结构</b></summary>

```text
AgentLearn/
├── README.md                       # 项目说明（你在这里）
├── LICENSE                         # AGPL-3.0
├── assets/                         # README 视觉素材
├── examples/                       # 可运行示例（核心零依赖 + 可选框架用例）
│   ├── agentlearn_demo/            # 最小 Agent / 工具 / RAG / 状态图
│   ├── frameworks/                # LangChain / LangGraph / AgentScope 真实用例
│   ├── tests/                      # 示例回归测试
│   ├── run_frameworks.py           # 框架示例批量运行器
│   └── 01—10_*.py                  # 10 个按章节递进的零依赖示例
└── docs/                           # 教程正文
    ├── 教程大纲.md                  # 全书结构与阅读路径
    ├── 第一部分-Agent基础认知/
    │   ├── 第1章-Agent的行动之源/    # 1.1—1.4
    │   ├── 第2章-Agent的武装力量/    # 2.1—2.5
    │   └── 第3章-框架与运行时/       # 3.1—3.5
    ├── 第二部分-Harness工程理论/
    │   ├── 第4章-从模型到Harness/    # 4.1—4.4
    │   ├── 第5章-Harness的机制/      # 5.1—5.4
    │   └── 第6章-Harness的方法论/    # 6.1—6.7
    ├── 第三部分-Harness工程实践/
    │   ├── 第7章-知识与检索/         # 7.1—7.7
    │   ├── 第8章-多Agent协作/        # 8.1—8.6
    │   ├── 第9章-交付与规模化/       # 9.1—9.6
    │   └── 第10章-综合实战/          # 10.1—10.3
    ├── 第四部分-未来展望与挑战/
    │   └── 第11章-选型产品与未来/    # 11.1—11.3
    └── 附录/                         # A—F
```

目录约定：`docs/部分/章/正文.md`，最多 3 层；正文直接放在章目录下，不再往下分节目录。

</details>

---

## 🤝 贡献指南

欢迎修正错别字、补充案例、改进论证。提交前请确认：

- 章节仍然回答一个完整问题，不写成词条拼接；
- 机制先讲原理与架构，再给代码；
- 代码块可解析，不写真实 Key 与内部数据；
- 交叉引用统一用「N.x 节」，不写旧章号；
- 目录不超过 3 层，不新增章节 `README.md`。

```mermaid
graph LR
    A[Fork 仓库] --> B[创建分支]
    B --> C[提交修改]
    C --> D[推送分支]
    D --> E[Pull Request]
    E --> F[Review]
    F --> G[Merge 🎉]
```

---

## 📄 许可证

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-yellow.svg?style=for-the-badge)](https://www.gnu.org/licenses/agpl-3.0.html)

本项目采用 **GNU Affero General Public License v3.0（AGPL-3.0）**，详见 [LICENSE](LICENSE)。

在遵守 AGPL-3.0 条款的前提下，你可以：✅ 使用 · ✅ 修改 · ✅ 分发。

> 注意：AGPL-3.0 带有网络服务条款。如果你修改本项目并通过网络向用户提供服务，需要向这些用户提供对应的源代码。

---

## 🔗 相关资源

| 🧠 核心框架 | 🔌 协议标准 | 🌐 平台工具 |
|:-----------|:-----------|:-----------|
| [LangChain](https://docs.langchain.com/oss/python/langchain/overview) | [MCP](https://modelcontextprotocol.io) | [Dify](https://dify.ai/) |
| [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | [A2A](https://a2aproject.github.io/A2A/) | [Flowise](https://flowiseai.com/) |
| [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) | [OpenTelemetry GenAI](https://opentelemetry.io/) | [LangSmith](https://smith.langchain.com/) |
| [Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/) | [JSON-RPC](https://www.jsonrpc.org/) | [Langfuse](https://langfuse.com/) |

---

## ⭐ 支持项目

如果这本教程对你有帮助，欢迎点一个 ⭐。

| [![Star](https://img.shields.io/badge/⭐-Star%20on%20GitCode-brightgreen?style=for-the-badge)](https://gitcode.com/mininote/AgentLearn) | [![Fork](https://img.shields.io/badge/🍴-Fork%20this%20repo-blue?style=for-the-badge)](https://gitcode.com/mininote/AgentLearn) | [![Issue](https://img.shields.io/badge/🐛-Report%20Issue-red?style=for-the-badge)](https://gitcode.com/mininote/AgentLearn/issues) |
|:-|:-|:-|

---

### 🙏 致谢

感谢以下开源项目与社区：

| 项目 | 用途 |
|:----|:-----|
| [LangChain](https://github.com/langchain-ai/langchain) | Agent 装配与协议层 |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 状态图运行时 |
| [AgentScope](https://github.com/agentscope-ai/agentscope) | 事件驱动 Agent 运行时 |
| [MCP](https://github.com/modelcontextprotocol) | 工具与上下文协议 |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 轻量 Agent 框架 |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 企业级 Agent 框架 |

---

> ### 🚀 让 AI Agent 成为你的超级助手，开启智能开发新纪元！
>
> **有问题？** 欢迎提交 [Issue](https://gitcode.com/mininote/AgentLearn/issues) 或参与社区讨论 💬
