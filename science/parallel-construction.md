# Matching one-layer construction

We give a collective receiver using $`O(d)`$ ordinary parallel queries. It has an exact, known support-projector description and a polynomial-known-gate approximate realization for $`d=2^n`$. Every trial produces a hypothesis label.

## 1. Bell inputs and a crossed Bell test

Prepare $`k`$ independent normalized Bell pairs on query and reference registers, and apply all $`k`$ unknown calls simultaneously to the query halves. Write

```math
|u\rangle=\frac{|U\rangle\!\rangle}{\sqrt d},\qquad
D=d^2.
```

The retained output is $`|u\rangle^{\otimes k}`$; each full copy has dimension $`D`$. On two full copies define the known normalized vector

```math
|s\rangle=\frac{1}{d}\sum_{a,b=1}^{d}
|a,b\rangle\otimes|b,a\rangle .
```

It is the crossed Bell product (Bell between the first output and second reference, and between the second output and first reference). Equivalently, it is maximally entangled between the two full copies of dimension $`D`$. Its overlap evaluates an ordinary second trace moment without a sequential unknown call:

```math
\langle s|u\rangle^{\otimes2}
=\frac{\sum_{a,b}U_{ab}U_{ba}}{d^2}
=\frac{\operatorname{Tr}(U^2)}{d^2}.
```

For the balanced second-root promise, $`U^2=e^{2i\theta}I`$, so the squared magnitude is $`1/D`$. For the balanced fourth-root promise, $`\operatorname{Tr}(U^2)=0`$, so it is zero. Both statements hold for all eigenbases and global phases.

For each unordered pair of copy labels $`i<j`$, let $`F_{ij}=|s\rangle\langle s|_{ij}\otimes I_{\rm others}`$ and form the known positive operator

```math
G=\sum_{i<j}F_{ij},
\qquad M=\binom{k}{2}.
```

The exact receiver is the two-outcome projective measurement

```math
P=\mathbf 1_{G>0},\qquad I-P.
```

Output the second-root label on $`P`$, the fourth-root label otherwise. Under the fourth-root promise, every $`F_{ij}`$ annihilates the state, so the false-positive probability vanishes. The receiver does not test separate pairs by independently reusing or rereading them; the single joint projector accounts for all overlaps.

## 2. Detection probability

Under the second-root promise,

```math
\langle F_{ij}\rangle=1/D,\qquad
\langle G\rangle=M/D.
```

For disjoint pairs, the product probes give $`\langle F_{ij}F_{\ell m}\rangle=1/D^2`$. For distinct overlapping pairs the projector product norm is $`1/D`$: the vector $`|s\rangle`$ is maximally entangled across the full copies, and the overlap is the same normalized Bell contraction used in the converse, with local dimension $`D`$. More explicitly, projecting the range of one edge projector onto the adjacent edge projector induces an isometry scaled by $`1/D`$ on the third register. Thus Cauchy–Schwarz gives

```math
|\langle F_{ij}F_{i\ell}\rangle|
\leq \|F_{ij}F_{i\ell}\|
\sqrt{\langle F_{ij}\rangle\langle F_{i\ell}\rangle}
=\frac1{D^2}.
```

Therefore

```math
\langle G^2\rangle\leq\frac M D+\frac{M(M-1)}{D^2}.
```

The identity $`G=PG`$ and Cauchy–Schwarz on $`P|\psi\rangle,G|\psi\rangle`$ imply

```math
\Pr(P)\geq\frac{\langle G\rangle^2}{\langle G^2\rangle}
\geq\frac{M}{D+M-1}.
```

For $`k=2d+1`$, $`M=d(2d+1)\geq2(D-1)`$; the last bound is at least $`2/3`$. The other hypothesis is always recognized. This proves worst-case, all-trial success at least $`2/3`$ with a single layer of at most $`2d+1`$ calls. Larger fixed confidence below one can similarly be obtained by increasing the constant multiplying $`d`$, or by parallel independent blocks.

The support measurement is known and independent of the supplied device. This is a physically valid POVM in the query model; it does not presuppose an efficient elementary-gate synthesis of the exact exponentially large matrix $`P`$.

A close precursor is Nemoz, Alléaume and Brown, [*Exact distinguishability between real-valued and complex-valued Haar random quantum states*](https://doi.org/10.22331/q-2026-05-29-2120), which uses harmonic sectors of state copies to test imaginarity. The receiver here is an adaptation of that pair-contraction viewpoint to vectorized unitary outputs: crossed Bell pairs implement the trace-square moment. In a Hermitian matrix basis the involution outputs have real coefficients up to phase. This state-copy mechanism alone does not establish the [lower bound](parallel-lower.md) for arbitrary joint channel inputs, or a serial/parallel recurrence-query separation.

## 3. Approximate receiver with a known-gate circuit

The exact support projection is not needed to retain the query law at constant confidence. The positive spectrum of $`G`$ is separated from zero. Each edge projector has $`2(k-2)`$ overlapping neighbors and disjoint pairs commute. The anticommutator estimate from the converse gives

```math
G^2\succeq\eta_g G,\qquad
\eta_g=1-\frac{2(k-2)}D.
```

For $`k=2d+1`$ and $`d\geq4`$, $`\eta_g=1-(4d-2)/d^2\geq1/8`$ and $`\|G\|\leq M`$. This gap permits an explicit spectral filter independent of the unknown unitary.

Use conventional phase estimation with $`\ell`$ ancillas on the known unitary

```math
W=\exp(i\Delta G),\qquad
\Delta=\frac{\pi}{M+1},\qquad L=2^\ell.
```

Let the integer phase-estimation result zero mean the fourth-root label; any nonzero result labels second-root. On an eigenvalue $`\lambda=0`$, the result is zero with certainty. For a positive eigenvalue $`\lambda\in[\eta_g,M]`$, the probability of result zero in ideal phase estimation is

```math
p_{\rm zero}(\lambda)
=\left|\frac1L\sum_{j=0}^{L-1} e^{ij\Delta\lambda}\right|^2
\leq\frac{1}{L^2\sin^2(\Delta\lambda/2)}
\leq\left(\frac{M+1}{L\eta_g}\right)^2 .
```

The final inequality uses $`\sin x\geq 2x/\pi`$ for $`x\in[0,\pi/2]`$. Choose the smallest power of two $`L\geq(M+1)/(\eta_g\sqrt\delta)`$ for a desired positive-spectrum false-negative bound $`\delta`$. The ideal approximate measurement detects with probability at least $`(1-\delta)\langle P\rangle`$ on any given input and has no false positive on the kernel.

### Explicit product-formula implementation

Phase estimation controls only known $`G`$-evolutions, not calls to the unknown gate. To implement those evolutions, we can use controlled first-order product formulas for the terms $`F_{ij}`$. Put

```math
C=\sum_{e<f}\|[F_e,F_f]\|.
```

Only edges sharing a vertex contribute. There are $`M(k-2)`$ such unordered pairs, and $`\|[F_e,F_f]\|\leq2/D`$ by the projector overlap. Therefore

```math
C\leq\frac{2M(k-2)}D=O(d)
```

for $`k=2d+1`$. A first-order product formula with $`r`$ steps at time $`t`$ has operator-norm error at most $`t^2 C/(2r)`$. This follows from the integral commutator formula for two Hermitian terms, extended by telescoping over terms and time steps; all evolution products are unitary, so no exponential norm factor is incurred. The same error bound applies to the controlled product.

For phase-estimation times $`t_j=\Delta\,2^j`$, with $`0\leq j<\ell`$, choose a total controlled-evolution operator-norm budget $`\epsilon_{\rm sim}`$ and

```math
r_j=\max\left\{1,\left\lceil
\frac{C t_j^2\ell}{2\epsilon_{\rm sim}}\right\rceil\right\}.
```

The errors telescope to at most $`\epsilon_{\rm sim}`$. Since $`L`$ is the smallest permitted power of two,

```math
\sum_{j=0}^{\ell-1}t_j^2
=\frac{\Delta^2(L^2-1)}3
\leq\frac{4\pi^2}{3\eta_g^2\delta}.
```

In total there are

```math
M\sum_jr_j
=O\!\left(M\ell
\left[1+\frac{C}{\epsilon_{\rm sim}\eta_g^2\delta}\right]\right)
```

known controlled elementary projector-phase rotations. At fixed $`\delta,\epsilon_{\rm sim}`$ the count is $`O(d^3\log d)`$.

Each $`F_{ij}`$ is the projector onto two crossed Bell pairs of dimension $`d`$; for $`d=2^n`$, prepare or unprepare that vector with $`2n`$ Hadamards and $`2n`$ CNOTs on the four-register support. Unprepare, apply a phase on the all-zero bit string (controlled by the phase-estimation ancilla), then reprepare. The controlled all-zero phase is implemented using a reversible conjunction, a known single-qubit phase rotation, and uncomputation with $`O(n)`$ Toffoli/one-qubit gates and $`O(n)`$ reusable clean ancilla bits. Hence the total controlled projector rotations use $`O(d^3(\log d)^2)`$ known elementary gates at fixed error, in a basis allowing arbitrary specified one-qubit phases and standard Clifford/Toffoli gates; the inverse phase-estimation Fourier transform adds $`O((\log d)^2)`$ gates. Toffoli is itself a constant-size fixed Clifford+T circuit. No claim of an exact discrete synthesis of the arbitrary known one-qubit phases is made; if a finite gate alphabet is required, these known phases can additionally be approximated to a per-rotation error with a logarithmic-polylogarithmic synthesis overhead. The stated known-gate bound is an explicit sufficiency bound, not an optimal complexity.

The resource account includes all $`k`$ input and reference registers, i.e. $`2kn`$ qubits, the $`O(\log d)`$ phase-estimation qubits, and reusable $`O(n)`$ clean work qubits. These auxiliary operations use no further oracle calls or black-box control/inversion.

### Fixed all-trial confidence with approximate gates

For any state, changing the complete unitary receiver by operator norm at most $`\epsilon_{\rm sim}`$ changes any outcome probability by at most $`2\epsilon_{\rm sim}`$. Take, for example, $`\delta=1/16`$ and $`\epsilon_{\rm sim}=1/64`$. One block detects the second-root promise with probability at least

```math
(1-\delta)\frac23-2\epsilon_{\rm sim}=\frac{19}{32};
```

the fourth-root false-positive probability is at most $`1/32`$. Prepare two independent blocks, supplying their $`4d+2`$ calls in the same query layer, and return the second-root label if either receiver detects; otherwise return fourth-root. For any fixed device, independence of the product probes gives second-root success at least $`1-(13/32)^2>2/3`$. The fourth-root error is at most $`1/16`$ by the union bound. The circuit therefore retains the linear one-layer query complexity without treating the exact support projector as directly implementable. All trials, including all nondetections, are scored.

The serial protocol remains much simpler: one standard Bell pair of query and reference dimension $`d`$, two consecutive black-box calls to the query half, then a Bell test, with $`O(n)`$ known elementary gates. Counting oracle calls or known-gate implementation overhead does not amount to an end-to-end cost comparison for realizing the arbitrary unknown unitary itself.
