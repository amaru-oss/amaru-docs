#!/usr/bin/env python3
"""Check that every item of the Light inventory belongs to exactly one capability note. Exit 1 if not.

`05 Light Inventory/inventory.json` lists the routes, tables, settings, environment
variables, commands, ticket states and prompts of Amaru Light at one commit.
"""
import json
import sys

import kb


def problems(items, notes):
    owner = {}
    for note in notes:
        for item in note.meta.get("covers") or []:
            if item not in items:
                yield f"{note.rel}: covers '{item}', which is not in the inventory"
            elif item in owner:
                yield f"{note.rel}: covers '{item}', which {owner[item]} already covers"
            else:
                owner[item] = note.rel
    for item in sorted(set(items) - set(owner)):
        yield f"no capability covers '{item}' ({items[item]})"


def main():
    items = json.loads((kb.ROOT / "05 Light Inventory/inventory.json").read_text(encoding="utf-8"))["items"]
    found = list(problems(items, [n for n in kb.notes() if n.meta.get("type") == "capability"]))
    print("\n".join(found) if found else f"{len(items)} items, all covered once")
    return bool(found)


if __name__ == "__main__":
    sys.exit(main())
