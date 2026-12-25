#!/usr/bin/env python3
"""Import documents from a code repository until its docs/ folder is removed.

  import_docs.py amaru ../amaru <commit>
  import_docs.py amaru-light ../amaru-light <commit>

A note keeps its metadata; only its body follows the source. `source` records the
commit. A note whose body was edited here since the last import is reported and
left alone, so nothing written in the vault is lost. Delete this script once both
repositories have dropped docs/.
"""
import posixpath
import re
import subprocess
import sys
from urllib.parse import quote, unquote

import kb

GO = "90 Reference/Go Platform"
# First match wins. A folder rule keeps the path below it.
MAP = {
    "amaru": [
        ("docs/architecture/adr/0000-template.md", None),
        ("docs/architecture/adr/", "03 Decisions/"),
        ("docs/architecture/DECISIONS.md", "03 Decisions/DECISIONS.md"),
        ("docs/architecture/OPEN_QUESTIONS.md", "03 Decisions/OPEN_QUESTIONS.md"),
        ("docs/architecture/ecosystem/ADR_RECONCILIATION.md", "03 Decisions/ADR_RECONCILIATION.md"),
        ("docs/architecture/ecosystem/CONTRACT_BOUNDARY_CATALOG.md", "04 Contracts/CONTRACT_BOUNDARY_CATALOG.md"),
        ("docs/architecture/ecosystem/CROSS_PRODUCT_CONTRACT_DESIGN.md", "04 Contracts/CROSS_PRODUCT_CONTRACT_DESIGN.md"),
        ("docs/architecture/CONTRACT_VERSIONING.md", "04 Contracts/CONTRACT_VERSIONING.md"),
        ("docs/architecture/WORKER_PROTOCOL.md", "04 Contracts/WORKER_PROTOCOL.md"),
        ("docs/architecture/ecosystem/MIGRATION_ROADMAP.md", "06 Migration/MIGRATION_ROADMAP.md"),
        ("docs/architecture/ecosystem/LEGACY_CAPABILITY_MAPPING.md", "06 Migration/LEGACY_CAPABILITY_MAPPING.md"),
        ("docs/architecture/ecosystem/LEGACY_ARCHITECTURE_ASSESSMENT.md", "06 Migration/LEGACY_ARCHITECTURE_ASSESSMENT.md"),
        ("docs/architecture/ecosystem/IMPLEMENTATION_READINESS.md", "07 Delivery/IMPLEMENTATION_READINESS.md"),
        ("docs/architecture/ecosystem/SERVICE_IMPLEMENTATION_MILESTONES.md", "07 Delivery/SERVICE_IMPLEMENTATION_MILESTONES.md"),
        ("docs/architecture/ecosystem/", "02 Architecture/"),
        ("docs/architecture/", GO + "/"),
        ("docs/product/GLOSSARY.md", "00 Home/GLOSSARY.md"),
        ("docs/product/", GO + "/Product/"),
        ("docs/security/", GO + "/Security/"),
        ("docs/validation/", "90 Reference/Validation/"),
        ("docs/engineering/", "08 Engineering/amaru/"),
        ("docs/README.md", None),
        ("docs/legal/", None),  # contributor signatures: the CLA stays with the code
    ],
    "amaru-light": [("docs/", "08 Engineering/amaru-light/")],
}
KINDS = [("03 Decisions/0", "adr", "Architecture"), ("03 Decisions/", "index", "Architecture"),
         ("00 Home/GLOSSARY", "glossary", "Architecture"), ("02 ", "architecture", "Architecture"),
         ("04 ", "contract", "Contracts"), ("06 ", "migration", "Architecture"), ("07 ", "delivery", "Architecture"),
         ("08 Engineering/amaru-light", "engineering", "Runtime"), ("08 ", "engineering", "Platform"),
         ("90 ", "reference", "Platform")]


class Source:
    def __init__(self, name, path, commit):
        self.name, self.path = name, path
        self.commit = kb.git("rev-parse", commit, cwd=path).strip()
        self.files = set(kb.git("ls-tree", "-r", "--name-only", self.commit, cwd=path).split("\n"))

    def read(self, file):
        return subprocess.run(["git", "show", f"{self.commit}:{file}"], cwd=self.path, check=True, capture_output=True).stdout

    def target(self, file):
        for prefix, folder in MAP[self.name]:
            if file == prefix or (prefix.endswith("/") and file.startswith(prefix)):
                if folder is None:
                    return None
                return folder + file[len(prefix):] if prefix.endswith("/") else folder
        return None

    def link(self, file, link):
        path, hash_, anchor = link.partition("#")
        if not path or re.match(r"[a-z][a-z0-9+.-]*:", link):
            return link
        full = posixpath.normpath(posixpath.join(posixpath.dirname(file), unquote(path)))
        here = posixpath.dirname(self.target(file))
        if full in ("docs", "docs/README.md"):
            goal = "00 Home/Home.md"
        else:
            goal = self.target(full) or self.target(full + "/")
        if goal and (full in self.files or any(f.startswith(full + "/") for f in self.files)):
            return quote(posixpath.relpath(goal.rstrip("/"), here), safe="/,@") + hash_ + anchor
        kind = "blob" if full in self.files else "tree"
        return f"https://github.com/amaru-oss/{self.name}/{kind}/{self.commit}/{full}{hash_}{anchor}"

    def body(self, file):
        meta, body = kb.split(self.read(file).decode())
        out, fenced = [], False
        for line in body.split("\n"):
            if kb.FENCE.match(line):
                fenced = not fenced
            elif not fenced:
                line = kb.LINK.sub(lambda m: m[0].replace(m[1], self.link(file, m[1].strip("<>")), 1), line)
            out.append(line)
        return meta, "\n".join(out)


def metadata(rel, old, body, source, file):
    kind, owner = next((k, o) for prefix, k, o in KINDS if rel.startswith(prefix))
    heading = re.search(r"^# (.+)$", body, re.M)
    title = old.get("title") or (heading[1] if heading else posixpath.basename(rel)[:-3])
    status = old.get("status") if kind == "adr" else "historical" if kind == "reference" else "active"
    products = ["runtime"] if source.name == "amaru-light" else ["platform"] if kind in ("reference", "engineering") else sorted(kb.PRODUCTS)
    meta = {"title": title, "type": kind, "status": status, "owner": owner, "products": products}
    if kind == "adr":
        meta |= {"date": old["date"], "deciders": old["deciders"]}
        for key in ("supersedes", "superseded-by"):
            if old.get(key):
                meta[key.replace("-", "_")] = re.findall(r"\d{4}", str(old[key]))
    return meta


def main():
    name, path, commit = sys.argv[1:4]
    prefix = sys.argv[4] if len(sys.argv) > 4 else "docs/"
    source = Source(name, path, commit)
    counts = {"written": 0, "same": 0}
    for file in sorted(f for f in source.files if f.startswith(prefix)):
        rel = source.target(file)
        if not rel:
            continue
        goal = kb.ROOT / rel
        goal.parent.mkdir(parents=True, exist_ok=True)
        if not file.endswith(".md"):
            goal.write_bytes(source.read(file))
            continue
        old, body = source.body(file)
        if goal.exists():
            note = kb.Note(goal)
            last = re.match(rf"{name}@(\w+):(.*)", note.meta.get("source", ""))
            before = Source(name, path, last[1]) if last else None
            if before and before.read(last[2]) == source.read(file):
                counts["same"] += 1
                continue
            if not before or before.body(last[2])[1].strip() != note.body.strip():
                print(f"edited here and changed in {name}: {rel}")
                continue
            meta = note.meta
        else:
            meta = metadata(rel, old, body, source, file)
        meta["source"] = f"{name}@{source.commit}:{file}"
        goal.write_text(kb.dump(meta) + "\n" + body.lstrip("\n"), encoding="utf-8")
        counts["written"] += 1
    print(counts)


if __name__ == "__main__":
    main()
