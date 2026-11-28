# 附录 A 环境与排错

> 本附录解决「跑不起来」的问题。所有命令以 Windows PowerShell 与 macOS/Linux 的通用写法为主，差异处单独标注。

## A.1 版本基线

| 组件 | 版本 | 说明 |
|:--|:--|:--|
| Python | 3.12+ | LangChain 1.5 最低 3.11，本书统一 3.12 |
| uv | 0.5+ | 依赖与虚拟环境管理 |
| LangChain | 1.5.x | `create_agent`、中间件 |
| LangGraph | 1.2.x | 状态图、持久化 |
| AgentScope | 当前稳定版 | 以官方文档为准 |

## A.2 安装与初始化

```bash
# 安装 uv（Windows）
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# 创建项目
uv init agentlearn-demo
cd agentlearn-demo
uv python install 3.12
uv add langchain langgraph langchain-openai python-dotenv
```

`pyproject.toml` 中至少要有：

```toml
[project]
requires-python = ">=3.12"
dependencies = [
  "langchain>=1.5.2",
  "langgraph>=1.2.24",
  "langchain-openai>=1.8.3",
  "python-dotenv>=1.0",
]
```

## A.3 环境变量

```bash
# .env（不要提交到仓库）
MODEL_ID=openai:gpt-4.1-mini
OPENAI_API_KEY=sk-...
# 可选：兼容 OpenAI 协议的国内/自建服务
OPENAI_BASE_URL=https://your-endpoint/v1
```

读取方式：

```python
import os
from dotenv import load_dotenv

load_dotenv()
MODEL_ID = os.environ["MODEL_ID"]
```

不要把 key 写进代码、日志、异常信息。生产环境用密钥管理服务注入。

## A.4 五分钟自检

```python
import os
from langchain.chat_models import init_chat_model

model = init_chat_model(os.environ["MODEL_ID"])
resp = model.invoke("用一句话解释什么是 Agent。")
print(resp.content)
```

能打印出一句话，说明模型链路通了；报错则按 A.5 定位。

## A.5 常见错误对照

| 现象 | 根因 | 处理 |
|:--|:--|:--|
| `ModuleNotFoundError: langchain` | 没在 uv 环境里运行 | `uv run python 脚本.py` |
| `401 Unauthorized` | key 错误/过期/未加载 | 检查 `.env` 与前缀 |
| `404 model_not_found` | 模型名或 base_url 不对 | 用 `MODEL_ID` 统一配置 |
| `429 Too Many Requests` | 限流 | 指数退避 + 并发上限 |
| `APITimeoutError` | 网络/长上下文 | 设超时、缩短输入、重试 |
| `SSL: CERTIFICATE_VERIFY_FAILED` | 代理/证书 | 配公司 CA，不要全局关校验 |
| 中文乱码 | 文件编码 | 读写统一 `encoding="utf-8"` |
| `UnicodeDecodeError` | PDF/Word 编码 | 指定编码或转文本 |
| `Token limit exceeded` | 上下文超窗 | 裁剪、压缩、分块 |
| `Invalid tool call` | 模型输出格式错 | 结构化输出 + 重试 |
| Windows 路径报错 | 反斜杠转义 | 用 `Path` / 原始字符串 |
| `git` 找不到 | PATH 未刷新 | 重开终端或绝对路径 |

## A.6 分层排错法

不要从「模型是不是不行」开始。按层往下查：

```text
1 环境层：Python/uv/依赖版本对不对
2 配置层：key、base_url、模型名、超时
3 输入层：消息格式、上下文长度、编码
4 工具层：参数 schema、权限、返回值
5 循环层：终止条件、步数、异常吞掉
6 模型层：换一个模型/降低温度复现
```

每层用一个最小用例验证，不要一上来跑完整 Agent。

## A.7 复现最小用例

```python
def reproduce(question: str) -> str:
    """把问题缩到最小：单轮、无工具、固定模型。"""
    from langchain.chat_models import init_chat_model
    model = init_chat_model("openai:gpt-4.1-mini", temperature=0)
    return model.invoke(question).content
```

如果最小用例正常、完整 Agent 失败，问题在 Harness（工具、循环、上下文），不在模型。

## A.8 日志与轨迹

排错时至少保留：

- 请求消息（脱敏后的 role/content 摘要）；
- 工具名、参数、返回码、耗时；
- 每步 token 与累计成本；
- 终止原因（完成/步数/超时/异常）。

没有轨迹，只能靠猜。6.6 节给了完整的 span 设计。

## A.9 依赖冲突

```bash
uv lock --upgrade-package langchain
uv sync
uv pip list | findstr langchain   # Windows
uv pip list | grep langchain      # macOS/Linux
```

先把 `langchain`、`langchain-core`、`langgraph` 三个版本对齐，再查第三方集成包。集成包滞后是常见冲突源。