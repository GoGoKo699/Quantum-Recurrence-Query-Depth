#!/usr/bin/env python3
"""Exact dimension-four certificate for the classical-only recurrence gap.

Matrices are integer numerators with positive integer denominators. All matrix
products and scalar multiples are checked against the int64 overflow limit
before performing the operation. No numerical eigensolver is used.
"""

from fractions import Fraction
from math import lcm

import numpy as np


D = 4
SLOT = D * D
I = np.eye(D, dtype=np.int64)
I_SLOT = np.eye(SLOT, dtype=np.int64)
SWAP = I_SLOT.reshape(D, D, D, D).transpose(0, 1, 3, 2).reshape(SLOT, SLOT)
INT_MAX = np.iinfo(np.int64).max


def max_abs(a):
    return int(np.max(np.abs(a)))


def checked_scale(a, k):
    assert max_abs(a) * abs(k) <= INT_MAX, "integer overflow"
    return a * k


def checked_product(a, b):
    assert a.shape[1] == b.shape[0]
    assert a.shape[1] * max_abs(a) * max_abs(b) <= INT_MAX, "integer overflow"
    return a @ b


def combine(*terms):
    """Sum (rational weight, (integer numerator, denominator)) terms."""
    coefficients = [Fraction(weight, den) for weight, (_, den) in terms]
    den = lcm(*(c.denominator for c in coefficients))
    weights = [int(c * den) for c in coefficients]
    assert sum(abs(k) * max_abs(a) for k, (_, (a, _)) in zip(weights, terms)) <= INT_MAX
    numerator = sum(k * a for k, (_, (a, _)) in zip(weights, terms))
    return numerator, den


def equal(a, b):
    return np.array_equal(checked_scale(a[0], b[1]), checked_scale(b[0], a[1]))


def vectorize(x):
    """End(E⊗E) -> End(E)⊗End(E) interleaved Choi-slot order."""
    return x.reshape(D, D, D, D).transpose(0, 2, 1, 3).ravel()


def outer(x):
    return np.outer(x, x)


def theta(a):
    """Transpose the first entire Choi slot, then conjugate by K."""
    x, den = a
    x = x.reshape(SLOT, SLOT, SLOT, SLOT).transpose(2, 1, 0, 3)
    x = x.reshape((D,) * 8).transpose(1, 0, 2, 3, 5, 4, 6, 7)
    return x.reshape(SLOT * SLOT, SLOT * SLOT), den


def make_projectors():
    # Traceless projection on either single slot.
    p0_num = D * I_SLOT - outer(I.ravel())
    p00 = np.kron(p0_num, p0_num), D * D
    p_s = outer(vectorize(D * SWAP - I_SLOT)), D * D * (D * D - 1)

    # {E_jk - δ_jk I/d} is a tight frame for the traceless subspace.
    # Multiply its elements by d, so that all entries are integers.
    traceless_frame = []
    for j in range(D):
        for k in range(D):
            x = np.zeros_like(I)
            x[j, k] = D
            x -= (np.trace(x) // D) * I
            traceless_frame.append(x)

    remainders = []
    adjoint_vectors = []
    for sign in (1, -1):
        p_num = I_SLOT + sign * SWAP  # 2 P_pm
        dim = D * (D + sign) // 2
        q_num = np.kron(p_num, p_num).reshape((D,) * 8)
        q_num = q_num.transpose(0, 2, 1, 3, 4, 6, 5, 7).reshape(SLOT * SLOT, SLOT * SLOT)
        q = q_num, 4  # projector onto End(E_pm)

        # Vectors are scaled by 2d relative to L_pm applied to the frame.
        vectors = [
            vectorize((np.kron(x, I) + np.kron(I, x)) @ p_num)
            for x in traceless_frame
        ]
        adjoint_vectors.append(vectors)
        p_scalar_pm = outer(vectorize(p_num)), 4 * dim
        p_adjoint_pm = sum(outer(v) for v in vectors), 4 * D * D * (D + 2 * sign)
        remainders.append(combine((1, q), (-1, p_scalar_pm), (-1, p_adjoint_pm)))

    # L_+/6 - L_-/2 is (v_+ - 3 v_-)/48 in the scaled frame.
    # Its norm squared on a unit traceless vector is 2/3.
    plus, minus = adjoint_vectors
    p_a = 3 * sum(outer(vp - 3 * vm) for vp, vm in zip(plus, minus)), 2 * 48 * 48
    p_c = (
        sum(
            outer(vectorize((np.kron(x, I) - np.kron(I, x)) @ SWAP))
            for x in traceless_frame
        ),
        D * D * 2 * D,
    )
    p_rplus, p_rminus = remainders
    p_w = combine((1, p00), *((-1, p) for p in (p_s, p_a, p_rplus, p_rminus, p_c)))
    return p00, (p_s, p_a, p_rplus, p_rminus, p_c, p_w)


def verify_projectors(p00, projectors):
    expected_ranks = (1, 15, 84, 20, 15, 90)
    assert equal(combine(*((1, p) for p in projectors)), p00)
    for i, (a, den) in enumerate(projectors):
        assert np.array_equal(a, a.T)
        assert np.array_equal(checked_product(a, a), checked_scale(a, den))
        assert int(np.trace(a)) == den * expected_ranks[i]
        for b, _ in projectors[:i]:
            assert not np.any(checked_product(a, b))
    print("Projector ranks and orthogonality:", expected_ranks)


def verify_certificate(projectors):
    p_s, p_a, p_rplus, p_rminus, p_c, p_w = projectors

    # Moment coefficients from the exact scalar/adjoint norm and the two
    # irreducible remainder dimensions. No Haar sampling is used here.
    c_scalar = Fraction(D * D, D * D - 1)
    c_adjoint = -Fraction(D, D * D - 1) * (
        Fraction(1, D + 2) + Fraction(1, D - 2)
    )

    def remainder_coefficient(sign):
        dim = D * (D + sign) // 2
        return (
            Fraction(D, D + 2 * sign) - Fraction(D * D, 4 * dim)
        ) / (dim * dim - D * D)

    delta = combine(
        (c_scalar, p_s),
        (c_adjoint, p_a),
        (remainder_coefficient(1), p_rplus),
        (remainder_coefficient(-1), p_rminus),
    )
    y = combine(
        (Fraction(6, 7), p_s),
        (1, theta(combine((Fraction(4, 35), p_rminus), (Fraction(1, 35), p_c)))),
    )
    y_minus = combine(
        (Fraction(2, 35), p_a),
        (1, theta(combine((Fraction(1, 21), p_a), (Fraction(1, 45), p_w)))),
    )
    assert equal(combine((1, y), (-1, delta)), y_minus)
    print("Exact decomposable identity for Y - Delta: PASS")
    return y


def verify_contraction(y):
    num, den = y
    # Trace over the second output, then restrict the second input to |0>.
    assert D * max_abs(num) <= INT_MAX
    contraction = np.trace(num.reshape((D,) * 8), axis1=2, axis2=6)
    contraction = contraction.reshape(SLOT, D, SLOT, D)[:, 0, :, 0]
    assert np.array_equal(contraction, contraction.T)
    assert not np.any(checked_product(contraction, I.reshape(SLOT, 1)))

    # A spanning eigenbasis of the first-slot traceless space.
    lower = [np.outer(I[j], I[k]) for j in range(1, D) for k in range(1, D) if j != k]
    lower.extend(np.diag(I[j] - I[1]) for j in range(2, D))
    row = [np.outer(I[0], I[j]) for j in range(1, D)]
    spaces = [
        ([np.diag([3, -1, -1, -1])], Fraction(2, 35)),
        (row, Fraction(17, 280)),
        ([w.T for w in row], Fraction(47, 840)),
        (lower, Fraction(17, 280)),
    ]
    for vectors, eigenvalue in spaces:
        for w in vectors:
            v = w.reshape(SLOT, 1)
            left = checked_scale(checked_product(contraction, v), eigenvalue.denominator)
            right = checked_scale(v, eigenvalue.numerator * den)
            assert np.array_equal(left, right)
        print(f"Contraction eigenvalue {eigenvalue}, multiplicity {len(vectors)}")
    assert sum(len(v) for v, _ in spaces) == D * D - 1
    upper = max(eigenvalue for _, eigenvalue in spaces)
    assert upper == Fraction(17, 280)
    return upper


def main():
    p00, projectors = make_projectors()
    verify_projectors(p00, projectors)
    y = verify_certificate(projectors)
    upper = verify_contraction(y)
    one_call_mean = Fraction(D, D * D - 1)
    success = (1 + upper / one_call_mean) / 2
    assert success == Fraction(275, 448)
    print(f"Classical-gap equal-prior upper bound: {success}")
    print("PASS: exact classical-gap certificate")


if __name__ == "__main__":
    main()
