"""框架示例的回归测试：未安装依赖时自动跳过。"""

from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FRAMEWORK_DIR = PROJECT_ROOT / "examples" / "frameworks"


def run_example(filename: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(FRAMEWORK_DIR / filename)],
        cwd=PROJECT_ROOT,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )


class FrameworkExamplesTest(unittest.TestCase):
    @unittest.skipUnless(importlib.util.find_spec("langchain"), "未安装 langchain")
    def test_langchain_agent(self) -> None:
        completed = run_example("01_langchain_agent.py")
        self.assertEqual(completed.returncode, 0, completed.stderr or completed.stdout)
        self.assertNotIn("SKIP:", completed.stdout)
        self.assertIn("ToolMessage", completed.stdout)

    @unittest.skipUnless(importlib.util.find_spec("langgraph"), "未安装 langgraph")
    def test_langgraph_state(self) -> None:
        completed = run_example("02_langgraph_state.py")
        self.assertEqual(completed.returncode, 0, completed.stderr or completed.stdout)
        self.assertNotIn("SKIP:", completed.stdout)
        self.assertIn("检查点数量", completed.stdout)

    @unittest.skipUnless(importlib.util.find_spec("agentscope"), "未安装 agentscope")
    def test_agentscope_agent(self) -> None:
        completed = run_example("03_agentscope_agent.py")
        self.assertEqual(completed.returncode, 0, completed.stderr or completed.stdout)
        self.assertNotIn("SKIP:", completed.stdout)
        self.assertIn("模型调用次数：2", completed.stdout)


if __name__ == "__main__":
    unittest.main()
