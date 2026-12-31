# Quantum Recurrence Query Depth

How much oracle depth is necessary to recognize the recurrence of an uncalibrated quantum evolution?

An unknown ordinary forward unitary channel acts on an $`n`$-qubit register ($`d=2^n`$, $`n\geq2`$). Its spectrum, up to a common phase, is promised to be either balanced second roots of unity or balanced fourth roots of unity. The unknown eigenbasis is fixed across calls. The goal is to identify which promise holds, with a binary answer on every trial.

Two serial calls on one half of a maximally entangled pair give a deterministic answer. In contrast, even arbitrary entangled inputs and joint output measurements require a number of simultaneous calls linear in the dimension for constant worst-case error.

## [Two forward layers on a fixed drive](science/two-layer-spectrum.md)

Every forward protocol needs at least (d + 1)/3 calls for success 2/3, even with unrestricted depth. One parallel layer of d Bell probes reaches limiting success 3/4. The [joint analysis](science/two-layer-spectrum.md) connects this model with [Floquet-Spectrum-Readout](https://github.com/GoGoKo699/Floquet-Spectrum-Readout).

## Two-step returns for noisy devices

The spectral promise can be removed for estimation. For any memoryless d-level channel, one collective measurement on parallel Bell probes estimates the two-step Bell return with Θ(d) calls at fixed additive error below 1/8 and confidence two thirds. Two serial layers need only a constant number of calls at that precision. The [quantitative proof](science/extension.md) includes nonunital channels and arbitrary dimensions. Run the [matrix check](verification/check_extension.py) with NumPy.

## Results

| Oracle access | Established result |
| --- | --- |
| One ordinary forward call | No advantage over fair guessing |
| Two serial forward calls | Exact recognition; $`2n`$ qubits and $`O(n)`$ known preparation/readout gates |
| Two serial calls, bounded retained memory | Worst-case success at least 2/3 with retained dimension d/2; lower bound d/2−5 |
| Two parallel forward calls | Optimal equal-prior success (Haar frame) and optimal worst-case success are computed exactly |
| One layer, bounded error | $`\Theta(d)=\Theta(2^n)`$ calls for worst-case success at least $`2/3`$ |
| One layer, exact | No finite number of calls suffices |

For two parallel calls, with equal priors and Haar-distributed unknown frames,

```math
p^{(2)}_{\rm av}=\tfrac12+\frac{1}{(d-1)(d-2)}.
```

The worst-case optimum is separately derived in [the two-query analysis](science/serial-and-two-query.md). More generally, $`k\leq d/4`$ parallel calls cannot succeed with worst-case probability $`2/3`$, while $`k=2d+1`$ suffice with independent maximally entangled probes and a joint output measurement. Thus the separation grows exponentially in the number of qubits per queried register.

## Quantum memory across the two-call gap

Charge the joint dimension $`r`$ of every coherent system that survives between calls; classical records and fresh local workspace are free. With exactly two forward calls and a worst-case target of two thirds, the minimum satisfies

```math
\frac d2-5\leq r_{\min}(d)\leq\frac d2.
```

The lower bound permits arbitrary adaptive instruments, including entangled input probes and conditional preparation after the gap. It follows by reshuffling the quadratic outcome amplitude into a rank-limited coefficient matrix and controlling the Haar adjoint sector. The upper bound uses a block measurement and an all-trial decision. Covariant compression of an entangled first probe improves finite-dimensional achievable success:

| Dimension | Retained dimension | Verified result |
| --- | --- | --- |
| 4 | 1 | Upper bound $`275/448`$ (arbitrary classical-only strategies) |
| 4 | 2 | Constructive $`331/495`$, improved to $`23/33`$ |
| 8 | 3 | Constructive $`1239/1990`$; full threshold unresolved |
| 8 | 4 | Constructive $`17501/26145`$, improved to $`561/830`$ |

The fixed-basis guarantee follows by applying the same random conjugation to both calls. See [retained-memory threshold](science/retained-memory.md) and [classical-gap certificate](science/classical-gap-certificate.md). The sister project [Quantum-Echo-Memory-Cost](https://github.com/GoGoKo699/Quantum-Echo-Memory-Cost) contributes charged-cut accounting and the compression mechanism; its inverse-versus-independent Haar oracle law is different, and is not used as the recurrence moment identity.

## How the distinction works

For a normalized maximally entangled pair $`|\Phi_d\rangle`$, running the unknown device twice on the same register and testing Bell return gives

```math
\Pr(\text{Bell return})=\left|\frac{\mathrm{tr}(U^2)}{d}\right|^2.
```

The value is one for the second-root class and zero for the fourth-root class. For a single simultaneous layer, no output of a call can become the input of another. A collective measurement can nevertheless recover the square information by testing crossed contractions between Choi states. The linear-in-dimension upper bound uses their joint support instead of separately measuring disjoint pairs. The matching lower bound controls the total weight in contraction sectors for every possible parallel probe. Exact impossibility follows from the nonempty interior of a relative product of the two conjugacy classes.

The square-test mechanism has precedent in finite-ensemble sequential unitary discrimination. Related harmonic-projection constructions are also known for state-copy imaginarity testing. The contribution studied here is the quantitative and exact one-layer query limitations for these full uncalibrated unitary conjugacy classes, rather than a claim to originate serial testing or harmonic measurement. See [related work](references/RELATED_WORK.md).

## Scope and resource accounting

This is a query-depth separation for a specified exact promise. All oracle calls are ordinary forward calls; no inverse, controlled access, free calibration, or postselection is supplied. The parallel converse permits arbitrary entanglement with an unrestricted reference and an arbitrary joint POVM. The exact support POVM acts on $`2kn`$ qubits before readout. A separate approximate known-gate receiver uses $`4d+2`$ calls in one layer, $`O(d\log d)`$ qubits and $`O(d^3(\log d)^2)`$ known gates with arbitrary specified one-qubit phases; see [the implementation analysis](science/parallel-construction.md#3-approximate-receiver-with-a-known-gate-circuit). This is a sufficiency bound, not an optimal gate count or exact discrete synthesis of the support projector. Neither implementation cost of the unknown device nor robustness against approximate spectral promises is established.

## Scientific notes

- [Model and success criteria](science/model.md)
- [Serial construction and exact two-call optima](science/serial-and-two-query.md)
- [Retained-memory threshold and covariant constructions](science/retained-memory.md)
- [Classical-gap upper certificate](science/classical-gap-certificate.md)
- [General parallel lower bound](science/parallel-lower.md)
- [Matching parallel construction](science/parallel-construction.md)
- [Exact one-layer impossibility](science/exact-impossibility.md)
- [Related work and scope of contribution](references/RELATED_WORK.md)
- [Finite verification and reproduction](verification/README.md)

One educational anchor, [Watrous, *The Theory of Quantum Information*](learning/anchor.md), supports the [30 learning milestones](learning/milestones.md) from basic channel discrimination to the proofs in this repository. [Machine-readable navigation](llms.txt) points to the primary statements and notes.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

## Estimating a two-call return

One forward call per experiment and only classical memory suffice for o(d) calls at additive error 0.1 and confidence two thirds. The optimal sublinear rate remains open.

[Derivation](science/return-estimation.md) · [Coherent-Block-Process-Tomography](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography)
