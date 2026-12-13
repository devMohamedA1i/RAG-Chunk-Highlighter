"""Exact and fuzzy span matching for answer quotes."""

from __future__ import annotations

import re
from dataclasses import dataclass
from difflib import SequenceMatcher

_TOKEN = re.compile(r"\S+")


@dataclass(frozen=True, slots=True)
class SpanMatch:
    start: int
    end: int
    text: str
    score: float
    exact: bool

    def to_dict(self):
        return {
            "start": self.start,
            "end": self.end,
            "text": self.text,
            "score": round(self.score, 4),
            "exact": self.exact,
        }


def _tokens(text):
    return [(m.group(0), m.start(), m.end()) for m in _TOKEN.finditer(text)]


def find_span(passage, quote):
    if not quote:
        return None
    index = passage.find(quote)
    if index >= 0:
        return SpanMatch(index, index + len(quote), quote, 1.0, True)
    passage_tokens = _tokens(passage)
    quote_tokens = [t.group(0) for t in re.finditer(r"\S+", quote)]
    if not quote_tokens or len(quote_tokens) > len(passage_tokens):
        return None
    best = None
    width = len(quote_tokens)
    for start in range(len(passage_tokens) - width + 1):
        window = passage_tokens[start : start + width]
        window_text = passage[window[0][1] : window[-1][2]]
        score = SequenceMatcher(None, quote.lower(), window_text.lower()).ratio()
        if best is None or score > best.score:
            best = SpanMatch(window[0][1], window[-1][2], window_text, score, False)
    return best


def highlight_span(passage, quote, open_mark="<<", close_mark=">>"):
    match = find_span(passage, quote)
    if match is None:
        return passage
    return (
        passage[: match.start]
        + open_mark
        + passage[match.start : match.end]
        + close_mark
        + passage[match.end :]
    )


def find_in_chunks(chunks, quote, min_score=0.6):
    results = []
    for index, chunk_text in enumerate(chunks):
        match = find_span(chunk_text, quote)
        if match and match.score >= min_score:
            results.append(
                {
                    "chunk_index": index,
                    "span": match.to_dict(),
                    "highlighted": highlight_span(chunk_text, quote),
                }
            )
    results.sort(key=lambda item: -item["span"]["score"])
    return results
