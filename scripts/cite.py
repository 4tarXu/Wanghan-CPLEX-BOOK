#!/usr/bin/env python3
"""Print Zotero page/annotation links for Wanghan-CPLEX-BOOK.

Examples:
  python3 scripts/cite.py --page 95
  python3 scripts/cite.py --chapter 6
  python3 scripts/cite.py --heading slicing
  python3 scripts/cite.py --list
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "citations" / "pages.json"
GROUP = 5839766
ATTACH = "XHKBYF6I"


def load():
    return json.loads(PAGES.read_text(encoding="utf-8"))


def uri(page, key=None):
    suffix = f"&annotation={key}" if key else ""
    return f"zotero://open-pdf/groups/{GROUP}/items/{ATTACH}?page={page}{suffix}"


def label(title, page, key=None):
    return f"[📖 {title}, p. {page}]({uri(page, key)})"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--page", type=int)
    p.add_argument("--chapter", type=int)
    p.add_argument("--heading")
    p.add_argument("--list", action="store_true")
    args = p.parse_args()
    data = load()

    if args.page is not None:
        print(uri(args.page))
    if args.chapter is not None:
        ch = next(c for c in data["chapters"] if c["num"] == args.chapter)
        h = next((x for x in data["chapter_highlights"] if x["chapter"] == args.chapter), None)
        print(f"Chapter {ch['num']}: {ch['title']}")
        print(label(f"Ch. {ch['num']}", ch["start"], h["key"] if h else None))
        for group in ("sections", "subsections"):
            for x in data[group]:
                if x["chapter"] == args.chapter:
                    print(label(x["title"], x["page"], x["key"]))
    if args.heading:
        needle = args.heading.lower()
        found = []
        for group in ("chapter_highlights", "extra_yellow_highlights", "sections", "subsections"):
            found.extend(x for x in data[group] if needle in x["title"].lower())
        for x in found:
            print(label(x["title"], x["page"], x["key"]))
        if not found:
            raise SystemExit(f'No heading matches "{args.heading}"')
    if args.list:
        for ch in data["chapters"]:
            print(f"ch{ch['num']:02d} | {ch['title']} | pp. {ch['start']}–{ch['end']}")
    if not any((args.page is not None, args.chapter is not None, args.heading, args.list)):
        p.print_help()


if __name__ == "__main__":
    main()
