"""批量运行 examples/frameworks/ 下的真实框架示例。

    python examples/run_frameworks.py

未安装框架依赖时，示例会打印 SKIP 并以 0 退出；安装依赖后会真正执行。
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FRAMEWORK_DIR = ROOT / "frameworks"


def main() -> int:
    scripts = sorted(FRAMEWORK_DIR.glob("*.py"))
    if not scripts:
        print("没有找到框架示例。")
        return 1

    passed = skipped = failed = 0
    for script in scripts:
        print(f"\n{'=' * 72}\n▶ {script.relative_to(ROOT)}\n{'=' * 72}")
        completed = subprocess.run(
            [sys.executable, str(script)],
            cwd=ROOT.parent,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        output = (completed.stdout + completed.stderr).strip()
        if output:
            print(output)

        if completed.returncode != 0:
            failed += 1
            print(f"✗ 失败（exit {completed.returncode}）")
        elif "SKIP:" in output:
            skipped += 1
            print("○ 跳过（依赖未安装）")
        else:
            passed += 1
            print("✓ 通过")

    print(f"\n结果：通过 {passed}，跳过 {skipped}，失败 {failed}")
    if skipped:
        print("提示：安装 examples/frameworks/requirements.txt 后可运行全部框架示例。")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
