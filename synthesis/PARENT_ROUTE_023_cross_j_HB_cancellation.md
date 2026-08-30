# Parent Route 023 — exact cross-j cancellation inside the Heath--Brown decomposition

Date: 2026-08-29

Status: **[exact algebraic refinement / limitation of Route022]**. Route022 remains a valid obstruction for proofs that estimate each Heath--Brown `j`-subsum separately. It is not an obstruction to a proof that retains the binomial cancellation between different `j`-layers. In fact, that cancellation can be written explicitly: the balanced all-`n` composite blocks used as Route022 witnesses cancel pointwise across `j` once the relevant small Möbius factors are absent.

This does not prove any new prime-distribution estimate; after the cancellation is performed exactly, the surviving all-`m=1` sector is essentially the original prime indicator on sufficiently rough integers. Thus the algebra identifies a concrete loophole but also shows why exploiting it analytically risks becoming circular.

## 1. Correct sign convention

The standard Heath--Brown identity uses the binomial sign `(-1)^(j-1)` (Lichtman's recovered TeX displays `(-1)^j`; at `k=1` that display has the opposite global sign, immaterial for the zero-cancellation below but not for the prime normalization). We use the standard normalization

\[
\Lambda(n)=\sum_{j=1}^k(-1)^{j-1}\binom{k}{j}
\sum_{n=n_1\cdots n_jm_1\cdots m_j\atop m_i\le 2x^{1/k}}
\mu(m_1)\cdots\mu(m_j)\log n_1.
\]

## 2. The pure `m_i=1` sector

Define
\[
A_j(n):=\sum_{n_1\cdots n_j=n}\log n_1.
\]
By symmetry over the `j` coordinates,
\[
\boxed{A_j(n)=\frac{\tau_j(n)}{j}\log n,}
\tag{1}
\]
where `tau_j(n)` is the ordered `j`-fold divisor function.

Hence the contribution with every `m_i=1` is
\[
P_k(n)=\log n\sum_{j=1}^k(-1)^{j-1}\binom{k}{j}\frac{\tau_j(n)}j.
\tag{2}
\]

If `n` is squarefree with exactly `r` prime factors then every prime factor can be assigned independently to one of the `j` coordinates, so `tau_j(n)=j^r`. Therefore
\[
P_k(n)=\log n\sum_{j=1}^k(-1)^{j-1}\binom{k}{j}j^{r-1}.
\tag{3}
\]
The finite-difference identity gives
\[
\boxed{
P_k(n)=
\begin{cases}
\log n,&r=1,\\
0,&2\le r\le k.
\end{cases}}
\tag{4}
\]
The dependency-free check `outputs/PARENT/route023_cross_j_probe.py` verifies (3)--(4), and also the first nonzero higher-degree value at `r=k+1`.

More generally `tau_j(n)/j` is a polynomial in `j` of degree `Omega(n)-1` for `n>1`, but the missing `j=0` term matters. If `n` has at least two distinct prime factors then `tau_j(n)/j` still vanishes at `j=0`, so the same finite-difference annihilation holds whenever `Omega(n)<=k`. **Prime powers are different:** for `n=p^e`, `(tau_j(p^e)/j) log n` has value `log p` at `j=0`, and the pure sector equals `Lambda(p^e)=log p`, as it must. Thus the previous sentence claiming annihilation of all prime powers was false; proper prime powers survive but are power-negligible at the Goldbach scale.

## 3. Consequence for the Route022 `j=5` witness

Take `k>=6` and a squarefree integer
\[
n=p_1\cdots p_5\asymp x,
\qquad p_i\asymp x^{1/5}.
\]
For sufficiently large `x`, each `p_i>2x^{1/k}`. Thus every allowed Möbius variable `m_i|n` in the Heath--Brown identity must equal `1`. The full identity on this `n` is therefore exactly the pure sector (2). Since `r=5<=k`, (4) gives
\[
\boxed{P_k(n)=0.}
\]
So the `j=5`, `n_i~x^(1/5)`, `m_i=1` bad block from Route022 is not a genuine obstruction once different `j`-layers are retained: its composite contribution is canceled pointwise by the other pure-`m=1` layers.

This is stronger than merely saying that cross-`j` cancellation is logically possible; one explicit Route022 witness is known to cancel exactly for every `k>=6`.

## 4. Why this is not yet a breakthrough

For a prime `n=p~x`, the same cutoff forces all `m_i=1`, but (4) with `r=1` gives `P_k(p)=log p`. Thus the pure sector on sufficiently `2x^(1/k)`-rough integers is precisely the prime contribution (proper prime powers aside, which are negligible at the Goldbach scale).

Consequently, performing the cancellation *completely* simply reconstructs the original prime indicator. The hard large-residue AP problem has not disappeared; the analytic difficulty has been moved from individually bad composite factorization blocks back into the sparse prime-supported remainder.

A successful use of (4) would need an intermediate regrouping: cancel enough neighboring `j`-layers to eliminate the bad medium-factor composite blocks while preserving a representation of the prime remainder in Type-I/II regions compatible with the semiprime modulus geometry. No such regrouping has yet been proved.

## 5. Updated interpretation of Route022

Route022's statement should be read as:

> Every standard *separate-subsum* Heath--Brown proof has an explicit dyadic component whose direct semiprime insertion lies in the bad-`nu` window.

It must **not** be upgraded to:

> Every use of a higher-order Heath--Brown identity necessarily contains an analytically independent bad component.

The latter is false: equation (4) exhibits exact cross-layer cancellation of the canonical `k>=6` witness.

## 6. Next target

The concrete next question is whether one can find a partial binomial regrouping of Heath--Brown/Vaughan terms for which:

1. all components with convolution exponent in Route022's bad interval `[25/224,23/96]` cancel algebraically or are absorbed into easy Type-I terms;
2. the remaining coefficient sequences stay divisor-bounded, rough-supported, and Siegel--Walfisz;
3. the surviving semiprime modulus factors fit Lichtman's underlying `MainProp` slot geometry;
4. the regrouping does not simply reconstitute `Lambda` itself.

That is a much sharper formulation of the cross-`j` loophole than the previous generic statement.

## 7. Classification

- formula (1): exact by coordinate symmetry;
- finite-difference cancellation (4): exact;
- Route022 `k>=6`, five-rough-factor all-`n` witness survives cross-`j` summation: **false**;
- Route022 separate-subsum obstruction: **still valid**;
- cross-`j` cancellation alone proves semiprime-modulus distribution: **false / circular if carried to completion**;
- a useful partial regrouping avoiding the bad-`nu` range: **open**;
- Goldbach conjecture: **open**.
