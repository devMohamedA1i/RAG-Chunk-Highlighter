# rag-chunk-highlighter

Exact and fuzzy span matcher pinpointing verbatim answer quotes inside source passages.
A Python package for RAG pipelines and local search that runs locally, with a test suite designed to pass completely offline.

## Problem

Citation UIs need character spans, not just chunk IDs. This matcher finds exact quotes first, then token-window fuzzy matches when wording drifts slightly.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Highlight a quote:

```bash
rag-chunk-highlighter --quote "capital is Paris" --passage passage.txt --json
```

3. Python API:

```python
from rag_chunk_highlighter import find_span

print(find_span("The capital is Paris.", "capital is Paris"))
```

## Architecture

Substring search handles exact quotes. Otherwise every token window of quote width is scored with `SequenceMatcher` and the best span (with character offsets) wins.

## Usage

CLI flags: `--quote`, `--passage PATH`, `--min-score`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
