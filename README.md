# KSR-89 — factorisation isolates the argument, not the identity

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Tried the last mechanism: recover the operator shared across tasks by factorising each task's polynomial and
isolating the composed argument.

- Argument isolation: **PASS** — 5 tasks factored, l-dependence exactly quadratic, a 5-level operator exposed.
- Shared identity: **FAIL** — **0/3** task pairs matched under row/column permutation and value relabelling.

So the system can see the operator's *effect* but not recover the *same object* across tasks. Without identity
there is no reuse, no inheritance, no compounding. True RSI is **not established**.

The remaining problem: joint factorisation with the per-task argument map as a latent variable.

## Addendum, 17 December 2026 (exploratory)

A re-analysis of `KSR89_GAUGE_IDENTITY.json` finds that, if operators may also differ by terms that depend on one argument alone (an additive gauge), 3 of 10 task pairs match: three tasks from generations 1-3 reduce to multiplication mod 5. This is after the fact, not preregistered, and not a CAIN discovery. Reuse is not shown. The KSR-89 verdicts are unchanged. [Details and scripts](addendum-2026-12-17-gauge/README.md)

**Correction, same day:** the addendum did not cite KSR-90/91/92, which had already tested wider symmetry groups. Read together with them, the match shows that the *class* (rank-1 product structure) is shared, not an operator; null controls are in `addendum-2026-12-17-gauge/followup-null-controls/`.
