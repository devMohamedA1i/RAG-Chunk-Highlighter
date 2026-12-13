"""CLI for rag-chunk-highlighter."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import find_in_chunks


def build_parser():
    p = argparse.ArgumentParser(
        prog="rag-chunk-highlighter", description="Locate a quote inside source passages."
    )
    p.add_argument("--quote", required=True)
    p.add_argument(
        "--passage",
        type=Path,
        required=True,
        help="text file with passages separated by blank lines",
    )
    p.add_argument("--min-score", type=float, default=0.6)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        passages = [p for p in args.passage.read_text(encoding="utf-8").split("\n\n") if p.strip()]
        results = find_in_chunks(passages, args.quote, min_score=args.min_score)
        if args.json:
            print(json.dumps(results, indent=2))
        else:
            for result in results:
                print(result["highlighted"])
        return 0 if results else 1
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
