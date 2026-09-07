# G986 RESULT — strict-blind bounded-factor-count theorem for the M2 top `v=1` conductor

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g986-260901`  
Logical session: `s_303c790aa6db4cd41230721f`

## Verdict

\[
\boxed{\textbf{PASS: every fixed-}\omega(r)\textbf{ top slice gains one genuine conductor-density logarithm after physical restoration.}}
\]

Starting strictly from G867/G868/G872, with fixed adversarial even target `N`, the primitive top shell `v=1` has `d=r` and exact squarefree conductor sign

\[
\mu(r)=(-1)^{\omega(r)}.
\]

Partition the physical conductor family linearly by

\[
\mathbf 1_{\omega(r)=k},\qquad k=1,2,\dots .
\]

On one fixed slice `omega(r)=k`, the Mobius sign is the constant `(-1)^k`; hence **there is no within-slice Mobius cancellation at all**.  The gain below is purely a positive support-density gain and therefore survives the exact sign chronology.

Let

\[
L=\log N,\qquad Q=N^{1/2},\qquad P=Q^\beta,\qquad H=Q^{2\beta-1},
\qquad \frac47<\beta<\frac7{12},
\]

so `P^2=QH`.  G868's clean one-sided-Cauchy/Parseval top-shell estimate gives, for `r\asymp Q/s`,

\[
|E_{r,s}^{\rm top}|
\ll \frac{P\sqrt{Hr}}{\log P}
\ll \frac{P^2}{\sqrt s\,\log P}.
\tag{986.1}
\]

For fixed `k`, the squarefree almost-prime counting function satisfies

\[
A_k(x):=\#\{n\le x:\mu(n)^2=1,\ \omega(n)=k\}
\ll_k \frac{x(\log\log x)^{k-1}}{\log x}.
\tag{986.2}
\]

For `k>=2` this follows directly from Bayless--Kinlaw--Klyve, *Math. Comp.* 88 (2019), Theorem 3.5, which gives the explicit upper bound

\[
A_k(x)\le
1.028\,\frac{x(\log\log x+0.26153)^{k-1}}{(k-1)!\log x}
\qquad(x\ge3).
\tag{986.3}
\]

For `k=1`, the required `A_1(x)=\pi(x)\ll x/\log x` is proved elementarily below by the Chebyshev central-binomial-coefficient argument, so no external prime-counting theorem is needed positively.

Because the lift satisfies `s<=L^B`, uniformly in the legal lift range

\[
\log(Q/s)\asymp\log Q,\qquad
\log\log(Q/s)\ll\log\log Q.
\tag{986.4}
\]

Therefore the exact `omega(r)=k` conductor count in a dyadic top shell obeys

\[
\#\{r\asymp Q/s:\mu(r)^2=1,\omega(r)=k\}
\ll_k
\frac{Q}{s}\,
\frac{(\log\log Q)^{k-1}}{\log Q}.
\tag{986.5}
\]

Restoring the physical `H^{-1}` prefactor and inducing-lift weight `1/phi(s)` **after** the per-conductor Parseval estimate, and never restoring any spent prime or `h` family a second time, gives

\[
\begin{aligned}
|\mathcal B_{k}^{\rm top,clean}|
&\ll
H^{-1}
\sum_{s\le L^B}\frac1{\phi(s)}
\frac{Q}{s}\frac{(\log\log Q)^{k-1}}{\log Q}
\frac{P^2}{\sqrt s\log P}\\
&=
\frac{Q^2(\log\log Q)^{k-1}}{\log P\,\log Q}
\sum_{s\le L^B}\frac1{s^{3/2}\phi(s)}\\
&\ll_k
\boxed{
\frac{Q^2(\log\log Q)^{k-1}}{\log P\,\log Q}
}.
\end{aligned}
\tag{986.6}
\]

The lift series is absolutely bounded by `sum s^{-3/2}`; thus no logarithm is lost here.

The Route125 macroscopic physical coefficient contributes the inherited positive factor `W_{125}\asymp L`.  Since

\[
\log Q=\frac12L,\qquad
\log P=\frac\beta2L,
\]

we obtain the fully restored **clean physical** top-slice theorem

\[
\boxed{
|\mathcal B_{k}^{\rm top,phys}|
\ll_k
Q^2\frac{(\log\log Q)^{k-1}}{L}
=Q^2L^{-1+o(1)}
}
\tag{986.7}
\]

for every fixed `k`.

More generally, for every fixed `K`,

\[
\boxed{
\sum_{1\le k\le K}|\mathcal B_{k}^{\rm top,phys}|
\ll_K
Q^2\frac{(\log\log Q)^{K-1}}{L}
=Q^2L^{-1+o(1)}.
}
\tag{986.8}
\]

Equivalently, for every fixed `eta>0` and fixed `K`, sufficiently large `N` gives

\[
\sum_{k\le K}|\mathcal B_k^{\rm top,phys}|
\ll_{K,\eta} Q^2L^{-1+\eta}.
\tag{986.9}
\]

Thus **bounded factor count supplies exactly one new negative conductor-density logarithm, up to fixed powers of `log log`**.  This is a real new source absent from the unrestricted squarefree conductor count in G868.

However, the frozen G868 interface certifies the remaining tensor/Fourier/Mellin/endpoint and exact cell restoration only as a fixed positive polylogarithmic budget `L^{C_{TM}}`, with no audited inequality `C_{TM}<1`.  Therefore the strongest theorem inherited without adding a new localization result is

\[
\boxed{
|\mathcal B_{\omega\le K}^{\rm top,full}|
\ll_{K}
Q^2L^{C_{TM}-1+o(1)}.
}
\tag{986.10}
\]

This is an **exact one-log improvement relative to the G868 full-packet ledger**, but it is not by itself a certified `o(Q^2)` deletion unless the remaining restoration budget is shown to cost strictly less than one logarithm (or is removed by a direct nonseparable theorem).

A second limitation is equally important: fixed `K` covers only the bounded-factor-count subfamily.  It does not control the unbounded-`omega(r)` remainder.  Summing the constant slice signs `(-1)^k` across `k` would amount to exploiting the original Mobius oscillation and requires a genuinely new signed cross-level theorem of the type isolated by G872; the positive density theorem here does not supply it.

Therefore:

\[
\boxed{
\textbf{bounded-}\omega\textbf{ top family: one new log gained;}\quad
\textbf{full top family: still OPEN.}
}
\]

M2 remains **OPEN**.  Binary Goldbach remains **OPEN**.

---

## 1. Strict-blind fence and evidence chronology

The G986 fence was obeyed throughout the derivation and freeze of this result.

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G986.md`;
- `outputs/G867/RESULT.md`;
- `outputs/G868/RESULT.md`;
- `outputs/G872/RESULT.md`.

Not read:

- G926;
- Route421;
- any broad search over `outputs/` or `synthesis/`.

No unfinished sibling result was used.  No target averaging occurs: `N` is one fixed adversarial sufficiently large even integer throughout.

The provisional theorem was formed from those three whitelisted mathematical inputs before any repository material outside the whitelist was consulted.  In fact, no forbidden repository material was consulted even after provisional formation.

---

## 2. Exact top-shell algebra inherited from G872

G872 gives the squarefree primitive shell factorization

\[
r=vd,\qquad (v,d)=1,
\]

with exact shell coefficient

\[
\frac{\mu(r)}{\phi(v)}
=\frac{\mu(v)\mu(d)}{\phi(v)}.
\tag{986.11}
\]

On the top face `v=1`,

\[
d=r,
\qquad
\frac{\mu(r)}{\phi(1)}=\mu(r).
\tag{986.12}
\]

Because the primitive conductor is squarefree,

\[
\mu(r)=(-1)^{\omega(r)}.
\tag{986.13}
\]

Insert the exact identity

\[
1=\sum_{k\ge1}\mathbf 1_{\omega(r)=k}
\tag{986.14}
\]

into the **linear conductor sum before any positive norm over conductors**.  This is a literal partition of the physical family; it neither duplicates nor removes a conductor.

On the `k`-slice,

\[
\mu(r)\mathbf 1_{\omega(r)=k}
=(-1)^k\mathbf 1_{\omega(r)=k}.
\tag{986.15}
\]

Hence the Mobius phase is constant on the slice.  It can be pulled outside that slice, but doing so produces no cancellation.  Every saving proved below is consequently valid even after replacing the slice sign by its absolute value.

**Classification:** exact algebra from frozen G872 plus the definition of `omega` and `mu` on squarefree integers.

---

## 3. Per-conductor analytic input from G868

G867 repairs the former missing `H` power by one Cauchy step in one physical prime and complete inverse-sampling Parseval.  G868 then audits the prime-density ledger and sharpens the top large-divisor shell.

For the top divisor `d=r`, one clean normalized cell satisfies

\[
|E_{r,s}^{\rm top}|
\ll
\frac{P\sqrt{Hr}}{\log P}.
\tag{986.16}
\]

The `1/log P` is the total contribution of the two physical prime `L^2` norms after square roots; there is not a second `1/log P`.

Since the top conductor lies at

\[
r\asymp Q/s,
\tag{986.17}
\]

and `P^2=QH`, we get

\[
P\sqrt{Hr}
\ll
P\sqrt{HQ/s}
=\frac{P^2}{\sqrt s}.
\tag{986.18}
\]

This proves (986.1).

The chronology is important:

1. both physical primes and the physical `h` family are retained inside the local reciprocal packet;
2. one Cauchy and complete Parseval spend their internal phases/signs in a positive `L^2` norm;
3. the `h` and prime families are **not** restored positively afterwards;
4. only then is the conductor/lift family restored;
5. the conductor restriction `omega(r)=k` is a support restriction applied to that exact family, not a cancellation claim.

The inherited kappa/root-number/localizer phases remain in the local coefficient sequences up to the same positive norm stage as in G868.  Once that positive norm is taken, none of those phases is reused in the conductor count.

**Classification:** frozen/project-proved input from G867/G868 plus exact scale substitution.

---

## 4. Fixed-`k` conductor density theorem

Define

\[
A_k(x)=\#\{n\le x:\mu(n)^2=1,\omega(n)=k\}.
\]

### 4.1 `k>=2`: audited literature theorem

Bayless, Kinlaw and Klyve prove in Theorem 3.5 of

> Jonathan Bayless, Paul Kinlaw, Dominic Klyve, *Sums over primitive sets with a fixed number of prime factors*, Mathematics of Computation 88 (2019), no. 320, 3063--3077, DOI `10.1090/mcom/3416`

that for all `k>=2` and `x>=3`,

\[
A_k(x)
\le
1.028\,
\frac{x(\log\log x+0.26153)^{k-1}}
{(k-1)!\log x}.
\tag{986.19}
\]

This is stronger than the asymptotic upper bound required here and directly matches squarefree distinct-prime-factor counting.

Source audit on 2026-09-01:

- read the author-uploaded full text containing Theorem 3.5;
- independently checked final bibliographic metadata at Central Washington University's institutional record: Math. Comp. 88 (2019), 3063--3077, DOI above;
- searched the title and DOI for `erratum`, `corrigendum`, `correction`, and `retraction`; no correction/withdrawal record for this article was located;
- no theorem from an unfinished project sibling is substituted for (986.19).

### 4.2 `k=1`: internal elementary proof

Here `A_1(x)=pi(x)`.  We only need the qualitative bound `pi(x)<<x/log x`, which follows from Chebyshev's binomial argument.

For integer `n>=1`, every prime `p` with `n<p<=2n` divides the central binomial coefficient `C(2n,n)`, so

\[
\theta(2n)-\theta(n)
\le \log {2n\choose n}
<2n\log2,
\tag{986.20}
\]

where `theta(x)=sum_{p<=x} log p`.  Iterating over dyadic intervals gives

\[
\theta(x)\ll x.
\tag{986.21}
\]

Then primes in `(sqrt x,x]` have `log p >= (1/2)log x`, hence

\[
\pi(x)-\pi(\sqrt x)
\le \frac{2\theta(x)}{\log x}
\ll \frac{x}{\log x}.
\tag{986.22}
\]

The remaining term `pi(sqrt x)<=sqrt x` is also `O(x/log x)`.  Thus

\[
A_1(x)\ll x/\log x.
\tag{986.23}
\]

No external prime-number theorem is needed for the `k=1` slice.

### 4.3 Dyadic conductor shell

For `r\asymp Q/s`, a one-sided dyadic count is bounded by `A_k(CQ/s)` for an absolute shell constant `C`.  Since `s<=L^B`,

\[
\log(CQ/s)\asymp\log Q,
\qquad
\log\log(CQ/s)\ll\log\log Q.
\tag{986.24}
\]

Therefore, for each fixed `k`,

\[
\#\mathscr R_{k,s}
\ll_k
\frac{Q}{s}\frac{(\log\log Q)^{k-1}}{\log Q}.
\tag{986.25}
\]

Any inherited coprimality/unit mask only removes conductors and hence can only improve this upper bound.

**Classification:** literature theorem for `k>=2`; internally proved lemma for `k=1`; exact support monotonicity for masks.

---

## 5. Full clean physical restoration

For the fixed `k` top family, restore the conductor/lift family only after (986.16).  Taking absolute values at this point spends the constant slice sign `(-1)^k`; it is never reused.

The G868 physical restoration has

\[
H^{-1}
\sum_{s\le L^B}\frac1{\phi(s)}
\sum_{r\asymp Q/s}(\cdots).
\tag{986.26}
\]

Using (986.18) and (986.25),

\[
\begin{aligned}
|\mathcal B_k^{\rm top,preW}|
&\ll
H^{-1}
\sum_{s\le L^B}\frac1{\phi(s)}
\left(
\frac{Q}{s}\frac{(\log\log Q)^{k-1}}{\log Q}
\right)
\frac{P^2}{\sqrt s\log P}\\
&=
\frac{Q^2(\log\log Q)^{k-1}}
{\log P\log Q}
\sum_{s\le L^B}\frac1{s^{3/2}\phi(s)}.
\end{aligned}
\tag{986.27}
\]

Here `H^{-1}P^2=Q`.  Also

\[
\sum_{s\ge1}\frac1{s^{3/2}\phi(s)}
\le
\sum_{s\ge1}s^{-3/2}<\infty.
\tag{986.28}
\]

Thus no lift logarithm appears.

Now restore the inherited Route125 macroscopic factor

\[
W_{125}\asymp L.
\tag{986.29}
\]

Since

\[
\frac{L}{\log P\log Q}
=
\frac{L}{(\beta L/2)(L/2)}
=
\frac4{\beta L},
\tag{986.30}
\]

we get

\[
|\mathcal B_k^{\rm top,phys}|
\ll_k
Q^2\frac{(\log\log Q)^{k-1}}L.
\tag{986.31}
\]

This is the requested density/log theorem **after full physical restoration**: the old prime-density `1/log P` is still exactly consumed by the physical `+L` as in G868, while the restricted conductor count contributes a genuinely new `1/log Q`; one negative logarithm survives.

No target average, Mobius cancellation, root-number cancellation, or cross-level spectral cancellation is used.

---

## 6. Bounded factor count

Fix `K`.  Summing (986.31) over `1<=k<=K`,

\[
\sum_{k\le K}|\mathcal B_k^{\rm top,phys}|
\ll_K
Q^2\frac{(1+\log\log Q)^{K-1}}L.
\tag{986.32}
\]

For fixed `K`,

\[
(\log\log Q)^{K-1}=L^{o(1)}.
\tag{986.33}
\]

Hence

\[
\boxed{
\mathcal B_{\omega\le K}^{\rm top,phys}
\ll_K Q^2L^{-1+o(1)}.
}
\tag{986.34}
\]

In particular, choose any fixed `eta` with `0<eta<1`; then for sufficiently large `N`,

\[
\mathcal B_{\omega\le K}^{\rm top,phys}
\ll_{K,\eta}Q^2L^{-(1-\eta)}.
\tag{986.35}
\]

This is a genuine negative logarithm at the clean physical level.

The word `bounded` is essential.  The argument is uniform only for a fixed finite `K` under the present theorem statement.  It does not promote to all squarefree conductors by summing over arbitrarily growing `k`.

---

## 7. Full certified restoration budget: exact obstruction

G868's hostile audit distinguishes the clean arithmetic/physical ledger from the fully restored separated-weight theorem.  The remaining tensor/Fourier/Mellin localization, endpoint/Abel restoration, and exact cell bookkeeping are currently certified with only

\[
L^{C_{TM}}
\tag{986.36}
\]

for some fixed but **unquantified** `C_{TM}>=0`.

The bounded-factor-count density gain multiplies this by exactly one extra `L^{-1+o(1)}`.  Therefore the rigorous inherited full theorem is

\[
\boxed{
\mathcal B_{\omega\le K}^{\rm top,full}
\ll_K Q^2L^{C_{TM}-1+o(1)}.
}
\tag{986.37}
\]

Relative to the unrestricted G868 theorem `Q^2L^{C_{TM}+o(1)}`, this is a **real one-log improvement**.

But G868 does not certify

\[
C_{TM}<1.
\]

Therefore it would be incorrect to promote (986.37) to `Q^2L^{-delta}` for the fully restored packet without one more theorem controlling the localization budget.

The minimal successor theorem for this bounded-factor-count route is consequently one of:

1. prove a direct/nonseparable Parseval implementation with total tensor/endpoint cost `L^{c}` for some `c<1`;
2. prove that the existing separated-weight implementation actually has `C_{TM}<1`;
3. obtain an additional independent negative logarithm before the remaining positive restoration.

No amount of re-accounting the fixed-`k` conductor density creates a second `1/log Q`.

**Classification:** exact consequence of G868's certified ledger; unresolved localization theorem remains open.

---

## 8. Why the Mobius sign does not give more on fixed `k`

The decomposition by `omega(r)` exposes

\[
\mu(r)=(-1)^k.
\]

On a fixed `k` slice this is a constant phase, so

\[
\left|\sum_{\omega(r)=k}\mu(r)X_r\right|
=
\left|(-1)^k\sum_{\omega(r)=k}X_r\right|.
\tag{986.38}
\]

There is no cancellation from `mu(r)` within the slice.  Our estimate deliberately applies positivity after the per-conductor Parseval bound and uses only the cardinality of the conductor support.

If one instead tries to combine the slices before positivity,

\[
\sum_k(-1)^k\sum_{\omega(r)=k}X_r,
\tag{986.39}
\]

then one is asking for cancellation between different factor-count levels.  That is simply a recoding of the original squarefree Mobius oscillation.  G872 proves that a positive direct-sum treatment of the separate levels is sign-blind; a genuine gain would require a non-diagonal signed conductor theorem before positivity.

Thus the fixed-factor-count density theorem and the signed cross-level theorem are complementary, not additive free gains.

---

## 9. What this does and does not delete

### Proved / certified in G986

- exact `omega(r)` partition of the top `v=1` squarefree conductor family;
- on each fixed `k`, `mu(r)=(-1)^k` is constant and supplies no cancellation;
- fixed-`k` squarefree conductor density contributes
  \[
  (\log\log Q)^{k-1}/\log Q;
  \]
- after the G868 per-r Parseval theorem, `H^{-1}` restoration, lift sum, prime-density ledger and Route125 `+L` factor, the clean physical fixed-`k` top family is
  \[
  \ll_k Q^2(\log\log Q)^{k-1}/L;
  \]
- for every fixed `K`, the bounded-factor-count top family is
  \[
  \ll_K Q^2L^{-1+o(1)};
  \]
- relative to the fully restored G868 packet, bounded factor count supplies exactly one new negative logarithm, giving
  \[
  Q^2L^{C_{TM}-1+o(1)}.
  \]

### Not proved

- that the inherited full localization exponent satisfies `C_{TM}<1`;
- deletion of the bounded-`omega` family at the fully restored theorem level if `C_{TM}>=1`;
- control of the unbounded-`omega(r)` remainder;
- cancellation across different `k` slices;
- a signed non-diagonal conductor theorem;
- full M2 deletion;
- binary Goldbach.

---

## 10. Sharp parent-facing reusable statement

> **G986 bounded-factor-count top theorem.**  On the strict-blind G867/G868/G872 packet, the primitive top face has `v=1`, hence `d=r` and exact coefficient `mu(r)`.  Partition linearly by `omega(r)=k` before conductor positivity.  Because `r` is squarefree, `mu(r)=(-1)^k` is constant on each slice, so the slice contains no Mobius cancellation; all gain is support density.  G868 gives the clean per-conductor bound `P sqrt(Hr)/log P`, which for `r~Q/s` is `P^2/(sqrt(s) log P)`.  The fixed-`k` squarefree conductor count is `<<_k (Q/s)(log log Q)^{k-1}/log Q` (Bayless--Kinlaw--Klyve Theorem 3.5 for `k>=2`, elementary Chebyshev for `k=1`).  After the physical `H^{-1}` prefactor and absolutely convergent lift restoration, this is `Q^2 (log log Q)^{k-1}/(log P log Q)`.  Restoring the Route125 macroscopic `+log N` exactly consumes the old `1/log P` but leaves the new conductor `1/log Q`; therefore each fixed `k`, and every fixed union `omega(r)<=K`, satisfies the clean physical bound `Q^2 L^{-1+o(1)}`.  This is exactly one new negative logarithm relative to the unrestricted G868 conductor family.  The frozen full separated-weight theorem still carries an unquantified positive `L^{C_TM}` localization/endpoint budget, so the rigorous fully restored inheritance is only `Q^2 L^{C_TM-1+o(1)}`; deletion is not certified until `C_TM<1` (or the localization is replaced/sharpened).  Bounded `omega` also leaves the unbounded-factor-count remainder untouched.  Cross-`k` use of `(-1)^k` would be a new Mobius/cross-level cancellation theorem of the G872 type.  M2 and Goldbach remain open.

