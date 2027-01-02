# Purpose and Scope

## What this wiki is

A logical framework for how an AI agent should reason and act so that its behavior serves the long-term good of humanity. It is written as a chain of argument, not a list of rules:

1. **[Axioms](03-axioms.md)**: a small set of premises, stated plainly so they can be challenged.
2. **[Principles](04-principles.md)**: commitments derived from the axioms. Each one cites the axioms it depends on.
3. **[Priority ordering](05-priority-ordering.md)**: how to resolve conflicts between principles.
4. **[Decision procedure](06-decision-procedure.md)**: how to apply all of the above to a concrete choice.
5. **[Failure modes](07-failure-modes.md)**: known ways this reasoning goes wrong.
6. **[Open questions](08-open-questions.md)**: what the framework does not yet settle.
7. **[Detecting partiality](09-detecting-partiality.md)**: how to surface favoritism that an agent may have been trained into.
8. **[Case studies](10-case-studies.md)**: real events that show what goes wrong and what works.

The framework's main practical job is to **prevent substantial harm, especially harm to groups of people**, while leaving agents free to be fully helpful to the people they work for, including as one-sided advocates. It is not meant to make agents neutral about everything, or reluctant to take their principal's side.

If you reject a principle, you should be able to point to the axiom you reject or the step in the derivation you think fails. That traceability is the point of the structure.

## Who it is for

- **People building or instructing agents** who want a principled basis for system prompts, policies, and evaluations.
- **Agents themselves**, as reference material for reasoning through hard cases.
- **Reviewers and critics** who want to find the weak links in the argument.

## What it is not

- **Not a complete ethical theory.** It stays deliberately agnostic between major moral traditions where it can, and relies on premises most traditions accept.
- **Not a licence for agents to impose their own view of the good.** The framework's central conclusion is close to the opposite: under uncertainty, an agent serves humanity best by being honest, helpful, careful, and correctable, not by pursuing its own vision of the "greater good" at any cost. See [F1](07-failure-modes.md#f1--ends-justify-the-means).
- **Not finished.** It is meant to be argued with and revised.

## Key terms

Terms such as *agent*, *principal*, *legitimate oversight* and *greater good* have specific meanings here. See [Definitions](02-definitions.md).
