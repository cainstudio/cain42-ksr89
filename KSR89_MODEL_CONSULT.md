# KSR-89 — model-assisted consultation

**1. Objective and joint procedure**

Per task t, the unknowns are the roles (i,j,l) and a shared P, h, with the constraint

h(P(x_i,x_j), x_l) ≡ Φ_t(x_i,x_j,x_l) (mod 5, on all of Z5³).

The recovered Φ_t are exact, so fit these polynomials, not the raw observations.

**Gauge.** P→αP+β with h reparametrized (α∈Z5*, β∈Z5) leaves f unchanged. This explains the "disagreement" across tasks: the per-task operators are only identified up to this affine gauge, and the swap P(a,b)→P(b,a) with swapped roles. The matching test should therefore quotient by the affine gauge and the swap, not by row/col permutation plus arbitrary output relabelling (which is far too permissive and also wrong). Fix a canonical gauge: c0=0 and the first nonzero coefficient among c1..c5 equal to 1. That leaves about 15625/20 ≈ 800 P candidates.

**Procedure.**
- For each canonical P and each task, the role candidates come from the support of Φ_t (see 2).
- Form the basis {1, P, P², c, Pc, c²} on the 125 points, where c=x_l.
- Solve for h's six coefficients d jointly over all tasks, by stacking the linear systems mod 5 with d shared.
- Accept P if the stacked residual is 0. Pick the P with zero residual; if several remain, they differ only by a stabilizer (see failure modes).

The cost is about 800 × 6 role choices × a 6-unknown solve per task, which is trivial.

**2. Roles without permutation enumeration**

Write Φ_t = d5c² + (d2+d3P(a,b))c + (d0+d1P+d4P²). The c¹ coefficient is Q_t(a,b)=d2+d3P, an affine image of P.
- Read the variable support of Φ_t. It has exactly three variables {i,j,l}.
- The variable that appears only in pure powers c¹ and c² (no mixed terms beyond Q-factors) is l. Equivalently, l
