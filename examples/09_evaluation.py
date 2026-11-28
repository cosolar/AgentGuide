"""09 | 评测：同时证明「该变的变好了」和「不该变的没坏」。

运行：
    python examples/09_evaluation.py

边界集放这次改动应该修好的问题；保留集放原本正常、不能被顺手弄坏的能力。
只看总分，容易把「错误从一类样本搬到另一类样本」当成进步。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Case:
    query: str
    expected: tuple[str, ...]
    group: str


CASES: tuple[Case, ...] = (
    Case("订单签收 10 天，还能退款吗？", ("人工审核",), "boundary"),
    Case("定制商品可以无理由退款吗？", ("不适用",), "boundary"),
    Case("发票怎么开？", ("电子发票",), "retention"),
    Case("硬件保修多久？", ("12 个月",), "retention"),
)


def old_bot(query: str) -> str:
    if "退款" in query:
        return "7 天内可以无理由退款。"
    if "发票" in query:
        return "订单完成后可申请电子发票。"
    if "保修" in query:
        return "硬件商品保修 12 个月。"
    return "请补充问题。"


def new_bot(query: str) -> str:
    if "10 天" in query:
        return "超过 7 天需要人工审核，不能直接承诺退款。"
    if "定制商品" in query:
        return "定制商品不适用无理由退款。"
    if "发票" in query:
        return "订单完成后可申请电子发票。"
    if "保修" in query:
        return "硬件商品保修 12 个月。"
    return "请补充问题。"


def evaluate(bot, cases: tuple[Case, ...]) -> tuple[dict[str, tuple[int, int]], list[str]]:
    stats: dict[str, list[int]] = {}
    failures: list[str] = []

    for case in cases:
        answer = bot(case.query)
        passed = all(keyword in answer for keyword in case.expected)
        bucket = stats.setdefault(case.group, [0, 0])
        bucket[1] += 1
        if passed:
            bucket[0] += 1
        else:
            failures.append(f"[{case.group}] {case.query} -> {answer}")

    return {group: (correct, total) for group, (correct, total) in stats.items()}, failures


def print_report(name: str, report: dict[str, tuple[int, int]], failures: list[str]) -> None:
    print(f"\n{name}")
    for group, (correct, total) in sorted(report.items()):
        print(f"  {group:<10} {correct}/{total}")
    for failure in failures:
        print(f"  FAIL {failure}")


def main() -> None:
    old_report, old_failures = evaluate(old_bot, CASES)
    new_report, new_failures = evaluate(new_bot, CASES)

    print_report("改动前", old_report, old_failures)
    print_report("改动后", new_report, new_failures)

    assert old_report["boundary"][0] < old_report["boundary"][1]
    assert new_report["boundary"] == (2, 2)
    assert old_report["retention"] == (2, 2)
    assert new_report["retention"] == (2, 2)


if __name__ == "__main__":
    main()
