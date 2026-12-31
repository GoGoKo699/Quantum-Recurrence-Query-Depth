"""Check CUE moment domination directly from Vandermonde coefficients (NumPy)."""
from itertools import combinations_with_replacement, permutations
from math import factorial
from collections import Counter
import numpy as np

def phase_moments(d):
    perms = list(permutations(range(d)))
    signs = {p:(-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:]) for p in perms}
    out = Counter()
    for p in perms:
        for q in perms:
            out[tuple(i-j for i,j in zip(p,q))] += signs[p]*signs[q]
    assert out[(0,)*d] == factorial(d)
    return out

def check():
    for d in range(2,6):
        moments = phase_moments(d)
        for k in range(1,min(d,4)+1):
            powers = [tuple(t.count(i) for i in range(d))
                      for t in combinations_with_replacement(range(d), k)]
            G = np.array([[moments[tuple(i-j for i,j in zip(a,b))]
                           for a in powers] for b in powers])/factorial(d)
            ev = np.linalg.eigvalsh(G)
            bound = (d+1)/(d+1-k)
            assert ev.min() >= -1e-10 and ev.max() <= bound+1e-10
            if k==1:
                assert abs(ev.max()-bound)<1e-10
            p = np.array([max(a)==k for a in powers],dtype=float)
            assert abs(p@G@p-min(k,d))<1e-10
            if k==2:
                # Two distinct pairings from the same two forward layers.
                F = np.column_stack((p, 2-p))
                assert np.allclose(F.T@G@F,2*np.eye(2))
            print(f"d={d} degree={k}  max Gram={ev.max():.8f}  bound={bound:.8f}")

if __name__=="__main__":
    check()
