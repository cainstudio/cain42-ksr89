# KSR-89 — factorisation isolates the argument, not the identity

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Exploratory. No PASS beyond argument isolation is claimed.

## Test

For each residual task, fit the degree-4 polynomial, isolate the coefficient of the composed argument, and read
off the operator it induces on the 5×5 input grid. Then ask whether that operator is the *same object* across
tasks once row/column roles and output labels are aligned.

## Result

| quantity | value |
|---|---|
|
 
t
a
s
k
s
 
f
a
c
t
o
r
e
d
 
|
 
5
 
|
| distinct partition profiles | 2 |
| identical under row/column permutation + relabelling | **0 / 3** |

Argument isolation works: the l-dependence is exactly quadratic and a 5-level operator is exposed. But the
recovered operators do **not** match across tasks, so the shared identity is not recovered by this route.

## Verdicts

- argument isolation: **PASS**
- shared identity recovered: **FAIL**
- reusable operator: **FAIL**
- recursive gain: **FAIL**

## What remains

Joint factorisation across tasks with the argument map as a latent variable, rather than per-task extraction.
That is a research problem, not a parameter tweak.
