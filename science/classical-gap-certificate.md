# Exact classical-gap upper certificate at dimension four

[Model](model.md) · [Two-query recurrence](serial-and-two-query.md) · [Retained-memory problem](retained-memory.md)

For the fixed-frame balanced-root promise, let the two forward calls be separated by an instrument which retains **only classical information**. At $`d=4`$, with arbitrary fresh quantum ancillas allowed on either side of the gap, every such strategy obeys

```math
\boxed{p_{\min}\le p_{\rm av}\le\frac{275}{448}.}
```

Here $`p_{\rm av}`$ is the equal-prior Haar-frame success defined in the model. This is a finite-dimensional **upper bound**, not an assertion of tightness or a restriction to computational-basis measurements.

## Two-slot moment difference

Write $`E=\mathbb C^4`$ and $`H=\mathrm{End}(E)`$, with Hilbert–Schmidt vectorization $`|A\rangle\!\rangle=\sum_{ij}A_{ij}|i,j\rangle`$. Put $`H_0=\{A:\mathrm{tr}A=0\}`$, with orthogonal projector $`P_0`$. We use **unnormalized** Choi vectors. For class $`b`$, let

```math
J_b=\int\bigl(|U_{b,V}\rangle\!\rangle
                   \langle\!\langle U_{b,V}|\bigr)^{\otimes2}\,dV,
\qquad \Delta=J_0-J_1.
```

Both one-call means are $`4P_0/15`$. The two-call moments are supported on $`H_0^{\otimes2}`$, embedded in $`H^{\otimes2}`$.

Identify the two-slot space with $`\mathrm{End}(E^{\otimes2})`$ by interleaving row and column indices. Write $`F`$ for the swap on $`E^{\otimes2}`$, $`P_\pm=(I\pm F)/2`$, and

```math
L_\pm(X)=(X\otimes I+I\otimes X)P_\pm,\qquad X\in H_0.
```

The following six projectors are mutually orthogonal and sum to $`P_0^{\otimes2}`$. Their definitions refer to vectorized matrices in the Hilbert–Schmidt space just described.

| Projector | Range | Rank |
| --- | --- | ---: |
| $`P_s`$ | Scalar line spanned by $`F-I/4`$ | 1 |
| $`P_a`$ | Span of $`L_+(X)/6-L_-(X)/2`$ | 15 |
| $`P_{R+}`$ | Remainder of $`\mathrm{End}(\mathrm{Sym}^2E)`$ after its scalar and adjoint spaces are removed | 84 |
| $`P_{R-}`$ | Remainder of $`\mathrm{End}(\Lambda^2E)`$ after its scalar and adjoint spaces are removed | 20 |
| $`P_c`$ | Span of $`(X\otimes I-I\otimes X)F`$ | 15 |
| $`P_w`$ | Remaining orthogonal complement in $`H_0^{\otimes2}`$ | 90 |

In the span definitions $`X`$ ranges over $`H_0`$. These projectors can be constructed without diagonalizing any numerical matrix. For an orthonormal traceless basis $`X_j`$, the norms of the vectors defining $`P_a`$ and $`P_c`$ are respectively $`\sqrt{2/3}`$ and $`\sqrt8`$, and vectors for different basis elements are orthogonal. The remainder projectors subtract the normalized scalar line and the adjoint projection from the projector onto each endomorphism space, as in the [two-query decomposition](serial-and-two-query.md#symmetrized-probe-and-representation-spaces).

The Haar moment difference is

```math
\Delta=\frac{16}{15}P_s-\frac8{45}P_a
       +\frac1{315}P_{R+}+\frac1{15}P_{R-}.
```

Indeed, the class-0 scalar projection of the unnormalized two-call vector is $`(4F-I)/15`$, of squared norm $`16/15`$. Class 1 has no scalar component; its joint adjoint projection is $`L_+(U^2)/6-L_-(U^2)/2`$, of squared norm $`8/3`$, whereas class 0 has no adjoint component. Haar twirling distributes that norm uniformly over the 15-dimensional adjoint copy. The two inequivalent remainder spaces have dimensions 84 and 20. Writing $`D_+=10,D_-=6`$ for the dimensions of the symmetric and antisymmetric input spaces, their difference coefficients are

```math
\frac{4/(4\pm 2)-16/(4D_\pm)}{D_\pm^2-16}.
```

This gives the stated remainder coefficients. Both two-call vectors have zero component in the last two projector ranges.

## A certificate positive on products of slots

Consider the linear operation

```math
\Theta(Q)=(K\otimes I)Q^{T_1}(K\otimes I),
\qquad K|A\rangle\!\rangle=|A^T\rangle\!\rangle.
```

The superscript $`T_1`$ denotes matrix transpose of the **entire first Choi slot**, not one of its row or column indices. For any positive semidefinite $`Q`$, the operator $`\Theta(Q)`$ is block positive: its expectation against $`B_1\otimes B_2`$ is nonnegative for all positive semidefinite $`B_1,B_2`$. This follows by moving the transpose and $`K`$ onto the first positive factor, which remains positive semidefinite.

Define the Hermitian certificate

```math
Y=\frac67P_s+
  \Theta\left(\frac4{35}P_{R-}+\frac1{35}P_c\right).
```

The crucial identity is

```math
Y-\Delta=\frac2{35}P_a+
   \Theta\left(\frac1{21}P_a+\frac1{45}P_w\right).
```

Since all projectors have nonnegative coefficients inside these decompositions, both $`Y`$ and $`Y-\Delta`$ are block positive, despite neither needing to be positive semidefinite on the whole two-slot space.

For a second-input density operator $`\sigma`$, define the contraction $`T(\sigma)`$ on the first Choi slot by

```math
\mathrm{Tr}[A\,T(\sigma)]
=\mathrm{Tr}[Y(A\otimes I_{B_{\rm out}}\otimes\sigma)]
```

for any first-slot operator $`A`$. Then

```math
T(\sigma)\preceq\frac{17}{280}P_0.
```

Here is an exact check of the constant. All six projectors are invariant under simultaneous matrix conjugation in both slots; $`\Theta`$ preserves that invariance because $`K`$ intertwines the conjugate matrix-conjugation representation with the original one. Therefore linearity and covariance reduce the inequality to $`\sigma=|0\rangle\langle0|`$. Let $`E_{ij}`$ denote a matrix unit, with indices starting at zero. The contraction has the following four eigenspaces within the traceless first slot, and is zero on its scalar complement.

| Subspace | Dimension | Eigenvalue |
| --- | ---: | ---: |
| Span of $`\mathrm{diag}(3,-1,-1,-1)`$ | 1 | $`2/35`$ |
| Span of $`E_{0j}`$, $`j>0`$ | 3 | $`17/280`$ |
| Span of $`E_{j0}`$, $`j>0`$ | 3 | $`47/840`$ |
| Traceless lower-right three-by-three block | 8 | $`17/280`$ |

The displayed rational identities and eigenvalues are obtainable by ordinary matrix multiplication of the stated projectors. The [exact certificate verifier](../verification/verify_classical_275_448.py) uses integer-scaled matrices and checks projector orthogonality/idempotence, the full identity for $`Y-\Delta`$, and the contraction on spanning matrix units. No floating-point optimization is needed for this certificate.

## Arbitrary adaptive classical instruments

Before the first call, arbitrary state preparation and a fresh reference are allowed. After it, any measurement with classical outcome $`x`$ defines a positive one-call tester effect $`E_x`$ on the first Choi slot. If the first input is reduced to $`\rho`$ on the port, its tester effects sum to $`I\otimes\rho^T`$ in the adopted vectorization convention. The probability of the flag $`x`$ is the Born pairing of $`E_x`$ with the first Choi operator. Refining the positive $`E_x`$ into rank-one effects can only give the tester additional classical information; the original protocol is included by ignoring the refinement. Equivalently, expand each $`E_x`$ into rank-one components while using the same second tester for every component.

Write such a refined effect as $`|A_x\rangle\!\rangle\langle\!\langle A_x|`$. Only the traceless part of $`A_x`$ contributes to probabilities under either promise, so we may take $`A_x\in H_0`$. Since the one-call means coincide, its flag has the common averaged probability

```math
p_x=\frac4{15}\|A_x\|_{\rm HS}^2,\qquad \sum_xp_x=1.
```

All coherent input preparations and auxiliary systems for the second call are fresh and conditioned only on $`x`$. Such a one-call tester has positive final effects $`F_{x,0},F_{x,1}`$ with sum

```math
F_{x,0}+F_{x,1}=I_{B_{\rm out}}\otimes\sigma_x
```

for a density operator $`\sigma_x`$ (absorbing a possible transpose into its definition). This includes arbitrary entanglement and final readout within the second side. The final outcome bit is mandatory, so both effects must be counted.

For flag $`x`$, the difference between the probabilities of returning bit 0 under the two hypotheses is

```math
\mathrm{Tr}\left[\Delta
 \bigl(|A_x\rangle\!\rangle\langle\!\langle A_x|
                       \otimes F_{x,0}\bigr)\right].
```

Block positivity of $`Y-\Delta`$ bounds this expression by the same pairing with $`Y`$. Block positivity of $`Y`$ further permits replacing $`F_{x,0}`$ by $`F_{x,0}+F_{x,1}`$. The contraction bound gives

```math
\mathrm{Tr}\left[\Delta
 \bigl(|A_x\rangle\!\rangle\langle\!\langle A_x|
                       \otimes F_{x,0}\bigr)\right]
\le \frac{17}{280}\|A_x\|_{\rm HS}^2.
```

Summing every flag, including every measurement outcome, the total class-dependent difference in probability of declaring 0 is at most $`(17/280)(15/4)=51/224`$. If the flags form a continuous outcome space, the finite-dimensional positive effect-valued measure has an operator density relative to its scalar trace measure, and the same inequalities apply to the integrated refinements. No flag cardinality bound is needed.

The equal-prior success is one half plus one half of this probability difference. Thus it is at most

```math
\frac12+\frac12\frac{51}{224}
=\frac{275}{448}.
```

The worst-case success cannot exceed the Haar-frame average, completing the bound. The result makes no assumption about favorable frames, fresh ancillary dimensions or the particular classical measurement. A classical-only gap is therefore insufficient for the specified worst-case success threshold of $`2/3`$ at dimension four.
