# Two forward layers on a fixed drive

Every forward protocol needs at least (d + 1)/3 calls for success 2/3, even with unrestricted depth. One parallel layer of d Bell probes reaches limiting success 3/4.

## Why a two-call return behaves differently for a continuous spectrum

The exact recurrence test compares two discrete spectra whose second powers have sharply different traces. For independent uniform phases and circular-unitary eigenvalues the second powers fluctuate under both laws. Sending half a Bell pair through the same drive twice gives a return probability equal to the squared trace of the squared drive divided by d². Its means are 1/d and 2/d², respectively. Replacing the second use by a fresh draw would change the experiment.

For a single parallel layer, consider a symmetrized probe and one fixed query port. Its total initial Bell weight against k possible reference partners is at most 1 + (k − 1)/d, because distinct partners sharing the port have contraction norm 1/d. This bounds the trace contribution even though there are k² port pairs overall. After one layer, however, the input to the next layer can depend coherently on the very same eigenbasis and phases. Treating it as a fresh symmetrized input would lose that correlation.

There is a stronger comparison that follows the amplitudes through both layers. Fix the labeled eigenbasis. Every ordinary forward call multiplies amplitudes by matrix entries linear in the eigenvalues. Even a direct two-step return contributes only nonnegative powers. For k calls the resulting polynomials have total degree at most k, including all intermediate wiring. A comparison of nonsymmetric Jack polynomial norms bounds the mean squared amplitude under circular-unitary statistics by at most (d + 1)/(d + 1 − k) times its independent-phase value for k ≤ d.

Applying the inequality to the decision reporting circular statistics gives success at most one half plus k divided by 2(d + 1). This argument allows arbitrary forward depth. The matching order uses independent Bell probes on the one fixed drive and reports independent phases on any return. Inverse periods would introduce negative powers and fall outside this proof.

## Proof and checks

The [full derivation in Floquet-Spectrum-Readout](https://github.com/GoGoKo699/Floquet-Spectrum-Readout/blob/6716d18277bbd4e322fdec27a79630e4961ab67e/science/two-layer-spectrum.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/tree/130d2c8dde89aaf50fb3a7c19fa2908c6f1d8e77/science) supplies the starting model here.

Run `python3 verification/check_two_layer_spectrum.py` from the repository root to [check the finite example](../verification/check_two_layer_spectrum.py). See the [guided application](../learning/milestones.md) and [overview](../README.md).
