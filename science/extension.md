# Estimating a two-step return without a spectral promise

A Bell pair starts in a known state. Send one half through the same device twice. What is the probability that the original pair passes its Bell test? One layer can estimate that number even for a noisy channel, provided the receiver measures the **size** of a sum of pair contractions.

## Task and answer

The unknown map $`\mathcal E`$ is trace preserving and completely positive on dimension $`d`$. Every call uses the same map with fresh environment. Set

```math
|\phi\rangle=d^{-1/2}\sum_a |a,a\rangle,\quad
\Phi=|\phi\rangle\langle\phi|,\quad
r=\mathrm{Tr}\left[\Phi\,(\mathcal E^2\otimes\mathrm{id})(\Phi)\right].
```

For fixed $`0\lt\epsilon\lt1/8`$ and confidence at least two thirds, the worst-case call complexity of estimating $`r`$ to additive error $`\epsilon`$ is **linear in d** in one layer and bounded independently of d in two layers. Inputs, references and the final joint measurement can be arbitrary. Only ordinary forward calls count. The result concerns query cost, with no efficiency assumption on known gates.

In two layers use the defining experiment on independent pairs. Its Bernoulli mean is $`r`$. The sample mean has variance at most $`1/(4m)`$ on $`m`$ pairs, for $`2m`$ calls.

## A single observable for every channel

In one layer use $`k\ge2`$ separate Bell inputs. Each retained copy on output and reference is the normalized Choi state $`\rho=(\mathcal E\otimes\mathrm{id})(\Phi)`$. Write $`D=d^2`$ for the dimension of a copy. On two copies put

```math
|s\rangle=\frac1d\sum_{a,b}|a,b\rangle|b,a\rangle,
\qquad A=D|s\rangle\langle s|.
```

For Kraus matrices $`K_\alpha`$, the Choi state is the sum of outer products of row-vectorized matrices $`K_\alpha/\sqrt d`$. The amplitude of the crossed vector against two such matrices is $`\mathrm{Tr}(K_\alpha K_\beta)/d^2`$. Consequently

```math
\mathrm{Tr}(A\rho^{\otimes2})
 =\frac1{d^2}\sum_{\alpha,\beta}|\mathrm{Tr}(K_\alpha K_\beta)|^2=r,
```

where the second equality follows from the Kraus family of the composite channel. This identity permits nonunital maps.

Use $`M=\binom{k}{2}`$ and measure the spectral decomposition of

```math
Z=\frac1M\sum_{i\lt j}A_{ij}.
```

Report the observed eigenvalue clipped to the unit interval. Clipping can only reduce absolute error. The raw outcome has expectation $`r`$. The pair terms need not commute, so independently measuring each listed pair on the same copies would be unjustified.

## Why the variance stays small

A single edge has second moment $`Dr\le D`$. Disjoint edges factor. For an overlapping ordered pair, trace out the two unshared copies first. Each contraction induces the same operator $`B=S\rho^T S`$ on the shared copy, where $`S`$ interchanges output and reference. Indeed the rank-one kernel expands into $`\sum_{u,v}|u\rangle\langle v|\otimes S|u\rangle\langle v|S`$ after the factor $`D`$ is included. The mixed term is therefore $`\mathrm{Tr}(\rho B^2)\le1`$, since $`B`$ is a density operator. Each edge meets $`2(k-2)`$ others. Thus

```math
\mathrm{Var}(Z)\le\frac{D+2(k-2)}{M}
\le\frac{4d^2}{k^2}+\frac4k.
```

Chebyshev's inequality gives the advertised confidence for $`k=\lceil 24(\epsilon^{-2}+d/\epsilon)\rceil`$. This upper bound at varying precision is sufficient here. No matching precision dependence is claimed.

## Why arbitrary entangled probes still need linear width

For powers of two at least four, the [parallel lower bound](parallel-lower.md) applies to two unitary families with return probabilities one and zero. Thresholding the estimate separates them.

For other $`d\ge4`$, let $`h`$ be the largest power of two at most $`d`$. Split the input into the hard h-dimensional subspace and its complement by a projective measurement. Apply the unknown unitary to the first block and replace the second with a fixed pure state inside the complement. Discard the measurement outcome after preparing the output. A hard oracle call on a dummy input in the replacement branch implements this noisy channel for exactly one call even on entangled inputs. This simulation preserves the parallel layer. All Kraus products between blocks vanish. On the complement the replacement channel is idempotent and contributes a sum of squared Kraus traces of one. The gap between returns is $`h^2/d^2`$, strictly larger than one quarter. The estimator would separate the two hard hypotheses with the requested confidence, requiring more than $`h/4`$ simultaneous calls.

## Relation to recurrence tests

The [balanced-unitary construction](parallel-construction.md) introduced the crossed vector and measured support. Here a support bit cannot in general recover the return. The mixed-state contraction controls fluctuations of a quantitative measurement. For the precedent of squaring and Bell readout, see [Bavaresco, Murao and Quintino](https://arxiv.org/abs/2105.13369) and the [comparison of access models](../references/RELATED_WORK.md). Shared memory inside the device could invalidate both the independent Choi inputs and the assumed composition.

The [NumPy checks](../verification/check_extension.py) compare direct channel evolution with the full three-copy matrices. Run `python3 verification/check_extension.py` from the repository root.
