# Finite verification

Run from the repository root, with Python 3 and NumPy:

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_recurrence.py
```

The script uses a fixed random seed (20261217) for reproducible complex unitary conjugations. It prints the number of successful checks in each category, maximum absolute discrepancy where relevant, and an aggregate result. No proprietary solver, GPU, or network connection is needed after installing NumPy.

| Check | Regime and purpose |
| --- | --- |
| Root spectra and serial receiver | Both exact spectral families, independently conjugated and multiplied by an arbitrary global phase; dimensions 4, 8, 16, 32. Verify unitarity, trace and root conditions, and the one-vs-zero Bell-return probabilities after two serial applications. |
| Crossed Bell-pair test | Direct overlap using vectorization in dimensions 4, 8 and 16; explicit three- and four-copy tensor calculations at dimension 4 check the pair projector overlap, disjoint and overlapping moments, support-projection probability and absence of false positives on tested inputs. |
| Contraction operator | Two ket and two bra slots in dimensions 4 and 8. Compute pair range isometries and the nonzero spectrum of their aggregate projector sum. Check overlapping-product norm, gap and squared-operator inequality. Directly check the anticommutator inequality at dimension 4. |
| Contraction expectation | Build invariant query marginals from symmetric and antisymmetric sectors, with four sector weights. Directly check the isotropic pre/postquery contraction identity for both spectra in dimensions 4 and 8. |
| Exact two-query law | Build both Schur isometries in dimensions 4 and 8, form the entire traceless Pauli basis and check the adjoint Gram identity, scalar and adjoint projection masses, and overlap formulas. In dimension 4, explicitly compare the contraction kernel with the orthogonal complement of the scalar-plus-adjoint subspace. |
| No-finite-exact proof ingredient | For finitely many random conjugations in dimensions 4 and 8, compute the rank of the stacked common-commutator map and check its scalar kernel. This corroborates examples; it does not prove generic transversality. |
| Exact constants | Python rational arithmetic for dimensions from 4 through 4096 tests the stated lower and upper constants, the two-query Bayes/minimax expressions, the approximate-receiver gap of at least 1/8, and the fixed one- and two-block confidence constants. |
| Approximate receiver sizing | For the same dimensions, exact rational checks test the smallest power-of-two phase-estimation grid, zero-result bound, geometric time sum, overlapping edge-pair count, commutator-sum bound and conservative integer product-formula step counts using pi squared less than 10. |

Floating-point equality checks use absolute tolerance `2e-10`; spectral supports and matrix ranks are inferred with numerical threshold `1e-9`. The exact constant checks use `fractions.Fraction`, with no floating-point approximation. Tests of the no-finite-exact proof check only finite examples of a common-commutant argument.

These checks corroborate the normalized algebra, inequalities and small-dimensional instances. The universal one-layer lower bound requires the mixed-tensor symmetry/commutant proof, the no-finite-exact statement requires the analytic argument for an open product set, and the upper query bound requires the general moment proof. No numerical test constitutes those proofs or certifies gate-level implementation of a support projection. The approximate-receiver constants and sizing checks corroborate its finite arithmetic; the spectral gap, phase-estimation inequality, product-formula error, and gate-count bound depend on the analytic derivations. The verifier does not construct or simulate the exponentially large receiver circuit.
