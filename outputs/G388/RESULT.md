# G388 RESULT — blind hostile confirmation of nonprimitive direct-FS descent

Date: 2026-08-30
Durable child: `goldbach-g388-260830`

## Verdict

**Positive hostile duplicate / descent-transfer lemma. Goldbach remains OPEN.**

G388 independently re-derived the nonprimitive phase descent before reading G383. The exact Fouvry–Shparlinski Lemmas 2.3–2.4 give, at descended modulus scale
\[
q'\asymp N^{1/2-\lambda},\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\]
the two direct signed-residual windows
\[
\boxed{3\beta-\frac32-5\lambda<\tau<2+4\lambda-3\beta}
\]
and
\[
\boxed{4\beta-2-4\lambda<\tau<\frac32+5\lambda-2\beta},
\]
interpreted as a **union** of two valid FS orientations, together with the independent literal source constraints
\[
\boxed{\beta-\frac12+\lambda<\tau<\frac12-\lambda}
\]
for clean fixed-margin use.

Let `D=(K,q)` be the exact phase gcd, `q=Dq'`, and `K=DK'`. Then
\[
(K',q')=1,
\qquad
 e_q(K\overline{pr})=e_{q'}(K'\overline{pr}).
\]
The exact descent introduces **no positive power of `D`** through phase reduction, conversion of the q-family, material-frequency multiplicity, or Poisson normalization. For fixed material frequency, admissible exact gcd values are divisors of the numerator and therefore only `N^{o(1)}` many. The original Poisson prefactor and original material-frequency count continue to cancel because descent is performed after Poisson; one must not re-Poisson at modulus `q'`.

This independently confirms the central G383 conclusion. G383’s stronger all-gcd summation makes the transfer especially transparent: the good descent sectors retain `d^{-5/4}` or `d^{-1}` gains, while the large-gcd sector is bounded by
\[
\boxed{T_{\rm bad}\ll M\max(P,R)N^{o(1)}}.
\]
Both Route153 direct-FS windows lie strictly inside the power-saving region of this trivial large-gcd bound. Hence arbitrary exact numerator gcd descent does not shrink the certified Route153 exponent windows once the component is legitimately in the FS Lemma-2.4 class.

## Exact benchmark `(beta,tau)=(10/19,1/4)`

Here
\[
R=N^{21/76}.
\]
The direct Lemma-2.4 source-length restriction reaches
\[
\boxed{0\le\lambda<17/76}
\]
(up to fixed theorem margins). Independently checked neighboring mechanisms give:

- descended Baker: `5/209<lambda<=1/4`;
- Route143 / FS Theorem 3.3: `1/4<=lambda<=1/3`;
- too-giant/trivial branch: `lambda>1/3`.

These intervals overlap and cover the full exact descent line `0<=lambda<=1/2`.

In fact an even simpler observation is enough for the large-gcd side: after exact descent, absolute counting of the descended modulus/primes/residual family costs
\[
Q'PR=N^{1/2-\lambda+\beta+o(1)},
\]
which is power-saving as soon as
\[
\lambda>\beta-\frac12.
\]
At the benchmark this is merely
\[
\boxed{\lambda>1/38},
\]
so it already overlaps heavily with the direct-FS range. Thus the benchmark has no nonprimitive `lambda` gap.

## Primary theorem interfaces checked

Primary Fouvry–Shparlinski 2011 Lemma 2.4 was re-opened directly. Its outer sum is
\[
\sum_{\ell\le L,(\ell,q)=1}
\left|\sum_{m\le M_\ell,(m,q)=1}\beta_m e_q(a\overline{\ell m})\right|,
\]
so the outer peeled-prime subset may be enlarged after the signed residual sum is formed, while `kappa(r)` remains in the arbitrary inner coefficient slot. The hard condition `L,M<=q` is literal and was kept.

Primary Baker 2012 Theorem 2 and Fouvry–Shparlinski Theorem 3.3 were independently checked for their stated prime-length ranges before using the benchmark continuation.

Primary PDF provenance recorded in TRACE:
- Fouvry–Shparlinski 2011 cached PDF SHA-256: `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.
- Baker 2012 cached PDF SHA-256 is recorded in `TRACE.md` from direct local hashing.

## Blind duplicate comparison

The provisional derivation, exponent windows, source-length strip, no-extra-`D` ledger, and benchmark analysis were written to `TRACE.md` before G383 was available. After the blindness fence was satisfied, G383 was read. It independently agrees that:

1. exact nonprimitive phase descent is algebraically legal;
2. the divisor/gcd family costs no polynomial loss;
3. large gcd layers are trivially power-saving throughout the direct-FS windows;
4. fixed adversarial `N` requires no averaging;
5. Route153’s direct-FS exponent region is unchanged by nonprimitive descent.

G388 therefore supplies an independent hostile confirmation rather than importing the result.

## Scope

Established:
- exact nonprimitive phase identity: **proved lemma**;
- lambda-shifted direct-FS windows: **independently derived from primary FS Lemmas 2.3–2.4**;
- no positive `D` restoration loss: **proved ledger**;
- full benchmark gcd line `(10/19,1/4)`: **closed for this tagged component**;
- unchanged Route153 exponent region under exact numerator gcd descent: **hostile-confirmed transfer lemma**.

Not established:
- whole `kappa` anatomy deletion;
- squarepart / repeated-prime / `u=1` layers;
- selector-to-anatomy recombination;
- complete H5 deletion;
- Goldbach.

`outputs/G388/descent_check.py` verifies the exact rational thresholds and finite phase-descent identities.

**Goldbach remains OPEN.**
