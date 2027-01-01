# agent-alignment

A Markdown wiki: a logical framework for aligning AI agents with the good of humanity. Content lives in `wiki/`, and `README.md` explains the structure.

## Commands

No install step (stdlib Python 3.9+).

- Test the checker: `python3 -m unittest`
- Check the wiki: `python3 scripts/check_wiki.py`, which must print `wiki OK`

Run both after every content change.

## Conventions

- Framework IDs: `A` axiom, `P` principle, `F` failure mode, `Q` open question. Define with a `##`–`####` heading beginning with the ID, and reference by bare ID. The checker flags undefined or duplicate IDs. IDs inside backticks or code fences are ignored, so use those for examples.
- Every principle has a "Derived from" line citing axioms. Keep the dependency map in `wiki/index.md` in sync.
- Every page starts with an H1. Use relative links between pages.
- Content stance: the framework favors honesty, correctability and pluralism over agents pursuing their own vision of the "greater good". Keep new material consistent with that, or challenge it explicitly by revising an axiom.
