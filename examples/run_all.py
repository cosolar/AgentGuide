"""运行 examples/ 下的全部示例，并汇总退出码。

用法：
    python examples/run_all.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parent
    scripts = sorted(
        path
        for path in root.glob("*.py")
        if path.name != Path(__file__).name and not path.name.startswith("run_")
    )
    failures: list[str] = []

    for script in scripts:
        print(f"\n{'=' * 12} {script.name} {'=' * 12}")
        environment = dict(os.environ)
        environment.setdefault("PYTHONIOENCODING", "utf-8")
        completed = subprocess.run(
            [sys.executable, str(script)],
            cwd=root,
            capture_output=True,
            text=True,
            timeout=60,
            env=environment,
            check=False,
        )
        if completed.stdout:
            print(completed.stdout.rstrip())
        if completed.stderr:
            print(completed.stderr.rstrip(), file=sys.stderr)
        if completed.returncode != 0:
            failures.append(script.name)

    print(f"\n共运行 {len(scripts)} 个示例，失败 {len(failures)} 个。")
    if failures:
        for name in failures:
            print(f"  FAILED: {name}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
