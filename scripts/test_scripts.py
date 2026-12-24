"""The checks must fail on the faults they exist for."""
import tempfile
import unittest
from pathlib import Path

import coverage
import kb
import validate

GOOD = {"title": "Example", "type": "architecture", "status": "active", "owner": "Architecture", "products": ["runtime"]}
ADR = {**GOOD, "type": "adr", "status": "accepted", "date": "2026-12-24", "deciders": "someone"}


class Vault(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(setattr, kb, "ROOT", kb.ROOT)
        kb.ROOT = Path(folder.name).resolve()

    def note(self, name, meta=GOOD, body="# Example\n"):
        path = kb.ROOT / "Notes" / name
        path.parent.mkdir(exist_ok=True)
        path.write_text((kb.dump(meta) if meta else "") + body, encoding="utf-8")
        return kb.Note(path)

    def links(self, note):
        return list(validate.links(note, {n.path: n.anchors() for n in kb.notes()}))

    def test_good_note_passes(self):
        self.note("Other note.md", body="# Some heading\n")
        note = self.note("a.md", body="[x](Other%20note.md#some-heading) `[y](gone.md)`\n")
        self.assertEqual(list(validate.metadata(note)) + self.links(note), [])

    def test_missing_metadata(self):
        self.assertEqual(list(validate.metadata(self.note("a.md", meta=None))), ["no metadata"])
        without_owner = {k: v for k, v in GOOD.items() if k != "owner"}
        self.assertIn("metadata: 'owner' is missing", list(validate.metadata(self.note("b.md", without_owner))))

    def test_unknown_product_and_status(self):
        found = list(validate.metadata(self.note("a.md", {**GOOD, "products": ["lite"], "status": "done"})))
        self.assertEqual(len(found), 2)

    def test_broken_links(self):
        self.note("b.md", body="# Here\n")
        note = self.note("a.md", body="[x](gone.md)\n[y](b.md#not-here)\n[z](../../outside.md)\n")
        found = " ".join(self.links(note))
        for text in ("broken link: gone.md", "missing anchor: b.md#not-here", "leaves the vault"):
            self.assertIn(text, found)

    def test_link_that_obsidian_does_not_find(self):
        self.note("One, two.md")
        self.assertIn("encoded comma", self.links(self.note("a.md", body="[x](One%2C%20two.md)\n"))[0])
        self.assertEqual(self.links(self.note("b.md", body="[x](One,%20two.md)\n")), [])

    def test_duplicate_adr_number(self):
        found = [t for _, t in validate.decisions([self.note("0001-a.md", ADR), self.note("0001-b.md", ADR)])]
        self.assertEqual(len(found), 1)
        self.assertIn("already used", found[0])

    def test_supersession_names_both_sides(self):
        old, new = self.note("0001-a.md", ADR), self.note("0002-b.md", {**ADR, "supersedes": ["0001"]})
        self.assertIn("does not name 0002", [t for _, t in validate.decisions([old, new])][0])

    def test_empty_capability_section(self):
        meta = {**GOOD, "type": "capability", "disposition": "preserve", "current_owner": "x", "target_owner": "y",
                "evidence_commit": "z"}
        found = list(validate.metadata(self.note("a.md", meta, "## What it does\n\n## Evidence\n\nfile\n")))
        self.assertIn("section 'What it does' is missing or empty", found)
        self.assertNotIn("section 'Evidence' is missing or empty", found)

    def test_coverage(self):
        notes = [self.note(f"{n}.md", {**GOOD, "covers": c}) for n, c in (("a", ["x", "z"]), ("b", ["x"]))]
        found = " ".join(coverage.problems({"x": "", "y": ""}, notes))
        for text in ("already covers", "'z', which is not in the inventory", "no capability covers 'y'"):
            self.assertIn(text, found)

    def test_metadata_survives_a_round_trip(self):
        meta = {**GOOD, "title": 'Colons: and "quotes"', "covers": ["route GET /{*path}"]}
        self.assertEqual(kb.split(kb.dump(meta) + "x")[0], meta)


if __name__ == "__main__":
    unittest.main()
