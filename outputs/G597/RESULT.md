# G597 RESULT — U1 nonzero bounded-shift signed attack beyond the two-prime sieve

Date: 2026-08-31
Durable child: `goldbach-g597-260831`
Logical session: `s_0316cc0ef414113e6792354c`

## Verdict

**ROUTE258 INDEPENDENT SUPPORT/SIEVE AUDIT: PASS. NEW PRIME-RESIDUAL SUBCOMPONENT DELETION. GENERAL SIGNED NONZERO-SHIFT THEOREM REMAINS OPEN. Goldbach remains OPEN.**

G597 independently replayed the Route253 equality geometry and the G584/Route258 nonzero-shift reduction. The exact gcd collapse and the dimension-two Selberg-sieve ledger survive hostile checking. In particular, for one fixed nonzero bounded shift,

\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad n\asymp P\ \text{prime},
\]

with

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\qquad \frac9{16}<\beta<\frac7{12},
\]

put

\[
g=(h_2r_1,h_1r_2).
\]

Since `g<n` by a fixed power and `g|kn`, while `n` is prime, one has

\[
\boxed{g\mid k.}
\]

After division by `g`, the two giant primes lie on two coprime linear forms

\[
\boxed{a p_1-bp_2=(k/g)n,\qquad (a,b)=1.}
\]

The solution parameter lies in an interval

\[
T\ll \frac{Gg}{R\max(|h_1|,|h_2|)},
\]

whose shortest power scale is

\[
\frac{G}{HR}=N^{3-5\beta}\ge N^{1/12+o(1)}.
\]

The two-linear-form Selberg upper-bound sieve therefore gives, uniformly in the exact physical dyadic cells,

\[
\boxed{
\mathcal I_{n,k}^{\ne0}
\ll
P(\log N)^{-2}(\log\log N)^{O(1)}.
}
\]

The local-factor audit is safe: away from primes dividing the slopes and the determinant `(k/g)n`, the two roots are distinct and the local root count is exactly two; exceptional primes contribute only

\[
\prod_{\ell\mid ab(k/g)n}(1+O(1/\ell))
\ll (\log\log N)^{O(1)}.
\]

The inherited one-count, smooth, gcd and compact localizers can only shrink the coefficient-blind support; their fixed logarithmic normalization must still be charged exactly as in Route253/G584. Thus G597 promotes the **structural/support statement** of Route258 from one-child candidate to independently checked PASS. It does not by itself prove the missing signed logarithm for arbitrary squarefree residuals.

---

## 1. New positive result: the physical prime-residual component is strictly subcritical after Route258

Restrict the *physical* equality component to

\[
\boxed{r\asymp R\ \text{prime}.}
\]

This is a legal one-count subcomponent: the physical modulus remains `q=pr`, with `p~G` the unique giant prime and `r~R` the smaller prime residual. On the energy copy, both `r_1,r_2` are prime.

Because

\[
R=H^2\gg H,
\qquad |k|=O(1),
\]

Route258's `(r_1,r_2)|k` implies that for `k!=0`

\[
\boxed{r_1\ne r_2,\qquad (r_1,r_2)=1.}
\]

Since each `r_i>H>=|h_j|`, no `r_i` can divide either material frequency. Hence the full descent gcd simplifies further to

\[
\boxed{
(h_2r_1,h_1r_2)=(h_1,h_2)=:e,
\qquad e\mid k.
}
\tag{1.1}
\]

Thus the only gcd loss is a divisor of the bounded shift.

The Selberg parameter length becomes

\[
T\ll \frac{Ge}{R\max(|h_1|,|h_2|)}.
\]

For each fixed `e|k`, writing `h_i=e a_i` gives

\[
\sum_{(h_1,h_2)=e}
\frac{e}{\max(|h_1|,|h_2|)}
\ll \frac{H}{e},
\]

so the complete bounded-`k` material family costs `O_k(H)`.

The elementary prime upper bound gives

\[
\#\{r\asymp R:r\text{ prime}\}
\ll \frac{R}{\log R}
\asymp \frac{R}{L}.
\]

Applying the already-audited two-prime sieve and summing the exact geometry therefore gives

\[
\begin{aligned}
\mathcal I_{n,k}^{r\text{-prime},\ne0}
&\ll
\frac{(\log\log N)^{O(1)}}{L^2}
\frac GR
\left(\frac RL\right)^2
\sum_{e\mid k}
\sum_{(h_1,h_2)=e}
\frac{e}{\max(|h_1|,|h_2|)}\\
&\ll_k
\frac{GHR}{L^4}(\log\log N)^{O(1)}\\
&=
\boxed{
\frac{P}{L^4}(\log\log N)^{O(1)}.
}
\end{aligned}
\tag{1.2}
\]

This is **two additional logarithms at centered-energy level** beyond the Route258 two-prime-sieve scale. Equivalently, for every fixed `delta<2`,

\[
\boxed{
\mathcal I_{n,k}^{r\text{-prime},\ne0}
\ll_{\delta,k} P L^{-2-\delta}.
}
\tag{1.3}
\]

In the Route253/G584 normalization, where all inherited fixed restoration logs are charged before stating the successor theorem, (1.3) supplies the required extra fixed logarithm with room to spare.

### Zero shift becomes literal diagonal on this component

Route253 classifies `k=0` as

\[
p_1=p_2,\qquad
h_1=ad,\quad h_2=bd,
\qquad
r_1=as,\quad r_2=bs,
\qquad (a,b)=1.
\]

If `r_1,r_2~R` are prime while `a,b<=H` and `R=H^2\gg H`, then `s=1` would force `r_i=a,b<=H`, impossible. Hence `s>1`, and primality forces

\[
\boxed{a=b=1,\qquad r_1=r_2=s.}
\]

Thus the whole proportional zero-shift Gram collapses to the literal diagonal on the prime-residual component. The geometric centering required by Route253 removes it completely.

**Classification:** `proved_lemma` plus the directly sourced classical Selberg upper-bound sieve.

### Component consequence

At the normalized centered-energy interface, the physical prime-residual component has

\[
\boxed{
\mathcal E_{h,r\text{-prime}}^{\rm cent}
\ll
Q_0P L^{-4+o(1)}.
}
\tag{1.4}
\]

Hence it satisfies Route253's target

\[
Q_0P L^{-2-2\eta}
\]

for any fixed `0<eta<1` after the same fixed-log normalization. Under the inherited equality energy-to-linear conversion this gives a strict logarithmic deletion of the populated prime-residual component. This is stronger than the old G550 observation that a prime residual supplied only one borderline density logarithm in the pre-Irving opening-triangle architecture.

This does **not** cover arbitrary squarefree `r`.

---

## 2. General density-transfer lemma

The prime-residual calculation is an instance of a reusable support lemma.

Let `Rcal` be any physical residual subfamily in one fixed equality cell with

\[
\#\mathcal R\ll R L^{-J+o(1)}
\]

for fixed `J>=0`, while preserving the Route253/258 one-count geometry. Since the centered energy contains two copies of the same physical component, Route258 gives

\[
\boxed{
\mathcal I_{n,k}^{\mathcal R,\ne0}
\ll
P L^{-2-2J+o(1)}.
}
\tag{2.1}
\]

provided the bounded-shift gcd factors remain `L^{o(1)}` (automatic for actual bounded `k`). For the prime residual, `J=1`, yielding (1.2). For prescribed products of several macroscopic prime boxes, the same principle reproduces and strengthens the earlier density-component philosophy.

**Classification:** `proved_lemma` at the support/counting level.

---

## 3. Why the surviving Möbius sign does not yet yield the missing logarithm on arbitrary residuals

The favorable sign statement is real:

\[
d=(r_1,r_2)\mid k,\qquad
r_i=d u_i,\qquad
\mu(r_1)\mu(r_2)=\mu(u_1u_2).
\]

But the sign and the available long parameter live in complementary coordinates.

### 3.1 Residual parameter is too short once the prime pair is frozen

After dividing the bounded common gcd and fixing `h_i,p_i,n,k`, the residual equation is a two-variable linear Diophantine equation. Its step sizes are of order `HG`, whereas the residual interval has length `R`. Thus its parameter length is

\[
\boxed{
\frac{R}{HG}
=\frac{R^2}{P}
=N^{3\beta-2+o(1)}
\le N^{-1/4+o(1)}.
}
\tag{3.1}
\]

through the whole strict equality strip. There is therefore no long one-dimensional Möbius progression left on which Davenport, Möbius-BV or a standard Chowla theorem can be applied after the prime pair is frozen.

### 3.2 Prime parameter is long only after the Möbius sign is frozen

Conversely, if `h_i,r_i,n,k` are fixed, the prime pair is parameterized on a genuinely long interval

\[
\boxed{
T\gg N^{3-5\beta-o(1)}
\ge N^{1/12-o(1)}
}
\]

when the cell is populated away from endpoint truncations. But `mu(r_1)mu(r_2)` is then a fixed coefficient. A positive Selberg sieve can exploit the long prime parameter, but it cannot create Möbius cancellation.

This **sign/length complementarity** is the main G597 obstruction to one-variable Möbius technology.

### 3.3 Divisor switching stops at bounded divisors

The useful common divisor is exactly `g|k`. Since actual `k=O(1)`, switching `g` produces only `O_k(1)` sectors. It removes the large common-factor obstruction but creates no long divisor average capable of generating an extra logarithm.

### 3.4 Character/root-number covariance is not free

For prime conductor `n`, the normalized Gauss/root-number multiplier has modulus one on primitive nonprincipal characters. Any positive `L^2` character moment is therefore unchanged by inserting this phase. Orthogonality with the phase retained linearly merely reassembles the physical reciprocal/Kloosterman phase. A useful theorem must exploit genuinely off-diagonal cross-character or cross-modulus covariance **before** positivity; ordinary large sieve or modewise zero-density does not do so.

### 3.5 Davenport/Fourier placement still loses a power

If one writes the nonzero incidence as an additive Fourier coefficient of the product sequence `h r p`, Davenport gives arbitrary logarithmic decay for a complete `r`-sum at fixed `(h,p,alpha)`. Summing the outer `h,p` family, however, costs a power-sized family. Pairing the resulting `L^infinity` estimate with the exact `L^2`/Parseval energy returns at best the diagonal-size positive energy (or a power-losing `L^infinity x L^1` bound), not `P L^{-2-delta}`. The Selberg sieve is already sharper at the support level; Davenport does not multiply independently with it without a sign-preserving joint theorem.

### 3.6 Current Chowla results do not match this kernel

Jizhou Guo, *Quantitative Logarithmic Chowla Correlations Uniformly over Growing Shifts*, arXiv:2608.23500 (2026), proves an all-scale **logarithmically weighted** Liouville two-point estimate for growing additive shifts. The present residual sign is an ordinary unweighted two-residual affine coefficient inside two simultaneous prime linear forms and a prime-modulus root-number packet. The theorem does not attach. Earlier Tao--Teräväinen ordinary two-point results are almost-all-scale statements, incompatible with the fixed adversarial Goldbach target when used as a uniform theorem.

These sources are used only as interface/no-go comparisons, not as positive inputs.

### 3.7 Spectral/complete-Kloosterman methods

Current complete-Kloosterman bilinear theorems become available only after a completion/rearrangement in which the modulus and coefficient arrays are linked by the same `(h_i,r_i,p_i,n,k)` tuple. The standard positive Cauchy step erases precisely the residual sign that G597 is trying to exploit. No audited fixed-modulus ordinary-array theorem supplies the missing fixed logarithm in this moving linked family.

**General arbitrary-squarefree residual theorem:** `open`.

---

## 4. Independent Route258 source/local-factor audit

Positive source read directly:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025.

G597-owned cached source:

`outputs/G597/sources/vaughan_selberg_sieve.pdf`

SHA-256:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

The extracted text records the general `k`-tuple local root count `rho(d)`, with `rho(p)<=k` and equality away from the finite determinant set, and the `k`-dimensional Selberg sieve framework. Specializing to the two affine prime forms in Route258 gives the required `T/(log T)^2` scale. Since `log T\asymp log N` uniformly on compact strict equality cells, this is the claimed `L^-2` factor.

The only exceptional local primes divide explicit slopes/determinant data. Their Euler correction is iterated-logarithmic, not a hidden fixed power of `L` or `N`.

**Route258 independent verdict:** `PASS` for the exact structural and coefficient-blind Selberg-sieve support claim, with the same explicit caveat already stated by G584: fixed Route125/transition restoration logarithms belong to the parent normalization and are not silently discarded.

---

## 5. Exact checker

`outputs/G597/CHECKER.py` verifies:

- the exact equality exponent identities;
- fixed-power inequalities `G>H`, `G>R`, `G>HR` and `G/(HR)=N^(3-5 beta)`;
- 1,402 finite actual nonzero-shift incidences satisfying `g|k` and `p1!=p2`;
- the prime-residual identity `(h2 r1,h1 r2)=(h1,h2)`;
- collapse of the prime-residual zero-shift proportional family to the literal diagonal;
- the energy density-transfer exponent `L^(-2-2J)`, in particular `L^-4` for `J=1`.

Output:

`CHECK=PASS; actual finite incidences=1402; prime-residual energy exponent=L^-4`

Finite tests are diagnostic only.

---

## 6. Claim classification

| Claim | Status |
|---|---|
| Route253 equality geometry used here | hostile-certified literature/project input |
| `g|k` for nonzero bounded shift | `proved_lemma`, independently replayed |
| `p1!=p2` | `proved_lemma`, independently replayed |
| two coprime prime linear forms and long `t` interval | `proved_lemma` |
| dimension-two `P/L^2` support | `literature` + independently audited insertion |
| Route258 structural/support candidate | **PASS / gate discharged at child level** |
| arbitrary squarefree residual gains an extra signed log | `open` |
| prime-residual centered support `P/L^4+o(1)` | **proved_lemma + sieve input** |
| prime-residual zero shift is literal diagonal | **proved_lemma** |
| normalized prime-residual equality component deleted | **proved component** |
| whole U1 equality nucleus | `open` |
| Goldbach | **OPEN** |

## Final status

G597 does **not** prove a new general Möbius/Chowla theorem. It sharpens the frontier in two ways:

1. Route258's `P/L^2` nonzero-shift support reduction survives an independent source/local-factor audit.
2. The previously borderline physical component `r prime` becomes strictly deletable after this centered two-prime-sieve reduction, because the two-copy energy squares its residual prime-density gain and reaches `P/L^4+o(1)`.

The remaining arbitrary-squarefree residual core still needs a genuinely sign-preserving joint theorem delivering any fixed logarithmic saving over the two-prime sieve scale.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
