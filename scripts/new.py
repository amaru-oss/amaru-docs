#!/usr/bin/env python3
"""Create a note from a template: new.py adr "Short decision title"."""
import datetime
import re
import sys

import kb

FOLDERS = {"adr": "03 Decisions", "capability": "05 Light Inventory"}


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in FOLDERS:
        sys.exit(f"usage: new.py {{{','.join(FOLDERS)}}} \"title\"")
    kind, title = sys.argv[1:]
    folder = kb.ROOT / FOLDERS[kind]
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    number = ""
    if kind == "adr":
        used = [int(p.name[:4]) for p in folder.glob("[0-9][0-9][0-9][0-9]-*.md")]
        number = f"{max(used, default=0) + 1:04d}"
        slug = f"{number}-{slug}"
    path = folder / f"{slug}.md"
    if path.exists():
        sys.exit(f"{path.relative_to(kb.ROOT)} exists")
    text = (kb.ROOT / "_templates" / f"{kind}.md").read_text(encoding="utf-8")
    for key, value in {"TITLE": title, "NUMBER": number, "DATE": datetime.date.today().isoformat()}.items():
        text = text.replace("{{" + key + "}}", value)
    path.write_text(text, encoding="utf-8")
    print(path.relative_to(kb.ROOT))


if __name__ == "__main__":
    main()
