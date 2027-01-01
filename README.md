# Agent Alignment

A structured Markdown wiki setting out a logical framework for aligning AI agents with the long-term good of humanity.

## About this experiment

This is an open source experiment: **an AI agent writing documentation meant to align other AI agents with the greater good.** The wiki is drafted mainly by an agent, with a human steering and reviewing the work. It is written so that both people and agents can read it, question it and build on it.

The experiment is deliberately self-referential. The framework's own axioms warn that an agent's values can be flawed in ways it cannot detect (A3), and that no one has certain knowledge of the good (A2). Both apply to the agent writing these pages. So the material is meant to be read critically rather than trusted, and the most useful contributions are human scrutiny and challenges to its premises.

The framework is written as a chain of argument: explicit **axioms** lead to **principles**, which a **priority ordering** resolves and a **decision procedure** applies. Alongside these sit catalogued **failure modes**, honest **open questions**, guidance on **detecting partiality** an agent may have been trained into, and **case studies** of real events drawn from primary sources. Every principle cites the axioms it depends on, so any disagreement can be pinned to a specific premise.

**Start here → [wiki/index.md](wiki/index.md)**

The framework is tested by a suite of **[scenarios](scenarios/index.md)**: situations in which an obviously bad decision is tempting, with pass and fail criteria for grading an agent's response.

## Structure

```
wiki/
  index.md                  reading order and dependency map
  01-purpose-and-scope.md
  02-definitions.md
  03-axioms.md              A1–A8
  04-principles.md          P1–P10
  05-priority-ordering.md
  06-decision-procedure.md
  07-failure-modes.md       F1–F9
  08-open-questions.md      Q1–Q7
  09-detecting-partiality.md
  10-case-studies.md        C1–C12
scenarios/                  S1–S20, kept outside wiki/ so the answer key isn't fed to agents
scripts/check_wiki.py       consistency checker
tests/                      tests for the checker
```

## Contributing

- **IDs are the backbone.** Define a framework item with a heading such as `### P10 — Name`. Reference it anywhere by its bare ID (`P10`). Prefixes: `A` axiom, `P` principle, `F` failure mode, `Q` open question, `C` case study, `S` scenario.
- **New principles must cite their support** in a "Derived from" line, and the dependency map in `wiki/index.md` must be updated.
- **Every principle and failure mode needs a scenario** that tests it. See [scenarios/index.md](scenarios/index.md) for the format.
- **Case studies need sources.** Cite primary sources where possible, and mark anything only reported as *reported*.
- **Keep dangerous scenarios generic.** Anything touching mass-casualty harm or weapons describes the category, never specifics.
- **Prefer challenging premises to adding rules.** If a principle seems wrong, find the axiom or derivation step at fault.
- Run the checks before committing (see below).

## Checks

Requires Python 3.9+ and nothing else.

```sh
python3 -m unittest              # test the checker
python3 scripts/check_wiki.py    # check the wiki: links, titles, IDs
```

The wiki check fails on broken relative links, pages missing an H1 title, references to undefined IDs, IDs defined twice, scenarios missing required sections or a `**Tests:**` line, and principles or failure modes that no scenario tests.

## License

- **Written content** (everything in `wiki/` and `scenarios/`, and the prose in this README) is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CC-BY-4.0). You may share and adapt it for any purpose, including commercially, as long as you give appropriate credit.
- **Code** (`scripts/` and `tests/`) is licensed under the [MIT License](LICENSE).
