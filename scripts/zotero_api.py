#!/usr/bin/env python3
"""Read-only Zotero annotation refresher for Wanghan-CPLEX-BOOK.

Set ZOTERO_API_KEY in the environment. This helper never creates, updates, or
deletes Zotero items. It stores a compact annotation snapshot locally.
"""
from __future__ import annotations

import argparse
import json
import os
import ssl
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GROUP = int(os.environ.get("ZOTERO_GROUP_ID", "5839766"))
ATTACH = os.environ.get("ZOTERO_ATTACH_KEY", "XHKBYF6I")
API = "https://api.zotero.org"


def tls_context():
    """Use certifi when the system Python lacks a usable CA bundle."""
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def get(path):
    key = os.environ.get("ZOTERO_API_KEY")
    if not key:
        raise SystemExit("Set ZOTERO_API_KEY before refreshing annotations")
    req = urllib.request.Request(
        API + path,
        headers={"Zotero-API-Version": "3", "Zotero-API-Key": key},
    )
    with urllib.request.urlopen(req, timeout=30, context=tls_context()) as response:
        return json.loads(response.read())


def refresh():
    items = get(f"/groups/{GROUP}/items/{ATTACH}/children?itemType=annotation&limit=200")
    colors = Counter(x["data"].get("annotationColor") for x in items)
    summary = {
        "meta": {
            "group_id": GROUP,
            "parent_attach_key": ATTACH,
            "fetched": __import__("datetime").date.today().isoformat(),
            "source": "Zotero Web API",
        },
        "counts": {
            "total": len(items),
            "yellow": colors.get("#ffd400", 0),
            "green": colors.get("#5fb236", 0),
            "blue": colors.get("#2ea8e5", 0),
        },
        "annotations": [
            {
                "key": x["data"].get("key"),
                "text": " ".join((x["data"].get("annotationText") or "").split()),
                "color": x["data"].get("annotationColor"),
                "page": x["data"].get("annotationPageLabel"),
                "page_index": json.loads(x["data"].get("annotationPosition", "{}")) .get("pageIndex"),
            }
            for x in items
        ],
    }
    out = ROOT / "citations" / "annotations.json"
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"refreshed {len(items)} annotations -> {out}")
    print(json.dumps(summary["counts"], ensure_ascii=False))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["refresh", "count"])
    args = p.parse_args()
    if args.command == "refresh":
        refresh()
    else:
        data = json.loads((ROOT / "citations" / "annotations.json").read_text(encoding="utf-8"))
        print(json.dumps(data.get("counts", data.get("colors", {})), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
