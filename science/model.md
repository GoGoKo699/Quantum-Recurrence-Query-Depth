# Model and operational question

Suppose a device implements a closed-system time step whose basis is not calibrated. Can we certify that it recurs after two steps by interrogating the device? The issue here is not whether a recurrence can be observed in a long trajectory, but how many uses are required when the experiment permits feeding one use into another versus when all inputs must be prepared before any output is accessible.

## Promise

Let $`n\geq 2`$ and $`d=2^n`$. Define two known diagonal unitary matrices, with $`S=\mathrm{diag}(1,i)`$, $`Z=\mathrm{diag}(1,-1)`$:

```math
D_0=Z\otimes I_{d/2},\qquad D_1=S\otimes Z\otimes I_{d/4}.
```

The first has the eigenvalues $`1,-1`$, each with multiplicity $`d/2`$. The second has the four eigenvalues $`1,i,-1,-i`$, each with multiplicity $`d/4`$. The unknown quantum channel is

```math
\mathcal U_{b,V}(\rho)=U_{b,V}\rho U_{b,V}^{\dagger},\qquad
U_{b,V}=VD_bV^{\dagger},\quad b\in\{0,1\},\quad V\in U(d).
```

The bit $`b`$ must be returned. The frame $`V`$ is arbitrary, unknown and **fixed across every call in one experiment**. It is not supplied as classical information. The promise consists of both full conjugacy classes, not a choice between two known numerical matrices. Consequently, a worst-case strategy must work for every member of either class; comparing two possible instances may use different frames.

The distinction concerns channels, so all global phases of a representative describe the same input. The representatives above satisfy

```math
\mathrm{tr}U_0=\mathrm{tr}U_1=0,\qquad U_0^2=I_d,\qquad \mathrm{tr}U_1^2=0.
```

For an arbitrary choice of representatives the corresponding phase-invariant statements are $`|\mathrm{tr}U_b|=0`$, $`U_0^2\propto I_d`$, and $`|\mathrm{tr}U_1^2|=0`$. In particular, class 0 has channel recurrence at two steps, and class 1 does not, although both have recurrence by four steps.

## Access and resource contract

- Each call applies the ordinary forward channel $`\mathcal U_{b,V}`$ once to a designated $`n`$-qubit register. All uses are counted. The inverse, an oracle-controlled unitary, a basis-dependent measurement of its eigenstates, and a classical description of $`V`$ are not supplied.
- A sequential strategy may prepare an arbitrary state, interleave the forward calls with operations independent of $`b,V`$, and perform any final measurement. The exact serial construction uses no intermediate measurement or dependence on a measurement outcome.
- In the two-call retained-memory problem, place a cut after the first call and its local instrument and before the second call and its local preparation. Charge $`r`$, the **joint Hilbert-space dimension of every accessible coherent system that survives this cut**, including any untouched reference, retained query state, and coherent control or record. Classical flags are free: conditioned on each flag, the joint retained quantum system has dimension at most $`r`$. Arbitrary fresh local ancillas on either side of the cut are free, but any ancilla or part of an entangled pair that remains accessible across it must be charged. The operations before and after the cut may depend on observed classical records, not on the unknown frame. The case $`r=1`$ is classical-only intercall communication, still permitting arbitrary local quantum operations on each side. It is not the same as simultaneous parallel access.
- A one-layer parallel strategy with $`k`$ calls may prepare an arbitrary joint state of $`k`$ input registers and a private reference. It receives the output of $`\mathcal U_{b,V}^{\otimes k}`$ on those registers, then performs an arbitrary joint measurement, with no output of a call used to prepare another input. Arbitrary entanglement across inputs and with the reference is permitted. There is no bound on nonoracle computation or on the reference dimension in the parallel converse.
- A strategy returns exactly one bit on every trial. Postselection, a separate inconclusive outcome, and uncharged repetitions are not allowed. A fixed cap of $`k`$ is charged even if a strategy can pad unused calls with discarded inputs. Where several preparations are randomized, their randomness is part of the strategy, not a change in the unknown frame.

The matching query-and-layer result also has an approximate known-gate receiver in the parallel construction, but does not claim an optimal total gate complexity for that global measurement or a general lower bound when several oracle layers are allowed. The separate retained-memory theorem concerns exactly two serial calls to the same fixed instance and the worst-case target below. Neither result assumes fresh independently randomized frames at each use.

## Success criteria

For a strategy $`A`$, let $`p_b(A,V)`$ denote its probability of returning the correct bit given $`\mathcal U_{b,V}`$. We use worst-case success

```math
p_{\min}(A)=\min_{b\in\{0,1\}}\inf_{V\in U(d)}p_b(A,V).
```

Bounded error means $`p_{\min}(A)\geq 2/3`$; exact recognition means $`p_{\min}(A)=1`$. Define $`r_{\min}(d)`$ to be the least positive integer retained dimension for which a two-forward-call strategy satisfies the bounded-error criterion under the charged-cut contract. A useful auxiliary statistic is the equal-prior, Haar-frame Bayes success

```math
p_{\rm av}(A)=\frac{1}{2}\sum_{b=0}^1\int p_b(A,V)\,dV.
```

Every strategy has $`p_{\min}(A)\leq p_{\rm av}(A)`$. The Haar average is a proof device, not an assumption about a favorable laboratory distribution. We will state separately when equal-prior and worst-case optima differ. An invariant preparation and readout can make the success probability constant on each conjugacy class, but those two class-conditional probabilities still need not equal each other. For a two-call construction one may choose a known Haar-random basis change and conjugate both uses by the same change. This does not increase the coherent memory across the cut because the basis label is a classical record. Randomized decisions can equalize the two class-conditional correct probabilities; all outcomes, including nonreturns, contribute to the success criterion.

## Symmetry reduction for parallel access

Write $`\mathcal H=(\mathbb C^d)^{\otimes k}`$ for the input register space and $`\rho`$ for its reduced input state. It is sufficient to consider pure probes on the inputs and a reference: a mixed probe can be purified, and the original measurement can ignore the additional purification. All purifications of a fixed $`\rho`$ are equivalent up to a reference isometry. We use the canonical purification

```math
|\sqrt{\rho}\rangle\!\rangle
   =\sum_{a,b}(\sqrt{\rho})_{ab}|a\rangle|b\rangle.
```

Here vectorization is isometric for the Hilbert-Schmidt inner product. The trace of $`\rho`$ is one, so this vector is normalized. The resulting pure output is $`|U^{\otimes k}\sqrt{\rho}\rangle\!\rangle`$.

For a conjugation-invariant averaged discrimination problem, there is no loss in twirling the reduced input:

```math
\bar\rho=\int W^{\otimes k}\rho W^{\dagger\otimes k}\,dW.
```

Indeed, conjugating a strategy by a known $`W`$ leaves class-averaged success unchanged. An ensemble of these probes with a retained classical preparation flag has the twirled reduced state; giving its purification to the tester can only improve the discrimination task because the flagged preparation is recovered by a channel on the reference. The same reasoning applies to worst-case success by averaging conjugated strategies: the class-conditional probability becomes constant on that class and cannot be below the original worst-case success. The symmetry reduction can be justified using finite convex combinations of rotated states for averaged optimality, or the Haar integral by compactness and continuity. These arguments require no classical information about the instance.

We may therefore take $`\rho=\bar\rho`$. Its canonical purification is invariant under $`W^{\otimes k}\otimes\overline W^{\otimes k}`$. For such a probe, conjugating the oracle changes its pure output by this representation, so the ensemble states used for Bayes discrimination are its conjugation-twirled output states. An invariant final measurement achieves the same statistics at all members of a given class. This reduction does not say that every invariant measurement is optimal; it only restricts the search without loss.

## Navigation

- [Serial construction and exact two-call optima](serial-and-two-query.md): the constructive recurrence test, the one-call obstruction, and the full optimal two-parallel-call discriminator.
- [Retained-memory threshold](retained-memory.md): the charged-cut converse and attaining-order two-forward-call constructions.
- [Classical-gap certificate](classical-gap-certificate.md): the dimension-four upper bound when the retained dimension is one.
- [Exact one-layer impossibility](exact-impossibility.md): why finite parallel access can never yield a deterministic zero-error answer for both full classes.
