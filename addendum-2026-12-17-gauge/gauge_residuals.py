"""Triviality check for gauge_check.py: prints each operator after removing row/column terms, and its GF(5) interaction rank. stdlib only."""
import json, sys, random, itertools
sys.argv=[sys.argv[0]]+sys.argv[1:]
M=5; rows=json.load(open(sys.argv[1]))["rows"]
def dd(t): return [[(t[i][j]-t[i][0]-t[0][j]+t[0][0])%M for j in range(M)] for i in range(M)]
for r in rows:
    d=dd(r["phi1"]); nz=sum(x!=0 for row in d for x in row)
    # is the residual a pure product a*x'*y' (bilinear) after relabel? report rank over GF(5)
    A=[row[1:] for row in d[1:]]
    def rank(A):
        A=[r[:] for r in A]; rk=0; c=0
        for c in range(len(A[0])):
            p=next((i for i in range(rk,len(A)) if A[i][c]%M),None)
            if p is None: continue
            A[rk],A[p]=A[p],A[rk]; inv=pow(A[rk][c],M-2,M)
            A[rk]=[(x*inv)%M for x in A[rk]]
            for i in range(len(A)):
                if i!=rk and A[i][c]: f=A[i][c]; A[i]=[(a-f*b)%M for a,b in zip(A[i],A[rk])]
            rk+=1
        return rk
    print(r["tid"], "nonzero after gauge:", nz, "/25  GF(5) rank of interaction:", rank(A))
    for row in d: print("   ", row)
