# KSR-89 — factorisation isolates the argument, not the identity

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Tried the last mechanism: recover the operator shared across tasks by factorising each task's polynomial and
isolating the composed argument.

- Argument isolation: **PASS** — 5 tasks factored, l-dependence exactly quadratic, a 5-level operator exposed.
- Shared identity: **FAIL** — **0/3** task pairs matched under row/column permutation and value relabelling.

So the system can see the operator's *effect* but not recover the *same object* across tasks. Without identity
there is no reuse, no inheritance, no compounding. True RSI is **not established**.

The remaining problem: joint factorisation with the per-task argument map as a latent variable.
