"""Shared code of the vault scripts: notes, metadata, headings and links."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP = {".git", ".obsidian", ".trash", "_templates", "node_modules"}

TYPES = {"index", "product", "architecture", "adr", "contract", "capability",
         "migration", "delivery", "engineering", "reference", "glossary"}
STATUSES = {
    "adr": {"proposed", "under-investigation", "accepted", "rejected", "superseded", "deprecated"},
    "*": {"draft", "active", "superseded", "historical"},
}
PRODUCTS = {"runtime", "platform", "brain", "host", "contracts", "experience"}
DISPOSITIONS = {"preserve", "adapt", "replace", "defer", "remove"}
REQUIRED = {
    "*": ["title", "type", "status", "owner", "products"],
    "adr": ["date", "deciders"],
    "capability": ["disposition", "current_owner", "target_owner", "evidence_commit"],
}
CAPABILITY_SECTIONS = ["What it does", "Evidence", "Current behavior", "Rationale", "Dependencies",
                       "Migration impact", "Regression plan", "Acceptance gate"]

FENCE = re.compile(r"^\s*(```|~~~)")
LINK = re.compile(r"(?<!\\)\]\((<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\)")


def split(text):
    """(metadata, body). Metadata is `key: value` lines; a list is written as JSON."""
    if not text.startswith("---\n"):
        return {}, text
    head, sep, body = text[4:].partition("\n---\n")
    if not sep:
        return {}, text
    meta = {}
    for line in head.split("\n"):
        key, colon, value = line.partition(":")
        if colon:
            meta[key.strip()] = parse(value.strip())
    return meta, body


def parse(value):
    if value[:1] in '["':
        try:
            return json.loads(value)
        except ValueError:
            return value
    return value


def dump(meta):
    lines = []
    for key, value in meta.items():
        plain = isinstance(value, str) and not re.search(r'^[\[\]"\'{}&*!|>%@`#-]|: | #|:$', value)
        lines.append(f"{key}: {value if plain else json.dumps(value, ensure_ascii=False)}".rstrip())
    return "---\n" + "\n".join(lines) + "\n---\n"


class Note:
    def __init__(self, path):
        self.path = path
        self.rel = path.relative_to(ROOT).as_posix()
        self.meta, self.body = split(path.read_text(encoding="utf-8"))

    def prose(self):
        """(line number, line) outside code fences."""
        offset = len(self.meta) + 2 if self.meta else 0
        fenced = False
        for number, line in enumerate(self.body.split("\n"), offset + 1):
            if FENCE.match(line):
                fenced = not fenced
            elif not fenced:
                yield number, line

    def anchors(self):
        found, seen = set(), {}
        for _, line in self.prose():
            heading = re.match(r"#{1,6}\s+(.*?)\s*#*$", line)
            if heading:
                slug = slugify(heading[1])
                count = seen.get(slug, 0)
                seen[slug] = count + 1
                found.add(f"{slug}-{count}" if count else slug)
            found.update(re.findall(r'<a (?:id|name)="([^"]+)"', line))
        return found

    def links(self):
        for number, line in self.prose():
            for match in LINK.finditer(re.sub(r"`[^`]*`", lambda m: " " * len(m[0]), line)):
                yield number, match[1].strip("<>")


def slugify(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*]", "", text).lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def notes():
    for path in sorted(ROOT.rglob("*.md")):
        parts = path.relative_to(ROOT).parts
        if len(parts) > 1 and not SKIP & set(parts):
            yield Note(path)


def resolve(note, link):
    """(target path, anchor) of a relative link."""
    target, _, anchor = link.partition("#")
    path = (note.path.parent / unquote(target)).resolve() if target else note.path
    return path, unquote(anchor)


def git(*args, cwd=ROOT):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout
