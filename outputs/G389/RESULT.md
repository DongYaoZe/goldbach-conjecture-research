# G389 RESULT — the long-residual `R>q'`, `P<q'` descent gap is closed by periodized pointwise FS

Date: 2026-08-30

## Verdict

**Positive component-extension lemma, conditional only on the task's explicit short-regime Route149 assumption.**

Assume, as G389 instructs, that after exact primitive phase descent the direct Fouvry–Shparlinski Lemma-2.4 signed-residual component is a legal theorem attachment whenever both physical lengths satisfy
\[
P,R\le q'.
\]
Then the first length failure
\[
\boxed{R>q',\qquad P<q'}
\]
does **not** create a new analytic gap.

The key observation is elementary but theorem-interface sensitive: for each fixed descended modulus `q'`, split the long residual into periods of length `q'`. On a period
\[
r=bq'+m,\qquad 1\le m\le q',
\]
one has exactly
\[
(r,q')=(m,q'),
\qquad
\overline r\equiv\overline m\pmod{q'}.
\]
Thus every period is again a Fouvry–Shparlinski Lemma-2.4 reciprocal double sum. The inner coefficient becomes
\[
\beta^{(q',b)}_m=\kappa(bq'+m)\times\text{(the already-separated smooth factors)},
\]
which may depend on `q'` and the period `b`, but remains `N^{o(1)}` in sup norm.

This dependence means one must **not** apply the modulus-averaged Corollary 2.6 to all periods at once. Instead apply the **pointwise Corollary 2.5 separately for each modulus and period**, then restore periods and moduli absolutely. The signed `kappa` residual is therefore retained until the theorem itself supplies the bound.

The resulting estimate power-saves throughout every fixed-margin Route149 candidate component. Consequently the nominal long-residual gap has **zero remaining exponent width**.

Goldbach remains **OPEN**.

---

## 1. Normalization

Write
\[
q'\asymp Q'=N^\gamma,
\qquad \gamma=\frac12-\lambda,
\]
\[
P=N^\tau,
\qquad R=N^\rho,
\qquad \rho=\beta-\tau.
\]
The G389 sector is precisely
\[
\boxed{\tau<\gamma<\rho.}
\tag{1}
\]
Equivalently,
\[
\boxed{
\frac12-(\beta-\tau)<\lambda<\frac12-\tau.
}
\tag{2}
\]
It exists only if `tau<beta/2`. Its nominal `lambda`-width is
\[
\boxed{\Delta\lambda=\beta-2\tau.}
\tag{3}
\]

The Route125 root Poisson prefactor is reciprocal to the number of material nonzero frequencies. As in the assumed descended direct-FS normalization, after fixing a material frequency and a descent-divisor layer, the FS estimate below is applied; the subsequent material-frequency restoration cancels the Poisson prefactor, while divisor-supported descent layers cost only `N^{o(1)}`. The fixed even target `N` is never averaged.

---

## 2. Primary Fouvry–Shparlinski input

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. **150.3** (2011), 285–314.

Cached primary text SHA-256:

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Their Lemma 2.4 treats
\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})
\right|,
\]
for `(a,q)=1`, arbitrary complex inner coefficients `beta_m`, variable cutoffs `1<=M_ell<=M`, and
\[
L,M\le q.
\]

Its pointwise Corollary 2.5 gives:

- if `q^(1/3)<=L,M<=q`,
\[
S\ll \|\beta\|_\infty q^\varepsilon L^{15/16}M^{15/16};
\tag{4}
\]
- if `L<=q^(1/3)` and `M<=q`,
\[
S\ll \|\beta\|_\infty q^{1/4+\varepsilon}L^{1/2}M^{3/4}.
\tag{5}
\]

The pointwise character of Corollary 2.5 is the decisive feature: `beta_m` may be chosen afresh for each individual `q'` and each period block.

---

## 3. Period decomposition

For fixed `q'`, a dyadic physical interval `r~R` intersects
\[
O(1+R/q')=O(R/q')
\]
periods because `R>q'`.

On each period, write `r=bq'+m`. The reciprocal phase is unchanged modulo `q'`, and the residual coefficient becomes
\[
\beta_m^{(q',b)}=\kappa(bq'+m)W_{q',b}(m).
\]
On the relevant cube-free/squarefree support,
\[
|\kappa(n)|\le \tau(n)=N^{o(1)},
\]
so
\[
\|\beta^{(q',b)}\|_\infty\le N^{o(1)}.
\]
A partial period or a `p`-dependent interval intersection is the difference of at most two allowed initial cutoffs, costing only an absolute factor.

Thus all long-residual arithmetic remains inside the arbitrary inner coefficient slot until Corollary 2.5 is invoked.

---

## 4. Direct long-r estimates

### Case A: `P >= (q')^(1/3)`

Put
\[
L=P,\qquad M=q'.
\]
By (4), each period costs
\[
N^{o(1)}P^{15/16}(q')^{15/16}.
\]
There are `R/q'` periods and `Q'` descended moduli, hence
\[
\boxed{
T_{\rm long,A}
\ll N^{o(1)}R P^{15/16}(Q')^{15/16}.
}
\tag{6}
\]
The exponent is
\[
\boxed{
E_A
=\rho+\frac{15}{16}\tau+\frac{15}{16}\gamma
=\beta-\frac{\tau}{16}+\frac{15\gamma}{16}.
}
\tag{7}
\]

### Case B: `P <= (q')^(1/3)`

By (5), each period costs
\[
N^{o(1)}P^{1/2}q'.
\]
Therefore
\[
\boxed{
T_{\rm long,B}
\ll N^{o(1)}R P^{1/2}Q',
}
\tag{8}
\]
with exponent
\[
\boxed{
E_B
=\rho+\frac12\tau+\gamma
=\beta-\frac{\tau}{2}+\gamma.
}
\tag{9}
\]

---

## 5. The entire Route149 candidate long-r sector is power-saving

The Route149 candidate region is
\[
\tau\in
(3\beta-3/2,\,2-3\beta)
\cup
(4\beta-2,\,3/2-2\beta),
\qquad
\frac12<\beta<\frac7{12},
\tag{10}
\]
with fixed margins.

Every point in either interval satisfies
\[
\boxed{\tau>3\beta-\frac32.}
\tag{11}
\]
Inside the long-r gap, `gamma<rho=beta-tau`.

For Case A,
\[
E_A
<\frac{31}{16}\beta-\tau
<\frac32-\frac{17}{16}\beta
<\frac{31}{32}<1.
\tag{12}
\]

For Case B,
\[
E_B
<2\beta-\frac32\tau
<\frac94-\frac52\beta
<1
\tag{13}
\]
for every fixed `beta>1/2`; fixed distance from the Route149 boundary gives a fixed power margin.

Hence the period loss `R/q'` is always affordable in the complete Route149 candidate component.

Therefore
\[
\boxed{\Delta\lambda_{\rm open}=0}
\tag{14}
\]
for the `R>q'`, `P<q'` transition itself.

No new analytic theorem is missing here.

---

## 6. Benchmark `(beta,tau)=(10/19,1/4)`

Here
\[
\rho=\frac{21}{76}.
\]
The residual first exceeds the descended modulus at
\[
\lambda=\frac12-\rho=\frac{17}{76},
\]
while the peeled prime reaches the modulus at
\[
\lambda=\frac12-\tau=\frac14.
\]
Thus the nominal gap is
\[
\boxed{
\frac{17}{76}<\lambda<\frac14,
}
\tag{15}
\]
with exact width
\[
\boxed{\frac1{38}.}
\tag{16}
\]

Throughout (15), `gamma<21/76<3tau`, so Case A applies everywhere. The worst point is the entrance `gamma=rho=21/76`, giving
\[
E_A
=\frac{21}{76}
 +\frac{15}{16}\left(\frac14+\frac{21}{76}\right)
=\boxed{\frac{117}{152}}.
\tag{17}
\]
Therefore the direct long-r bound has saving
\[
\boxed{
1-E_A=\frac{35}{152}=0.230263\ldots
}
\tag{18}
\]
from the `N^1` target.

So the full nominal width `1/38` is closed with ample fixed-power room.

---

## 7. `p|r` coupled diagonal

If one temporarily enlarges the theorem-facing sum and then removes the forbidden `p|r` layer, write `r=ps`. Across the peeled-prime family there are only `N^{o(1)}R` such pairs per modulus, so the descended modulus family contributes
\[
\ll N^{\gamma+\rho+o(1)}.
\]

From (11),
\[
\rho=\beta-\tau<\frac32-2\beta<\frac12,
\]
and the long-r gap has `gamma<rho`. Hence
\[
\gamma+\rho<1.
\]
Thus the coupled repeated-prime diagonal is power-saving and does not change (6)–(9).

---

## 8. Why opening `kappa=mu*mu`, SW, or Poisson is unnecessary

A residue-class completion would ask for cancellation of `kappa` modulo `q'`. Near the benchmark, `q'` is of polynomial size (`N^(1/4+o(1))`), far beyond the classical Siegel–Walfisz range.

Opening
\[
\kappa=\mu*\mu
\]
turns a residue-class problem into a bilinear Möbius congruence
\[
de\equiv a\pmod{q'},
\]
for which no simpler pointwise polynomial-modulus SW theorem is available. Direct Poisson in `r` is also blocked by the arithmetic coefficient.

The periodized FS argument avoids both issues because Corollary 2.5 treats the entire period coefficient as arbitrary bounded data.

---

## 9. Independent post-freeze check against G383

The derivation above was frozen in `TRACE.md` before reading G383/G388 RESULT/TRACE. Afterwards I read G383. Its result independently obtains the coarser exact large-gcd-sector estimate
\[
T_{\rm bad}\ll M\max(P,R)N^{o(1)}.
\]
In the present gap `R>P`, this is
\[
\boxed{T_{\rm bad}\ll N^{2\beta-\tau+o(1)}.}
\tag{19}
\]
Using (11),
\[
2\beta-\tau<\frac32-\beta<1.
\]
Thus even a fully trivial estimate after exact gcd-sector isolation closes the same transition. This independently confirms the G389 conclusion.

At the benchmark (19) has exponent
\[
\frac{61}{76}=0.802631\ldots,
\]
whereas the direct periodized FS estimate (17) is stronger at `117/152=0.769736...`.

G388 had no frozen `RESULT.md` when checked.

---

## 10. Baker / Route143 comparison

Only after deriving the direct long-r estimate was the neighboring upper-prime machinery compared.

Baker 2012 Theorem 2, primary cached text SHA-256

`a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`,

has prime-length range
\[
(Q')^{1/2}\le P\le 2Q'.
\]
At the benchmark, this range is compatible throughout (15), but no Baker restoration is needed because the direct periodized FS estimate already closes the full interval.

Route143 starts precisely when
\[
P\ge q'
\quad\Longleftrightarrow\quad
\lambda\ge\frac12-\tau.
\]
At the benchmark this is `lambda>=1/4`. Since
\[
\frac{10}{19}<\frac{13}{24},
\]
Route143's hostile-certified upper/giant component takes over from that point.

Thus, for this **single tagged peeled-prime component**, the benchmark line is patched as
\[
\lambda\le17/76:
\text{ ordinary descended direct FS},
\]
\[
17/76<\lambda<1/4:
\text{ G389 periodized pointwise FS},
\]
\[
\lambda\ge1/4:
\text{ Route143 upper/giant component}.
\]

For `13/24<=beta<7/12`, G389 still removes the long-r transition, but Route143 does not certify the later `P>=q'` sector; no claim is made there.

---

## 11. Scope and classification

This result is deliberately narrow.

### Established here

- exact inverse-period identity: **proved_lemma**;
- legal use of pointwise FS Corollary 2.5 with a modulus/block-dependent signed residual coefficient: **literature-dependent proved extension, conditional on the task's assumed Route149 short-regime interface**;
- long-r estimates (6) and (8): **proved from the cited primary theorem and stated normalization**;
- complete removal of the `R>q'`, `P<q'` transition on every Route149 candidate component: **proved under the task assumption**;
- benchmark nominal gap width `1/38`: **fully closed**, with worst periodized exponent `117/152`.

### Not established here

- correctness of every original Route149 promotion blocker outside the task's explicit assumption;
- anatomy deletion after summing all peeled-prime components;
- squarepart / `u=1` / all-small sectors;
- the later `P>=q'` region above the certified Route143 beta range;
- the binary Goldbach conjecture.

Goldbach remains **OPEN**.

A dependency-free guardrail `outputs/G389/checker.py` verified 9,665 exact inverse-period identities, the exact benchmark fractions, and 37,548 rational-grid long-r points in the Route149 candidate region.
