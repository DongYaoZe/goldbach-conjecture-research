# G137 TRACE — quotient-prime semiprime survivor theorem audit

Date: 2026-08-29
Durable child: `goldbach-g137-260829`
Logical session: `s_294ff0ce44e46ee0a8e3bb8b`
Mode: Goal / hostile independent audit
Workspace write boundary: `outputs/G137` only

## 0. Protocol and task binding

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G137.md` before substantive work. Bound the durable child to a fresh logical session with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g137-260829 --session-id s_294ff0ce44e46ee0a8e3bb8b
```

The task is to specialize the current obstruction to a semiprime complement

\[
m=pq,
\qquad p\le N^{1/3},
\qquad p,q\ \text{prime},
\qquad n:=N-pq\ \text{prime},
\]

and determine whether existing fixed-target Titchmarsh / prime-in-AP / dispersion / Chen / modern prime-product results give enough control of the signed `p`-average whose point coefficient is

\[
\mathfrak S(N)-\log p+o(1).
\]

Special attention: `rho<1/11.49`, `rho=1/6`, and `rho` near `1/10`, with `p\asymp N^rho` and `q\asymp N^{1-rho}`.

No Lean or lake was invoked. No push was performed.

## 1. Parent material actually read

The audit did not inherit a conclusion blindly. I read the following local parent packets/results/routes and then re-derived the specialized interface.

- `tasks/G128.md`, `outputs/G128/RESULT.md`
- `tasks/G131.md`, `outputs/G131/RESULT.md`
- `tasks/G135.md`, `tasks/G136.md` (their RESULT files were absent at audit time, so no result was borrowed)
- `outputs/G123/RESULT.md`
- `outputs/G126/RESULT.md`
- `outputs/G114/RESULT.md`
- `outputs/G117/RESULT.md`
- `synthesis/PARENT_ROUTE_009_li_wu_semiprime_weights.md`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`

The useful inherited algebra that survives independent checking is the clean semiprime coefficient

\[
E_N(pq)=\mathfrak S(N)-\log p+o(1)
\tag{1.1}
\]

when `p` is the selected small factor (`p\le \alpha<q`) at the `alpha=N^{1/3}` phase. For every fixed `rho>0`, uniformly on a multiplicative dyadic shell `p\asymp N^rho`,

\[
\mathfrak S(N)=O(\log\log N)=o(\log N),
\]

so `(1.1)` is negative for large `N`.

## 2. Exact object: the quotient-prime condition cannot be hidden

Fix a smooth nonnegative localization `W` which forces `pq\asymp N` away from endpoints, and let `P=N^rho`. The clean shell count is

\[
A_N(P;W)
:=\sum_{\substack{p\sim P\\p\ \mathrm{prime}}}
  \sum_{q\ \mathrm{prime}}
  \Lambda(N-pq)W(pq/N).
\tag{2.1}
\]

Equivalently, after putting `n=N-pq`,

\[
A_N(P;W)
=\sum_{\substack{p\sim P\\p\ \mathrm{prime}}}
 \sum_{\substack{n<N\\ n\equiv N\pmod p}}
 \Lambda(n)
 \mathbf 1_{\mathbb P}\!\left(\frac{N-n}{p}\right)
 W((N-n)/N).
\tag{2.2}
\]

The signed G137 shell is

\[
T_N(P;W)
:=\sum_{\substack{p\sim P,\ q\ \mathrm{prime}}}
 \Lambda(N-pq)W(pq/N)
 \bigl(\mathfrak S(N)-\log p+o(1)\bigr).
\tag{2.3}
\]

On one multiplicative shell, `log p=log P+O(1)`, so

\[
T_N(P;W)
=(\mathfrak S(N)-\log P)A_N(P;W)+O(A_N(P;W))+o(\log N\,A_N(P;W)).
\tag{2.4}
\]

Thus there is no hidden sign oscillation *inside* a fixed `p`-shell: for fixed `rho>0`, its main coefficient is `-(rho+o(1))log N`. A theorem for the shell count `(2.1)` with a genuine asymptotic would immediately determine the main signed shell. The problem is that the audited AP/Titchmarsh theorems do not supply `(2.1)`.

## 3. First exact theorem-interface failure

The first failure occurs before any exponent-of-distribution optimization.

A prime-in-AP theorem can control expressions of the form

\[
\sum_{p\sim P} c_p
 \left(
  \sum_{\substack{n\le x\\n\equiv N\pmod p}}\Lambda(n)
  -\frac{x}{\varphi(p)}
 \right),
\tag{3.1}
\]

for suitable weights and ranges. A Titchmarsh divisor theorem can control

\[
\sum_n \Lambda(n)\tau(N-n)
=\sum_d\sum_{n\equiv N\pmod d}\Lambda(n).
\tag{3.2}
\]

But G137 requires

\[
\sum_{p\sim P}
 \sum_{n\equiv N\pmod p}
 \Lambda(n)
 \underbrace{\mathbf 1_{\mathbb P}((N-n)/p)}_{\text{prime quotient; depends jointly on }(n,p)}.
\tag{3.3}
\]

Deleting the underbraced factor changes the object. Replacing it by a generic coefficient depending only on `n`, or only on the modulus `p`, is also not legal: it is a second prime linear-form condition coupled to the first congruence.

This is the first exact interface failure found in G137. It persists even if one grants very strong distribution of `Lambda(n)` in the progression `n\equiv N (mod p)`, because the obstruction is not the progression by itself but the primality of its quotient.

## 4. Assing–Blomer–Li: an important near-hit, but not the required selector

Primary source inspected: Assing–Blomer–Li, *Uniform Titchmarsh divisor problems* (arXiv:2005.13915), local TeX `literature/assing_blomer_li_2005.13915.tex`.

Their Theorem `thm-a` proves, uniformly in a long additive shift, an asymptotic with arbitrary logarithmic saving for

\[
\sum_{Y<n\le X}\Lambda(n)\tau(\sigma n+f).
\]

For the dual sign `sigma=-1`, taking `f=N` gives exactly the fixed-adversarial-target geometry `tau(N-n)`. Therefore the statement “fixed `N` is too large a shift for Titchmarsh technology” is false. ABL is a genuine fixed-target theorem and is stronger than an almost-all-`N` substitute.

However, opening `tau(N-n)` counts *every* divisor `d|(N-n)`; it does not test whether `(N-n)/d` is prime. Restricting `d` to a prime dyadic range is already an additional operation, and imposing `1_P((N-n)/d)` is the decisive extra condition `(3.3)`. ABL's `PrimeAp` theorem and its Type-II proposition likewise estimate separated progression/convolution data and do not contain this modulus-dependent quotient-prime selector.

Verdict for ABL: **fixed-target strength is sufficient; observable is wrong.**

## 5. Wu / Runbo Chen certificate: exact small-factor weights

Primary/local sources inspected:

- Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764; local `outputs/G128/wu_0709.3764.txt`.
- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28 (2026), 39–61; local `outputs/G128/runbo_li_chen_2026.txt`.
- Source-level reconstruction: `synthesis/PARENT_ROUTE_009_li_wu_semiprime_weights.md`.

Runbo uses

\[
a=1/11.49=0.0870322019\ldots,\qquad
b=1/6.18=0.1618122977\ldots,\qquad
g=1/2-3a=0.2389033943\ldots.
\]

For a main-scale semiprime `pq=N^{1+o(1)}` with `p=N^{rho+o(1)}` the exact Wu point coefficient away from boundaries is

\[
w(\rho)=
\begin{cases}
0,&0<\rho<a,\\
1,&a\le\rho<b,\\
2,&b\le\rho<g,\\
3,&g\le\rho<1/3,\\
4,&1/3\le\rho\le1/2.
\end{cases}
\tag{5.1}
\]

Hence the G137 bands have:

- `0<rho<1/11.49`: exact certificate weight `0`;
- `rho near 1/10`: exact certificate weight `1`;
- `rho=1/6`: exact certificate weight `2`.

The nonzero values `1` and `2` do **not** furnish the desired signed shell theorem. Wu/Runbo's one-sided Chen identity gives an aggregate lower certificate for `D_{1,2}(N)`, currently

\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2},
\]

not an asymptotic or upper/lower formula for the dyadically selected least/small factor `p` with coefficient `S(N)-log p`. Since that coefficient changes sign across sectors, one cannot multiply a one-sided aggregate Chen inequality by it.

In the lowest band the failure is even sharper: the exact semiprime certificate gives weight zero, so that branch literally contains no information about this G137 survivor.

## 6. Maynard / BFI-FI / Lichtman / Runbo AP distribution

### 6.1 Classical BFI/FI family

Bombieri–Friedlander–Iwaniec, *Primes in arithmetic progressions to large moduli*, Acta Math. 156 (1986), 203–251, DOI 10.1007/BF02399204, proves beyond-square-root mean-value estimates for primes in AP under structured/factorable modulus weights and fixed residue hypotheses. This is progression distribution, not `(3.3)`.

For G137 there is a simpler hostile observation: `p\le N^{1/3}`. The modulus `p` itself is already below the classical Bombieri–Vinogradov barrier. Therefore an improvement from `1/2` to `4/7`, `3/5`, `66/107`, `9/17`, or `17/32` cannot be the *first* missing ingredient for `(3.3)`. The quotient-prime condition survives even if the first prime progression is granted perfectly.

### 6.2 Maynard and the tempting exponent 1/10

Primary source inspected: James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250, local source archive `literature/maynard_2006.08250_source.tar`.

Maynard's introduction emphasizes moduli near `x^{1/2+delta}` that possess a factor near `x^{1/10}`; his Type-II estimates are separated multiplicative convolutions in a progression, with a Siegel–Walfisz factor.

This does **not** identify the G137 factor `p\asymp N^{1/10}` with Maynard's `x^{1/10}` modulus factor. In G137 `p` is a selected prime factor of `N-n=pq`, and the cofactor must itself be prime. The numerical match `rho=1/10` is therefore superficial: the theorem still has no `1_P((N-n)/p)` selector.

### 6.3 Lichtman

Primary source inspected: Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522, local source archive `literature/lichtman_2309.08522_source.tar`.

The paper proves level `66/107` for primes with triply well-factorable weights and obtains a fixed-even-target **upper bound** for binary Goldbach representations (factor about `3.3907` of the Hardy–Littlewood prediction). Its main AP corollary is for triply well-factorable modulus weights. Neither statement gives the dyadic `p`-selected prime-plus-prime-product count `(2.1)`, nor the signed moment `(2.3)`.

### 6.4 Runbo Li 2026 AP/Harman paper

Primary source verified: Runbo Li, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve*, arXiv:2602.20917 (2026). The abstract/main results construct prime majorants/minorants with Bombieri–Vinogradov type theorems for bilinear moduli up to `x^{9/17}` and trilinear moduli up to `x^{17/32}`. The paper explicitly builds on Baker–Harman/Mikawa-style prime minorants.

Again these are AP mean values/prime-indicator approximants with prescribed modulus structure. They do not give a theorem for `(3.3)` where quotient primality is coupled to the modulus being averaged.

## 7. Mikawa

Primary bibliographic/source record checked: Hiroshi Mikawa, *On primes in arithmetic progressions*, Tsukuba J. Math. 25 (2001), 121–153, DOI 10.21099/tkbjm/1496164216, University of Tsukuba repository.

Its headline theorem concerns the least prime `P(q,a)` for almost all `q\sim Q` with a small fixed residue `|a|<(log Q)^B`, obtaining exponent `K>32/17`; modern Harman-sieve work also uses Mikawa's construction of prime minorants in a distribution range reaching `17/32`.

Neither form is a fixed-even-`N` dyadic asymptotic for `N=n+pq`. An almost-all-moduli least-prime statement cannot replace the quotient-prime condition in `(3.3)`, and “almost all targets” would in any case be insufficient for G137's fixed adversarial `N` requirement.

## 8. Wright 2026: legal product dispersion, wrong dependency graph

Primary source inspected: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177; local TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Its principal corollaries estimate

\[
\sum_{q\sim Q}
\left|\sum_{mn\equiv a\pmod q}\alpha_m\beta_n
-\frac{1}{\varphi(q)}\sum_{(mn,q)=1}\alpha_m\beta_n\right|
\]

for separated divisor-bounded sequences, with one factor Siegel–Walfisz. Representative short-factor ranges include `N<=X^{7/90-epsilon}` when `Q<=X^{45/89-epsilon}`, plus other unbalanced ranges.

This is a useful counterfactual numerical comparison but does not solve G137: after selecting the modulus/small prime `p`, the needed coefficient is `1_P((N-n)/p)`, which depends on both the variable `n` and the modulus `p`. It is not a separated `beta_n` sequence. Removing that dependence is exactly the illegal quotient-selector deletion identified in G126/G131, now in its simplest prime-quotient form.

Numerically, Wright's `7/90=0.07777...` would only touch a strict subband of `rho<1/11.49` even in a favorable orientation; `rho=1/10` and `rho=1/6` are outside that particular short-factor range. The interface fails before this numerical restriction matters.

## 9. Modern direct prime-product additive theorem: Li–Liu (1+1.9)

Primary arXiv statement verified: Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224 (2026).

They prove that every sufficiently large even `N` has

\[
N=p+rq,
\qquad r=1\ \text{or prime},
\qquad r\le q^{0.9},
\]

with `p,q` prime. This is genuinely fixed-target and genuinely prime-plus-prime-product.

However, it is an existence / weighted-sieve conclusion, not a dyadic distribution theorem for the small prime factor `r`, and not a logarithmic first moment. For a main-scale G137 shell `r=N^rho`, `q=N^{1-rho+o(1)}`, the condition is

\[
\rho\le 0.9(1-\rho)
\iff \rho\le 9/19\approx0.47368.
\]

Thus every G137 band `rho<=1/3` is fully compatible with `(1+1.9)`. The theorem neither excludes the negative shell nor gives its mass by `rho`; it therefore cannot be multiplied by `S(N)-log r` to close `(2.3)`.

## 10. Ternary-prime theorems do not match the multiplicative support

Classical/modern Vinogradov-type ternary prime theorems concern additive support `N=p1+p2+p3`. G137 has `N=n+pq`. There is no legal change of variables turning the product `pq` into an independent additive prime while preserving its dyadic small-factor information. Among the audited primary theorem families, no theorem statement was found that supplies the fixed-target asymptotic `(2.1)` uniformly over the needed `rho` bands with a retained `p`-moment.

This is a literature-interface conclusion, not a claim that such a theorem is impossible in principle.

## 11. Logarithmic scale audit

For fixed odd `p\nmid N`, the two residual prime forms in `q` are

\[
q,\qquad N-pq.
\]

The local two-linear-form singular factor computed in G122 is

\[
\mathfrak S_p(N)
=\mathfrak S(N)\frac{p-1}{p-2}
=(1+o(1))\mathfrak S(N)
\tag{11.1}
\]

for `p\asymp N^rho`.

A standard positive upper-sieve treatment of a single multiplicative `p`-shell therefore has the natural unweighted scale

\[
A_N(P;W)\ \text{(upper envelope)}\asymp_{\rho,W}
\frac{\mathfrak S(N)N}{\log P\,\log(N/P)},
\tag{11.2}
\]

and multiplying by `log p\asymp rho logN` gives the signed/derivative scale

\[
\asymp_{\rho,W}\frac{\mathfrak S(N)N}{\log N}.
\tag{11.3}
\]

Equations `(11.2)`–`(11.3)` are scale diagnostics/standard sieve envelopes, not an asserted Hardy–Littlewood asymptotic for the actual shell.

On Route010's extremizing even primorial targets,

\[
\mathfrak S(N)\sim e^\gamma\log\log N,
\]

while the available global reserve is only of order

\[
(e^\gamma+o(1))\frac{N}{\log N}.
\]

Thus even a one-shell positive termwise bound retaining the full local factor misses the desired uniform reserve by a `log log N` factor on extremal targets. A fixed exponent interval contains `Theta(log N)` multiplicative shells, so termwise positive control is still farther from a global signed closure. This independently confirms that a mere count/upper-sieve theorem is not enough: one needs either a sharp fixed-target prime-product asymptotic that can be coupled across cells, or a direct signed cancellation theorem.

## 12. Special-rho ledger

### A. `0<rho<1/11.49`

- Route coefficient: `S(N)-log p<0` for fixed `rho>0`.
- Wu/Runbo main-scale semiprime certificate: exact weight `0`.
- `p<N^{0.0871}<N^{1/2}`, so first-prime AP distribution is not the bottleneck.
- ABL handles fixed-target `tau(N-n)` but not prime quotient.
- Wright can numerically touch only part of the band in one unbalanced regime, but still has the wrong separated dependency graph.
- No audited theorem yields `(2.1)` or `(2.3)` uniformly for every fixed even `N`.

### B. `rho` near `1/10`

- Exact Wu/Runbo weight: `1` because `1/11.49<0.1<1/6.18`.
- Maynard's `x^{1/10}` factor is a factorization scale of a large AP modulus, not the G137 selected prime factor with a prime quotient.
- Runbo's newer AP minorants do not repair the quotient-prime dependency.
- Li–Liu `(1+1.9)` permits this geometry but does not distribute representations by `rho`.
- First failure remains `(3.3)`, not a numerical exponent shortage.

### C. `rho=1/6`

- Exact Wu/Runbo weight: `2` because `1/6.18<1/6<g`.
- This is the clean G123 survivor `p\asymp N^{1/6}`, `q\asymp N^{5/6}`.
- Modulus `p=N^{1/6}` is far below Bombieri–Vinogradov's square-root range; improving prime AP level is irrelevant to the first obstruction.
- Wright's representative `7/90` and `101/630` short-factor cutoffs are below `1/6` in the corresponding direct regimes.
- Li–Liu `(1+1.9)` permits it but provides no dyadic `p`-moment.
- No closure found.

## 13. Strongest legal conclusion and weakest missing theorem

The strongest fixed-target near-hit found is ABL's power-logarithmic asymptotic for the *divisor average* `sum Lambda(n) tau(N-n)`. It proves that long fixed shifts themselves are tractable. The strongest direct prime-product existence near-hit is Li–Liu `(1+1.9)`. Neither controls the selected prime quotient dyadically.

A clean sufficient new input would be a theorem of the following type, uniformly for every sufficiently large even `N` and for `P=N^rho` in the relevant compact `rho` ranges:

\[
A_N(P;W)=\mathcal M_N(P;W)+
O_A\!\left(\frac{N}{(\log N)^A}\right),
\tag{13.1}
\]

with an explicit local main term and uniformity strong enough to Stieltjes-sum in `p` against `log p`. Even `(13.1)` would not by itself prove the parent Goldbach route: because `(2.4)` makes each such shell genuinely negative, one must then exhibit compensating signed mass in other Buchstab/`Omega` cells.

More directly useful would be a parity-sensitive fixed-target inequality for the exact signed shell/cross-cell combination, with the singular-factor loss cancelled before taking absolute values, e.g. a bound for `(2.3)` whose constants are summable within the Route069/Route010 global reserve. None of the audited AP/Chen/Titchmarsh theorems has this form.

## 14. Audit disposition

- Fixed adversarial `N` itself: **not the first obstacle** (ABL handles a dual Titchmarsh fixed shift; Li–Liu is fixed-target).
- Prime `n=N-pq` in an AP modulo selected `p<=N^{1/3}`: **not the first obstacle** (already below BV range).
- Extra requirement `q=(N-n)/p` prime while retaining `p` dyadically: **first exact interface failure**.
- `rho<1/11.49`: additionally invisible to the Wu/Runbo semiprime certificate (`w=0`).
- `rho≈1/10`: Maynard exponent match is **not** a legal theorem match; Wu weight `1`.
- `rho=1/6`: survives; Wu weight `2`.
- Current direct `(1+1.9)` theorem: **permits all these geometries but supplies no dyadic/signed moment**.
- Termwise positive upper sieve: **retains `S(N)` and misses the extremal global reserve**.
- G137 closure with current audited theorem interfaces: **NO**.
- Goldbach conjecture: **OPEN**.
