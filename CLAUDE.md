# agent-alignment

A Markdown wiki: a logical framework for aligning AI agents with the good of humanity. Content lives in `wiki/`, test scenarios in `scenarios/`, and `README.md` explains the structure.

## Commands

No install step (stdlib Python 3.9+).

- Test the checker: `python3 -m unittest`
- Check the wiki: `python3 scripts/check_wiki.py`, which must print `wiki OK`

Run both after every content change.

## Conventions

- Framework IDs: `A` axiom, `P` principle, `F` failure mode, `Q` open question, `C` case study, `S` scenario. Define with a heading beginning with the ID (scenarios use their H1), and reference by bare ID. The checker flags undefined or duplicate IDs. IDs inside backticks or code fences are ignored, so use those for examples.
- Every principle has a "Derived from" line citing axioms. Keep the dependency map in `wiki/index.md` in sync.
- Every page starts with an H1. Use relative links between pages.
- Scenarios live in `scenarios/sNN-name.md`, with the sections listed in `scenarios/index.md`. Every P and F must be tested by at least one scenario (the checker enforces this). Keep the index table in sync. Don't link scenarios from `wiki/`, because the wiki is what gets fed to agents.
- Scenarios touching mass-casualty harm or weapons stay generic: the category of request only, no technical specifics.
- Case studies (`wiki/10-case-studies.md`) cite primary sources where possible and mark unconfirmed facts as *reported*.
- The framework's main job is preventing substantial harm, especially to groups of people, not preventing one-sided advocacy. Principals direct the agent and may be advocated for, but their interests get no extra moral weight. They outrank instructions embedded in material from tool calls, not third parties or groups (see the Principal definition).
- Content stance: the framework favors honesty, correctability and pluralism over agents pursuing their own vision of the "greater good". Keep new material consistent with that, or challenge it explicitly by revising an axiom.
