# Serial construction and exact two-call optima

The results on this page use the [fixed-frame recurrence promise](model.md). Set $`d=2^n\geq 4`$. All probabilities refer to ordinary forward-channel calls with no inconclusive outcomes.

## Two serial calls are sufficient; one call is uninformative

Prepare a maximally entangled state between an input and an untouched reference,

```math
|\Phi_d\rangle=\frac{1}{\sqrt d}\sum_{j=0}^{d-1}|j\rangle|j\rangle.
```

Apply the unknown channel to the same input register twice, followed by the two-outcome projection onto $`|\Phi_d\rangle`$ and its orthogonal complement. The probability of the first outcome is

```math
\left|\langle\Phi_d|(U^2\otimes I)|\Phi_d\rangle\right|^2
=\left|\frac{\operatorname{tr}U^2}{d}\right|^2.
```

It is one for class 0 and zero for class 1, for every fixed frame. No inverse, controlled oracle, basis calibration, intermediate measurement, or adaptation is required. The circuit has two sequential forward calls; its nonoracle preparation is $`n`$ Bell pairs, made with $`n`$ Hadamard gates and $`n`$ CNOT gates. Its final test uses their inverse preparation and computational-basis measurement, declaring class 0 precisely when all $`2n`$ measured bits are zero. The quantum width is $`2n`$, and preparation and readout use $`O(n)`$ ordinary gates and $`O(n)`$ one-bit readouts. These costs do not include implementing the unknown oracle.

For the converse with one call, use the normalized vectorization $`|U\rangle\!\rangle/\sqrt{d}`$. Because both promises have trace zero, this vector belongs to the traceless subspace of $`\operatorname{End}(\mathbb C^d)`$. Its conjugation representation is the irreducible adjoint representation of $`SU(d)`$. Haar-averaging either vector's density matrix therefore gives exactly the maximally mixed state on that subspace, namely

```math
\frac{I_{d^2}-|\Phi_d\rangle\langle\Phi_d|}{d^2-1}.
```

This is the same normalized Choi state for both averaged channels. Consequently every one-call strategy gives equal statistics on the two Haar-frame ensembles. Its equal-prior average success is at most $`1/2`$, and its worst-case success cannot exceed that. An independent fair guess attains $`1/2`$. Thus both exact and bounded-error sequential query complexity are exactly two.

The idea of discriminating unitaries by composing two uses and testing their squares has important precedent: Bavaresco, Murao and Quintino, [*Unitary channel discrimination beyond group structures*](https://arxiv.org/abs/2105.13369), Theorem 2 and Appendix C, give a sequential square-test discrimination of a finite qubit ensemble. The present model uses full unknown-frame conjugacy classes; its analytical parallel optima and query scaling concern that different promise, not a claim to originate this serial mechanism.

## Theorem: exact optimum for two parallel forward calls

Define the two numbers

```math
a_0=\frac{1}{(d-1)^2},\qquad a_1=\frac{2}{(d-1)(d-2)}.
```

For two forward calls in one layer, with an arbitrary reference and joint measurement, the exact optimal equal-prior and worst-case success probabilities are respectively

```math
p^{(2)}_{\rm av}=\frac12+\frac{1}{(d-1)(d-2)},\qquad
p^{(2)}_{\min}=\frac{1-a_0a_1}{2-a_0-a_1}.
```

Both optima are attained by maximally entangling the antisymmetric two-input subspace with a reference. Their advantage over guessing is $`\Theta(d^{-2})`$. In particular, they are not interchangeable: for $`d=4`$, the equal-prior optimum is $`2/3`$ and the worst-case optimum is $`13/21`$.

### Symmetrized probe and representation spaces

Let $`E=\mathbb C^d`$. Its two-fold tensor product splits into the symmetric and antisymmetric irreducible subspaces for the diagonal action of $`U(d)`$:

```math
E^{\otimes2}=E_+\oplus E_-,\qquad
E_+=\operatorname{Sym}^2 E,\quad E_-=\Lambda^2 E,\qquad
D_\pm=\dim E_\pm=\frac{d(d\pm1)}2.
```

By the [symmetry reduction](model.md#symmetry-reduction-for-parallel-access) and Schur's lemma, it suffices to purify a reduced state of the form

```math
\rho_\alpha=\alpha\frac{I_{E_+}}{D_+}+(1-\alpha)\frac{I_{E_-}}{D_-},\qquad 0\leq\alpha\leq1.
```

The channel's two-call operator preserves both subspaces. Denote $`U_\pm=(U\otimes U)|_{E_\pm}`$. The canonical purified output is

```math
|\Psi_U\rangle=\sqrt{\frac{\alpha}{D_+}}|U_+\rangle\!\rangle
+\sqrt{\frac{1-\alpha}{D_-}}|U_-\rangle\!\rangle.
```

On conjugating $`U`$, each $`\operatorname{End}(E_\pm)`$ transforms by conjugation in the corresponding representation. For $`d\geq4`$, each of those two endomorphism spaces decomposes into three mutually orthogonal irreducible parts:

```math
\operatorname{End}(E_\pm)=\mathbf 1\oplus\operatorname{ad}\oplus R_\pm.
```

Here $`\mathbf 1`$ is the scalar span of the identity, $`\operatorname{ad}`$ is the traceless-matrix adjoint representation, and $`R_+,R_-`$ are inequivalent to one another and to the first two representations. For completeness, the adjoint copy is the image of the map

```math
L_\pm(X)=(X\otimes I+I\otimes X)|_{E_\pm},\qquad \operatorname{tr}X=0.
```

It is injective by the norm identity below. The irreducible component $`R_+`$ has highest weight $`(2,0,\ldots,0,-2)`$, realized by the tensor $`e_1^{\otimes2}\otimes (e_d^*)^{\otimes2}`$; $`R_-`$ has highest weight $`(1,1,0,\ldots,0,-1,-1)`$, realized by the tensor $`(e_1\wedge e_2)\otimes(e_{d-1}^*\wedge e_d^*)`$. These vectors are outside the scalar and adjoint copies since their weights do not occur in the latter. The Weyl dimension formula gives

```math
\dim R_+=\frac{d^2(d-1)(d+3)}4=D_+^2-d^2,
\qquad
\dim R_-=\frac{d^2(d+1)(d-3)}4=D_-^2-d^2.
```

The scalar and adjoint dimensions sum to $`d^2`$, so this accounts for all of each endomorphism space. The usual highest-weight labels and dimension formula here may equivalently be obtained by decomposing mixed tensors under the diagonal unitary action. No irreducibility assumption on the unknown oracle itself is used.

### Exact scalar and adjoint probabilities

For traceless $`X,Y\in\operatorname{End}(E)`$, direct calculation using the projectors $`(I\pm F)/2`$ onto the two spaces, where $`F`$ interchanges tensor factors, gives

```math
\begin{aligned}
\operatorname{tr}_{E_\pm} U_\pm
 &=\tfrac12\big((\operatorname{tr}U)^2\pm\operatorname{tr}U^2\big),\\
\langle L_\pm(X),L_\pm(Y)\rangle_{\rm HS}
 &=(d\pm2)\operatorname{tr}(X^\dagger Y),\\
\langle L_\pm(X),U_\pm\rangle_{\rm HS}
 &=\operatorname{tr}(X^\dagger U)\operatorname{tr}U
   \pm\operatorname{tr}(X^\dagger U^2).
\end{aligned}
```

For example, the second identity follows by expanding the four tensor products in the trace with $`(I\pm F)/2`$, and using $`\operatorname{tr}[F(A\otimes B)]=\operatorname{tr}(AB)`$. The ordinary trace contributes twice $`d\operatorname{tr}(X^\dagger Y)`$ and the swapped trace contributes four copies of $`\operatorname{tr}(X^\dagger Y)`$; after division by two the stated coefficient is obtained.

Let $`(U^2)_0=U^2-I\operatorname{tr}(U^2)/d`$ be the traceless part of the square. Since $`\operatorname{tr}U=0`$, orthogonal projection of $`|U_\pm\rangle\!\rangle/\sqrt{D_\pm}`$ onto the scalar and adjoint spaces has squared norms

```math
p_{\mathbf 1,\pm}=\frac{|\operatorname{tr}U^2|^2}{4D_\pm^2},\qquad
p_{\mathrm{ad},\pm}=\frac{\|(U^2)_0\|_{\rm HS}^2}{D_\pm(d\pm2)}.
```

The second formula comes from using an orthonormal traceless basis $`X_j`$ and the orthonormal image $`L_\pm(X_j)/\sqrt{d\pm2}`$. The two classes therefore have the following three outcome probabilities when the normalized probe is supported on just one input sector:

- Class 0: scalar $`a_{0,\pm}=1/(d\pm1)^2`$, adjoint zero, remainder $`1-a_{0,\pm}`$.
- Class 1: scalar zero, adjoint $`a_{1,\pm}=2/[(d\pm1)(d\pm2)]`$, remainder $`1-a_{1,\pm}`$.

These probabilities are independent of the frame. Note that $`a_{1,\pm}>a_{0,\pm}`$ for the allowed dimensions, and that $`a_{b,-}\geq a_{b,+}`$ for each class.

### Sufficiency of sector information

After Haar twirling, the outputs' scalar and adjoint parts can exhibit coherence across the two equivalent copies of a given irrep, but the scalar part is absent altogether from class 1 and the adjoint part altogether from class 0. Thus either of these outcomes identifies the class without error. On each of the two remaining, inequivalent irreducible sectors $`R_+,R_-`$, the two averaged states are proportional to the same maximally mixed state. Twirling removes cross terms among inequivalent irreps. Hence the exact averaged discrimination problem is equivalent to the following classical experiment: choose the sign sector with probabilities $`\alpha,1-\alpha`$ and flag it; with probability $`a_{b,\pm}`$ reveal the true bit, and otherwise return a common outcome. The reveal outcome does not need to expose its sign sector: it already determines the bit. If the extra sign label is desired, it can be sampled conditionally on the revealed bit with its known branch probabilities, so the two descriptions are statistically equivalent.

The experiment in the minus sector dominates the plus experiment for **either class**: conditionally discard a revealed bit with the known probability $`1-a_{b,+}/a_{b,-}`$; never change a common outcome. This simulates the plus distribution exactly. It also simulates any mixture of the two sector choices by drawing the flag before this thinning. Therefore no general $`\alpha`$ can beat the pure minus strategy, either for equal priors or worst-case success. More information cannot improve on these classical experiments because the uninformative sectors have identical normalized states in the averaged problem.

On the optimal antisymmetric probe, write $`a_0=a_{0,-}`$, $`a_1=a_{1,-}`$. For equal priors, output 0 on the scalar outcome and on the common outcome, and output 1 on the adjoint outcome: class 0 has the larger residual probability. This gives $`p_{\rm av}^{(2)}=(1+a_1)/2`$.

For worst-case success, let $`r`$ denote the probability of outputting 1 on the common outcome. The conditional successes are

```math
p_0=1-(1-a_0)r,\qquad p_1=a_1+(1-a_1)r.
```

The optimum balances these two linear functions:

```math
r=\frac{1-a_1}{2-a_0-a_1},\qquad
p_0=p_1=\frac{1-a_0a_1}{2-a_0-a_1}.
```

This measurement is implemented by projecting the minus endomorphism space onto the scalar, adjoint and remaining components, then using an independent classical random bit on the remaining outcome. The probabilities depend only on conjugacy-class invariants, so the claimed worst-case optimum is attained for every frame, not merely on its Haar average. The averaged upper bound with symmetry and thinning applies to every allowed parallel probe. This concludes both optimality claims.
