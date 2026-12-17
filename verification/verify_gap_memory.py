#!/usr/bin/env python3
"""Exact checks for the two-forward-query shared-memory results.

Uses only the Python 3 standard library. Numerical finite checks in
verify_recurrence.py remain separate; no simulation or nonconvex optimization
in this file certifies an unrestricted d=8, r=3 converse.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import comb

PERMS = list(permutations(range(4)))
SIGN = (1, 1, -1, -1)


def cycles(p):
    todo = set(range(4))
    result = []
    while todo:
        i = min(todo)
        c = []
        while i in todo:
            c.append(i)
            todo.remove(i)
            i = p[i]
        result.append(c)
    return result


CYCLES = {p: cycles(p) for p in PERMS}


def compose(p, q):
    return tuple(p[q[i]] for i in range(4))


def inverse(p):
    return tuple(p.index(i) for i in range(4))


def solve_rational(A, b):
    """Exact Gauss-Jordan for the 24-by-24 Haar Gram matrix."""
    n = len(b)
    rows = [[F(x) for x in row] + [F(rhs)] for row, rhs in zip(A, b)]
    for j in range(n):
        i = next(i for i in range(j, n) if rows[i][j])
        rows[i], rows[j] = rows[j], rows[i]
        pivot = rows[j][j]
        rows[j] = [x / pivot for x in rows[j]]
        for i in range(n):
            if i == j or not rows[i][j]:
                continue
            scale = rows[i][j]
            rows[i] = [x - scale*y for x, y in zip(rows[i], rows[j])]
    out = [row[-1] for row in rows]
    assert all(sum(a*x for a, x in zip(row, out)) == rhs for row, rhs in zip(A, b))
    return out


@lru_cache(None)
def coefficients(d, k):
    """Coefficients of E[U⊗U⊗U†⊗U†], same conjugation on both calls."""
    G = [[d**len(CYCLES[compose(inverse(p), q)]) for q in PERMS] for p in PERMS]
    t = [d**len(CYCLES[p]) if all(sum(SIGN[i] for i in c) % k == 0
                                  for c in CYCLES[p]) else 0 for p in PERMS]
    return tuple(zip(PERMS, solve_rational(G, t)))


def probability(d, k, B, j):
    """Unconditional joint probability of block B and final basis outcome j."""
    p = F(0)
    for a, b in product(B, B):
        out, inp = (j, a, b, 0), (a, 0, j, b)
        p += sum(c for q, c in coefficients(d, k)
                 if all(out[h] == inp[q[h]] for h in range(4)))
    return p


def table(d, m, contains_zero, k):
    """Per-outcome probabilities in order: return, inside nonreturn, outside."""
    D = (d-1)*(d+1)*(d+3)
    E = (d-3)*D
    Q = (d-2)*(d-1)*(d+1)*(d+2)
    if k == 2:
        common = F(d*(d*m-m*m-2), E)
        if contains_zero:
            return (F(d*m*m+d*m+d+2*m*m-2*m-3, D),
                    F((d-m)*(d*m-6), E), common)
        return (F(m*(d+2)*(m+1), D), common, F(m*(d*d-d*m-6), E))
    assert k == 4
    common = F(d*(d*m-2), Q)
    if contains_zero:
        return (F(d*d*m+d*d-6*d-2*m*m+2*m+4, Q),
                F(d*d*m-6*d+2*m, Q), common)
    return (F(m*(d*d-2*m-2), Q), common, F(m*(d*d-2), Q))


def observations(d, block_sizes):
    labels = []
    offset = 0
    for b, m in enumerate(block_sizes):
        B = list(range(offset, offset+m))
        for j in range(d):
            typ = 0 if j == 0 else (1 if j in B else 2)
            labels.append((b, j, table(d, m, b == 0, 2)[typ],
                           table(d, m, b == 0, 4)[typ]))
        offset += m
    assert offset == d
    assert sum(x[2] for x in labels) == sum(x[3] for x in labels) == 1
    return labels


def equal_success(labels, accept):
    p2 = sum(p*accept(b, j) for b, j, p, q in labels)
    p4 = sum(q*(1-accept(b, j)) for b, j, p, q in labels)
    assert p2 == p4
    return p2


def minimax(labels):
    """Exact fractional likelihood-ratio test; no postselection."""
    # Use (q==0,p/q) for sorting, rather than a floating-point infinity.
    sorted_labels = sorted(labels, key=lambda z: (z[3] == 0,
                           z[2]/z[3] if z[3] else F(0)), reverse=True)
    x = y = F(0)
    for b, j, p, q in sorted_labels:
        if p+q == 0:
            continue
        f = min(F(1), (1-x-y)/(p+q))
        assert 0 <= f <= 1
        x += f*p
        y += f*q
        if x+y == 1:
            break
    assert x+y == 1
    return x


def partitions(n, maxm):
    if n == 0:
        yield ()
    else:
        for m in range(min(n, maxm), 0, -1):
            for tail in partitions(n-m, m):
                yield (m,)+tail


def simple_probability(d):
    return F(2*(d**4+2*d**3-10*d*d-16*d+12), d*(3*d**3+12*d*d-4*d-38))


def simple_success(d):
    return F(2*(d**5+4*d**4-2*d**3-17*d*d-2*d+15),
             (d-1)*(d+1)*(3*d**3+12*d*d-4*d-38))


def improved_probability(d):
    return F(d**5-4*d**4-10*d**3+56*d*d+12*d-144, d*d*(d+2)*(3*d*d-26))


def improved_success(d):
    return F(4*d**5+8*d**4-37*d**3-80*d*d+20*d+72,
             2*(d-1)*(d+1)*(d+2)*(3*d*d-26))


def covariant_observations(d, r):
    """Covariant Choi instrument, normalized off-first-block conditional law."""
    scale = F(d*d-1, d*r)
    a = tuple(scale*x for x in table(d, r, False, 2))
    b = tuple(scale*x for x in table(d, r, False, 4))
    labels = [(0, j, a[0 if j == 0 else 1 if j <= r else 2],
                       b[0 if j == 0 else 1 if j <= r else 2]) for j in range(d)]
    assert sum(x[2] for x in labels) == sum(x[3] for x in labels) == 1
    t = (1-a[0]-b[0]) / (r*(a[1]+b[1]))
    assert 0 <= t <= 1
    success = equal_success(labels, lambda b, j: F(1) if j == 0 else t if j <= r else F(0))
    return a, b, t, success


def shifted_polynomial(coeffs, shift=4):
    """Coefficients in x=d-shift, ascending degree."""
    return [sum(coeffs[k]*comb(k, j)*shift**(k-j) for k in range(j, len(coeffs)))
            for j in range(len(coeffs))]


def check_block_table():
    count = 0
    for d in (4, 8, 16):
        for m in range(1, d+1):
            for includes in (True, False):
                if not includes and m == d:
                    continue
                B = list(range(0 if includes else 1, m if includes else m+1))
                for k in (2, 4):
                    q = table(d, m, includes, k)
                    js = [0]
                    inside = next((j for j in B if j != 0), None)
                    outside = next((j for j in range(1, d) if j not in B), None)
                    js.extend(j for j in (inside, outside) if j is not None)
                    for j in js:
                        typ = 0 if j == 0 else 1 if j in B else 2
                        assert probability(d, k, B, j) == q[typ], (d, m, k, j)
                        count += 1
    print(f"Exact S4 Gram contraction / closed table: {count} entries passed")


def check_finite_protocols():
    a4 = observations(4, (2, 2))
    assert equal_success(a4, lambda b, j: F(1) if j == 0 else F(43, 165) if b == 0 else F(0)) == F(331, 495)
    assert minimax(a4) == F(331, 495)
    a8 = observations(8, (4, 4))
    assert equal_success(a8, lambda b, j: F(1) if j == 0 or (b == 0 and j < 4)
                         else F(185, 1328) if b == 0 else F(0)) == F(17501, 26145)
    assert minimax(a8) == F(17501, 26145)
    best = max((minimax(observations(8, (m,)+tail)), (m,)+tail)
               for m in range(1, 4) for tail in partitions(8-m, 3))
    assert best[0] == F(12937, 20895) < F(2, 3)
    print("Exact block successes d=4, r=2:", F(331,495),
          "d=8, r=4:", F(17501,26145))
    print("Best aligned disjoint r<=3 partition at d=8:", best[0], best[1])


def check_general_arithmetic():
    # Shifted coefficient signs certify all d>=4 for the probability and
    # margin numerators of both equal-half decision rules.
    simple_num = [24, -32, -20, 4, 2]
    simple_den = [0, -38, -4, 12, 3]
    improved_num = [-144, 12, 56, -10, -4, 1]
    improved_den = [0, 0, -52, -26, 6, 3]
    for num, den in ((simple_num,simple_den), (improved_num,improved_den)):
        assert all(c > 0 for c in shifted_polynomial(num))
        assert all(c > 0 for c in shifted_polynomial(den))
        padding = num+[0]*(len(den)-len(num))
        assert all(c > 0 for c in shifted_polynomial([a-b for a,b in zip(den,padding)]))
    assert all(c > 0 for c in shifted_polynomial([14,-20,-2,2]))
    assert all(c > 0 for c in shifted_polynomial([8,-44,-8,5]))
    for n in range(2, 13):
        d = 2**n
        lab = observations(d, (d//2,d//2))
        t, v = simple_probability(d), improved_probability(d)
        assert 0 < t < 1 and 0 < v < 1
        assert equal_success(lab, lambda b,j: F(1) if j == 0 else t if b == 0 else F(0)) == simple_success(d) > F(2,3)
        assert equal_success(lab, lambda b,j: F(1) if j == 0 or (b == 0 and j < d//2)
                             else v if b == 0 else F(0)) == improved_success(d) > F(2,3)
        # Finite exact checks of the aligned block pointwise lower bound.
        for m in (1, 2, max(2,d//2-1), d//2, d-1):
            for contains in (True,False):
                p,q = table(d,m,contains,2),table(d,m,contains,4)
                counts = (1,m-1,d-m) if contains else (1,m,d-1-m)
                ratio_floor = 1-F(m,d)-F(7,d*d)
                assert all(a >= ratio_floor*b for a,b,c in zip(p,q,counts) if c)
        # Exact general converse arithmetic: analytic rank/spectral bound,
        # not these finite checks, establishes the unrestricted theorem.
        eta=F(d*d-4,(d-1)*(d+3))
        lower=F(d*d-4,d)*(1-F(1,2)/eta)-4
        assert lower == F(d,2)-5-F(5,2*d)
        assert lower > F(d,2)-6
    print("Universal decision-probability signs and finite constant arithmetic passed")


def check_moment_spectrum():
    # Trace and crossed-swap traces of the two-query moment matrix.
    # The analytical irrep proof establishes the sector identification.
    for n in range(2,13):
        d=2**n
        dims=(1,d*d-1,d*d*(d-1)*(d+3)//4,d*d*(d+1)*(d-3)//4)
        assert sum(dims)==(d*d-1)*(d*d)//2
        roots2=(F(d*d,d*d-1),F(0),F(2*(d+2),(d-1)*(d+1)*(d+3)),
                F(2*(d-2),(d-3)*(d-1)*(d+1)))
        roots4=(F(0),F(2*d*d,(d*d-1)*(d*d-4)),F(2,(d-1)*(d+2)),
                F(2,(d-2)*(d+1)))
        for weights in (roots2,roots4):
            masses=[e*m for e,m in zip(weights,dims)]
            assert sum(masses)==d*d
            assert -masses[0]/d-F(2,d)*masses[1]+masses[2]-masses[3]==d
        assert min(e for e in roots2 if e)==roots2[2]
        assert max(roots4)==roots4[3]
        assert roots2[2]/roots4[3]==F(d*d-4,(d-1)*(d+3))
    print("Moment-sector dimensions, traces, and extremal ratios passed")


def check_covariant():
    for d,r,expected in ((4,2,F(23,33)), (8,3,F(1239,1990)), (8,4,F(561,830))):
        a,b,t,value=covariant_observations(d,r)
        assert value == expected
        for h,k,table_row in ((0,2,a),(1,4,b)):
            for j in range(d):
                typ = 0 if j == 0 else 1 if j <= r else 2
                assert table_row[typ] == F(d*d-1,d*r)*probability(d,k,list(range(1,r+1)),j)
        print(f"Covariant Choi instrument d={d}, r={r}: alpha={t}, success={value}")
    for n in range(2,13):
        d=2**n; r=d//2
        p2,p4=F((r+1)*(d+2),d*(d+3)),F(d*d-2-2*r,d*(d*d-4))
        a,b,t,s=covariant_observations(d,r)
        assert a[0]==p2 and b[0]==p4
        assert 2*p2-p4-1 == F(2*d+5,d*(d+2)*(d+3)) > 0
        assert s > F(2,3)
    print("Covariant return-law and equal-half constant arithmetic passed")


if __name__ == "__main__":
    check_block_table()
    check_finite_protocols()
    check_general_arithmetic()
    check_moment_spectrum()
    check_covariant()
    print("PASS: shared-gap exact verification (unrestricted d=8, r=3 not settled)")
