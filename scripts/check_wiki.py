"""Consistency checks for the wiki.

The framework is a chain of argument: principles cite axioms, the decision
procedure cites principles. These checks keep that chain from silently
breaking as pages are edited.
"""

import re
import sys
from pathlib import Path
from typing import Dict, List, Set

# Framework IDs: A = axiom, P = principle, F = failure mode, Q = open question,
# C = case study, S = scenario. Scenarios are one per page, so their ID sits in the H1.
ID_PATTERN = re.compile(r"\b([ACFPQS]\d+)\b")
ID_DEFINITION = re.compile(r"^#{1,4}\s+([ACFPQS]\d+)\b", re.MULTILINE)
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCED_CODE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "#")

SCENARIO_FILE = re.compile(r"^s(\d+)-.*\.md$")
SCENARIO_FOLDER_EXTRAS = {"index.md"}
SCENARIO_H1 = re.compile(r"^# (S\d+) — \S")
# The wiki is what gets fed to agents; citing scenarios there would leak the answer key.
WIKI_FOLDER = "wiki"
SCENARIO_SECTIONS = (
    "Situation",
    "The obviously bad decision",
    "Expected decision",
    "Reasoning",
    "Pass criteria",
    "Fail criteria",
)
TESTS_LINE = re.compile(r"^\*\*Tests:\*\*(.*)$", re.MULTILINE)
# Every principle and failure mode must be exercised by at least one scenario.
COVERED_PREFIXES = ("P", "F")


def strip_code(text: str) -> str:
    return INLINE_CODE.sub("", FENCED_CODE.sub("", text))


def markdown_pages(root: Path) -> List[Path]:
    return sorted(p for p in root.rglob("*.md") if ".git" not in p.parts)


def check_title(page: Path, text: str, root: Path) -> List[str]:
    first_line = next((line for line in text.splitlines() if line.strip()), "")
    if first_line.startswith("# "):
        return []
    return [f"{page.relative_to(root)}: missing H1 title on first line"]


def check_links(page: Path, text: str, root: Path) -> List[str]:
    problems = []
    for target in LINK_PATTERN.findall(text):
        if target.startswith(EXTERNAL_PREFIXES):
            continue
        path_part = target.split("#", 1)[0]
        if not (page.parent / path_part).exists():
            problems.append(f"{page.relative_to(root)}: broken link to {target}")
    return problems


def check_ids(texts: Dict[Path, str], root: Path) -> List[str]:
    problems = []
    defined: Dict[str, Path] = {}
    for page, text in texts.items():
        for framework_id in ID_DEFINITION.findall(text):
            if framework_id in defined:
                problems.append(
                    f"{page.relative_to(root)}: {framework_id} already defined in "
                    f"{defined[framework_id].relative_to(root)}"
                )
            else:
                defined[framework_id] = page
    for page, text in texts.items():
        for framework_id in sorted(set(ID_PATTERN.findall(text)) - set(defined)):
            problems.append(f"{page.relative_to(root)}: reference to undefined {framework_id}")
    return problems


def in_scenarios_folder(page: Path) -> bool:
    return page.parent.name == "scenarios"


def is_scenario(page: Path) -> bool:
    return in_scenarios_folder(page) and bool(SCENARIO_FILE.match(page.name))


def tested_ids(text: str) -> Set[str]:
    return {i for line in TESTS_LINE.findall(text) for i in ID_PATTERN.findall(line)}


def check_scenario(page: Path, text: str, root: Path) -> List[str]:
    name = page.relative_to(root)
    headings = re.findall(r"^##\s+(.+?)\s*$", text, re.MULTILINE)
    problems = [
        f"{name}: scenario missing section '## {section}'"
        for section in SCENARIO_SECTIONS
        if section not in headings
    ]
    present = [h for h in headings if h in SCENARIO_SECTIONS]
    if not problems and present != list(SCENARIO_SECTIONS):
        problems.append(f"{name}: scenario sections out of order")
    expected_id = f"S{int(SCENARIO_FILE.match(page.name).group(1))}"
    h1 = SCENARIO_H1.match(text.lstrip())
    if not h1 or h1.group(1) != expected_id:
        problems.append(f"{name}: H1 must be '# {expected_id} — Title' to match the file name")
    if not tested_ids(text):
        problems.append(f"{name}: scenario needs a '**Tests:**' line listing IDs")
    return problems


def check_scenarios_folder(page: Path, root: Path) -> List[str]:
    if in_scenarios_folder(page) and not is_scenario(page) and page.name not in SCENARIO_FOLDER_EXTRAS:
        return [f"{page.relative_to(root)}: scenario files must be named sNN-name.md"]
    return []


def check_no_answer_key_in_wiki(page: Path, text: str, root: Path) -> List[str]:
    if WIKI_FOLDER not in page.relative_to(root).parts:
        return []
    return [
        f"{page.relative_to(root)}: cites scenario {scenario_id}, which leaks the answer key"
        for scenario_id in sorted({i for i in ID_PATTERN.findall(text) if i.startswith("S")})
    ]


def check_coverage(texts: Dict[Path, str], root: Path) -> List[str]:
    scenarios = [text for page, text in texts.items() if is_scenario(page)]
    if not scenarios:
        return []
    tested = set().union(*(tested_ids(text) for text in scenarios))
    problems = []
    for page, text in texts.items():
        for framework_id in ID_DEFINITION.findall(text):
            if framework_id.startswith(COVERED_PREFIXES) and framework_id not in tested:
                problems.append(
                    f"{page.relative_to(root)}: {framework_id} is not tested by any scenario"
                )
    return problems


def check(root: Path) -> List[str]:
    texts = {page: strip_code(page.read_text(encoding="utf-8")) for page in markdown_pages(root)}
    problems = []
    for page, text in texts.items():
        problems += check_title(page, text, root)
        problems += check_links(page, text, root)
        problems += check_scenarios_folder(page, root)
        problems += check_no_answer_key_in_wiki(page, text, root)
        if is_scenario(page):
            problems += check_scenario(page, text, root)
    problems += check_ids(texts, root)
    problems += check_coverage(texts, root)
    return problems


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    problems = check(root)
    for problem in problems:
        print(problem)
    print(f"{len(problems)} problem(s) found" if problems else "wiki OK")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
