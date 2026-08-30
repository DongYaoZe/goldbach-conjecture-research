# G296 TRACE — primary-source mining for one-toggle prime-radical correlations

Date: 2026-08-30
Durable child: `goldbach-g296-260830`
LWS logical session: `s_7ccc2682e6a59d4b5a173d56`
Status: source audit complete; negative theorem-interface result plus exact algebraic reformulation. Goldbach remains OPEN.

## 0. Independence / write-scope record

I read, independently, the following project-level sources:

- `tasks/G296.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_116_*.md` through `synthesis/PARENT_ROUTE_126_*.md`.

I did **not** read sibling child `RESULT.md` or `TRACE.md` files. The only project files written by this child are under `outputs/G296/`.

The task is narrowly H4 in Route126: the one-toggle first-log-moment boundary supported on

\[
R<s_R(y)\le R^2,
\qquad R=\exp((\log\log(3N))^3),
\]

with every even target `N` fixed and adversarial.

## 1. Exact project target recovered before literature matching

Route123 defines

\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q
\]

and gives, if `u=u_R(y)` is the full `R`-smooth prime-power part and `v=v_R(y)=y/u`,

\[
D_R(y)=\mu(v)\left[
\mu(u)1_{u\le R}\log u+
\sum_{s\mid u,\ s\le R}\mu(s)\Lambda(u/s)
\right].
\tag{T1}
\]

It follows exactly that `D_R(y)=0` on `s_R(y)<=R`, and `D_R(y) != 0` only if `R<s_R(y)<=R^2`.

### 1.1 Pivotal-prime expansion

On the boundary `s_R(y)>R`, the first term in (T1) vanishes. A nonzero term of the second sum has

\[
u/s=\ell^e,\qquad \ell\le R\text{ prime},\quad e\ge1.
\]

Because `mu(s)!=0`, `s` is squarefree. If `ell|s`, then `rad(u)=s<=R`, contrary to the boundary condition. Hence `(s,ell)=1`, and

\[
\operatorname{rad}(u)=s\ell,
\qquad s\le R<s\ell\le R^2.
\]

Thus the exact coefficient is

\[
\boxed{
D_R(y)=
\sum_{\ell\le R\atop \ell\ \mathrm{prime}}(\log\ell)
\sum_{e\ge1}
\sum_{\substack{s\le R,\ \mu^2(s)=1\\(s,\ell)=1,\ s\ell>R}}
\mu(s)\mu(v)
1_{\{y=s\ell^e v,\ P^-(v)>R\}}.
}
\tag{T2}
\]

The prime-power exponent `e>=1` is part of the exact formula and must not be dropped.

Since `Lambda=mu*log`, Route123's theorem-facing correlation is also exactly

\[
\mathcal B_1(N)=\sum_{y<N}D_R(y)\Lambda(N-y),
\tag{T3}
\]

hence

\[
\boxed{
\mathcal B_1(N)=
\sum_{\ell\le R}(\log\ell)
\sum_{e\ge1}
\sum_{\substack{s\le R,\ \mu^2(s)=1\\(s,\ell)=1,\ s\ell>R}}
\mu(s)
\sum_{\substack{v<N/(s\ell^e)\\P^-(v)>R}}
\mu(v)\Lambda(N-s\ell^e v).
}
\tag{T4}
\]

This is the exact object used for theorem matching. The desired Route123 scale is `B_1(N)=o(N)`.

### 1.2 Finite exact checker

An in-memory Python checker compared (T1) and (T2) coefficient-by-coefficient, representing every logarithm as a formal prime-log basis vector rather than floating-point numbers. It checked all boundary `y<=30000` for `R=3,5,7,11,13`. Results:

```
R=3: PASS
R=5: PASS
R=7: PASS
R=11: PASS
R=13: PASS
```

No project checker file was created, so the child write scope remains `outputs/G296/` only.

## 2. Primary-source theorem audit

The scan was deliberately restricted to primary papers/manuscripts close to (T4): shifted-prime Möbius correlations; convolution-type Bombieri–Vinogradov with external coefficients; and well-factorable/dispersion prime-AP theorems in which a distinguished factor creates an averaging family.

### 2.1 Jared Duker Lichtman, *Averages of the Möbius Function on Shifted Primes*

Primary source: arXiv:2009.08969v2 (2021); *Quarterly Journal of Mathematics* 73 (2022), 729–757, DOI 10.1093/qmath/haab054.

- **Theorem 1.1, printed p.1.** If `H<X` and `log H/log_2 X -> infinity`, then
  \[
  \sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|=o(H\pi(X)).
  \]
  If `H=X^theta`, it gives a quantitative `log^{1/3-delta}` saving.
- **Theorem 1.3, printed p.2.** For `(log X)^300 < H < X`, `H=(log X)^{psi(X)}`, fixed distinct integer tuple `A={a_1,...,a_k}`, and `m,k>=1`,
  \[
  \sum_{h_1,...,h_m\le H}
  \left|\sum_{n\le X}
  \prod_{j=1}^m\mu(n+h_j)
  \prod_{i=1}^k\Lambda(n+a_i)
  \right|
  \ll
  \frac{XH^m}{\min\{\psi(X)^m,(\log X)^{m/3-\delta}\}}.
  \]
- **Theorem 6.2.** The technical theorem allows a fixed moderate-growth, sieve-amenable `G(n)` but retains the same additive-shift architecture `mu(n+h_j)`; the outer shift is averaged and the base `n` is common.

**Why this is genuinely close.** It is an unconditional `mu`–`Lambda` correlation theorem and the allowed additive averaging family can be as short as `H=(log X)^{psi(X)}` with `psi(X)->infinity`. Our `R` satisfies

\[
\frac{\log R}{\log\log N}=(\log\log N)^2\to\infty,
\]

and eventually `R>(log N)^300`. So *family length is not the obstruction*.

**First exact obstruction.** (T4) averages a **multiplier/dilation**:

\[
\sum_v\mu(v)\Lambda(N-qv),\qquad q=s\ell^e,
\]

whereas Lichtman averages an **additive translation** `mu(n+h)` with a common base variable. Setting `n=qv` gives `mu(n/q)` on a moving congruence class `n=0 (mod q)`, not `mu(n+h)`. Setting `p=N-qv` gives `mu((N-p)/q)`, again not an additive translate. The required `G` would depend on the outer `q/h`, which Theorem 6.2 does not permit. Therefore the theorem cannot be applied to (T4), even though the available averaging length is ample.

No residue-primitivity issue arises in this theorem; the failure is earlier and structural.

### 2.2 Pan–Ding–Wang mean-value theorem (primary author restatement)

Primary author manuscript: Yuan Wang, *Goldbach Problem*, Mathematische Arbeitstagung 1979, Bonn, **Theorem 2, author p.5**; it cites the original Pan–Ding–Wang paper, *Sci. Sinica* 18 (1975), 599–610, DOI 10.1360/YA1975-18-5-599.

The theorem is a convolution-type Bombieri–Vinogradov statement with an **arbitrary bounded coefficient** `|f(l)|<=1`, maximum over `y<=x`, and maximum over primitive residue classes, for moduli

\[
q\le x^{1/2}(\log x)^{-B}
\]

with the `l` interval above a polylogarithmic lower threshold. In modern notation its core is the error in

\[
\sum_l f(l)
\sum_{lp\le y\atop lp\equiv a\pmod q}1
\]

uniformly over `(a,q)=1`.

This is important because it shows that **arbitrary bounded coefficients on a long convolution factor plus every primitive residue** are available at the classical square-root modulus level.

**First exact obstruction.** Its geometry is multiplicative `l p ≡ a (mod q)`, not the fixed reflection `p=N-qv` with a Möbius quotient `v`. Trying to assign the pivotal precursor `s` to `l` produces `s p ≡ N (mod ell^e)`, which is not equivalent to `p=N-s ell^e v`. Thus even this unusually flexible coefficient theorem does not match (T4).

A second obstruction is that it is primitive: `(a,q)=1`. In a recasting with `a=N`, all layers with `(N,q)>1` would have to be restored separately.

### 2.3 Zhiwei Wang, *Sur les plus grands facteurs premiers d'entiers consécutifs*

Primary source: arXiv:1706.02980; *Mathematika* 64 (2018), 343–379.

- **Proposition 2 in the arXiv version, printed pp.11–12** (journal numbering is shifted): for fixed nonzero integer `a`, well-factorable `lambda(q)` of level `Q=x^{4/7-epsilon}`, and a long `l` interval, the weighted sum of prime-progression errors for the product `lp` is `O_{a,A,epsilon}(x/log^A x)`.
- **Lemma 3.3, printed p.13** restates the Pan–Ding–Wang root-level result with arbitrary bounded `f(l)` and full maximum over primitive residue classes.

**Obstruction.** The `4/7` gain requires well-factorability in the modulus weight and the implied constant depends on the fixed residue `a`. Neither is legal for the adversarial growing target `a=N`. The root-level arbitrary-`f` lemma is uniform in the residue, but still has the wrong product-congruence geometry described above.

### 2.4 James Maynard, *Primes in arithmetic progressions to large moduli II: well-factorable estimates*

Primary source: arXiv:2006.07088; Memoirs AMS 306 (2025), no.1543.

- **Theorem 1.1, printed p.2.** For fixed `a in Z` and a **triply well-factorable** weight of level `Q<=x^{3/5-epsilon}`, the signed weighted prime-AP error is `O_{a,A,epsilon}(x/log^A x)`.
- **Theorem 1.2, printed p.3.** For fixed `a` and upper-bound well-factorable linear-sieve weights, level `D<=x^{7/12-epsilon}` is allowed with arbitrary logarithmic saving.

**Obstruction.** The residue is fixed, not `a=N`, and (T4)'s threshold crossing `s<=R<s ell` with the independent sign `mu(s)` is not supplied as a triply well-factorable or linear-sieve modulus weight. Replacing it by an upper-bound sieve weight would lose exactly the sign whose cancellation is sought. Finally, the theorem controls unweighted primes in a residue class; it does not attach `mu((N-p)/q)`.

### 2.5 James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*

Primary source: arXiv:2006.08250.

- **Theorem 1.1, printed p.3.** Gives complete primitive-residue uniformity for specially factorized moduli slightly beyond `x^{1/2}`, with a weaker error scale.
- **Theorem 1.2, printed p.3.** Gives strong logarithmic error for `q=q1 q2 q3` in an explicit factor-size regime, with residue variation constrained through a common congruence class in part of the factorization.
- **Theorem 1.3, printed p.4.** Gives a prime minorant uniform in all primitive residues for a two-factor modulus regime.

This paper matters because it demonstrates that the **growing target residue itself is not an absolute barrier** for plain prime-AP problems when the modulus has the required factor geometry.

**Obstruction.** The theorem still estimates a prime progression, not the quotient-weighted correlation `mu(v)Lambda(N-qv)`. The convenient factors live at fixed power scales (e.g. around the published `x^{1/10}` / `x^{2/5}` ranges), whereas the distinguished pivotal prime is `ell<=R=N^{o(1)}`. At `e=1`, `q=s ell<=R^2` is already far below ordinary BV's modulus ceiling; extra distribution exponent does not address the hard coefficient.

### 2.6 Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*

Primary source: arXiv:2309.08522.

- **Corollary 1.5, printed p.3.** Fixed nonzero residue `a`, triply well-factorable weights, exponent `<66/107`.
- **Theorem 1.7, printed p.4.** In addition to the small-`a` regime, it gives a genuinely **uniform** result for `|a|<x^{1+epsilon}` with triply well-factorable weights to exponent
  \[
  \vartheta_1=(5-\theta_{\rm spectral})/8-\epsilon.
  \]
  With Kim–Sarnak `theta_spectral<=7/32`, this is `153/256-epsilon`.

This is the cleanest primary theorem found that allows a residue as large as our adversarial `N` while retaining a strong large-modulus prime-AP estimate.

**Obstruction.** It still requires primitive residue `(a,q)=1`, triply well-factorable modulus weights, and has **no Möbius quotient coefficient**. Consequently it cannot estimate the inner sum of (T4). This is a coefficient/geometry mismatch, not an exponent shortfall.

### 2.7 Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*

Primary source: arXiv:2505.00653v2 (2025).

- **Theorem 1.3, printed p.2.** For fixed nonzero `a`, triply well-factorable weights reach `Q<=x^{5/8-epsilon}`; upper-bound well-factorable linear-sieve weights reach `Q<=x^{3/5-epsilon}`, with arbitrary logarithmic saving.
- **Remark / discussion, printed p.4.** The author notes that analogous large-`a` results should be possible and discusses what exponent one expects; this is not stated as the theorem needed here.

**Obstruction.** Strongest exponent in this cluster, but the theorem as stated has fixed `a`, and the same triply-well-factorable/plain-prime mismatch remains. No pivotal-prime coefficient of the form in (T4) is allowed.

### 2.8 Zhiyuan Yang, *Convolution-type Bombieri–Vinogradov theorem with well-factorable weights, and its applications*

Primary source: arXiv:2608.13299v1, submitted 13 Aug 2026.

This is the closest **dispersion/sieve architecture** found in the 2026 literature.

The paper's equation (1.2), printed p.2, studies an outer divisor-bounded coefficient `gamma_d`, a well-factorable modulus weight `lambda_q`, and the error in a long product convolution

\[
\sum_{l\sim L}\sum_{p<x/l\atop lp\equiv a\pmod{qd}}1,
\]

with `(a,dq)=1`.

- **Theorem 1.1, printed p.3.** At `d=1`, permits arbitrary well-factorable `lambda_q` up to a piecewise exponent `L(nu)` (always at least the classical `4/7` well-factorable strength in the stated range); the upper linear-sieve variant has its own improved exponent.
- **Theorem 1.2, printed p.4.** For `D=x^theta`, `L=x^nu`, `0<theta<nu-epsilon`, permits a divisor-bounded outer `gamma_d` and a well-factorable `lambda_q` up to the paper's explicit `L(theta,nu)-epsilon`; the upper-sieve variant uses `max(L(theta,nu),3/5-6theta/5)`.

**Why it is close.** Unlike the older prime-AP theorems, it genuinely accommodates an *external signed divisor-bounded family*; in principle `gamma_d=mu(d)` is within the coefficient-size hypothesis. This is exactly the kind of theorem one would hope might exploit a distinguished factor before Cauchy.

**First exact obstructions, in order.**

1. The theorem is stated with implied constant depending on a **fixed** residue `a`; setting `a=N` is not justified.
2. It requires `(a,dq)=1`; nonprimitive gcd layers are outside the theorem.
3. The arithmetic relation is the product congruence `lp≡a (mod dq)`, not `p=N-s ell^e v` with `mu(v)`.
4. The paper's theorem does not grant an arbitrary pivotal threshold coefficient on `l`; the outer flexibility is in `gamma_d` plus a well-factorable modulus weight.
5. Paying separately for every `(s,ell)` would destroy the intended signed aggregate and incurs a raw family count too large for a fixed logarithmic saving (see the ledger below).

So Yang's theorem is the best architectural near-miss found, but it does not yield a nonempty positive region for (T4).

## 3. Full family / exponent ledger

Let `L=log N`. Then

\[
R=\exp((\log\log(3N))^3)=N^{o(1)},
\qquad \log R\asymp(\log\log N)^3.
\]

### 3.1 Raw pivotal-family count cannot be paid

There are at most `R*pi(R)` pairs `(s,ell)` before threshold and coprimality restrictions. Thus

\[
\#\{(s,\ell)\}\le R^{2+o(1)}
=\exp((2+o(1))(\log\log N)^3).
\]

For every fixed `A`, this eventually exceeds `(log N)^A=exp(A log log N)`. Therefore a theorem giving `L^{-A}` for each pair separately does **not** close the aggregate. This rules out a hidden termwise/localized use of an arbitrary-log theorem.

### 3.2 Natural harmonic family cost is small enough — if a theorem preserves it

For the `e=1` layer, the multiplier is `q=s ell`, and

\[
\sum_{\ell\le R}\frac{\log\ell}{\ell}
\sum_{R/\ell<s\le R}\frac1s
\ll \sum_{\ell\le R}\frac{(\log\ell)^2+O(\log\ell)}{\ell}
\ll (\log R)^2.
\tag{T5}
\]

Thus a theorem whose error naturally comes with `1/q`-type density and which permits the **signed aggregate before localization** could absorb the whole boundary family at poly-`log R` cost. None of the audited theorems supplies this exact interface.

For `e>=2`,

\[
\sum_{\ell\le R}(\log\ell)
\sum_{e\ge2}\ell^{-e}
\sum_{R/\ell<s\le R}s^{-1}
\ll \sum_{\ell}\frac{(\log\ell)^2+O(\log\ell)}{\ell^2}
\ll 1.
\tag{T6}
\]

This says the higher-prime-power outer family is harmonically summable. It does **not** prove its correlation is `o(N)`; at the natural main scale it can still be `O(N)`, so cancellation remains necessary.

### 3.3 `e=1` versus `e>=2` modulus geometry

- For `e=1`, `q=s ell<=R^2=N^{o(1)}`. Consequently the numerical modulus level is nowhere near the BV barrier. A theorem whose only novelty is an exponent of distribution beyond `1/2` is addressing the wrong bottleneck.
- For `e>=2`, the radical remains `s ell<=R^2`, but the numerical multiplier `s ell^e` can be much larger, even a fixed power of `N`. These layers cannot be silently merged into the subpower-modulus case. They are sparse/harmonically summable but still require a signed estimate or a separate rigorous endpoint deletion.

### 3.4 Coefficient size

From (T2), if `u_R(y)` is squarefree then all contributing pivotal logs sum to at most `log rad(u_R(y))<=2 log R`; if it is not squarefree, a nonzero term forces all repeated small-prime power into a single pivotal prime and contributes at most `log R`. Hence

\[
\boxed{|D_R(y)|\le 2\log R.}
\tag{T7}
\]

This is useful for future norm bookkeeping but is not by itself enough for `B_1(N)=o(N)`.

## 4. Primitive / nonprimitive layers

Any translation of (T4) into a prime progression writes

\[
p=N-qv\quad\Longrightarrow\quad p\equiv N\pmod q.
\]

Maynard/Pascadi/Lichtman-large-modulus/Yang prime-AP theorems impose primitive residue conditions such as `(N,q)=1` (or `(a,dq)=1`). The pivotal family does not ensure this. Because `N` is fixed and adversarial, the layers

\[
g=(N,s\ell^e)>1
\]

must be restored, not discarded by phrase. On actual prime support, `g|p` strongly restricts `p`; with `Lambda` one also has prime-power cases. I did not use this observation to delete the layer because a complete aggregate endpoint/prime-power ledger would be required. Thus **nonprimitivity remains an explicit secondary obstruction** to importing the AP theorems.

Lichtman's shifted-prime correlation theorem avoids this particular issue, but fails earlier because its averaging variable is additive.

## 5. Route126 q=1 / b=2 guardrail

No ordinary `q`-localization or positive Cauchy/BDH step is used here.

The exact operation that creates (T2) is the signed divisor recombination defining `D_R`. As Route123 proves, the derivative coefficient vanishes on selector-retained fibers; therefore the one-toggle boundary itself does not contain the upstream `q=1` selector atom as a separately localizable term.

This does **not** evade Route126 for the original master core. If one expands the upstream `c_R(q)` family and asks for a theorem uniform under ordinary `q` localizers, Route121/126 immediately isolates `q=1`, and ordinary slope localization can isolate `b=2`. Likewise, estimating (T4) separately for every multiplier `s ell^e` loses the exact `mu(s)` aggregate and incurs the raw `R^{2+o(1)}` family count. The only theorem interface that could be genuinely weaker is one that keeps the single pivotal boundary aggregate signed before any positive norm.

## 6. Source-audit conclusion

I found **no unconditional primary theorem** that gives the required

\[
\mathcal B_1(N)=o(N)
\]

for every fixed even `N`.

The nearest results fail for precise, different reasons:

1. **Lichtman 2022 shifted primes:** right `mu`–`Lambda` correlation and sufficiently short averaging length, but the average is an additive shift, not the pivotal multiplier/dilation.
2. **Yang 2026 convolution BV:** right idea of a signed external coefficient plus factorable dispersion, but fixed residue, primitive product congruence, and no Möbius quotient / pivotal-threshold multiplier.
3. **Pan–Ding–Wang:** even allows arbitrary bounded long-factor coefficients and uniform primitive residue at root level, but product-congruence geometry is wrong.
4. **Lichtman 2023 large-modulus uniform residue:** repairs the adversarial large residue for plain primes, but has triply well-factorable modulus weights and no quotient Möbius coefficient.
5. **Maynard/Pascadi:** stronger modulus exponents are not useful for the `e=1` boundary because its modulus is already subpower; their coefficient/residue hypotheses do not match.

The **first theorem-level obstruction is averaging geometry / coefficient placement, not the modulus exponent of distribution**. A plausible missing theorem would have to keep `N` fixed while averaging the threshold-crossing pivotal multiplier *before* Cauchy and retain the Möbius signs in both `s` and `v`.

Goldbach remains OPEN.


## 7. Exact parameter addendum for the two closest theorem interfaces

This addendum records the published parameter functions rather than only their headline exponent, so that later parent synthesis need not reconstruct them from a survey.

### 7.1 Yang 2026, Theorems 1.1–1.2: exact level functions

In equation (1.2) on printed p.2, Yang assumes `L=x^nu`, `D=x^theta`, divisor-bounded `gamma_d` and `lambda_q`, support `d~D`, `q<=x^{mathcal L(theta,nu)-epsilon}`, `(a,dq)=1`, and `lambda` well-factorable at the stated level. The implied constant is `<<_{epsilon,A,a}`: `a` is fixed, not averaged and not allowed to grow in the theorem statement.

For Theorem 1.1 (printed pp.3–4), the exact well-factorable exponent is

\[
\mathcal L(\nu)=
\begin{cases}
5/8-189\nu/200,&\epsilon<\nu\le25/441,\\
4/7,&25/441\le\nu\le1/7,\\
1/2+\nu/2,&1/7\le\nu\le1/6,\\
1-5\nu/2,&1/6\le\nu\le6/35,\\
4/7,&6/35\le\nu\le3/14,\\
1/2+\nu/3,&3/14\le\nu\le25/94,\\
32/39-34\nu/39,&25/94\le\nu\le2/7,\\
2/5+3\nu/5,&2/7\le\nu\le3/8,\\
1/4+\nu,&3/8\le\nu\le1/2,\\
1/2+\nu/2,&1/2\le\nu\le1.
\end{cases}
\]

For the upper-bound well-factorable linear-sieve weights,

\[
\mathcal L'(\nu)=
\begin{cases}
5/8-189\nu/200,&\epsilon<\nu\le5/189,\\
3/5,&5/189\le\nu\le1/3,\\
\mathcal L(\nu),&1/3\le\nu\le1.
\end{cases}
\]

Thus `mathcal L(nu)>=4/7` and `mathcal L'(nu)>=3/5` in the stated ranges.

For Theorem 1.2 (printed p.4), `0<theta<nu-epsilon` and

\[
\mathcal L(\theta,\nu)=
\begin{cases}
\max\{\mathcal L_1,\mathcal L_2,\mathcal L_3,\mathcal L(\nu)-\theta\},&\epsilon<\nu\le3/8,\\
\mathcal L(\nu)-\theta,&3/8\le\nu\le1,
\end{cases}
\]

where

\[
\mathcal L_1=\min\left(93/136-157\nu/136,\ 5/8-189\nu/200-11\theta/200\right),
\]
\[
\mathcal L_2=\min\left(1-5\theta/2,\ 1/2-\theta/2\right),
\]
\[
\mathcal L_3=\min\left(1-\nu-2\theta,\ 2/5+3\nu/5-2\theta/5\right).
\]

For upper-bound linear-sieve weights,

\[
\mathcal L'(\theta,\nu)=
\max\left(\mathcal L(\theta,\nu),\ 3/5-6\theta/5\right).
\]

The actual averaging variables are `d`, the well-factorable modulus factor `q`, the long convolution factor `l`, and primes `p`; the target residue `a` is fixed. There is **no theorem-level average over a distinguished pivotal prime ell** of the Route123 threshold form `s<=R<s ell`, and no coefficient `mu((a-p)/(s ell^e))`.

### 7.2 Lichtman 2022, technical Theorem 6.2: exact coefficient hypothesis

Theorem 6.2 of *Averages of the Möbius Function on Shifted Primes* assumes `A>5`, `delta>0`,

\[
(\log X)^{40A}<H<X,
\]

and the sifted set `mathcal S=mathcal S(X,H,A,delta)` defined in that paper. The auxiliary function `G:N->C` must satisfy the precise second-moment bound

\[
\sum_{n\le X}|G(n)|^2\ll X(\log X)^{A/20}.
\]

It then bounds

\[
\sum_{h_1,\ldots,h_m\le H}
\left|\sum_{n\le X}G(n)\prod_{j=1}^m\mu(n+h_j)\right|
\]

by a sifted exceptional contribution plus `m X H^m/(log X)^{A/40}`. The essential point for G296 is that `G` is one function of `n`, while **all outer averaging enters as additive translations in the Möbius arguments**. To encode (296.2), one would need a family `G_q` containing the moving progression/division constraint `n≡0 (mod q)` and `mu(n/q)`, so the theorem's coefficient hypothesis is not preserved by the attempted substitution.

### 7.3 Lichtman 2023, Theorem 1.7: exact fixed-target uniformity

For a triply well-factorable `lambda_q`, Theorem 1.7 (printed p.4) gives two statements:

\[
\vartheta=\frac{5-4\theta_{\rm spectral}}{8-6\theta_{\rm spectral}}-\epsilon,
\qquad
\sup_{0<|a|<x^\epsilon}
\left|\sum_{q\le x^\vartheta,(a,q)=1}\lambda_q E(x;q,a)\right|
\ll_{A,\epsilon}\frac{x}{(\log x)^A},
\]

and, crucially,

\[
\vartheta_1=\frac{5-\theta_{\rm spectral}}8-\epsilon,
\qquad
\sup_{0<|a|<x^{1+\epsilon}}
\left|\sum_{q\le x^{\vartheta_1},(a,q)=1}\lambda_q E(x;q,a)\right|
\ll_{A,\epsilon}\frac{x}{(\log x)^A}.
\]

With Kim–Sarnak `theta_spectral<=7/32`, the latter reaches `153/256-epsilon`. This explicitly confirms that `a=N~x` can be kept adversarial in a **plain primitive prime-AP** theorem. The failure for G296 therefore cannot be blamed merely on the growth of `N`: it is the additional quotient Möbius coefficient and pivotal multiplier family that are outside the theorem.


## 8. Freeze / completion record

`RESULT.md` was finalized and then marked read-only before hashing.

- Frozen RESULT SHA-256: `c0aa5670f77417084eb614cf72946f592b287496b4d87f153bc90230e99eb13f`
- Frozen RESULT size at hash time: 10257 bytes.
- Project write-scope basis: `outputs/G296` did not exist at the pre-write check; all project-mutating calls in this logical session targeted only `outputs/G296/TRACE.md` and `outputs/G296/RESULT.md`. The finite checker ran in memory and created no project file. LWS registry/session writes occurred only in the separate LWS supervisor workspace as required by the child protocol.
- No Lean/lake command and no push was run.

A final filesystem/hash/read-only check is performed after this TRACE append; RESULT is not modified after the freeze hash.
