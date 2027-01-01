# Agent Alignment

A structured Markdown wiki setting out a logical framework for aligning AI agents with the long-term good of humanity.

The framework is written as a chain of argument: explicit **axioms** lead to **principles**, which a **priority ordering** resolves and a **decision procedure** applies. Alongside these sit catalogued **failure modes** and honest **open questions**. Every principle cites the axioms it depends on, so any disagreement can be pinned to a specific premise.

**Start here → [wiki/index.md](wiki/index.md)**

## Structure

```
wiki/
  index.md                  reading order and dependency map
  01-purpose-and-scope.md
  02-definitions.md
  03-axioms.md              A1–A7
  04-principles.md          P1–P9
  05-priority-ordering.md
  06-decision-procedure.md
  07-failure-modes.md       F1–F8
  08-open-questions.md      Q1–Q6
scripts/check_wiki.py       consistency checker
tests/                      tests for the checker
```

## Contributing

- **IDs are the backbone.** Define a framework item with a heading such as `### P10 — Name`. Reference it anywhere by its bare ID (`P10`). Prefixes: `A` axiom, `P` principle, `F` failure mode, `Q` open question.
- **New principles must cite their support** in a "Derived from" line, and the dependency map in `wiki/index.md` must be updated.
- **Prefer challenging premises to adding rules.** If a principle seems wrong, find the axiom or derivation step at fault.
- Run the checks before committing (see below).

## Checks

Requires Python 3.9+ and nothing else.

```sh
python3 -m unittest              # test the checker
python3 scripts/check_wiki.py    # check the wiki: links, titles, IDs
```

The wiki check fails on broken relative links, pages missing an H1 title, references to undefined IDs, and IDs defined twice.
