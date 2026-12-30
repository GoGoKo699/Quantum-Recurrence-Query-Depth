# An adaptive return estimator with sublinear query count

For a memoryless channel E on d levels let r be the probability of a Bell return after two successive applications on one half of a maximally entangled state. In each experiment we instead allow **one** ordinary forward call, a fresh reference and a measurement. Only classical records survive.

**At additive error 0.1 and confidence two thirds the worst-case query count is $`o(d)`$.** Thus the parallel linear lower bound fails with this kind of feedback. The proof gives an asymptotic existence bound. It does not identify the optimal sublinear order, guarantee efficient classical processing, or assert the same result at every smaller tolerance.

The idea is to look for rare repeated outcomes across several measurements. A repeated outcome amplifies a projection onto a leading output direction. The normalized vector itself can still have vanishing overlap with that direction. Preparing that direction afresh amplifies a small return signal. One direction alone may miss a second large eigenvalue. Two columns and many settings within their span expose both.

## What ordinary collisions give

Let J be the normalized Choi state on dimension $`D_0=d^2`$ and S swap its factors. The [crossed contraction](extension.md) says $`r=\mathrm{Tr}(J S J^T S)`$. In a common random complex basis the expected collision probability of two outcomes is $`(1+\mathrm{Tr} J^2)/(D_0+1)`$. In a random orthonormal basis real for the conjugation $`S\circ\mathrm{conjugation}`$, it is $`(1+\mathrm{Tr} J^2+r)/(D_0+2)`$. These are the complex and real sphere fourth moments. In coordinates fixed by the conjugation the additional real pairing is $`\mathrm{Tr}(JJ^T)`$.

For each basis use d independent copies and count all colliding pairs. The count has bounded second moment uniformly. Indeed for basis probabilities $`p_i`$ the means of $`\sum p_i^j`$ are $`O(D_0^{1-j})`$ for j equal to 2 and 3. This follows by convexity from the pure-state sphere moments, taking real and imaginary parts in the real case. For disjoint pairs use $`(\sum p_i^2)^2\le\sum p_i^3`$. Grouping identical, overlapping and disjoint pairs proves the bound. Scale the pair frequency by the respective denominator and subtract. A constant number of independent basis trials suffices by averaging, even though the basis randomness is shared within each trial. This gives a nonadaptive linear baseline.

## Reduce the adaptive problem to two quadratic forms

Choose a large integer k and $`h=\lceil k^{1/4}\rceil`$. Use the order of limits d tending to infinity for fixed k, followed by k tending to infinity. Write $`D=dh`$ and $`B=E\otimes\mathrm{id}_h`$. Sample a Haar pure state $`\psi`$ on D levels once as a classical description and prepare it afresh when needed. Define

```math
\rho=B(\psi),\qquad T=B^*(\psi),\qquad
R=\mathrm{Tr}(\rho T)=\mathrm{Tr}(\psi B^2(\psi)).
```

Here pure states denote projectors. An arbitrary known state X can be tested against T by sending X through B and measuring $`\psi`$. The adjoint channel itself is never used. This is a one-call tester with its input chosen from the past transcript, as in [Coherent Block Process Tomography](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography).

Uniformly over channels, in probability in the stated limits,

```math
R=r+o(1),\qquad \mathrm{Tr}T=1+o(1),\qquad
\|T\|_\infty\le \lambda_1(\rho)+o(1).
```

For the first claim the Haar second moment gives $`\mathbb E R=(Dr+1)/(D+1)`$ because the normalized Bell return is unchanged by the reference identity channel. The function on the unit sphere is 4-Lipschitz by trace contraction and the pure-state distance bound, so sphere concentration gives variance $`O(1/D)`$. For the trace, apply the same second moment to $`B(I)`$. Its squared Hilbert–Schmidt norm is $`\mathrm{Tr}(B(I)^2)\le hd^2`$, giving variance at most $`1/h`$.

For clarity, let the Kraus operators of B be $`L_i`$. The nonzero spectra of the two forms are those of the Gram matrices of $`L_i|\psi\rangle`$ and $`L_i^\dagger|\psi\rangle`$. Their means are transposes. By the Haar second moment their expected squared Frobenius deviations are bounded respectively by

```math
\frac{\sum_{ij}\|L_i^\dagger L_j\|_F^2}{D(D+1)}
=\frac{\mathrm{Tr}(B(I)^2)}{D(D+1)},
\qquad
\frac{\sum_{ij}\|L_i L_j^\dagger\|_F^2}{D(D+1)}
=\frac{1}{D+1}.
```

This proves the eigenvalue comparison even for nonunital channels. Below condition on $`\rho,T`$ with $`\mathrm{Tr}T\le2`$.

## Implement a biased random choice of columns

For q equal to one or two, let G denote a D by q matrix of independent standard complex Gaussian entries of mean square one. Fix k unit vectors $`u_j`$ in q dimensions. The desired distribution has density relative to the Gaussian law proportional to

```math
W(G)=\prod_{j=1}^k u_j^\dagger G^\dagger \rho G u_j .
```

For fixed k this can be sampled up to vanishing total variation with $`o(d)`$ one-call experiments, without knowing the state. Draw D independent matrices $`G_i`$. For setting j use the effects

```math
\frac{G_i u_j u_j^\dagger G_i^\dagger}{100D},\qquad 1\le i\le D,
```

and the remaining effect. If invalid, abort with a default estimate. This exceptional probability vanishes. For any fixed unit vector the unscaled sum evaluated on it is a sum of D independent mean-one exponentials. Its probability to exceed $`50D`$ is at most $`2^D e^{-25D}`$ by the exponential moment at one half. A quarter-net with at most $`9^{2D}`$ elements bounds the operator norm by twice the net maximum. Union bound over k settings.

Use an independent Poisson number of copies of $`\rho`$ of mean $`m=D^{1-1/(2k)}`$ in each setting, capping at $`\lceil 2m\rceil`$ with default output on overflow. Keep the first label i seen in **every** setting, or default if none. For the analysis draw independent Poisson counts of means $`a z_{ij}`$ with $`a=m/(100D)`$ and $`z_{ij}=u_j^\dagger G_i^\dagger \rho G_i u_j`$. On valid matrices these are exactly the nonremainder counts by Poisson splitting before capping. Invalidity and overflow cost vanishing probability.

In this independent model each label qualifies with conditional probability $`\prod_j(1-e^{-az_{ij}})`$. Dividing by $`a^k`$ gives W up to $`O_k(a)`$ in mean absolute error, by $`0\le x-1+e^{-x}\le x^2/2`$ and uniform moment bounds $`\mathbb E z_{ij}^s\le s!`$ from convexity. Also $`\mathbb E W\ge e^{-k}`$ by Jensen for the log and $`\mathbb E\log Z\ge-1`$ for a mean-one exponential Z. Thus the expected number of qualifying labels diverges like a positive constant times $`D^{1/2}`$ at fixed k. Independence shows the first qualifying matrix has the desired tilted law up to $`o(1)`$, uniformly over states.

### Estimate the two leading eigenvalues

The same experiment for one column and j settings estimates $`\mathbb E (G^\dagger\rho G)^j`$ by dividing the number of qualifying labels by $`Da^j`$, using j in place of k. The independent count variance and bias just proved give consistency for each fixed j. Use all orders through k. The generating function of these moments divided by factorials is $`\prod_i(1-t\lambda_i)^{-1}`$ for descending eigenvalues $`\lambda_i`$ of $`\rho`$. Taking its formal logarithm recovers the power sums through k.

Consequently the two largest eigenvalues can be estimated to $`o(1)`$ in the iterated limits. Indeed, the jth root of the jth power sum lies between $`\lambda_1`$ and $`\lambda_1^{1-1/j}`$. After determining the first eigenvalue arbitrarily accurately, subtract its powers at fixed orders and use the same argument for the second. Equivalently fit any descending nonnegative list of sum at most one minimizing the maximum error for powers 2 through k. Compactness in coordinatewise convergence and the uniform tail bound $`\sum_{i\gt m}\lambda_i^j\le(m+1)^{1-j}`$ show that every subsequential limit matches all powers of order at least two, hence both leading coordinates. One may fit lists of length D. No rates uniform in k are assumed.

## What a successful label measures

Put $`X=G/\sqrt{k}`$ for the selected matrix. Prepare $`GG^\dagger/\mathrm{Tr}(GG^\dagger)`$ and test against T on $`\lceil D/\sqrt{k}\rceil`$ fresh calls. Multiply the empirical frequency by $`\mathrm{Tr}(GG^\dagger)/k`$. This estimates

```math
S_q=\mathrm{Tr}(X^\dagger T X).
```

For fixed k the selected squared norm divided by D tends to q, by Gaussian concentration and the bounded second moment of the normalized tilt. The conditional variance is at most $`S_q\mathrm{Tr}(GG^\dagger)/(k\lceil D/\sqrt k\rceil)`$. The next argument bounds $`S_q`$ in probability in the regimes used, so the added error vanishes.

For q one take the single direction in every setting. For q two choose deterministic directions with empirical distribution tending to Haar measure on the complex unit sphere. Only use q when $`\lambda_q`$ is bounded below. The following description holds along converging subsequences. At degeneracies any maximizing direction may occur.

- For one column $`S_1`$ approaches a diagonal entry of T on a top eigenvector of $`\rho`$.
- For two columns $`S_2`$ approaches $`y t_1+(1-y)t_2`$ on some ordered orthonormal pair of leading eigenvectors, with $`t_i`$ their diagonal entries of T. Here y is the unique maximizer on $`[1/2,1]`$ of

```math
F(y)=\int_0^1 \log\left(\lambda_1 y s+\lambda_2(1-y)(1-s)\right)\,ds.
```

In these statements eigenvectors and entries refer to limiting forms, so an arbitrarily small eigenvalue gap never requires estimating an individual eigenvector. If the leading eigenvalue is simple the first entry agrees in both experiments. If the leading two coincide, $`y=1/2`$ and their sum suffices. For positive second eigenvalue, $`y\lt1`$ because the left derivative at one is negative infinite. Strict concavity and continuity of the integral give continuity of the maximizer, so the gap from one is uniform on compact ranges with $`\lambda_2`$ bounded away from zero.

### Proof of the tilted limit

Here are details that control the growing ambient dimension. In common coordinates in a separable Hilbert space take a subsequence on which both forms converge in operator norm. Such coordinates exist by putting the first m eigenvectors of each in the first 2m coordinates simultaneously for every m, using successive orthogonalization. Extract converging finite coordinates by diagonal selection. The trace bounds control the operator norm omitted by the finite-rank spectral truncations. Zero padding is harmless.

For fixed finite coordinates the Gaussian density of X has exponential rate $`-\|X\|_F^2`$ at speed k. Multiplication by $`W/k^k`$ adds the average log of $`u_j^\dagger X^\dagger\rho X u_j`$. Thus the tilted forms concentrate at the quadratic forms of maximizers of

```math
\int \log(u^\dagger X^\dagger\rho X u)\,d\mu(u)-\|X\|_F^2,
```

with the limiting forms and direction law. To justify this finite-coordinate argument uniformly:

1. The second moment of $`W/k^k`$ is at most $`(2k)!/k^{2k}\le4^k`$ by Hölder and the exponential moment formula for powers. Its mean is at least $`e^{-Ck}`$ when $`\lambda_q`$ is bounded below. Restrict the leading q rows of X to a small fixed ball about the identity, costing at most exponential loss. Every factor after division by k is then bounded below.
2. Let P retain the first 2m coordinates. For either form A the tail $`(I-P)A(I-P)`$ has norm at most $`2/(m+1)`$ and trace at most two. The exponential moment of $`\mathrm{Tr}(X^\dagger(I-P)A(I-P)X)`$ at parameter $`k(m+1)/4`$ is at most $`e^{q(m+1)}`$, by the product formula and $`-\ln(1-t)\le2t`$ up to one half. Hence any fixed positive tail threshold has arbitrarily large exponential decay rate as m increases. The same argument for the full form gives arbitrarily large decay rate at a sufficiently large fixed threshold. Cauchy–Schwarz transfers these bounds to the tilted law. Cross terms are bounded by the geometric mean of the two quadratic masses. Thus both q by q forms are approximated by finite coordinates to any fixed tolerance outside events of arbitrarily small exponential order.
3. On a fixed coordinate block restrict to a large Frobenius ball, using the Gaussian tail and step 1. For an upper bound replace the log by its continuous truncation from below at $`-M`$. The empirical integrals then converge uniformly on that ball by compactness and the tail approximation can be made arbitrarily accurate. Integrating the finite-dimensional Gaussian density bounds the exponential rate by the supremum of the truncated objective on the closed constraint, enlarged by that tolerance. Sending the tolerance to zero and M to infinity gives the stated upper bound. Indeed bounded candidate matrices have weakly convergent subsequences, both limiting forms are compact, the quadratic forms converge along these subsequences and the squared norm is lower semicontinuous. A fixed log truncation bounds every higher truncation from above. For the matching lower bound use a small ball about a finite-coordinate optimizer or approximation with strictly positive compressed form. The other coordinates have vanishing quadratic mass in probability by the trace bound and independence. The log is continuous on this ball. This gives the optimizer rate and excludes any closed set of quadratic forms separated from the maximizers.

It remains to maximize. Scaling fixes squared Frobenius norm one. Write the squared singular values of X as y and $`1-y`$ for two columns. For a fixed left singular subspace the eigenvalues of the compression of $`\rho`$ to that plane are bounded by $`\lambda_1,\lambda_2`$ by the variational principle. Increasing either in its eigenbasis increases the integral for full rank, so the leading plane is optimal. For fixed compressed eigenvalues and y, the determinant of $`X^\dagger\rho X`$ is fixed and aligning the larger eigenvalues maximizes its trace. At fixed positive determinant the Haar log integral increases with trace. Indeed pairing s with $`1-s`$ in the integral for eigenvalues A and B gives the log of $`AB+(A-B)^2s(1-s)`$ up to the averaging factor. This proves the alignment rule, including ties. The rank-one boundary uses the top direction and is excluded for q two by the derivative of F. For q one the top direction is immediate. This proves the two descriptions.

## Assemble the estimate

Use the fitted eigenvalues for all choices and arithmetic below.

- If $`\lambda_1\lt0.18`$, set the captured contribution c to zero.
- Otherwise if $`\lambda_2\lt0.15`$, take $`c=\lambda_1 S_1`$.
- In the remaining case take

```math
c=\lambda_1 S_1+
\frac{\lambda_2}{1-y}(S_2-y S_1).
```

Return $`c+0.09`$ clipped to the unit interval. In the last formula the coefficient of $`S_1`$ vanishes at a top tie. Thus c captures a valid leading two-direction contribution in every subsequential limit. This remains true at a tie with the third eigenvalue because any maximizing plane suffices.

Operator norm convergence suffices to pass the product trace to the limit. Bound each difference term by the operator norm error in one factor times the trace bound for the other. The uncaptured contribution is nonnegative in the limit. In the first two cases it is bounded respectively by $`0.18`$ and $`0.15`$ using $`\mathrm{Tr}T=1+o(1)`$. In the third case it is at most

```math
\lambda_1(1-\lambda_1-\lambda_2)
\le (1-0.15)^2/4=0.180625
```

in the limit by the operator norm comparison. The same closed bounds apply at switching thresholds. Hence the limiting error is at most 0.090625, strictly below 0.1. All concentration statements hold uniformly in the sequential limit, since a violating sequence would have the convergent subsequences just analyzed.

For each fixed k all selection and eigenvalue batches use $`o(d)`$ calls with deterministic caps. The two return tests together cost at most $`2\lceil dh/\sqrt{k}\rceil`$. For any positive target fraction of d first choose k sufficiently large to put the error probability below one third for all sufficiently large d and make that fraction arbitrarily small. This proves the little-o bound. Every overflow, invalid effect family or missing label produces an ordinary answer. No selected event is supplied for free.

On the balanced hidden-unitary promises the output is pure, so the one-column experiment alone already suffices to distinguish the two returns. The shared unknown frame does not give an adaptive linear lower bound. The full channel argument needs both the second direction and the control of nonunital effects.

[Companion analysis in Coherent-Block-Process-Tomography](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography/blob/main/science/return-estimation.md). Construct a measurement using two Gaussian columns. Compare its repeated outcomes with ordinary Choi collisions.

[Reproduce the finite checks](../verification/check_return_estimation.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
