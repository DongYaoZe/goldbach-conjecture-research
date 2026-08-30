# G389 TRACE — long-residual nonprimitive gap after direct FS descent

Status at provisional freeze: independent derivation before consulting G383/G388 RESULT/TRACE.

## 0. Task and independence fence

Task G389 assumes the direct Fouvry–Shparlinski Lemma-2.4 component is already valid whenever both physical variables fit below the descended primitive modulus `q'`, and asks specifically for the first nonprimitive transition

\[
R>q',\qquad P<q'.
\]

I first read the protocol, G389 task packet, Routes 125/139/143/149/151, and the primary Fouvry–Shparlinski 2011 Section 2 source. I have not used G383/G388 RESULT/TRACE in the derivation below. This section is frozen before any such comparison.

Use exponent notation
\[
q'\asymp Q'=N^\gamma,\quad \gamma=\frac12-\lambda,
\qquad P=N^\tau,
\qquad R=N^\rho,
\qquad \rho=\beta-\tau.
\]
The long-residual gap is
\[
\tau<\gamma<\rho.
\]
Equivalently in the descent exponent,
\[
\frac12-\rho<\lambda<\frac12-\tau.
\]
It exists only when `tau<beta/2`.

## 1. Primary source facts used

Primary text: Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314. Cached text SHA-256

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

The paper defines the double reciprocal quantity (the OCR text drops some vertical-bar glyphs; the primary formula and the independently checked source transcription show the inner absolute value)
\[
S(a,q,\beta,L,M,(M_\ell))
=\sum_{\ell\le L\atop (\ell,q)=1}
\left|
 \sum_{m\le M_\ell\atop(m,q)=1}
 \beta_m\,e_q(a\overline{\ell m})
\right|,
\]
with `(a,q)=1`, `1<=M_ell<=M`, arbitrary complex inner coefficients controlled by `||beta||_infty`.

Lemma 2.4 requires `L,M<=q`. Corollary 2.5 is pointwise in each individual modulus `q` and gives, in particular,

- if `q^(1/3)<=L,M<=q`,
\[
S\ll ||\beta||_\infty q^\varepsilon L^{15/16}M^{15/16};
\]
- if `L<=q^(1/3)` and `M<=q`,
\[
S\ll ||\beta||_\infty q^{1/4+\varepsilon}L^{1/2}M^{3/4}.
\]

This pointwise corollary is crucial below: unlike Corollary 2.6, it does not require one common coefficient sequence while averaging the modulus family.

## 2. Exact periodic block decomposition for a long residual

Under the assumed Route149 interface, after primitive descent the relevant reciprocal phase is of the form
\[
e_{q'}(a_{q'}\,\overline p\,\overline r),
\qquad (a_{q'},q')=1,
\]
with the signed residual coefficient `kappa(r)` retained in the inner variable. Smooth/tensor factors and a `p`-dependent upper cutoff are assumed already reduced to the same legal source class as in the short-residual attachment.

Fix one descended modulus `q'`. Partition the physical `r` interval into consecutive pieces whose endpoints are multiples of `q'`. On a block
\[
bq'<r\le (b+1)q'
\]
write
\[
r=bq'+m,\qquad 1\le m\le q'.
\]
Then exactly
\[
(r,q')=(m,q'),
\qquad \overline r\equiv \overline m\pmod{q'}.
\]
Hence the block sum has the same reciprocal phase as FS Lemma 2.4, with inner coefficient
\[
\beta^{(q',b)}_m
=\kappa(bq'+m)\times\hbox{(the already-separated smooth factors)}.
\]
On the squarefree residual support,
\[
|\kappa(n)|=2^{\omega(n)}\le n^{o(1)},
\]
and in general `|kappa(n)|<=tau(n)=n^{o(1)}` on the cube-free support. Thus
\[
||\beta^{(q',b)}||_\infty\le N^{o(1)}.
\]

The coefficient now depends on both the modulus and the block. Therefore it would be illegal to feed these blocks directly into FS Corollary 2.6, whose modulus-average proof uses a common coefficient sequence. But Corollary 2.5 is pointwise and accepts each `beta^(q',b)` separately. This is the correct theorem interface.

A dyadic interval `r~R` intersects only
\[
O(1+R/q')=O(R/q')
\]
period blocks because here `R>q'`. A block intersection that is not an initial residue interval is the difference of two initial cutoffs, which costs only an absolute factor and remains inside the allowed variable-cutoff form.

The signed residual is therefore kept intact until the pointwise FS theorem is applied. Only after obtaining the block theorem bound do we sum blocks and moduli absolutely.

The Route125 root Poisson normalization has prefactor `H^{-1}` and `H N^{o(1)}` material nonzero frequencies. For each fixed frequency and fixed descent-divisor dyadic layer the argument below applies pointwise; after the theorem bound, the frequency count cancels the prefactor, and the divisor/descent layers are divisor-supported and cost only `N^{o(1)}` under the same descent normalization assumed in the task. Thus no extra `H` or positive power of the phase gcd is missing from (G389.1)–(G389.4).

## 3. Long-r bound, regime P >= q'^(1/3)

Take `L=P` and one period as `M=q'`. If
\[
P\ge (q')^{1/3},
\]
Corollary 2.5(a) gives per block
\[
\ll N^{o(1)}P^{15/16}(q')^{15/16}.
\]
There are `O(R/q')` blocks for this modulus. The descended modulus family has `O(Q')` members (up to the already-assumed `N^{o(1)}` descent multiplicity). Thus
\[
\boxed{
\mathcal T_{\rm long,A}
\ll N^{o(1)}R P^{15/16}(Q')^{15/16}.
}
\tag{G389.1}
\]
Its total `N`-exponent is
\[
\boxed{
E_A
=\rho+\frac{15}{16}\tau+\frac{15}{16}\gamma
=\beta-\frac{\tau}{16}+\frac{15\gamma}{16}.
}
\tag{G389.2}
\]

## 4. Long-r bound, regime P <= q'^(1/3)

If
\[
P\le (q')^{1/3},
\]
Corollary 2.5(b), with `M=q'`, gives per block
\[
\ll N^{o(1)}(q')^{1/4}P^{1/2}(q')^{3/4}
=N^{o(1)}P^{1/2}q'.
\]
After `R/q'` blocks and `Q'` moduli,
\[
\boxed{
\mathcal T_{\rm long,B}
\ll N^{o(1)}R P^{1/2}Q'.
}
\tag{G389.3}
\]
with exponent
\[
\boxed{
E_B
=\rho+\frac12\tau+\gamma
=\beta-\frac{\tau}{2}+\gamma.
}
\tag{G389.4}
\]

## 5. Why the Route149 candidate range automatically pays the period loss

The Route149 candidate union lies in `1/2<beta<7/12` and every member of either candidate interval satisfies the common lower inequality
\[
\tau>3\beta-\frac32.
\tag{G389.5}
\]
(The second interval has the larger lower endpoint `4beta-2`.)

Inside the long-r gap `gamma<rho=beta-tau`.

For (G389.2),
\[
E_A
<\rho+\frac{15}{16}(\tau+\rho)
=\frac{31}{16}\beta-\tau
<\frac32-\frac{17}{16}\beta
<\frac{31}{32}<1.
\tag{G389.6}
\]
Thus the large-`P` pointwise branch has a uniform fixed-power margin throughout the candidate strip.

For (G389.4),
\[
E_B
<\rho+\frac12\tau+\rho
=2\beta-\frac32\tau
<\frac94-\frac52\beta
<1
\tag{G389.7}
\]
for every fixed `beta>1/2`; with the task's fixed-margin convention this is again a fixed power saving.

Therefore the period factor `R/q'` does **not** create a new obstruction on any Route149 candidate component. The pointwise FS theorem is weaker than the modulus-averaged Corollary 2.6, but after descent the smaller number of moduli and the full-period reindexing leave ample room.

## 6. Benchmark beta=10/19, tau=1/4

Here
\[
\rho=\beta-\tau=\frac{21}{76}.
\]
The long-r gap is exactly
\[
\boxed{
\frac{17}{76}<\lambda<\frac14,
}
\]
with width
\[
\boxed{\frac1{38}}.
\]
Throughout this interval
\[
\gamma=\frac12-\lambda<\frac{21}{76}<3\tau,
\]
so only regime A is needed. The worst point is the entrance `gamma=rho=21/76`, where
\[
E_A
=\frac{21}{76}+\frac{15}{16}\left(\frac14+\frac{21}{76}\right)
=\boxed{\frac{117}{152}}
=0.769736\ldots
\]
and the saving from the `N^1` target is
\[
\boxed{1-E_A=\frac{35}{152}=0.230263\ldots}.
\]
Thus the entire `lambda`-gap of width `1/38` is closed with a very large fixed-power margin by the direct periodized pointwise FS estimate, before invoking Baker or Route143.

## 7. Coupled condition p|r

The prime-peel anatomy normally has `(p,r)=1`. If the theorem-facing extension temporarily includes `p|r`, write `r=ps`. Summing trivially over the diagonal for each modulus costs at most `N^{o(1)}R` pairs across the `p` family, hence over the descended modulus family
\[
\ll N^{o(1)}Q'R.
\]
In the long-r gap `gamma<rho`, and from (G389.5)
\[
\rho=\beta-\tau<\frac32-2\beta<\frac12
\]
for fixed `beta>1/2`. Therefore
\[
\gamma+\rho<2\rho<1,
\]
so this coupled diagonal is power-saving and does not spoil (G389.1)–(G389.4).

## 8. Why SW / opening kappa is not needed for this gap

A tempting completion argument would try to exploit cancellation of `kappa` in reduced residue classes modulo `q'`. At the benchmark `q'` is a fixed power of `N` (roughly `N^(1/4)`), far outside the classical Siegel–Walfisz range. Opening
\[
\kappa=\mu*\mu
\]
turns such a residue-class sum into a bilinear Möbius congruence `de == a (mod q')`; there is no pointwise polynomial-modulus SW theorem available that would be simpler than the original reciprocal problem. Direct Poisson in `r` is likewise unavailable before removing the arithmetic coefficient.

The periodic FS block argument avoids this entirely: the theorem treats the block coefficient as arbitrary bounded data.

## 9. Provisional verdict before sibling comparison

Under the task's explicit assumption that the direct Route149 Lemma-2.4 component is a legal theorem attachment in the short regime `P,R<=q'`, the first nonprimitive length violation `R>q'`, `P<q'` is **not a genuine gap**. Exact period decomposition modulo each descended modulus, followed by the pointwise Fouvry–Shparlinski Corollary 2.5 and only then absolute restoration of periods/moduli, gives (G389.1)–(G389.4). These estimates power-save throughout every fixed-margin Route149 candidate component.

At `(beta,tau)=(10/19,1/4)`, the nominal gap `17/76<lambda<1/4` is completely deleted, with worst exponent `117/152`.

This is a component extension only. It does not upgrade prime-divisor component coverage to whole-anatomy deletion and does not address any failure of the short-regime Route149 attachment itself.

## 10. Post-freeze comparison with G383: an even coarser bound also closes the sector

Only after Sections 0–9 were frozen did I read `outputs/G383/RESULT.md` (SHA-256 `bd1c2e30a440971ff12af193320bda47aa9499823d7c7c9b25178bc31ad4d6a5`). G388 had no `RESULT.md` at the time of this audit.

G383 independently proves the exact descent identity and isolates the large-gcd sector before taking absolute values. Its direct bound is
\[
T_{\rm bad}\ll M\max(P,R)N^{o(1)}.
\]
In the present long-residual gap, `R>P`, so this is simply
\[
\boxed{T_{\rm bad}\ll N^{2\beta-\tau+o(1)}.}
\tag{G389.8}
\]
Every Route149 candidate component has
\[
\tau>3\beta-\frac32,
\]
whence
\[
2\beta-\tau<\frac32-\beta<1
\]
for `beta>1/2`. Thus even this coarse exact-sector bound is already power-saving on the entire long-r transition.

This sibling comparison is consistent with, but logically unnecessary for, the independent periodized estimate. The periodized Corollary-2.5 route is stronger numerically and answers the task's specific request to explore the long residual itself rather than merely discard the whole large-gcd sector.

At the benchmark,
\[
2\beta-\tau
=\frac{20}{19}-\frac14
=\boxed{\frac{61}{76}}
=0.802631\ldots,
\]
while the sharper periodized-FS exponent is `117/152=0.769736...`.

## 11. Comparison with descended Baker and Route143

Primary comparison source: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2. Cached text SHA-256

`a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

Baker's Theorem 2 gives a modulus-averaged reciprocal-prime estimate in the range
\[
(Q')^{1/2}\le P\le 2Q'.
\]
At `(beta,tau)=(10/19,1/4)` and throughout the nominal long-r interval
\[
17/76<\lambda<1/4,
\]
we have
\[
1/4<\gamma<21/76,
\]
so
\[
\tau=1/4\ge\gamma/2,
\qquad \tau<\gamma.
\]
Thus the prime length is Baker-range-compatible throughout this particular gap. However the corrected Route139 theorem requires a full residual-restoration ledger, and no Baker input is needed here because (G389.1) already closes the sector with a larger margin.

Route143 is the natural continuation once the peeled prime reaches the descended modulus:
\[
P\ge q'
\quad\Longleftrightarrow\quad
\lambda\ge\frac12-\tau.
\]
At the benchmark this threshold is exactly
\[
\lambda=\frac14.
\]
Since `beta=10/19<13/24`, the hostile-certified Route143 upper/giant peeled-prime component applies from that point onward (with its separate too-giant branch when necessary). Therefore, for this single tagged component and subject to the task's assumed short-regime Route149 attachment, the benchmark descent line has the clean patching
\[
\begin{cases}
\lambda\le17/76 &: \text{ordinary descended direct FS, }R\le q',\\
17/76<\lambda<1/4 &: \text{G389 periodized pointwise FS,}\\
\lambda\ge1/4 &: \text{Route143 upper/giant component.}
\end{cases}
\]
No exponent hole remains on this tagged component.

For `13/24<=beta<7/12`, G389 still closes the `R>q',P<q'` transition whenever the assumed Route149 component exists, but Route143 no longer supplies the subsequent `P>=q'` continuation. G389 makes no claim about that later sector.

## 12. Nominal gap width and missing-theorem verdict

For general `beta,tau` with `tau<beta/2`, the nominal long-residual descent interval has width
\[
\boxed{
\Delta\lambda
=\left(\frac12-\tau\right)
 -\left(\frac12-(\beta-\tau)\right)
=\beta-2\tau.
}
\tag{G389.9}
\]
On every fixed-margin Route149 candidate component, (G389.1)–(G389.7) cover **all** of this interval. Hence the uncovered width after G389 is
\[
\boxed{\Delta\lambda_{\rm open}=0}
\]
for the `R>q',P<q'` transition itself.

There is therefore **no missing analytic theorem for this particular gap**. The exact mechanism is already in the 2011 primary source: periodicity of the reciprocal phase plus the pointwise Corollary 2.5. The only remaining assumptions are inherited scope assumptions from the task—namely that the short-regime Route149 physical component has legitimately been reduced to the FS Lemma-2.4 class, with its coefficient/weight/prime-peel bookkeeping already valid.

The finite guardrail `outputs/G389/checker.py` verified 9,665 exact inverse-period identities, the benchmark rational ledger, and 37,548 rational grid points in the Route149 candidate long-r region. This is only an algebra/combinatorics guardrail; the asymptotic input is the cited FS theorem.

## Final classification

- period identity `r=bq'+m => bar(r)=bar(m) mod q'`: **proved_lemma**;
- blockwise use of FS Corollary 2.5 with modulus/block-dependent signed coefficient: **literature-dependent proved extension under the task's assumed Route149 interface**;
- bounds (G389.1)–(G389.4): **proved_lemma from the cited source plus the stated interface assumption**;
- full coverage of the nominal `R>q',P<q'` gap on every Route149 candidate component: **conditional on the task's short-regime component assumption; no additional theorem needed**;
- benchmark gap `17/76<lambda<1/4`: **fully closed**, worst direct periodized exponent `117/152`;
- whole H5 anatomy / whole prime-divisor recombination / Goldbach conjecture: **OPEN**.
