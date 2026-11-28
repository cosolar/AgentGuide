"""不依赖 LangGraph 的最小状态图。

它保留三个关键概念：节点、条件边、检查点。
示例用它说明「把流程画成图」到底画了什么，而不是复刻框架 API。
"""

from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Any, Callable

END = "__end__"

Node = Callable[[dict[str, Any]], dict[str, Any] | None]
Router = Callable[[dict[str, Any]], str]


@dataclass
class GraphRun:
    """一次图运行的结果与检查点。"""

    state: dict[str, Any]
    checkpoints: list[dict[str, Any]] = field(default_factory=list)
    status: str = "completed"


class StateGraph:
    """极简状态图构建器。"""

    def __init__(self) -> None:
        self._nodes: dict[str, Node] = {}
        self._edges: dict[str, str] = {}
        self._conditional: dict[str, tuple[Router, dict[str, str]]] = {}
        self._entry: str | None = None

    def add_node(self, name: str, node: Node) -> "StateGraph":
        if name in self._nodes:
            raise ValueError(f"节点重复：{name}")
        self._nodes[name] = node
        return self

    def add_edge(self, source: str, target: str) -> "StateGraph":
        if source in self._edges or source in self._conditional:
            raise ValueError(f"节点 {source} 已有出边")
        self._edges[source] = target
        return self

    def add_conditional_edges(
        self,
        source: str,
        router: Router,
        mapping: dict[str, str],
    ) -> "StateGraph":
        if source in self._edges or source in self._conditional:
            raise ValueError(f"节点 {source} 已有出边")
        if not mapping:
            raise ValueError("条件边至少需要一个分支")
        self._conditional[source] = (router, dict(mapping))
        return self

    def set_entry(self, name: str) -> "StateGraph":
        self._entry = name
        return self

    def compile(self) -> "CompiledGraph":
        if not self._entry:
            raise ValueError("必须先设置入口节点")
        if self._entry not in self._nodes:
            raise ValueError(f"入口节点不存在：{self._entry}")
        return CompiledGraph(dict(self._nodes), dict(self._edges), dict(self._conditional), self._entry)


class CompiledGraph:
    """编译后的图，负责执行与记录检查点。"""

    def __init__(
        self,
        nodes: dict[str, Node],
        edges: dict[str, str],
        conditional: dict[str, tuple[Router, dict[str, str]]],
        entry: str,
    ) -> None:
        self._nodes = nodes
        self._edges = edges
        self._conditional = conditional
        self._entry = entry

    def run(self, initial_state: dict[str, Any], max_steps: int = 12) -> GraphRun:
        state = copy.deepcopy(initial_state)
        current = self._entry
        checkpoints: list[dict[str, Any]] = []

        for step in range(1, max_steps + 1):
            if current == END:
                return GraphRun(state, checkpoints)

            node = self._nodes.get(current)
            if node is None:
                raise ValueError(f"节点不存在：{current}")

            update = node(state)
            if update is not None:
                state.update(update)

            checkpoints.append(
                {
                    "step": step,
                    "node": current,
                    "state": copy.deepcopy(state),
                }
            )

            current = self._next_node(current, state)

        raise RuntimeError(f"图在 {max_steps} 步内没有到达结束节点")

    def _next_node(self, current: str, state: dict[str, Any]) -> str:
        if current in self._conditional:
            router, mapping = self._conditional[current]
            branch = router(state)
            if branch not in mapping:
                raise ValueError(f"条件边返回了未知分支：{branch}")
            return mapping[branch]

        if current in self._edges:
            return self._edges[current]

        raise ValueError(f"节点 {current} 没有出边")
