import tempfile
import unittest
from pathlib import Path

from scripts.check_wiki import check


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


class CheckWikiTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_clean_wiki_has_no_problems(self):
        write(self.root, "a.md", "# A\n\nSee [b](b.md) and [section](b.md#x).\n")
        write(self.root, "b.md", "# B\n")
        self.assertEqual(check(self.root), [])

    def test_reports_broken_relative_link(self):
        write(self.root, "a.md", "# A\n\n[gone](missing.md)\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("missing.md", problems[0])

    def test_ignores_external_and_anchor_only_links(self):
        write(self.root, "a.md", "# A\n\n[x](https://example.com) [y](#top) [z](mailto:a@b.c)\n")
        self.assertEqual(check(self.root), [])

    def test_resolves_links_relative_to_linking_file(self):
        write(self.root, "sub/a.md", "# A\n\n[up](../b.md)\n")
        write(self.root, "b.md", "# B\n")
        self.assertEqual(check(self.root), [])

    def test_reports_page_without_h1_title(self):
        write(self.root, "a.md", "no title here\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("title", problems[0])

    def test_reports_reference_to_undefined_id(self):
        write(self.root, "axioms.md", "# Axioms\n\n### A1 — Something\n")
        write(self.root, "principles.md", "# P\n\nFollows from A1 and A2.\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("A2", problems[0])

    def test_reports_duplicate_id_definition(self):
        write(self.root, "a.md", "# A\n\n### P1 — One\n\n### P1 — Again\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("P1", problems[0])

    def test_ignores_ids_inside_code(self):
        write(self.root, "a.md", "# A\n\nUse `A9` as an example.\n\n```\nP7\n```\n")
        self.assertEqual(check(self.root), [])


if __name__ == "__main__":
    unittest.main()
