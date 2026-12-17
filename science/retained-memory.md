# Two forward calls with charged retained memory

[Model](model.md) · [Parallel two-call analysis](serial-and-two-query.md) · [Classical-gap certificate](classical-gap-certificate.md)

We use the same unknown forward channel twice, distinguishing balanced second roots from balanced fourth roots up to common phase in dimension $`d=2^n`$, $`n\ge2`$. Charge the joint dimension $`r`$ of every accessible coherent system crossing the gap, including surviving reference systems. Classical flags are free; fresh workspaces on either side are unrestricted. No inversion, controlled call, hidden-basis calibration or postselection is supplied. Every trial returns a binary answer.

Let $`r_{\min}(d)`$ be the least memory dimension for worst-case success at least $`2/3`$. We prove

```math
\boxed{\frac d2-5\le r_{\min}(d)\le\frac d2.}
```

In particular, $`r_{\min}(d)=d/2+O(1)`$. The converse permits arbitrary adaptive instruments, entangled probes and final measurements. At $`d=4`$ the exact threshold is two, while at $`d=8`$ whether a qutrit ($`r=3`$) suffices remains open. The result combines the fixed-frame model here with the charged-gap model and block mechanism in [Quantum-Echo-Memory-Cost](https://github.com/GoGoKo699/Quantum-Echo-Memory-Cost); the latter's inverse/independent gate-pair hypotheses are distinct.

## Basis-symmetrized block compression

Conjugate both queries by the same known Haar-random basis. For any fixed hidden frame the effective matrix $`U`$ is Haar-conjugated within its promise class, so the resulting class probabilities are uniform over all hidden frames. Prepare $`|0\rangle`$, query once, measure a computational-basis block partition, record the block label and retain the state within the selected block. Restore it to the query port, query again and measure the final basis. The unconditional block–basis outcome probability is

```math
p_k(B,j)=\mathbb E_k|\langle j|UP_BU|0\rangle|^2,\quad k\in\{2,4\},
```

where $`P_B`$ is the block projector. No outcome is discarded.

For the exact calculation, let $`\pi,\sigma\in S_4`$ and $`\epsilon=(1,1,-1,-1)`$. The Haar-conjugation twirl of $`U\otimes U\otimes U^\dagger\otimes U^\dagger`$ is in the permutation span by Schur–Weyl duality. Its coefficients $`c_k=G^{-1}t_k`$ follow by taking permutation inner products:

```math
G_{\pi\sigma}=d^{\#\mathrm{cycles}(\pi^{-1}\sigma)},\quad t_{k,\pi}=\prod_{C\in\mathrm{cycles}(\pi)}d\,\mathbf1[k\mid\sum_{h\in C}\epsilon_h].
```

The Gram matrix is invertible for $`d\ge4`$. Contract the result as

```math
p_k(B,j)=\sum_{a,b\in B}\sum_\sigma c_{k,\sigma}\prod_h\delta_{o_h,i_{\sigma(h)}},\quad o=(j,a,b,0),\ i=(a,0,j,b).
```

For a block of size $`m`$, let $`A`$ denote a block containing $`0`$, $`B`$ a block not containing $`0`$. Set $`D=(d-1)(d+1)(d+3)`$, $`E=(d-3)D`$, and $`F=(d-2)(d-1)(d+1)(d+2)`$. Counting equalities in the contraction gives per-basis-outcome probabilities:

| Block and final outcome | Second roots | Fourth roots |
| --- | --- | --- |
| $`A`$, return | $`(dm^2+dm+d+2m^2-2m-3)/D`$ | $`(d^2m+d^2-6d-2m^2+2m+4)/F`$ |
| $`A`$, inside nonreturn | $`(d-m)(dm-6)/E`$ | $`(d^2m-6d+2m)/F`$ |
| $`A`$, outside | $`d(dm-m^2-2)/E`$ | $`d(dm-2)/F`$ |
| $`B`$, return | $`m(d+2)(m+1)/D`$ | $`m(d^2-2m-2)/F`$ |
| $`B`$, inside | $`d(dm-m^2-2)/E`$ | $`d(dm-2)/F`$ |
| $`B`$, outside nonreturn | $`m(d^2-dm-6)/E`$ | $`m(d^2-2)/F`$ |

Multiplicities are respectively $`1,m-1,d-m`$ for $`A`$ and $`1,m,d-1-m`$ for $`B`$. A category of multiplicity zero contributes nothing. Each equality count is a polynomial of degree at most two in $`m`$.

### Two equal halves

Use two blocks of size $`d/2`$. Guess second roots on either return, and on a first-block nonreturn with probability

```math
z=\frac{2(d^4+2d^3-10d^2-16d+12)}{d(3d^3+12d^2-4d-38)}.
```

Otherwise guess fourth roots. Substitution balances the conditional successes at

```math
S=\frac{2(d^5+4d^4-2d^3-17d^2-2d+15)}{(d-1)(d+1)(3d^3+12d^2-4d-38)},
```

with $`0\lt z\lt 1`$ and

```math
S-\frac23=\frac{2(d^3-d^2-10d+7)}{3(d-1)(d+1)(3d^3+12d^2-4d-38)}\gt0.
```

The signs follow by expanding the numerators and denominators in $`d-4\ge0`$. This proves the upper bound.

At $`d=4`$ this rule gives $`z=43/165`$ and both successes $`331/495\gt2/3`$. The two block returns have probabilities $`29/105,12/35`$ under second roots and $`2/15,1/9`$ under fourth roots. The first-block nonreturns sum to $`4/21`$ and $`1/3`$, respectively.

At $`d=8`$ use the blocks $`\{0,1,2,3\},\{4,5,6,7\}`$. Guess second roots on either return or a first-block inside nonreturn, and with probability $`185/1328`$ on a first-block outside result. Guess fourth roots otherwise. The fully accepted events have probabilities

```math
 a_2=\frac3{11}+\frac{200}{693}+3\frac{104}{3465},\qquad
 a_4=\frac1{15}+\frac2{35}+3\frac2{35};
```

the randomized event has probabilities $`4(16/495)`$ and $`4(4/63)`$. Both conditional successes are $`17501/26145\gt2/3`$.

## Full arbitrary-instrument converse

Purify the first probe on the first-call side. Refine each intermediate instrument to one Kraus operator per flag; this reveals extra classical information but does not enlarge the retained memory. Dilate decoding on the second-call side to an isometry with fresh ancillas, and refine the final decision effect into rank-one effects. For any fully refined outcome, the unnormalized amplitude has the form

```math
f(U)=\sum_{i=1}^r\ell_i(U)h_i(U),
```

where both factors are complex-linear in the entries of the same $`U`$: the first amplitude survives in memory coordinate $`i`$, and the second is the corresponding output amplitude after decoding and the second query. Writing $`u=\mathrm{vec}(U)`$ unnormalized, this says $`f(U)=\langle Z,u\otimes u\rangle`$, where the coefficient tensor $`Z`$ as a matrix across the two Choi slots has rank at most $`r`$. Local projection onto traceless matrices and symmetrization of both slots leave the amplitude unchanged. Call the result $`z`$. Local projection cannot increase rank and adding the transpose can at most double it, so $`m=\mathrm{rank}(z)\le2r`$. This includes all accessible surviving references in the memory charge.

### Haar moment spectra

Use the unnormalized moment operators $`M_k=\mathbb E_k|u\otimes u\rangle\langle u\otimes u|`$ on the symmetric square of the traceless matrix space. The representation decomposition from the [parallel two-query analysis](serial-and-two-query.md) gives scalar, adjoint, and inequivalent $`R_+,R_-`$ sectors. Unlike a sector-supported parallel probe, the two equivalent adjoint copies and scalar copies must be combined coherently. Write $`F`$ for swap on the two query ports, $`P_\pm=(I\pm F)/2`$, $`L(X)=X\otimes I+I\otimes X`$, and $`D_\pm=d(d\pm1)/2`$.
The scalar projections of the second-root class combine to $`S=(dF-I)/(d^2-1)`$, with squared norm $`d^2/(d^2-1)`$. The adjoint projections of the fourth-root class combine to

```math
C(X)=\frac{L(X)P_+}{d+2}-\frac{L(X)P_-}{d-2}=\frac{dL(X)F-2L(X)}{d^2-4},\quad X=U^2,\quad \mathrm{tr}X=0.
```

For traceless $`X`$, orthogonality of the sign sectors and $`\|L(X)P_\pm\|_F^2=(d\pm2)\|X\|_F^2`$ give

```math
\|C(X)\|_F^2=\frac{2d}{d^2-4}\|X\|_F^2.
```

Projection onto both traceless slots removes the direct scalar and adjoint vectors $`I,L(X)`$, while $`S,C(X)`$ have vanishing slot traces. The higher sectors are traceless by equivariance (neither irrep maps into scalar or adjoint slot traces). The four resulting orthogonal sectors exhaust the symmetric traceless-slot space: their dimensions sum to $`d^2+(D_+^2-d^2)+(D_-^2-d^2)=d^2(d^2-1)/2`$.

| Sector | $`M_2`$ eigenvalue | $`M_4`$ eigenvalue |
| --- | --- | --- |
| Scalar | $`d^2/(d^2-1)`$ | 0 |
| Adjoint | 0 | $`2d^2/[(d^2-1)(d^2-4)]`$ |
| $`R_+`$ | $`2(d+2)/[(d-1)(d+1)(d+3)]`$ | $`2/[(d-1)(d+2)]`$ |
| $`R_-`$ | $`2(d-2)/[(d-3)(d-1)(d+1)]`$ | $`2/[(d-2)(d+1)]`$ |

For the adjoint coefficient, $`X=U^2`$ is a conjugated traceless unitary under the fourth-root promise, giving covariance $`d/(d^2-1)`$ on the traceless space, multiplied by the squared norm factor of $`C`$. For each higher sector, Schur's lemma divides its remaining squared norm by $`D_\pm^2-d^2`$. In the second-root class the remaining squared norm is $`D_\pm-d^2/(4D_\pm)`$ and in the fourth-root class it is $`D_\pm-d/(d\pm2)`$, as follows from the scalar and adjoint projections in the parallel analysis.
### Rank–spectral inequality

For a traceless matrix $`X`$ with $`\|X\|_F=1`$, reshape $`L(X)F`$ across the two Choi slots to obtain the matrix

```math
Y=(X\otimes I+I\otimes X^{\mathsf T})F.
```

Since $`z`$ is traceless on both slots, the direct $`L(X)`$ term has zero overlap with it. Hence the overlap with the normalized adjoint vector $`C(X)/\|C(X)\|_F`$ equals $`\sqrt{d/[2(d^2-4)]}`$ times that with the reshuffled $`Y`$. The rank-$`m`$ trace inequality (Cauchy–Schwarz on a best rank-$`m`$ singular-value truncation) bounds the squared overlap with $`Y`$ by $`\|z\|^2\sum_{j=1}^m s_j(Y)^2`$, where the singular values are decreasing.

We claim $`\sum_{j=1}^m s_j(Y)^2\le m+8`$. Omit the right-side unitary swap for this calculation. Write $`a_i`$ for the singular squares of $`X`$, with $`\sum_i a_i=1`$ and $`t=\max_i a_i`$. If $`t\le1/4`$, the Kronecker sum has operator norm at most $`2\sqrt t\le1`$. Otherwise its squared singular-value operator is $`D+E+E^\dagger`$, with

```math
D=X^\dagger X\otimes I+I\otimes\overline X X^{\mathsf T},\quad E=X^\dagger\otimes X^{\mathsf T}.
```

For any rank-$`m`$ projector $`P`$, the eigenvalues of $`D`$ are $`a_i+a_j`$, so

```math
\mathrm{tr}(PD)\le mt+\sum_{ij}(a_i+a_j-t)_+\le mt+1/t.
```

The last inequality uses $`(a_i+a_j-t)_+\le a_i a_j/t`$. The largest singular value of $`E`$ is $`t`$ and its squared Frobenius norm is one. Cauchy–Schwarz bounds the sum of its top $`m`$ singular values by $`t+\sqrt{m(1-t^2)}`$. Consequently

```math
\mathrm{tr}[P(D+E+E^\dagger)]\le mt+1/t+2t+2\sqrt{m(1-t^2)}\le m+8.
```

Here $`1/t\le4`$, $`2t\le2`$ and $`-v+2\sqrt{2v}\le2`$ for $`v=m(1-t)\ge0`$. Maximization over $`P`$ gives the singular-energy bound and maximization of the normalized overlap over traceless $`X`$ then gives

```math
\|\Pi_{\rm ad}z\|^2\le\frac{d(m+8)}{2(d^2-4)}\|z\|^2\le\frac{d(r+4)}{d^2-4}\|z\|^2.
```
### Applying the bound to the entire tester

For each refined outcome, $`p_k=\langle z,M_kz\rangle`$. The smallest positive $`M_2`$ eigenvalue is its $`R_+`$ value, and the largest $`M_4`$ eigenvalue is its $`R_-`$ value. The moment spectra and the bound on the adjoint weight therefore give

```math
p_2\ge\frac{d^2-4-d(r+4)}{(d-1)(d+3)}p_4.
```

If the multiplier is nonpositive the inequality is trivial. It applies to every refined outcome and hence to their sum over all flags declaring fourth roots. For continuous instruments the same argument applies to a Kraus density of the Choi-valued instrument relative to its scalar trace measure, integrating instead of summing; no flag-alphabet factor is introduced. Arbitrary final effects are covered by rank-one decomposition and the original tester can ignore all extra refinement labels.

Worst-case success at least $`2/3`$ entails that, over legitimate Haar frames, the averaged probability of declaring fourth roots is at least $`2/3`$ under fourth roots and at most $`1/3`$ under second roots. The multiplier must therefore be at most $`1/2`$. Solving gives

```math
r\ge \frac d2-5-\frac{5}{2d}.
```

Since $`d\ge4`$ is even and $`r`$ is an integer, $`r\ge d/2-5`$. The two-half protocol proves the matching leading coefficient in the full arbitrary-instrument model; this bound alone is vacuous in the smallest dimensions.

## Covariant compression and finite-dimensional boundaries

Using a maximally entangled first probe, one may improve the finite values. Its first output is $`|U\rangle\!\rangle/\sqrt d`$. Let $`Q`$ project onto the traceless matrix space and let the rank-$`r`$ coisometry $`K`$ select entries $`U_{i0}`$, $`1\le i\le r`$, for $`r\lt d`$. The adjoint representation $`\mathrm{Ad}_g`$ on that space is irreducible. Use the Kraus density

```math
K_g=\sqrt{\frac{d^2-1}{r}}K\,\mathrm{Ad}_g^\dagger,\quad \int K_g^\dagger K_g\,dg=Q.
```

Completeness on $`Q`$ follows from Schur's lemma and the rank of $`K`$; an extra trace-component outcome completes the instrument on the full first output and has probability zero for either promised channel. Thus this is not postselection onto a preferred block. Only the $`r`$-dimensional quantum output and classical flag $`g`$ survive the gap. Decode coordinate $`i`$ as $`|i\rangle`$, conjugate the second query into the same $`g`$ frame and measure the final basis. For $`B=\{1,\ldots,r\}`$ the normalized probabilities integrated over all flags are

```math
q_k(j)=\frac{d^2-1}{dr}p_k(B,j).
```

Indeed the flag's unnormalized decoded input has amplitude $`\sqrt{(d^2-1)/(dr)}P_B(g^\dagger Ug)|0\rangle`$, so the integral is exactly the preceding block contraction. In particular

```math
q_2(0)=\frac{(r+1)(d+2)}{d(d+3)},\qquad q_4(0)=\frac{d^2-2-2r}{d(d^2-4)}.
```

For $`r=d/2`$, $`2q_2(0)-q_4(0)-1=(2d+5)/[d(d+2)(d+3)]\gt0`$, so a binary return test with suitable nonreturn randomization already suffices. Using block membership too gives the following examples. Guess second roots on return and with probability $`z`$ on any outcome in $`B`$; otherwise guess fourth roots.

| Dimension and charge | $`z`$ | Equalized success |
| --- | --- | --- |
| $`d=4,r=2`$ | $`25/132`$ | $`23/33`$ |
| $`d=8,r=3`$ | $`283/398`$ | $`1239/1990`$ |
| $`d=8,r=4`$ | $`281/664`$ | $`561/830`$ |

These are attained values, not general optima. The maximally entangled reference is consumed by the first-side instrument and does not cross the gap.

At $`d=4`$ the [exact classical-gap certificate](classical-gap-certificate.md) proves the equal-prior Haar-frame success upper bound $`275/448`$ for arbitrary $`r=1`$ strategies, and hence the same worst-case upper bound. It is strictly below two thirds. This is not an assertion that the classical bound is tight. The two-block construction exceeds two thirds with $`r=2`$, proving $`r_{\min}(4)=2`$.

At $`d=8,r=3`$, exact enumeration of all disjoint computational-basis partitions with blocks of size at most three in the pure-input identity-restoration family gives best success $`12937/20895`$. For each partition the optimal final classical decision sorts outcomes by $`p_2(B,j)/p_4(B,j)`$ and randomizes at the boundary balancing the two class successes. The covariant protocol above attains a slightly larger $`1239/1990`$, still below two thirds. Neither result bounds general rank-three instruments.

A sharper converse might prove $`p_2/p_4\gt1/2`$ uniformly for nonzero fourth-root probabilities of all symmetrized rank-at-most-six tensors at $`d=8`$. No global certificate for this sharper inequality is established. The all-dimension lower bound does not resolve this finite case. The unrestricted $`d=8,r=3`$ question remains **open**.

The exact finite probability identities and algebraic constants are reproducible with [gap-memory verification](../verification/verify_gap_memory.py). The classical upper bound has its own [exact verifier](../verification/verify_classical_275_448.py). These checks complement the analytic all-dimension proof; they do not establish impossibility at the open qutrit boundary.

The representation and moment calculations inherit the [parallel recurrence analysis](serial-and-two-query.md). Related memory-cost work includes A. Bisio et al., *Memory cost of quantum protocols*, Phys. Rev. A **85**, 032333 (2012), and sequential unitary discrimination includes J. Bavaresco, M. Murao and M. T. Quintino, Phys. Rev. Lett. **127**, 200504 (2021), also [arXiv:2105.13369](https://arxiv.org/abs/2105.13369). This result concerns only the exact balanced-root promise, fixed hidden basis and two forward calls with charged coherent retention. It is not a noisy-promise theorem, a general memory threshold for unitary discrimination, or a gate-optimal implementation claim.
