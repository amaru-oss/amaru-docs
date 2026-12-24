#!/usr/bin/env python3
"""Check metadata, links, ADR numbers and supersession. Exit 1 on a problem."""
import re
import sys

import kb


def metadata(note):
    meta, kind = note.meta, note.meta.get("type")
    if not meta:
        yield "no metadata"
        return
    for key in kb.REQUIRED["*"] + kb.REQUIRED.get(kind, []):
        if not meta.get(key):
            yield f"metadata: '{key}' is missing"
    if kind not in kb.TYPES:
        yield f"metadata: unknown type '{kind}'"
    allowed = kb.STATUSES.get(kind, kb.STATUSES["*"])
    if meta.get("status") not in allowed:
        yield f"metadata: status '{meta.get('status')}' is not one of {sorted(allowed)}"
    products = meta.get("products")
    if not isinstance(products, list) or set(products) - kb.PRODUCTS:
        yield f"metadata: products must be a list from {sorted(kb.PRODUCTS)}"
    if kind == "capability":
        if meta.get("disposition") not in kb.DISPOSITIONS:
            yield f"metadata: disposition '{meta.get('disposition')}' is not one of {sorted(kb.DISPOSITIONS)}"
        for section in kb.CAPABILITY_SECTIONS:
            text = re.search(rf"^## {section}\n(.*?)(?=^## |\Z)", note.body, re.M | re.S)
            if not text or not text[1].strip():
                yield f"section '{section}' is missing or empty"


def decisions(notes):
    adrs = {}
    for note in notes:
        if note.meta.get("type") != "adr":
            continue
        number = re.match(r"(\d{4})-", note.path.name)
        if not number:
            yield note, "an ADR file name starts with its four-digit number"
        elif number[1] in adrs:
            yield note, f"ADR number {number[1]} is already used by {adrs[number[1]].rel}"
        else:
            adrs[number[1]] = note
    pairs = (("supersedes", "superseded_by"), ("superseded_by", "supersedes"))
    for number, note in adrs.items():
        for key, back in pairs:
            for other in note.meta.get(key) or []:
                if other not in adrs:
                    yield note, f"{key}: ADR {other} does not exist"
                elif number not in (adrs[other].meta.get(back) or []):
                    yield note, f"{key} names {other}, but {other} does not name {number} in {back}"
        for other in note.meta.get("amended_by") or []:
            if other not in adrs:
                yield note, f"amended_by: ADR {other} does not exist"
        if note.meta.get("status") == "superseded" and not note.meta.get("superseded_by"):
            yield note, "a superseded ADR names its successor in superseded_by"


def links(note, by_path):
    for line, link in note.links():
        if re.match(r"[a-z][a-z0-9+.-]*:", link):
            continue
        path, anchor = kb.resolve(note, link)
        if not path.is_relative_to(kb.ROOT):
            yield f"line {line}: link leaves the vault: {link}"
        elif not path.exists():
            yield f"line {line}: broken link: {link}"
        elif re.search(r"%(2C|40)", link, re.I):
            yield f"line {line}: Obsidian does not find a link with an encoded comma or @, write the character: {link}"
        elif anchor and path in by_path and anchor not in by_path[path]:
            yield f"line {line}: missing anchor: {link}"


def main():
    notes = list(kb.notes())
    anchors = {note.path: note.anchors() for note in notes}
    problems = [f"{note.rel}: {text}" for note in notes for text in (*metadata(note), *links(note, anchors))]
    problems += [f"{note.rel}: {text}" for note, text in decisions(notes)]
    print("\n".join(problems) if problems else f"{len(notes)} notes, no problems")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
