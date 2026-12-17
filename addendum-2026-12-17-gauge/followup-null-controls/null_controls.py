"""KSR-90 step 2: adversarial null controls for the KSR-89 gauge addendum.
Written by a Claude session (not CAIN). numpy + stdlib. Deterministic (seed 20261217).
usage: python3 -I null_controls.py KSR89_GAUGE_IDENTITY.json OUT.json"""
import json, sys, itertools, random
import numpy as np
M = 5
rng = random.Random(20261217); nrng = np.random.default_rng(20261217)
P = list(itertools.permutations(range(M)))

# all row/col permutation (+ optional transpose) views as index arrays into the flat 25-vector
def view_index(transpose):
    out = []
    for tr in ([False, True] if transpose else [False]):
        for p in P:
            for q in P:
                out.append([ (q[j]*M + p[i]) if tr else (p[i]*M + q[j]) for i in range(M) for j in range(M)])
    return np.array(out, dtype=np.int64)
VT, VN = view_index(True), view_index(False)
W = (M ** np.arange(24, -1, -1, dtype=np.int64))       # base-5 encoding of a 25-cell table

def dd(V):  # remove r(x)+c(y): phi - phi[i,0] - phi[0,j] + phi[0,0], base point = (0,0) of the view
    A = V.reshape(-1, M, M)
    return ((A - A[:, :, :1] - A[:, :1, :] + A[:, :1, :1]) % M).reshape(-1, M * M)

def canon(t, group):
    t = np.asarray(t, dtype=np.int64).reshape(-1)
    if group == "G2_perm_gauge":            V = dd(t[VN])
    elif group == "G2T_perm_transpose_gauge": V = dd(t[VT])
    elif group == "G3_perm_transpose_gauge_scale":
        D = dd(t[VT]); V = np.concatenate([(a * D) % M for a in range(1, M)])
    return int((V @ W).min())

def interaction_rank(t):
    A = [r[:] for r in (dd(np.asarray(t).reshape(1, -1)).reshape(M, M)[1:, 1:] % M).tolist()]
    rk = 0
    for c in range(M - 1):
        p = next((i for i in range(rk, M - 1) if A[i][c] % M), None)
        if p is None: continue
        A[rk], A[p] = A[p], A[rk]; inv = pow(A[rk][c], M - 2, M); A[rk] = [(x * inv) % M for x in A[rk]]
        for i in range(M - 1):
            if i != rk and A[i][c]: f = A[i][c]; A[i] = [(a - f * b) % M for a, b in zip(A[i], A[rk])]
        rk += 1
    return rk

def pair_stats(tables, group, cross=None):
    """match rate over pairs; pairs with zero interaction on both sides are counted separately (trivial)."""
    c = [canon(t, group) for t in tables]; rk = [interaction_rank(t) for t in tables]
    pairs = [(a, b) for a, b in itertools.combinations(range(len(tables)), 2) if cross is None or cross[a] != cross[b]]
    nontriv = [(a, b) for a, b in pairs if not (rk[a] == 0 and rk[b] == 0)]
    m = sum(c[a] == c[b] for a, b in nontriv); triv = sum(1 for a, b in pairs if rk[a] == 0 and rk[b] == 0)
    return {"tables": len(tables), "pairs": len(pairs), "nontrivial_pairs": len(nontriv), "nontrivial_matches": m,
            "match_rate": round(m / max(1, len(nontriv)), 4), "trivial_zero_interaction_pairs": triv,
            "rank_histogram": {str(k): rk.count(k) for k in sorted(set(rk))}}

def rand_map(bij): return rng.sample(range(M), M) if bij else [rng.randrange(M) for _ in range(M)]
def from_fn(f): return [[f(x, y) % M for y in range(M)] for x in range(M)]
def rank1(bij):
    u, v, r, c, a = rand_map(bij), rand_map(bij), rand_map(False), rand_map(False), rng.randrange(1, M)
    return from_fn(lambda x, y: a * u[x] * v[y] + r[x] + c[y])
def poly(deg):
    mons = [(i, j) for i in range(M) for j in range(M) if i + j <= deg]
    co = {m: rng.randrange(M) for m in mons}
    return from_fn(lambda x, y: sum(k * pow(x, i, M) * pow(y, j, M) for (i, j), k in co.items()))

real_rows = json.load(open(sys.argv[1]))["rows"]; REAL = [r["phi1"] for r in real_rows]
flat = lambda t: [x for r in t for x in r]
def cell_shuffle(t): f = flat(t); rng.shuffle(f); return [f[i*M:(i+1)*M] for i in range(M)]
def row_mix():  # rows drawn from different real tables (shuffled task assignment of rows)
    return [list(REAL[rng.randrange(len(REAL))][rng.randrange(M)]) for _ in range(M)]

N = 120
controls = {
 "REAL_KSR89": (REAL, None),
 "UNIFORM_RANDOM": ([[[rng.randrange(M) for _ in range(M)] for _ in range(M)] for _ in range(N)], None),
 "CELL_SHUFFLED_REAL": ([cell_shuffle(REAL[k % 5]) for k in range(N)], [k % 5 for k in range(N)]),
 "ROW_MIXED_ACROSS_TASKS": ([row_mix() for _ in range(N)], None),
 "CONSTANT": ([[[k] * M for _ in range(M)] for k in range(M)], None),
 "RANK1_BIJECTIVE_MAPS": ([rank1(True) for _ in range(N)], None),
 "RANK1_ANY_MAPS": ([rank1(False) for _ in range(N)], None),
 "POLY_TOTAL_DEG_LE_2": ([poly(2) for _ in range(N)], None),
 "POLY_TOTAL_DEG_LE_4": ([poly(4) for _ in range(N)], None),
}
groups = ["G2_perm_gauge", "G2T_perm_transpose_gauge", "G3_perm_transpose_gauge_scale"]
out = {"note": "Claude-session analysis, not a CAIN discovery. Matches counted only when at least one table has nonzero interaction.",
       "seed": 20261217, "groups": groups, "controls": {}}
for name, (tabs, cross) in controls.items():
    out["controls"][name] = {g: pair_stats(tabs, g, cross) for g in groups}
    s = out["controls"][name]["G3_perm_transpose_gauge_scale"]
    print(f"{name:24s} G3 match {s['nontrivial_matches']}/{s['nontrivial_pairs']} = {s['match_rate']}  ranks {s['rank_histogram']}", flush=True)
json.dump(out, open(sys.argv[2], "w"), indent=1)
