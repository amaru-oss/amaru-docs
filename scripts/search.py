#!/usr/bin/env python3
"""Search the vault by text and metadata.

  search.py lease fencing                      notes with both words, best first
  search.py --type adr --status accepted lease
  search.py --type capability --where disposition=adapt
  search.py --adr 0109                         one decision
  search.py --json ...                         for scripts and agents
"""
import argparse
import json
import re

import kb


def has(value, wanted):
    values = value if isinstance(value, list) else [value]
    return any(str(item).lower() == wanted.lower() for item in values)


def score(note, words):
    title = str(note.meta.get("title", "")).lower() + " " + note.rel.lower()
    body = note.body.lower()
    total = 0
    for word in words:
        in_title, in_body = title.count(word), body.count(word)
        if not in_title + in_body:
            return 0
        total += 20 * bool(in_title) + min(in_body, 10)
    # Current knowledge comes before history.
    return total * (0.3 if note.meta.get("status") in {"historical", "superseded", "deprecated"} else 1)


def snippets(note, words, limit):
    heading, found = "", []
    for number, line in note.prose():
        if line.startswith("#"):
            heading = line.lstrip("# ")
        hits = sum(word in line.lower() for word in words)
        if hits and not line.startswith("#"):
            at = min(line.lower().find(word) for word in words if word in line.lower())
            text = line[max(0, at - 60):at + 160].strip()
            found.append((-hits, number, heading, text))
    return [{"line": n, "section": h, "text": t} for _, n, h, t in sorted(found)[:limit]]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("words", nargs="*")
    parser.add_argument("--type", choices=sorted(kb.TYPES))
    parser.add_argument("--status")
    parser.add_argument("--product", choices=sorted(kb.PRODUCTS))
    parser.add_argument("--owner")
    parser.add_argument("--where", action="append", default=[], metavar="KEY=VALUE")
    parser.add_argument("--adr", metavar="NNNN")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    filters = [("type", args.type), ("status", args.status), ("products", args.product), ("owner", args.owner)]
    filters += [tuple(item.split("=", 1)) for item in args.where if "=" in item]
    words = [word.lower() for word in args.words]
    results = []
    for note in kb.notes():
        if args.adr and not re.match(rf"{args.adr.zfill(4)}-", note.path.name):
            continue
        if any(wanted and not has(note.meta.get(key, ""), wanted) for key, wanted in filters):
            continue
        rank = score(note, words) if words else 1
        if rank:
            results.append((-rank, note.rel, note))
    results.sort(key=lambda item: item[:2])
    shown = [{"path": rel, "title": note.meta.get("title"), "type": note.meta.get("type"),
              "status": note.meta.get("status"), "owner": note.meta.get("owner"),
              "matches": snippets(note, words, 2) if words else []}
             for _, rel, note in results[:args.limit]]
    if args.json:
        print(json.dumps({"total": len(results), "results": shown}, ensure_ascii=False, indent=2))
        return
    for item in shown:
        print(f"{item['path']}\n    {item['title']} [{item['type']}, {item['status']}, {item['owner']}]")
        for match in item["matches"]:
            print(f"    {match['line']}: {match['text']}")
    print(f"{len(shown)} of {len(results)} notes")


if __name__ == "__main__":
    main()
