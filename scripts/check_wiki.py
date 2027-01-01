"""Consistency checks for the wiki.

The framework is a chain of argument: principles cite axioms, the decision
procedure cites principles. These checks keep that chain from silently
breaking as pages are edited.
"""

import re
import sys
from pathlib import Path
from typing import Dict, List

# Framework IDs: A = axiom, P = principle, F = failure mode, Q = open question.
ID_PATTERN = re.compile(r"\b([APFQ]\d+)\b")
ID_DEFINITION = re.compile(r"^#{2,4}\s+([APFQ]\d+)\b", re.MULTILINE)
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCED_CODE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "#")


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


def check(root: Path) -> List[str]:
    texts = {page: strip_code(page.read_text()) for page in markdown_pages(root)}
    problems = []
    for page, text in texts.items():
        problems += check_title(page, text, root)
        problems += check_links(page, text, root)
    problems += check_ids(texts, root)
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
