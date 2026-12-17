# Follow-up check: is the KSR-89 gauge match real, trivial or useful?

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Who did this:** a Claude session (an AI agent working for the project). It is a check of the exploratory [KSR-89 addendum](https://github.com/cainstudio/cain42-ksr89/tree/main/addendum-2026-12-17-gauge). Nothing here was discovered by CAIN, and nothing here counts toward any autonomous-discovery score.

KSR-89's own results are unchanged and kept separate:

- KSR-89, preregistered group (permutations + value relabelling): **0 / 3** pairs identical.
- Exploratory addendum, wider group (+ additive row/column gauge): **3 / 10** pairs identical.

## Prior work this must be read with

The CAIN line had already gone further than the addendum on 6–7 December:

- [KSR-90](https://github.com/cainstudio/cain42-ksr90): joint factorisation with a canonical affine gauge fails; the tasks are `h(U,V)` with both arguments latent.
- [KSR-91](https://github.com/cainstudio/cain42-ksr91): the two-argument structure holds, but there is no shared operator.
- [KSR-92](https://github.com/cainstudio/cain42-ksr92): preregistered, under groups up to AGL(2,5) plus an output affine map. Operators share an orbit at chance or below. What is reusable is the low-degree polynomial **class**: held-out cost 0.153 of a full table, CONFIRMED.

The checks below agree with KSR-92: the match is a property of the class (rank-1 product structure), not a shared operator.

## A. Null controls (`null_controls.py`, seed 20261217)

A pair counts as a match only if at least one of its two tables has a nonzero interaction; pairs where both are purely additive are reported separately as trivial.

"Interaction rank" is the GF(5) rank of `phi(x,y) - phi(x,0) - phi(0,y) + phi(0,0)`.

| Control | Pairs matching (perm + transpose + gauge + scale) | Interaction rank |
|---|---|---|
| Real KSR-89 tables | **3 / 10** | four of rank 1, one of rank 0 |
| Uniform random tables | 0 / 7,140 | 3–4 |
| Real tables with cells shuffled | 0 / 5,760 | 3–4 |
| Rows mixed across real tasks | 249 / 7,140 (3.5%) | mostly 2 |
| Constant tables | no nontrivial pairs; all 10 pairs trivial | 0 |
| Random rank-1, one-to-one maps | **7,140 / 7,140** | 1 |
| Random rank-1, any maps | 665 / 7,140 (9.3%) | 1 |
| Random polynomials, total degree ≤ 2 | 4,465 / 6,840 (65%) | 0–1 |
| Random polynomials, total degree ≤ 4 | 458 / 7,140 (6.4%) | mostly 2–3 |

Results for the smaller groups (without transpose or scaling) are in `null_controls_out.json`. They give the same picture.

**Reading.**
- *Not an accidental collision and not a normalisation artifact:* random and shuffled tables never match, and their interaction rank is 3–4.
- *Genuine structure:* the real tables have rank ≤ 1. Among random degree-4 polynomials, that happens 2 times in 120.
- *But the identity follows from that structure:* every rank-1 table with one-to-one maps matches `x·y`. So "the same operator" means exactly "a rank-1 product interaction".
- That structure is common in low-degree polynomial classes (65% of degree ≤ 2 pairs). The match is therefore largely what such a task generator produces, not evidence of reuse.

## B. Is the structure useful? Observation savings (`observation_savings.py`, seed 20261218)

The class is every table `a·u(x)·v(y) + r(x) + c(y)` over Z5. It has 97,345 rank ≤ 1 interactions times the additive part.

For each table, cells are revealed in a random order. We find the smallest number after which exactly one table in the class fits them. This is exact: the script enumerates every interaction and solves the additive part over GF(5). Without the class, the whole table must be memorised: 25 cells.

| Table | Cells needed (10 random orders) | Mean |
|---|---|---|
| `Z5:1:train:3` | 16, 20, 16, 16, 18, 16, 18, 17, 16, 17 | 17.0 |
| `Z5:2:train:4` | 17, 17, 16, 16, 17, 16, 16, 16, 17, 17 | 16.5 |
| `Z5:3:train:0` | 16, 16, 17, 22, 18, 16, 15, 16, 18, 16 | 17.0 |
| `Z5:3:train:5` | 17, 16, 17, 19, 18, 16, 17, 19, 16, 16 | 17.1 |
| `Z5:3:train:1` (no interaction) | 25 every time | 25 |
| 30 random tables in the class (90 orders) | 16–25 | 19.2 |

**Reading.** For tables that have the product structure, knowing it pins the table down from about 17 of 25 cells: about 8 fewer observations, or 32%. That is close to the information floor of about 16 cells for this class. A purely additive table gains nothing; its interaction-free form is hard to certify inside this class. The structure is therefore useful, in a measurable but modest way.

## What this does not show

- It does not show that CAIN can find this structure itself.
- It does not show that a primitive built from it transfers to unseen task families at equal compute. KSR-92 tested that kind of reuse and left these open: beating strong per-task search, second-order gain, cross-domain transfer (underpowered) and reliability (1.43% false identifications against a 1% gate).
- It is not second-order RSI evidence.

## Check it yourself (Python 3 + numpy)

```
python3 -I null_controls.py ../../KSR89_GAUGE_IDENTITY.json null_controls_out.json        # ~3 min
python3 -I observation_savings.py ../../KSR89_GAUGE_IDENTITY.json observation_savings_out.json   # ~2 min
```

Run from this folder with `../../KSR89_GAUGE_IDENTITY.json` as the input.
