# Understanding map: 30 milestones

The map has 12 background milestones that assemble the channel-discrimination setting from local objects, followed by 18 narrative milestones that connect the serial and memory-limited tests, arbitrary-probe converses, constructive parallel receiver, and exact limitations. The allocation reflects the importance of both the quantum-information foundations and the several distinct proof mechanisms. Each phase ends in a synthesis; technical specialist details remain in the proofs.

The single [educational anchor and bridge](anchor.md) is Watrous, *The Theory of Quantum Information* (2018). Section numbers below refer to that book. The learning targets characterize the project, not any particular reader's prior knowledge.

## Background / preliminaries

### M01 — Eigenvalues and recurrence

- **Central question:** What does it mean for a unitary to recur after a fixed number of uses?
- **Understanding target:** Relate powers of a unitary to powers of its eigenvalues, and distinguish the balanced second-root and fourth-root spectra.
- **Dependencies and story role:** None; introduces the local spectral object.
- **Conceptual connection:** Multiplicity and phase, not the unknown eigenvectors, determine the trace of a power.
- **Source pointers:** Watrous §1.1.2–1.1.3; [model](../science/model.md).

### M02 — The supplied channel and hidden frame

- **Central question:** Which features of a unitary matrix are physically accessible through ordinary forward channel calls?
- **Understanding target:** Explain conjugation by an unknown eigenbasis, equivalence under a global phase, and why a controlled or inverse oracle is a different resource.
- **Dependencies and story role:** M01; turns spectra into the operational object.
- **Conceptual connection:** The promise is on the channel represented by a matrix, so a return probability must be phase-insensitive.
- **Source pointers:** Watrous §2.2.1–2.2.3; [model](../science/model.md).

### M03 — Composition versus tensor powers

- **Central question:** How does applying a gate twice to one system differ from applying it once to each of two systems?
- **Understanding target:** Differentiate $`U^2`$ from $`U\otimes U`$ and recognize which circuit wiring realizes each.
- **Dependencies and story role:** M01–M02; introduces temporal and spatial architectures.
- **Conceptual connection:** The resource distinction is the availability of a second time layer, not merely the number of gates.
- **Source pointers:** Watrous §1.1.2, §2.2.1; [model](../science/model.md).

### M04 — Trace invariants

- **Central question:** What can be learned from the traces of the promised spectra and their squares?
- **Understanding target:** Compute the zero single trace in both cases and the distinct absolute squared traces, invariant under conjugation.
- **Dependencies and story role:** M01–M03; identifies the numerical indicator of recurrence.
- **Conceptual connection:** Normalized trace magnitude provides a scalar target one can test without identifying eigenvectors.
- **Source pointers:** Watrous §1.1.2–1.1.3; [model](../science/model.md), [serial proof](../science/serial-and-two-query.md).

### M05 — States, references and purifications

- **Central question:** How can an arbitrary entangled or mixed query input be represented without losing information?
- **Understanding target:** Distinguish a reduced density matrix from a joint pure purification, and understand the freedom to choose a reference representation.
- **Dependencies and story role:** M02–M03; expands the class of allowed strategies.
- **Conceptual connection:** Canonical purification of a query marginal makes an arbitrary-probe converse possible.
- **Source pointers:** Watrous §2.1.2–2.1.3; [parallel lower proof](../science/parallel-lower.md).

### M06 — Bell pairs and operator vectors

- **Central question:** Why does a maximally entangled probe turn a channel call into an operator vector?
- **Understanding target:** Derive the normalized vectorization identity, Bell amplitude $`\mathrm{Tr}(U)/d`$, and conjugation action on ket/reference factors.
- **Dependencies and story role:** M02, M04–M05; links matrix invariants to physical states.
- **Conceptual connection:** The same Bell geometry becomes a contraction test in the converse and receiver.
- **Source pointers:** Watrous §1.1, §2.1.3, §2.2.2; [anchor bridge](anchor.md).

### M07 — Binary measurement and support

- **Central question:** What makes a two-outcome projector a valid all-trial discrimination measurement?
- **Understanding target:** Explain the Born probability of a projector and complement, positive support and kernel; distinguish deterministic exact, one-sided and bounded-error success.
- **Dependencies and story role:** M05–M06; turns output states into decision rules.
- **Conceptual connection:** Bell-return and harmonic-complement tests use the same binary measurement principle.
- **Source pointers:** Watrous §2.3; [model](../science/model.md), [parallel construction](../science/parallel-construction.md).

### M08 — Distinguishability and worst-case guarantees

- **Central question:** How do state discrimination formulas constrain the success of channel tests?
- **Understanding target:** Explain the equal-prior trace-norm formula, distinguish averaged success from a minimum over hypotheses and frames, and understand why exact discrimination needs orthogonal supports.
- **Dependencies and story role:** M05–M07; introduces the performance criterion.
- **Conceptual connection:** A small norm distance on a specific distribution suffices to rule out a large worst-case guarantee.
- **Source pointers:** Watrous §3.1, §3.3; [model](../science/model.md).

### M09 — Haar averaging and covariance

- **Central question:** How can unknown but fixed frame orientations be averaged without changing the problem into independent random calls?
- **Understanding target:** Identify Haar conjugation and its invariance, explain averaging with one shared draw, and distinguish the Bayes converse from a covariant construction with a uniform guarantee.
- **Dependencies and story role:** M02, M08; joins symmetry and discrimination.
- **Conceptual connection:** A conjugation-covariant moment state is much more structured than a collection of arbitrary independent gates.
- **Source pointers:** Watrous §7.2, §3.1; [parallel lower proof](../science/parallel-lower.md).

### M10 — Permutations and symmetry sectors

- **Central question:** What information about a parallel probe survives permutation and common-basis symmetrization?
- **Understanding target:** Explain commuting symmetry actions, invariant marginals, and the roles of irreducible sectors and multiplicities; identify symmetric and antisymmetric sectors for two ports.
- **Dependencies and story role:** M03, M05, M09; develops the symmetry language of the general probe.
- **Conceptual connection:** Schur–Weyl blocks preserve weights while reducing the possible degrees of freedom in invariant states.
- **Source pointers:** Watrous §7.1; [parallel lower proof](../science/parallel-lower.md), [serial and two-query proof](../science/serial-and-two-query.md).

### M11 — Contractions and harmonic vectors

- **Central question:** What does it mean to contract a ket with a conjugate factor in a mixed tensor space?
- **Understanding target:** Explain the normalized Bell projector, its kernel, and why the intersection of contraction kernels represents tensors with no contracted component.
- **Dependencies and story role:** M06–M07, M10; prepares the geometric language of the converse.
- **Conceptual connection:** The projection onto the harmonic subspace separates portions of the output where conjugation reveals or hides spectral information.
- **Source pointers:** Watrous §1.1, §7.1; [research-level mixed-tensor proof](../science/parallel-lower.md), [related work](../references/RELATED_WORK.md).

### M12 — The complete resource problem

- **Central question:** With these ingredients, what exactly must a depth-separation theorem establish?
- **Understanding target:** Formulate the balanced spectral promises, forward-only access, one-layer and serial architectures, all-trial criterion, and resource counts. For exactly two calls, define the joint retained dimension $`r`$ of all coherent systems crossing the gap; distinguish classical-only retention from strictly parallel access.
- **Dependencies and story role:** M01–M11; synthesizes the full background framework.
- **Conceptual connection:** A parallel lower bound must cover entangled probes and collective measurements, not just repetition of a simple Bell test. The two-call memory converse must also allow arbitrary instruments, flags, initial entanglement and fresh local ancillas, while charging every surviving coherent reference.
- **Source pointers:** [Model](../science/model.md); Watrous §§2.2, 3.1, 3.3, 7.1–7.2.

## Narrative / innovation

### M13 — The exact serial protocol and compressed test

- **Central question:** How does temporal wiring expose the square trace, and what survives a memory-limited cut?
- **Understanding target:** Follow the Bell preparation, two consecutive forward calls, Bell-return test and binary decision; account for known gates, qubits and query resources. Then work through the retained-half block instrument and the all-outcome randomized decision, including the exact dimension-four benchmark and the covariant Choi compression.
- **Dependencies and story role:** M03–M07, M12; establishes the constructive serial side.
- **Conceptual connection:** The recurrence promise makes the full serial Bell-return probability exactly one versus zero without control, inverse, or eigenbasis knowledge. Under memory compression the return test is probabilistic, and the all-trial decision matters.
- **Source pointers:** [Serial proof](../science/serial-and-two-query.md); [retained-memory constructions](../science/retained-memory.md); Watrous §2.2–2.3.

### M14 — Why one call is insufficient

- **Central question:** Can a different single-query probe reveal information that a simple Bell-return measurement misses?
- **Understanding target:** Explain the irreducible traceless operator space under conjugation, the identical Haar-averaged one-query Choi ensembles, and why an arbitrary reference-side filter cannot distinguish equal ensembles.
- **Dependencies and story role:** M06, M08–M10, M13; establishes the exact serial minimum.
- **Conceptual connection:** Both trace-zero promises produce the same average single-call information even with arbitrary probes.
- **Source pointers:** [Serial and two-query proof](../science/serial-and-two-query.md); Watrous §3.1, §7.2.

### M15 — Reducing all parallel probes

- **Central question:** Why is it legitimate to study symmetry-invariant purified probes without assuming independent queries?
- **Understanding target:** Track random conjugations and port permutations, their flags, the invariant reduced query state, and recovery of extensions from canonical purification.
- **Dependencies and story role:** M05, M09–M10, M12; opens the universal converse.
- **Conceptual connection:** Symmetry reduction loses no optimal averaged distinguishing power while preserving all entangled parallel input possibilities.
- **Source pointers:** [Parallel lower proof](../science/parallel-lower.md); Watrous §2.1.3, §7.1–7.2.

### M16 — Isotypic weights before and after queries

- **Central question:** Which sector information is independent of the unknown spectrum once the marginal is invariant?
- **Understanding target:** Describe the decomposition into matched Schur sectors and explain that their total weights are fixed by the probe, even after the unknown tensor-power channel.
- **Dependencies and story role:** M10, M15; isolates the conserved weights.
- **Conceptual connection:** The only way the two hypotheses can change harmonic weights is through unequal leakage into contracted pieces.
- **Source pointers:** [Parallel lower proof](../science/parallel-lower.md); Watrous §7.1.

### M17 — A bound for each contraction

- **Central question:** How can a trace-zero channel suppress a Bell contraction even when the original probe is entangled?
- **Understanding target:** Follow the isotropic ket/reference marginal and calculate the contraction's expectation after a forward query; understand the resulting sum bound over every ket/bra pair.
- **Dependencies and story role:** M04, M06, M09, M11, M15; quantifies local spectral leakage.
- **Conceptual connection:** The contraction expectation is at most $`1/(d^2-1)`$ per pair for both hypotheses.
- **Source pointers:** [Parallel lower proof](../science/parallel-lower.md); Watrous §7.2.

### M18 — From expectation to leaked weight

- **Central question:** Why is a small expectation of the sum of projectors sufficient to bound its support weight?
- **Understanding target:** Explain the commuting disjoint pairs, norm of overlaps sharing a slot, spectral inequality for the sum, and its positive spectral gap when $`k`$ is sufficiently smaller than $`d`$.
- **Dependencies and story role:** M07, M11, M17; converts local bounds into a mass bound.
- **Conceptual connection:** The nonharmonic subspace has total weight controlled uniformly by the probe and hypothesis.
- **Source pointers:** [Parallel lower proof](../science/parallel-lower.md); Watrous §1.1.3.

### M19 — Why the harmonic sector hides the hypothesis

- **Central question:** Why cannot the high-weight harmonic sector already contain a large distinguishing signal?
- **Understanding target:** Recognize the mixed-tensor decomposition and diagonal-permutation invariants; explain why the surviving irreducible blocks occur once and remain separate from contracted blocks under the twirl.
- **Dependencies and story role:** M09–M11, M16–M18; supplies the key research-level structure.
- **Conceptual connection:** Within each unmatched-by-contractions top sector the twirled density is determined only by its scalar weight.
- **Source pointers:** [Parallel lower proof](../science/parallel-lower.md), [research dependency](../references/RELATED_WORK.md).

### M20 — Trace-distance control

- **Central question:** How does leakage control bound the total distinguishing advantage?
- **Understanding target:** Track differences of harmonic block weights and the trace norm of the low blocks; account for the absence of low/high coherences after averaging.
- **Dependencies and story role:** M08, M16, M18–M19; assembles the norm estimate.
- **Conceptual connection:** Any difference in harmonic weights is balanced by leakage, so the trace norm is at most four times the common leakage bound.
- **Source pointers:** [Parallel lower proof](../science/parallel-lower.md); Watrous §3.1.

### M21 — The universal linear converse

- **Central question:** What query growth does the norm estimate force at fixed worst-case confidence?
- **Understanding target:** Reason from the Bayes bound for $`k\leq d/4`$ to the necessary linear order of parallel queries at success at least $`2/3`$, without restricting inputs, references or output measurements.
- **Dependencies and story role:** M12, M15–M20; completes the quantitative converse.
- **Conceptual connection:** An exponential-in-qubits lower bound emerges from the dimension dependence of the contraction leakage.
- **Source pointers:** [Parallel lower proof](../science/parallel-lower.md).

### M22 — Pair contraction on Choi copies

- **Central question:** How can a parallel receiver test the square trace without actually applying the unknown gate twice in time?
- **Understanding target:** Derive the crossed Bell amplitude between two Choi-copy registers and the one-sided pair event probability.
- **Dependencies and story role:** M04, M06–M07, M13; begins a constructive receiver.
- **Conceptual connection:** A single pair reveals recurrence only with probability $`1/d^2`$ under the second-root hypothesis; it is never triggered under the fourth-root hypothesis.
- **Source pointers:** [Parallel construction](../science/parallel-construction.md); [related work](../references/RELATED_WORK.md).

### M23 — The collective support test

- **Central question:** How can all pair-contraction opportunities be combined into one valid measurement?
- **Understanding target:** Explain the positive sum of pair projectors and its support projection, why the fourth-root outputs lie in the kernel, and why measuring support is not the same as separately measuring every overlapping pair.
- **Dependencies and story role:** M07, M18, M22; introduces collective measurement as the construction's central mechanism.
- **Conceptual connection:** The receiver accesses all pair opportunities without treating incompatible projectors as independent events.
- **Source pointers:** [Parallel construction](../science/parallel-construction.md); Watrous §2.3.

### M24 — Second moments and bounded error

- **Central question:** How large is the aggregate support probability under the second-root promise?
- **Understanding target:** Account for the first moment, disjoint and overlapping projector products, and the Cauchy–Schwarz support inequality; identify how order-$`k^2`$ pairs compensate the order-$`1/d^2`$ pair probability.
- **Dependencies and story role:** M18, M22–M23; quantifies the collective receiver.
- **Conceptual connection:** Bounds on correlated contractions, not an independence assumption, make the receiver effective with order-$`d`$ probes.
- **Source pointers:** [Parallel construction](../science/parallel-construction.md), [verification](../verification/verify_recurrence.py).

### M25 — Matching the query orders

- **Central question:** What has been proved by combining the lower bound and receiver?
- **Understanding target:** Explain why $`k=2d+1`$ is sufficient at worst-case success at least $`2/3`$, why the lower bound gives matching order, and explain how the positive spectral gap permits a separate approximate known-gate receiver with two independent blocks in the same layer. Distinguish that sufficiency bound from an exact gate synthesis of the collective POVM.
- **Dependencies and story role:** M21, M23–M24; completes the bounded-error separation.
- **Conceptual connection:** Two serial calls beat a linear-in-dimension one-layer call budget under a specific architecture resource model.
- **Source pointers:** [Parallel lower proof](../science/parallel-lower.md), [parallel construction](../science/parallel-construction.md), [model](../science/model.md).

### M26 — Two-call performance across architectures

- **Central question:** What can be determined at the two-call budget, with parallel access or with a charged retained memory?
- **Understanding target:** Relate the symmetric and antisymmetric query sectors to scalar, adjoint and top representations, trace weights and equal-prior versus worst-case discrimination; explain why the optimal two-parallel probe is supported on the antisymmetric sector. For a two-call retained-memory tester, derive the quadratic rank restriction and its use in a moment-sector bound, obtaining $`d/2-5\leq r_{\min}(d)\leq d/2`$. Recognize the separate classical-gap certificate at dimension four.
- **Dependencies and story role:** M08, M10, M14, M16, M19; refines the query law at finite budget.
- **Conceptual connection:** The exact two-parallel-call result is not inferred from asymptotic scaling; it characterizes distinct Bayes and minimax criteria. The charged-cut threshold is a different statement about bounded-error temporal wiring, sharp up to an additive constant in dimension.
- **Source pointers:** [Serial and two-query proof](../science/serial-and-two-query.md), [retained-memory theorem](../science/retained-memory.md), [classical-gap certificate](../science/classical-gap-certificate.md), [verification](../verification/README.md).

### M27 — Exact recognition as universal orthogonality

- **Central question:** What additional condition must any finite parallel strategy satisfy to be error-free?
- **Understanding target:** Express opposite-hypothesis output overlaps using a purified probe marginal and tensor powers of products of the two unitaries, even for an arbitrarily entangled input with a larger reference.
- **Dependencies and story role:** M05, M07–M08, M15, M25; begins the separate exactness obstruction.
- **Conceptual connection:** Perfect discrimination requires a polynomial matrix coefficient to vanish on the whole opposite-hypothesis product set.
- **Source pointers:** [Exact-impossibility proof](../science/exact-impossibility.md); Watrous §2.1.3, §3.1.

### M28 — Why the product set has an open part

- **Central question:** How can two spectral conjugacy classes generate a product set with interior in a fixed-determinant coset?
- **Understanding target:** Explain the generic absence of a nontrivial common reducing subspace, the dimension deficit of exceptional choices, and the tangent-space consequence of a scalar joint commutant.
- **Dependencies and story role:** M01–M02, M10, M27; gives the geometric input to the exactness proof.
- **Conceptual connection:** A full tangent image permits the submersion argument, converting independent frame variation into a local open set of product matrices.
- **Source pointers:** [Exact-impossibility proof](../science/exact-impossibility.md).

### M29 — The analytic contradiction

- **Central question:** Why does vanishing on the open part rule out every finite exact parallel tester?
- **Understanding target:** Connect real analyticity and connectedness of the determinant coset to vanishing throughout that coset; evaluate the overlap at a scalar matrix to obtain the contradiction.
- **Dependencies and story role:** M27–M28; completes the qualitative exactness obstruction.
- **Conceptual connection:** The impossibility applies for every finite parallel query number and is logically stronger than a small-budget bounded-error lower bound.
- **Source pointers:** [Exact-impossibility proof](../science/exact-impossibility.md).

### M30 — Scientific synthesis and limits

**Application.** Compare the averaged one-call input and the backward effect from a Bell return. Bound the contribution of small eigenvalues. [Check the argument](../science/return-estimation.md).

- **Central question:** What does this result establish about temporal versus spatial query access, and what does it leave unproved?
- **Understanding target:** Integrate the exact two-serial minimum, the matched linear parallel law, the finite two-parallel optimum, the retained-memory law and no-finite-exact obstruction. Distinguish the balanced unknown-frame forward-access problem from finite known ensembles, general unitary recurrence, inverse-versus-independent echo tests and real-state copy testing. Separate query complexity, retained dimension, oracle implementation and receiver gate cost. Identify the unrestricted dimension-eight rank-three boundary as unresolved.
- **Dependencies and story role:** M13–M29; synthesizes the complete scientific narrative.
- **Conceptual connection:** The value of temporal wiring is established for the stated promise and resource rules. Known serial, harmonic and echo-compression ideas have distinct inherited roles; the universal channel-probe and retained-memory converses and exact obstruction require their own proofs.
- **Source pointers:** [Model](../science/model.md), [related work](../references/RELATED_WORK.md), [retained-memory theorem](../science/retained-memory.md), [parallel construction](../science/parallel-construction.md), [exact-impossibility proof](../science/exact-impossibility.md), [verification](../verification/README.md).

## Apply the final milestone

Compute the two-step Bell return of a channel that always prepares the first basis state. Show it equals 1/d² by tracing the reference, then recover the same value from a crossed Bell projector on two Choi states. Explain why the pair projectors in the estimator cannot all be measured independently.

[Compare with the derivation](../science/extension.md) · [Reproduce a finite case](../verification/check_extension.py)

## Applying the final milestone to [two forward layers on a fixed drive](../science/two-layer-spectrum.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (Cambridge, 2018) for unitary averaging and the symmetric subspace. Track where intermediate processing can correlate the two layers and why a one-layer estimate alone is insufficient. Compare your calculation with the [finite check](../verification/check_two_layer_spectrum.py).
