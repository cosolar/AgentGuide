# 附录 F 协议速查

> 协议解决的是「不同系统怎么接」的问题。本附录只给结构、字段与安全边界，具体版本以官方规范为准。

## F.1 MCP：模型上下文协议

### F.1.1 三个角色

```text
Host（宿主应用，如 IDE/桌面端）
  └─ Client（每个 Server 一个客户端连接）
       └─ Server（暴露工具/资源/提示）
```

Host 决定「让模型看到哪些 Server」；Client 负责握手、能力协商、转发；Server 提供能力。

### F.1.2 三类原语

| 原语 | 用途 | 谁发起 |
|:--|:--|:--|
| Tools | 可执行动作，有输入 schema | 模型/客户端调用 |
| Resources | 可读数据，按 URI 标识 | 客户端读取 |
| Prompts | 可复用提示模板 | 用户/客户端选择 |

### F.1.3 生命周期

```text
initialize → 能力协商 → 正常调用 → shutdown
```

握手时要确认：协议版本、Server 能力、Client 能力。版本不匹配要明确失败，不要静默降级。

### F.1.4 工具描述示例

```json
{
  "name": "search_tickets",
  "description": "按时间与关键词检索工单",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": {"type": "string"},
      "days": {"type": "integer", "minimum": 1, "maximum": 30}
    },
    "required": ["query"]
  }
}
```

### F.1.5 安全边界

- Server 是不可信边界：工具返回的内容可能含注入指令，不能直接当系统指令执行。
- 工具权限按 Server + 工具粒度授予，不按会话「全开」。
- 资源 URI 要做白名单，防目录穿越。
- 记录每次调用的参数、返回码、耗时，便于审计。

## F.2 A2A：Agent 到 Agent

### F.2.1 核心对象

| 对象 | 作用 |
|:--|:--|
| Agent Card | 描述 Agent 的能力、端点、认证方式 |
| Task | 一次委派的工作单元，有状态机 |
| Message | 任务中的一条消息，含角色与 parts |
| Part | 文本/文件/结构化数据片段 |

### F.2.2 任务状态

```text
submitted → working → input-required → completed
                    ↘ failed / canceled
```

`input-required` 是人工介入或补充材料的挂起点；恢复时要带 task id。

### F.2.3 Agent Card 示例

```json
{
  "name": "research-agent",
  "description": "检索并汇总公开资料",
  "url": "https://example.com/a2a",
  "capabilities": {"streaming": true},
  "skills": [
    {"id": "web-research", "name": "资料检索", "tags": ["search", "summary"]}
  ]
}
```

### F.2.4 委派流程

```text
发现 Agent Card → 选择 skill → 创建 Task → 发送 Message
→ 轮询/流式取状态 → completed 取产物 / input-required 补输入
```

### F.2.5 安全边界

- 只向已信任的 Agent Card 端点委派；
- 任务产物要校验来源与完整性；
- 跨组织委派要限定数据范围，不把内部上下文整包传出；
- 记录 task id 与调用链，便于追责。

## F.3 MCP 与 A2A 的分工

| 维度 | MCP | A2A |
|:--|:--|:--|
| 解决 | 模型如何接工具/数据 | Agent 之间如何委派 |
| 粒度 | 工具、资源、提示 | 任务、消息、产物 |
| 典型场景 | IDE 接数据库、文件、API | 跨系统研究/客服/运维协作 |
| 安全重点 | 工具权限、注入 | 身份、数据边界、责任 |

一句话：**MCP 向下接能力，A2A 横向接同伴。**

## F.4 落地建议

1. 先把内部工具用 MCP 包一层，统一 schema 与权限。
2. 多 Agent 先在单进程内用框架消息协作，稳定后再上 A2A。
3. 协议层只做「发现、调用、状态」，业务语义留在 Agent 内部。
4. 所有跨边界调用都留 trace，否则出了问题无法定位是哪个 Agent 的决定。