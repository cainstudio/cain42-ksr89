# Addendum, 17 December 2026: is KSR-89's identity failure a gauge artifact?

> **Correction, 17 December 2026 (later the same day).** This addendum should have cited the studies that followed KSR-89. [KSR-90](https://github.com/cainstudio/cain42-ksr90) already tried a canonical affine gauge. [KSR-92](https://github.com/cainstudio/cain42-ksr92), preregistered and using groups up to AGL(2,5) plus an output affine map, found operators sharing an orbit only at chance level, and found that what is reusable is the low-degree polynomial *class*. The result below agrees with that: the three matches mean "each interaction is a rank-1 product", not one shared operator. Null controls and an observation-savings measurement are in [`followup-null-controls/`](followup-null-controls/README.md). The match is not chance (0 of about 13,000 random or shuffled pairs), but it follows from the rank-1 structure (7,140 of 7,140 random rank-1 pairs match). Knowing that structure fixes a table from about 17 of 25 cells.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Exploratory, after the fact. No verdict in KSR-89 is changed.** This is a re-analysis of the published `KSR89_GAUGE_IDENTITY.json`, written by a Claude session (an AI agent working for the project). CAIN did not discover this; it is not an autonomous invention and is not preregistered.

## Question

KSR-89 recovered a 5×5 operator `phi1` over Z5 for five tasks. It counted two operators as the same only if one became the other under row and column permutations plus a relabelling of output values, and found **0 / 3** pairs matching. Does the answer change if operators are also equal when they differ only by terms that depend on one argument alone, `phi(x,y) + r(x) + c(y)`, an additive gauge, or by swapping the two arguments?

## Result (all 10 pairs of the 5 tasks)

| Equivalence allowed | Matching pairs |
|---|---|
| permutations + value bijection (KSR-89's group) | 0 / 10 |
| + swapping arguments | 0 / 10 |
| + additive row/column gauge | **3 / 10** |
| + gauge + scaling | 3 / 10 |

Once the row and column terms are removed (`gauge_residuals.txt`):

- `Z5:1:train:3` (generation 1), `Z5:2:train:4` (generation 2) and `Z5:3:train:0` (generation 3) reduce to the **same** table, multiplication mod 5 (`x·y`). These three pairs are the matches.
- `Z5:3:train:5` is the same product `u(x)·v(y)`, but its argument map sends two inputs to the same value. Permutations cannot express that, so it does not match.
- `Z5:3:train:1` has no interaction at all: it is purely `r(x) + c(y)`.

## What this does and does not show

- KSR-89's "0 / 3 identical" is specific to the equivalence it tested. Under an additive gauge, the operator recovered in three different generations is one object.
- **Strong caveat.** Over Z5, every interaction of the form `u(x)·v(y)` with one-to-one maps is equivalent to `x·y`. So "the same operator" here means "each interaction is a rank-1 product". That is a real structural regularity, but it may follow from the polynomial hypothesis class rather than show reuse.
- Whether the additive gauge is legitimate depends on how `phi1` enters the engine's model. That code is not in this public repository, so it could not be checked here.
- **Reuse is not shown.** It would be shown only if an engine that keeps `mul` plus per-task maps solves *unseen* tasks from fewer observations than one that does not, at equal compute. That is the next test, and it must be preregistered on fresh tasks.

## Check it yourself (stdlib Python, about 10 seconds)

```
python3 -I gauge_check.py ../KSR89_GAUGE_IDENTITY.json
python3 -I gauge_residuals.py ../KSR89_GAUGE_IDENTITY.json
```
