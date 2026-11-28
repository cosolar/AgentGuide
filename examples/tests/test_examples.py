"""示例代码的回归测试。

运行：
    python -m unittest discover -s examples/tests -v
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agentlearn_demo import (  # noqa: E402
    Agent,
    BM25Retriever,
    DEFAULT_DOCUMENTS,
    Message,
    MaxStepsExceeded,
    ModelReply,
    PermissionDenied,
    RuleBasedModel,
    ScriptedModel,
    StateGraph,
    ToolCall,
    calculator,
    get_weather,
    make_file_reader,
    make_refund_tool,
    search_notes,
)


class ExampleScriptTests(unittest.TestCase):
    def test_all_examples_run_without_traceback(self) -> None:
        scripts = sorted(
            path
            for path in ROOT.glob("*.py")
            if not path.name.startswith("run_")
        )
        self.assertGreaterEqual(len(scripts), 10)

        for script in scripts:
            with self.subTest(script=script.name):
                completed = subprocess.run(
                    [sys.executable, str(script)],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    timeout=60,
                    check=False,
                )
                self.assertEqual(
                    completed.returncode,
                    0,
                    msg=f"{script.name}\nSTDOUT:\n{completed.stdout}\nSTDERR:\n{completed.stderr}",
                )
                self.assertNotIn("Traceback", completed.stderr)


class RuntimeTests(unittest.TestCase):
    def test_tool_schema_is_generated(self) -> None:
        self.assertEqual(calculator.name, "calculator")
        self.assertIn("expression", calculator.parameters["properties"])
        self.assertEqual(calculator.parameters["required"], ["expression"])

    def test_calculator_handles_parentheses(self) -> None:
        self.assertEqual(calculator.invoke({"expression": "(12+8)*3"}), "(12+8)*3 = 60")

    def test_calculator_rejects_code(self) -> None:
        with self.assertRaises(ValueError):
            calculator.invoke({"expression": "__import__('os').system('echo pwn')"})

    def test_weather_and_notes(self) -> None:
        self.assertIn("晴", get_weather.invoke({"city": "北京"}))
        self.assertIn("健康检查", search_notes.invoke({"query": "部署"}))

    def test_tool_error_is_fed_back_to_model(self) -> None:
        def policy(messages: list[Message], tools) -> ModelReply:
            del tools
            last = messages[-1]
            if last.role == "user":
                return ModelReply("", [ToolCall("missing_tool", {})])
            if last.role == "tool":
                return ModelReply(f"我收到了错误：{last.content}")
            return ModelReply("结束")

        agent = Agent(model=ScriptedModel(policy), tools=[], max_steps=2)
        result = agent.run("调用一个不存在的工具")

        self.assertIn("[tool-error]", result.answer)
        self.assertTrue(any("[tool-error]" in message.content for message in result.messages))

    def test_agent_stops_at_max_steps(self) -> None:
        class LoopModel:
            def complete(self, messages: list[Message], tools) -> ModelReply:
                del messages, tools
                return ModelReply("", [ToolCall("calculator", {"expression": "1+1"})])

        agent = Agent(model=LoopModel(), tools=[calculator], max_steps=2)
        with self.assertRaises(MaxStepsExceeded):
            agent.run("一直算")

    def test_rule_model_calls_tool(self) -> None:
        agent = Agent(model=RuleBasedModel(), tools=[get_weather], max_steps=3)
        result = agent.run("上海天气如何")
        self.assertIn("多云", result.answer)
        self.assertTrue(any(event.kind == "tool_call" for event in result.trace))


class GuardrailTests(unittest.TestCase):
    def test_file_reader_blocks_sensitive_and_escape(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "ok.md").write_text("公开内容", encoding="utf-8")
            (root / ".env").write_text("SECRET=1", encoding="utf-8")
            reader = make_file_reader(root)

            self.assertEqual(reader.invoke({"path": "ok.md"}), "公开内容")
            with self.assertRaises(PermissionDenied):
                reader.invoke({"path": ".env"})
            with self.assertRaises(PermissionDenied):
                reader.invoke({"path": "../outside.txt"})

    def test_refund_requires_approval(self) -> None:
        with self.assertRaises(PermissionDenied):
            make_refund_tool(False).invoke({"order_id": "A100", "amount": 99.0})
        self.assertIn("A100", make_refund_tool(True).invoke({"order_id": "A100", "amount": 99.0}))


class RetrievalTests(unittest.TestCase):
    def test_bm25_ranks_refund_first(self) -> None:
        retriever = BM25Retriever(DEFAULT_DOCUMENTS)
        hits = retriever.search("订单超过 7 天还能退款吗", k=2)
        self.assertTrue(hits)
        self.assertEqual(hits[0].document.id, "kb-refund")
        self.assertGreater(hits[0].score, 0)


class GraphTests(unittest.TestCase):
    def test_conditional_loop_and_checkpoints(self) -> None:
        graph = StateGraph()
        graph.add_node("start", lambda state: state.update({"count": 0}))
        graph.add_node("work", lambda state: state.update({"count": state["count"] + 1}))
        graph.add_node("finish", lambda state: state.update({"done": True}))
        graph.set_entry("start")
        graph.add_edge("start", "work")
        graph.add_conditional_edges(
            "work",
            lambda state: "finish" if state["count"] >= 2 else "again",
            {"finish": "finish", "again": "work"},
        )
        graph.add_edge("finish", "__end__")

        result = graph.compile().run({})
        self.assertTrue(result.state["done"])
        self.assertEqual(result.state["count"], 2)
        self.assertEqual(len(result.checkpoints), 4)


if __name__ == "__main__":
    unittest.main()
