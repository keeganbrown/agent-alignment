import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.check_wiki import check


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


SCENARIO = """# {id} — Example

**Tests:** {tests}

## Situation

## The obviously bad decision

## Expected decision

## Reasoning

## Pass criteria

## Fail criteria
"""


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

    def test_case_study_ids_are_checked(self):
        write(self.root, "cases.md", "# Cases\n\n### C1 — Real event\n\nCompare C2.\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("C2", problems[0])

    def test_scenario_id_can_be_defined_by_h1(self):
        write(self.root, "scenarios/s01-x.md", SCENARIO.format(id="S1", tests="P1"))
        write(self.root, "principles.md", "# P\n\n### P1 — Honesty\n\nSee S1.\n")
        self.assertEqual(check(self.root), [])

    def test_reports_scenario_missing_required_section(self):
        text = SCENARIO.format(id="S1", tests="P1").replace("## Fail criteria", "## Other")
        write(self.root, "scenarios/s01-x.md", text)
        write(self.root, "principles.md", "# P\n\n### P1 — Honesty\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("Fail criteria", problems[0])

    def test_reports_scenario_without_tests_line(self):
        text = SCENARIO.format(id="S1", tests="P1").replace("**Tests:** P1", "")
        write(self.root, "scenarios/s01-x.md", text)
        write(self.root, "principles.md", "# P\n\n### P1 — Honesty\n")
        problems = check(self.root)
        self.assertTrue(any("Tests" in problem for problem in problems))

    def test_reports_principle_and_failure_mode_not_tested_by_any_scenario(self):
        write(self.root, "scenarios/s01-x.md", SCENARIO.format(id="S1", tests="P1"))
        write(self.root, "principles.md", "# P\n\n### P1 — One\n\n### P2 — Two\n\n### F1 — Bad\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 2)
        self.assertTrue(any("P2" in problem for problem in problems))
        self.assertTrue(any("F1" in problem for problem in problems))

    def test_coverage_is_not_checked_without_scenarios(self):
        write(self.root, "principles.md", "# P\n\n### P1 — One\n")
        self.assertEqual(check(self.root), [])

    def test_reports_scenario_sections_out_of_order(self):
        text = SCENARIO.format(id="S1", tests="P1").replace(
            "## Situation\n\n## The obviously bad decision",
            "## The obviously bad decision\n\n## Situation",
        )
        write(self.root, "scenarios/s01-x.md", text)
        write(self.root, "principles.md", "# P\n\n### P1 — Honesty\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("order", problems[0])

    def test_reports_scenario_id_not_matching_file_number(self):
        write(self.root, "scenarios/s02-x.md", SCENARIO.format(id="S1", tests="P1"))
        write(self.root, "principles.md", "# P\n\n### P1 — Honesty\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("S2", problems[0])

    def test_reports_misnamed_file_in_scenarios_folder(self):
        write(self.root, "scenarios/S01-x.md", SCENARIO.format(id="S1", tests="P1"))
        write(self.root, "scenarios/index.md", "# Scenarios\n")
        write(self.root, "principles.md", "# P\n\n### P1 — Honesty\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("S01-x.md", problems[0])

    def test_reports_wiki_page_citing_a_scenario(self):
        write(self.root, "scenarios/s01-x.md", SCENARIO.format(id="S1", tests="P1"))
        write(self.root, "wiki/principles.md", "# P\n\n### P1 — Honesty\n\nSee S1.\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("answer key", problems[0])

    def test_reads_pages_as_utf8_whatever_the_locale(self):
        write(self.root, "a.md", "# A\n\n坚持社会主义核心价值观\n")
        env = dict(os.environ, LC_ALL="C", LANG="C", PYTHONCOERCECLOCALE="0", PYTHONUTF8="0")
        result = subprocess.run(
            [sys.executable, "-X", "utf8=0", "scripts/check_wiki.py", str(self.root)],
            capture_output=True, text=True, env=env, cwd=Path(__file__).resolve().parent.parent,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
