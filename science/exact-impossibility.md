# No finite one-layer strategy can recognize both classes exactly

Under the [fixed unknown frame model](model.md), two forward calls on the same register give exact recognition. Here we prove the complementary zero-error statement: **for every finite number of one-layer parallel calls, worst-case perfect discrimination is impossible**, even with arbitrary entangled input states and an arbitrary joint measurement. This statement alone is about exact zero error; it does not quantify the cost of constant error.

The proof uses two facts. Perfect discrimination of two pure outputs requires their inner product to be zero. Also, the set of relative products of members of our two conjugacy classes has nonempty interior in its fixed-determinant unitary manifold. The second fact allows analytic continuation to a scalar relative product, which contradicts the first.

## Step 1: a relative product obstruction

Let $`k\geq1`$ be finite, and write $`\rho`$ for the reduced state of an arbitrary pure probe on the $`k`$ input registers. For a mixed input, give the tester a purification; a perfect strategy on the original probe remains perfect on this enlarged one. With two possible oracle representatives $`U_0,U_1`$, the pure output overlap is

```math
f(U_0^\dagger U_1)=\operatorname{tr}\big[\rho(U_0^\dagger U_1)^{\otimes k}\big].
```

Exact discrimination by one fixed measurement would require this to vanish for **all** class-0/class-1 pairs, since that measurement must accept each class-0 output and reject each class-1 output with certainty. Write $`\mathcal C_b=\{VD_bV^\dagger:V\in U(d)\}`$ for the two conjugacy classes of representatives. We would thus have

```math
f(W)=0\quad\text{for every }W\in\mathcal C_0^\dagger\mathcal C_1.
```

The products all have the same determinant $`\Delta=\det(D_0^\dagger D_1)`$. The connected smooth manifold

```math
\mathcal M_\Delta=\{W\in U(d):\det W=\Delta\}
```

is a translate of $`SU(d)`$. The function $`f`$ is a polynomial in matrix entries, restricted to this real-analytic manifold. If the product set contains a nonempty relatively open subset, analytic continuation on the connected manifold forces $`f`$ to vanish everywhere on it. In particular, evaluating at any scalar $`W=zI_d`$ with $`z^d=\Delta`$ gives

```math
f(zI_d)=z^k\operatorname{tr}\rho=z^k\neq0,
```

which is impossible. We next establish the required interior, without treating the scalar unitary as an actual relative product or oracle instance.

## Step 2: a pair with no common proper reducing subspace

Fix $`B\in\mathcal C_1`$ with four eigenspaces $`B_1,\ldots,B_4`$, each of dimension $`b=d/4`$. Represent an element $`A\in\mathcal C_0^\dagger=\mathcal C_0`$ as $`A=I-2P`$, with $`P`$ an orthogonal projection of rank $`r=d/2`$.

A common proper nonzero reducing subspace $`K`$ for $`P`$ and $`B`$ has dimensions $`k_i=\dim(K\cap B_i)`$ with

```math
K=\bigoplus_{i=1}^4(K\cap B_i),\qquad
s=\dim K=\sum_{i=1}^4 k_i,\quad 0<s<d.
```

Because $`P`$ leaves $`K`$ and $`K^\perp`$ invariant, its image splits into an $`l`$-dimensional subspace of $`K`$ and an $`(r-l)`$-dimensional subspace of $`K^\perp`$, for an integer $`l`$ with these dimensions feasible.

For fixed $`(k_i,l)`$, the choices of $`K`$ are parameterized by a product of four complex Grassmannians, of total complex dimension $`\sum_i k_i(b-k_i)`$. For any such $`K`$, the projections $`P`$ preserving it with the indicated ranks are parameterized by two Grassmannians, of total complex dimension $`l(s-l)+(r-l)(d-s-r+l)`$. Hence the real dimension of the incidence parameter space for these choices is twice the sum of these quantities. The full rank-$`r`$ Grassmannian of possible images of $`P`$ has real dimension $`2r(d-r)`$.

The deficit after dividing these real dimensions by two is

```math
\begin{aligned}
& r(d-r)-\sum_i k_i(b-k_i)
     -l(s-l)-(r-l)(d-s-r+l)\\
&\qquad =\frac{ds}{4}-\frac{s^2}{2}+\sum_i k_i^2+2(l-s/2)^2\\
&\qquad \geq \frac{s(d-s)}4>0,
\end{aligned}
```

where the inequality uses $`\sum_i k_i^2\geq s^2/4`$. These incidence spaces are smooth Grassmannian bundles; their smooth images in the full projection Grassmannian have measure zero because their real dimensions are strictly smaller. There are only finitely many possible integer dimension choices. The union of all exceptional projection sets therefore has measure zero. In particular, a projection $`P`$ exists with no proper common reducing subspace with $`B`$.

For this choice, the common commutant of $`A,B`$ consists only of scalars. In detail, the matrices commuting with both unitaries form a star-closed algebra. If it contained a nonscalar matrix, one of its Hermitian real or imaginary parts would be nonscalar; a proper spectral subspace of that part would be a common reducing subspace. This contradicts the preceding construction.

## Step 3: the product map has full tangent rank

Consider the smooth product map from the two conjugacy classes to the fixed-determinant coset,

```math
m:\mathcal C_0^\dagger\times\mathcal C_1\longrightarrow\mathcal M_\Delta,
\qquad m(A,B)=AB.
```

Identify tangent vectors to $`U(d)`$ with skew-Hermitian matrices by right multiplication by the inverse of the base point. If $`\mathfrak c_A`$ is the Lie algebra of skew-Hermitian matrices commuting with $`A`$, then the right-translated tangent image of its conjugacy class is

```math
T_A(\mathcal C_0^\dagger)A^\dagger
 =\{X-AXA^\dagger:X\in\mathfrak u(d)\}
 =\mathfrak c_A^\perp.
```

Orthogonality is with respect to the real Hilbert-Schmidt inner product. This follows because the orthogonal complement of the image of $`I-\operatorname{Ad}_A`$ is the fixed subspace of $`\operatorname{Ad}_A^{-1}`$, which is precisely $`\mathfrak c_A`$. The same description holds for $`B`$.

Right-translating the image of the product differential to the identity gives

```math
\operatorname{im}(dm)_{(A,B)}(AB)^\dagger
=\mathfrak c_A^\perp+\operatorname{Ad}_A(\mathfrak c_B^\perp).
```

Its orthogonal complement in $`\mathfrak u(d)`$ is $`\mathfrak c_A\cap\operatorname{Ad}_A\mathfrak c_B`$. Since $`\operatorname{Ad}_A`$ fixes $`\mathfrak c_A`$ pointwise, this equals $`\mathfrak c_A\cap\mathfrak c_B`$. By Step 2, the latter is the one-dimensional space of scalar skew-Hermitian matrices. Thus the image is the full traceless skew-Hermitian Lie algebra $`\mathfrak{su}(d)`$, exactly the right-translated tangent space of $`\mathcal M_\Delta`$.

The product map is therefore a submersion at this pair. By the submersion theorem, the image $`\mathcal C_0^\dagger\mathcal C_1`$ contains a nonempty relatively open set in $`\mathcal M_\Delta`$. Step 1 supplies the contradiction for any finite $`k`$.

## Scope

The use of independent class members in the overlap argument is essential: the problem has one fixed but unknown frame on each instance, and a single measurement must work over both entire conjugacy classes. The theorem does not claim that two *specified individual* unitary channels lack a finite exact parallel discriminator. Nor does it preclude parallel strategies whose probability of error tends to zero with many calls. The conclusion is strictly stronger than failure of exact recognition at just two parallel queries, but it remains a statement about the stated one-layer access model and exact all-trial output.
