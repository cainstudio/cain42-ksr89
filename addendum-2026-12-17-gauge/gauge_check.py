"""Exploratory: are KSR-89's per-task operators (phi1, 5x5 over Z5) the same object
under wider equivalence groups than KSR-89 tested? stdlib only. usage: gauge_check.py GAUGE_IDENTITY.json"""
import json, sys, itertools
M = 5
rows = json.load(open(sys.argv[1]))["rows"]
T = [r["phi1"] for r in rows]; ids = [r["tid"] for r in rows]
P = list(itertools.permutations(range(M)))
def views(t):                      # all row/col permutations, with and without transpose
    for tt in (t, [list(c) for c in zip(*t)]):
        for p in P:
            for q in P:
                yield [[tt[p[i]][q[j]] for j in range(M)] for i in range(M)]
def canon_bij(t):                  # G1: value bijection -> relabel by first occurrence
    m, out = {}, []
    for v in (x for r in t for x in r):
        m.setdefault(v, len(m)); out.append(m[v])
    return tuple(out)
def canon_aff_gauge(t, scale):     # G2: a*phi + r(x) + c(y), base point (0,0) after permutation
    d = [[(t[i][j] - t[i][0] - t[0][j] + t[0][0]) % M for j in range(M)] for i in range(M)]
    if not scale: return tuple(x for r in d for x in r)
    return min(tuple((a * x) % M for r in d for x in r) for a in range(1, M))
groups = {"G0 perm+bijection (KSR-89 group, no transpose)": None,
          "G1 perm+transpose+bijection": lambda t: canon_bij(t),
          "G2 perm+transpose+additive row/col gauge": lambda t: canon_aff_gauge(t, False),
          "G3 perm+transpose+additive gauge+scale": lambda t: canon_aff_gauge(t, True)}
def orbit(t, f, transpose=True):
    s = set()
    for k, v in enumerate(views(t)):
        if not transpose and k >= len(P) ** 2: break
        s.add(f(v))
    return s
res = {"tasks": ids, "groups": {}}
for name, f in groups.items():
    orb = [orbit(t, canon_bij, False) if f is None else orbit(t, f) for t in T]
    pairs = {f"{ids[a]}~{ids[b]}": bool(orb[a] & orb[b]) for a, b in itertools.combinations(range(len(T)), 2)}
    res["groups"][name] = {"matching_pairs": sum(pairs.values()), "of": len(pairs), "pairs": pairs,
                           "degenerate_tasks": [ids[i] for i, o in enumerate(orb) if len(next(iter(o)) and set(next(iter(o)))) <= 1]}
    print(f"{name}: {sum(pairs.values())}/{len(pairs)}", [k for k, v in pairs.items() if v])
json.dump(res, open("gauge_check_out.json", "w"), indent=1)
