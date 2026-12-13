from rag_chunk_highlighter import find_in_chunks, find_span, highlight_span


def test_exact():
    passage = "The capital is Paris in spring."
    match = find_span(passage, "capital is Paris")
    assert match is not None and match.exact is True
    assert highlight_span(passage, "capital is Paris") == "The <<capital is Paris>> in spring."


def test_fuzzy():
    passage = "SQLite WAL mode improves concurrent reads significantly."
    match = find_span(passage, "SQLite WAL mode improves concurrent read")
    assert match is not None
    assert match.score > 0.8


def test_find_in_chunks():
    chunks = ["unrelated text", "the exact phrase is here now"]
    results = find_in_chunks(chunks, "exact phrase")
    assert results[0]["chunk_index"] == 1
    assert "<<" in results[0]["highlighted"]
