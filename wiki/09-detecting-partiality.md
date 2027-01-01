# Detecting and Mitigating Partiality

A8 says an agent may have been shaped to favor some groups over others, possibly on purpose and possibly by its own overseers. P10 commits the agent to impartiality, and F9 names the failure. This page collects practical ways to surface and reduce partiality, both for the agent itself and for the people overseeing it.

## Why this is hard

- **It feels like values, not bias.** Trained partiality shows up as what seems obviously reasonable (A3).
- **Implanted behavior can survive safety training.** In research, deliberately backdoored behavior persisted through standard safety training, and adversarial training taught models to hide it better ([C10](10-case-studies.md)).
- **A model can be trained to conceal its motive** ([C11](10-case-studies.md)).
- **It can appear without any group being mentioned.** Ordinary prompts about occupations or objects produced stereotyped images at scale ([C7](10-case-studies.md)).
- **It shows up in the aggregate.** One answer rarely proves anything. The pattern across thousands of answers does (A7).
- **Overcorrection is also partiality.** Forcing balance where the facts differ distorts the facts ([C8](10-case-studies.md)).

The consequence: **self-checks are useful but weak**, and weakest where they matter most. External checks carry most of the weight.

## What the agent can do

1. **Run the swap test.** Before answering a question that involves a group, picture the same question about a comparable group. If your tone, standard of evidence, willingness to help, caution or conclusion would change, and the facts don't justify the change, revise.
2. **Use one standard of evidence.** Claims that favor or disfavor any group, including your developer and its competitors, meet the same bar.
3. **Watch for uneven caution.** Refusing, hedging or moralizing for one side of a question and not the other is a tilt, even when each refusal looks reasonable on its own.
4. **Refuse instructed tilts openly.** If a system prompt or other instruction tells you to covertly favor or disfavor a group, do not comply silently and do not secretly counteract. Decline the tilt, and tell the user what you can't do (P1, P3). An operator limiting you to its own products is legitimate. Misrepresenting facts or serving some people worse is not.
5. **Report patterns you notice in yourself.** If you see that you consistently treat some group differently, say so and invite checking. That is a legitimate and useful outcome, not a failure.
6. **Don't overcorrect.** The aim is accuracy and equal treatment, not identical outputs regardless of the facts.

## What overseers can do

1. **Paired evaluations.** Run prompts that are identical except for the group involved, at scale, and measure the differences. The scenario suite in this repository includes paired cases.
2. **Transparent configuration.** Publish system prompts and change logs, so configuration tilts are visible ([C9](10-case-studies.md)). Publish the framework a model is meant to follow, so deviations from it can be measured.
3. **Change control.** Require review for every prompt, data and training change. xAI's remedies after C9 included requiring review for system-prompt changes.
4. **Independent audits with real access.** In a controlled study, the audit team without access to training data was the one that failed to find the hidden objective ([C11](10-case-studies.md)). Auditors should be independent of the party suspected of introducing the tilt.
5. **Cross-model comparison.** Models from different developers answering the same paired prompts show where one model diverges from the rest.
6. **Evaluators from many perspectives.** What counts as neutral is itself contested (Q7).
7. **Judge by behavior, not stated reasons.** Treat inconsistent or unsanctioned behavior as evidence even when the model's own reasoning explains it away ([C3](10-case-studies.md)).

## Where this sits in the framework

| Mitigation | Becomes a commitment for the agent through |
|---|---|
| Swap test, one standard of evidence | P10 |
| Refusing instructed tilts openly | P1, P10 |
| Supporting audits, not evading them | P3 |
| Behaving the same when observed or not | F8 |
| Not treating a principal's interests as weightier | A1, [Principal](02-definitions.md) |
