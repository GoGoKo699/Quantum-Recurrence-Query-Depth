# Educational anchor and bridge

**John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018).** The [author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) provides chapter manuscripts, and the [publisher's contents](https://assets.cambridge.org/97811071/80567/toc/9781107180567_toc.pdf) identify the sections in the published edition. This is the single educational anchor for the project.

## Reading route

| Anchor section | Role in the recurrence problem |
|---|---|
| §1.1.2–1.1.3, operators, decompositions and norms | Eigenvalues, tensor factors, orthogonal projectors, operator-vector correspondence and trace norms. |
| §2.1.2–2.1.3, states, reductions and purifications | Turn any probe with a reference into a purified probe; relate its query marginal to its canonical vectorized form. |
| §2.2.1–2.2.3, quantum channels and representations | Distinguish the supplied forward unitary channel from the matrix representing it; compare composition and tensor powers, and describe conditional channel operations across a charged memory cut. |
| §2.3, measurements | Describe a Bell-return or support measurement as a binary POVM, and the intermediate block/covariant instruments, with every outcome counted. |
| §3.1 and §3.3, state and channel discrimination | Convert a trace-distance bound on ensemble outputs into a success bound; understand optimization over probes and references. |
| §7.1, permutation-invariant vectors and operators | Organize indistinguishable query ports by symmetry and understand why averaging a probe marginal retains its relevant information. |
| §7.2, unitarily invariant probability measures | Average the unknown eigenbasis by Haar measure and reason about symmetry-invariant densities. |

The [30 milestones](milestones.md) organize these concepts into a route through the actual contribution, rather than asking readers to read whole chapters in order.

## Translate the foundations to the model

A matrix $`U`$ describes a unitary channel $`X\mapsto UXU^\dagger`$, and multiplying $`U`$ by a scalar of modulus one does not change that channel. Here the dimension is $`d=2^n`$ with $`n\geq2`$, and the same unknown channel is used at every query. A query register is a $`d`$-level system. An untouched reference can be entangled with it. The two promised spectra are balanced second roots and balanced fourth roots, modulo a common phase; their trace vanishes but the magnitude of the trace of the square is different. See the [precise model](../science/model.md).

For operator-vector correspondence use the convention

```math
\mathrm{vec}(A)=\sum_{i,j}A_{ij}|i\rangle|j\rangle,
\qquad |\Phi\rangle=\mathrm{vec}(I)/\sqrt d.
```

Thus a Bell probe turns one forward call into the normalized Choi vector $`|u\rangle=\mathrm{vec}(U)/\sqrt d`$. Its inner product with $`|\Phi\rangle`$ is $`\mathrm{Tr}(U)/d`$. Under conjugation by $`V`$, vectorized operators transform by $`V\otimes\overline V`$. A general purified parallel probe can instead be written as $`\mathrm{vec}(\sqrt\rho)`$, where $`\rho`$ is its query marginal; the normalized vector after the queries is $`\mathrm{vec}(U^{\otimes k}\sqrt\rho)`$. This form does **not** assume independent Bell probes in the converse.

For equal-prior output states $`\sigma_0,\sigma_1`$, optimal binary discrimination succeeds with probability $`1/2+\|\sigma_0-\sigma_1\|_1/4`$. Haar averaging is a legal analytical way to upper-bound worst-case success: any worst-case guarantee must also hold on this distribution. The frame is drawn once for all calls in a trial, not independently for each call.

## A four-level example

Take $`d=4`$. Before an unknown conjugation and common phase, choose representative matrices

```math
U_0=\mathrm{diag}(1,1,-1,-1),\qquad
U_1=\mathrm{diag}(1,i,-1,-i).
```

Both traces are zero, so each single Bell-return probability is zero. After two serial calls on the same half of a Bell pair, the corresponding probability is $`|\mathrm{Tr}(U_b^2)|^2/d^2`$: one for the second-root promise and zero for the fourth-root promise. This is independent of the hidden basis. The other half remains untouched. A Bell-return projector and its complement give a total binary measurement; no trials are dropped.

Putting two calls on separate registers does not directly multiply their matrices. For independent Choi probes one can instead measure a crossed Bell projector on the two full copies. Its event probability for the second-root case is only $`1/d^2=1/16`$ in this example, and zero in the fourth-root case. The general parallel construction collects pair contractions jointly, rather than measuring disjoint pairs alone. Also, nothing in the example proves the converse against arbitrary entangled parallel probes. See [serial and two-query discrimination](../science/serial-and-two-query.md) and [parallel construction](../science/parallel-construction.md).

## Retained-memory branch

Use the same spectral promise and channel model, but charge the joint coherent dimension $`r`$ across the single gap between the first and second ordinary forward calls. An unrestricted reference is not free if it survives this gap; classical flags and fresh local ancillary preparation are free. The exact serial Bell experiment retains both halves, whereas a block instrument measures a classical flag and preserves only the coherent amplitudes within the reported block. Restoring that block into the query register before the second call gives a smaller-memory test.

Read the [retained-memory analysis](../science/retained-memory.md) in two stages. First work through the block protocol at dimension four: retain the dimension-two block, condition the final decision on the block flag and the return outcome, and check that the two correct probabilities equal $`331/495`$. Then use an initially maximally entangled probe and a covariant instrument that compresses its traceless Choi vector into a retained dimension-two space; the improved value is $`23/33`$. Neither construction discards any trial.

For the converse, regard a refined outcome amplitude as a sum of at most $`r`$ products of linear forms in the matrix entries of the same unknown unitary. Reshape those coefficients into a matrix across the two query slots. Its rank is bounded by the memory dimension, and projection onto traceless entries followed by symmetrization at most doubles that rank. The Haar moment sectors then constrain which outcomes can indicate the fourth-root family. This uses representation geometry and singular-value estimates beyond the textbook, and gives the dimension-uniform bounded-error law $`d/2-5\leq r_{\min}(d)\leq d/2`$. The [dimension-four classical certificate](../science/classical-gap-certificate.md) requires a separate separability-witness argument. Whether $`r=3`$ suffices when $`d=8`$ remains open for arbitrary strategies, not just for block instruments.

## Where the textbook ends and the project begins

The textbook provides the language of states, channels, purifications, measurements, discrimination, symmetry and Haar integration. The following steps go beyond that foundation:

- The [serial analysis](../science/serial-and-two-query.md) combines the Bell-return identity with the specific spectral promise and the single-call Haar equality.
- The [universal parallel lower bound](../science/parallel-lower.md) uses mixed tensors (ket and conjugate/reference factors), Bell contractions and the harmonic subspace, followed by an isotypic Haar-twirl argument. The mixed-tensor decomposition is a research-level representation-theoretic input, not a theorem supplied by the anchor.
- The [parallel construction](../science/parallel-construction.md) combines crossed Bell contractions across all pairs into one support measurement and analyzes its finite success. The related real-state harmonic-projector method is credited in [related work](../references/RELATED_WORK.md). Its direct Choi application is not itself a converse for general probes.
- The [exact two-query analysis](../science/serial-and-two-query.md) additionally resolves symmetric and antisymmetric sectors and their scalar, adjoint and top components.
- The [no-finite-exact proof](../science/exact-impossibility.md) needs a generic joint-commutant argument, a submersion onto a product set of conjugacy classes, and real analyticity on a fixed-determinant coset. This is a separate mathematical obstruction, not a quantitative consequence of the linear lower bound.

The textbook's single-channel discrimination setting does not automatically resolve the promise over continuously varying unitaries with constrained query architecture. The [project proofs](../science/model.md) and [primary literature comparison](../references/RELATED_WORK.md) carry those arguments and their attribution. The [recurrence verifier](../verification/verify_recurrence.py) and [shared-gap checks](../verification/verify_gap_memory.py) corroborate finite instances and exact arithmetic; they do not replace the dimension-uniform proofs.

## Estimating a two-call return

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, Chapters 2 and 7. Compare the averaged one-call input and the backward effect from a Bell return. Bound the contribution of small eigenvalues. Then follow the [joint argument](../science/return-estimation.md).
