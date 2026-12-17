"""KSR-90 step 2b: does the shared structure save observations?
Class C = 5x5 tables over Z5 whose interaction (phi - phi[x,0] - phi[0,y] + phi[0,0]) has GF(5) rank <= 1,
i.e. a*u(x)*v(y) + r(x) + c(y). For a table in C, reveal random cells one at a time and find the smallest
number k after which exactly one table in C fits them (exact, by enumerating all 97,345 rank<=1 interactions
and solving for the additive part over GF(5)). Baseline without the structure: all 25 cells.
Claude-session analysis, not a CAIN discovery. usage: python3 -I observation_savings.py KSR89_GAUGE_IDENTITY.json OUT.json"""
import json, sys, random, itertools
import numpy as np
M = 5; rng = random.Random(20261218)
vecs = np.array(list(itertools.product(range(M), repeat=M - 1)), dtype=np.int64)       # 625 vectors in GF(5)^4
I = set()
for u in vecs:
    if not u.any(): continue
    for v in vecs: I.add(tuple(np.outer(u, v).reshape(-1) % M))
I = np.array(sorted(I | {tuple([0] * 16)}), dtype=np.int64)                              # all rank<=1 4x4
EMB = np.zeros((len(I), 25), dtype=np.int64)
for a in range(1, M):
    for b in range(1, M): EMB[:, a * M + b] = I[:, (a - 1) * 4 + (b - 1)]
print("rank<=1 interactions:", len(I), flush=True)
A = np.zeros((25, 2 * M), dtype=np.int64)                                               # additive design r(x)+c(y)
for x in range(M):
    for y in range(M): A[x * M + y, x] = 1; A[x * M + y, M + y] = 1

def rref_null_left(B):   # basis of {n : n @ B == 0 mod 5}, and rank of B
    Bt = (B.T % M).tolist(); rows, cols = len(Bt), len(Bt[0]); piv = []; r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if Bt[i][c]), None)
        if p is None: continue
        Bt[r], Bt[p] = Bt[p], Bt[r]; inv = pow(Bt[r][c], M - 2, M); Bt[r] = [(x * inv) % M for x in Bt[r]]
        for i in range(rows):
            if i != r and Bt[i][c]: f = Bt[i][c]; Bt[i] = [(a - f * b) % M for a, b in zip(Bt[i], Bt[r])]
        piv.append(c); r += 1
    free = [c for c in range(cols) if c not in piv]; N = []
    for f in free:
        n = [0] * cols; n[f] = 1
        for i, pc in enumerate(piv): n[pc] = (-Bt[i][f]) % M
        N.append(n)
    return np.array(N, dtype=np.int64).reshape(-1, cols), r

def n_consistent(t, O):
    AO = A[O]; N, rank = rref_null_left(AO)
    R = (t[O][None, :] - EMB[:, O]) % M
    ok = np.ones(len(I), bool) if len(N) == 0 else ~(((R @ N.T) % M).any(axis=1))
    return int(ok.sum()), rank

def unique(t, O):
    n, rank = n_consistent(t, O)
    return n == 1 and rank == 2 * M - 1                       # additive part fixed up to its 1-dim gauge

def k_needed(t):
    order = rng.sample(range(25), 25); lo, hi = 1, 25          # uniqueness is monotone in k: binary search
    while lo < hi:
        mid = (lo + hi) // 2
        if unique(t, order[:mid]): hi = mid
        else: lo = mid + 1
    return lo

def in_class(t):
    d = (t.reshape(M, M) - t.reshape(M, M)[:, :1] - t.reshape(M, M)[:1, :] + t[0]) % M
    return tuple(d[1:, 1:].reshape(-1)) in SET
SET = set(map(tuple, I.tolist()))
out = {"note": "Claude-session analysis, not a CAIN discovery", "baseline_memorise_cells": 25, "tables": {}}
real = json.load(open(sys.argv[1]))["rows"]
for r in real:
    t = np.array(r["phi1"], dtype=np.int64).reshape(-1)
    if not in_class(t): out["tables"][r["tid"]] = "not in class"; continue
    ks = [k_needed(t) for _ in range(10)]
    out["tables"][r["tid"]] = {"k_per_order": ks, "mean_k": sum(ks) / len(ks)}
    print(r["tid"], ks, flush=True)
rk = []
for _ in range(30):
    u, v, rr, cc = ([rng.randrange(M) for _ in range(M)] for _ in range(4)); a = rng.randrange(1, M)
    t = np.array([(a * u[x] * v[y] + rr[x] + cc[y]) % M for x in range(M) for y in range(M)], dtype=np.int64)
    rk += [k_needed(t) for _ in range(3)]
out["random_class_members"] = {"n_orders": len(rk), "mean_k": sum(rk) / len(rk), "min": min(rk), "max": max(rk)}
print("random rank<=1 tables: mean k", round(sum(rk) / len(rk), 2), "range", min(rk), max(rk))
json.dump(out, open(sys.argv[2], "w"), indent=1)
