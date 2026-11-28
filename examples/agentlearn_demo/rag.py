"""一个不依赖向量数据库的最小检索器。

它用 BM25 的关键词打分，目的是让读者看清 RAG 的第一层：
先把相关文档找出来，再谈向量、重排与生成。
"""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Iterable

from .runtime import Tool, tool


@dataclass(frozen=True)
class Document:
    id: str
    title: str
    text: str


@dataclass(frozen=True)
class SearchHit:
    document: Document
    score: float


def tokenize(text: str) -> list[str]:
    """英文按词切，中文按二元组切；够小，也够解释 BM25。"""
    text = text.lower()
    tokens = re.findall(r"[a-z0-9_]+", text)
    for run in re.findall(r"[\u4e00-\u9fff]+", text):
        if len(run) == 1:
            tokens.append(run)
        else:
            tokens.extend(run[index : index + 2] for index in range(len(run) - 1))
    return tokens


class BM25Retriever:
    """轻量 BM25 检索器，语料放在内存里。"""

    def __init__(self, documents: Iterable[Document], k1: float = 1.5, b: float = 0.75) -> None:
        self.documents = list(documents)
        if not self.documents:
            raise ValueError("语料不能为空")
        self.k1 = k1
        self.b = b
        self._tokens = [tokenize(f"{doc.title} {doc.text}") for doc in self.documents]
        self._term_counts = [Counter(tokens) for tokens in self._tokens]
        self._doc_freq: Counter[str] = Counter()
        for tokens in self._tokens:
            self._doc_freq.update(set(tokens))
        self._avg_length = sum(len(tokens) for tokens in self._tokens) / len(self._tokens)

    def search(self, query: str, k: int = 3) -> list[SearchHit]:
        query_tokens = tokenize(query)
        if not query_tokens:
            return []

        total = len(self.documents)
        hits: list[SearchHit] = []
        for index, document in enumerate(self.documents):
            length = len(self._tokens[index])
            score = 0.0
            for term in query_tokens:
                frequency = self._term_counts[index].get(term, 0)
                if not frequency:
                    continue
                doc_freq = self._doc_freq.get(term, 0)
                idf = math.log(1 + (total - doc_freq + 0.5) / (doc_freq + 0.5))
                denominator = frequency + self.k1 * (
                    1 - self.b + self.b * length / self._avg_length
                )
                score += idf * frequency * (self.k1 + 1) / denominator
            if score > 0:
                hits.append(SearchHit(document, score))

        hits.sort(key=lambda hit: (-hit.score, hit.document.id))
        return hits[:k]


DEFAULT_DOCUMENTS: tuple[Document, ...] = (
    Document(
        "kb-refund",
        "退款政策",
        "签收后 7 天内可无理由退款；超过 7 天需要人工审核，定制商品与已激活的数字商品不适用无理由退款。",
    ),
    Document(
        "kb-invoice",
        "发票规则",
        "订单完成后可申请电子发票；发票抬头与税号一旦开出，修改需要走红冲重开流程。",
    ),
    Document(
        "kb-warranty",
        "保修说明",
        "硬件商品自签收之日起保修 12 个月；人为损坏、进水与私自拆修不在保修范围内。",
    ),
    Document(
        "kb-security",
        "数据边界",
        "助手不得读取 .env、密钥文件和用户未授权的目录；高危操作必须经过审批与审计。",
    ),
)


def make_knowledge_tool(retriever: BM25Retriever) -> Tool:
    """把检索器包装成模型可调用的知识库工具。"""

    @tool(name="search_knowledge", description="检索企业知识库，返回最相关的文档片段与来源编号。")
    def search_knowledge(query: str) -> str:
        hits = retriever.search(query, k=2)
        if not hits:
            return "知识库没有找到相关条目。"
        blocks = [
            f"[{hit.document.id}] {hit.document.title}\n{hit.document.text}"
            for hit in hits
        ]
        return "\n\n".join(blocks)

    return search_knowledge
