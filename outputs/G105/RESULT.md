# G105 RESULT — independent hostile audit of Route059 fixed-power foundations

Date: 2026-08-31

Status: **Route059 foundations survive, with an important uniformity qualification.**

No proof or counterexample to binary Goldbach is claimed here.

## Executive verdict

I independently rechecked the fixed-power variable-hyperbola architecture requested in `tasks/G105.md`, without reading G97 or G98. The main conclusions are:

1. **Low-divisor side survives for every fixed `0 < eta < 1/2`.** For
   \[
   \alpha=N^\eta,
   \]
   Huang–Li's low-divisor coefficient/Euler-product lemma is valid for every fixed positive `eta`, while the actual prime-progression error is unconditionally classical-Bombieri–Vinogradov-small as long as `eta<1/2`. Thus
   \[
   S_1(N^\eta)=\mathfrak S(N)N+O_{A,\eta}(N/\log^A N)
   \]
   is supported by the source-level proof.

2. **The word “uniform” must be qualified.** Huang–Li's Lemmas 1 and 2 assume
   \[
   \log N\ll \log R.
   \]
   When `R=N^eta`, this is valid for each fixed `eta>0`, with constants/thresholds allowed to depend on `eta`. It is **not** a uniform statement as `eta=eta(N)\to0`. In particular `eta=0` is not merely outside the proof: at `alpha=1` the low logarithmic divisor coefficient is identically zero, so it cannot tend to `\mathfrak S(N)`.

3. **The exact triangular mean remains arbitrary-log-small after the small-`x_m` split.** For any fixed
   \[
   0<\delta<1-\eta,
   \]
   the range `x_m>=N^delta` is handled by Huang–Li/Goldston–Yıldırım Lemma 1, and the range `x_m<N^delta` has length `O(N^{eta+delta})`, hence is power-negligible. Therefore
   \[
   M_\triangle(N;N^\eta)
   =-\mathfrak S(N)C_\mu(N)+O_{A,\eta}(N/\log^A N).
   \]
   This mean calculation alone actually needs only `eta<1` plus a fixed positive `delta<1-eta`; the restriction `eta>0` comes from the coefficient/end-point machinery elsewhere in Route059.

4. **Route011's repaired coprime AP main term still cancels with lower endpoint `alpha=N^eta`.** The corrected `V_N(R)` partial sum tends to `-\mathfrak S(N)`, not zero. At fixed positive `eta`, every nonempty endpoint in the high-`k` block is at least `N^eta`, so Huang–Li Lemma 2 applies at all endpoints and the common `-\mathfrak S(N)` cancels exactly in the differences. The accompanying `U_N` endpoint terms are arbitrary-log-small by partial summation from the same `V_N` asymptotic (or equivalently the same zero-free-region coefficient argument). Thus the repaired high-`k` BV wedge survives unchanged.

5. **The rough squarefree-composite physical zero is exact.** If `m` is squarefree composite and `P^-(m)>alpha`, then the only divisor `d<=alpha` is `1`, whose logarithm is zero. Hence `W_low=0`; since `Lambda(m)=0`, also `W_high=0`. This is pointwise algebra, with no analytic hypothesis and no `eta>0` requirement beyond the chosen `alpha>=1`.

6. **The counterexample prime-complement bookkeeping is valid.** A prime complement `m>N^eta` has physical high coefficient `log m`. On a Goldbach counterexample, if the outer von Mangoldt factor `Lambda(N-m)` is nonzero then `N-m` cannot be prime; it is therefore a proper prime power (the case `1` has `Lambda(1)=0`). There are `O(sqrt N)` proper prime powers up to `N`, so these prime-complement terms contribute only `O(sqrt N log^2 N)` (the project-wide coarser `O(sqrt N log^3 N)` is also safe). Proper-prime-power **complements** are separately removed by the squarefree `mu^2` reduction with the same power-negligible scale.

The sharp combined range for the architecture audited here is therefore
\[
\boxed{\text{fixed }0<\eta<\frac12.}
\]
No stronger lower bound such as `eta>=1/100` is needed. The strict upper bound `eta<1/2` is the real limitation of the classical-BV low-divisor proof; the strict lower bound `eta>0` is the real limitation of the fixed-power Huang–Li coefficient/end-point completion.

---

## 1. Sources and independence

I used the following project/source material:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G105.md`;
- `synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`;
- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`;
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`;
- `synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md`;
- `outputs/G44/RESULT.md` for the already-identified Route011 coprimality defect and its repaired formula;
- Huang–Li primary TeX at
  `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, SHA-256
  `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`.

The primary source is Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811. The source passages used most heavily are their Lemma 1 (Goldston–Yıldırım), Lemma 2 (`serieslemma`), Lemma `S11`, and the Section 3.1 evaluation of `S_1(alpha)`.

I did **not** read `outputs/G97`, `outputs/G98`, or any G97/G98 result/trace while carrying out this audit.

---

## 2. Low-divisor side at `alpha=N^eta`

Write
\[
S_1(\alpha)=
\sum_{n<N}\Lambda(n)\mu^2(N-n)
\sum_{\substack{d\mid N-n\\d\le\alpha}}
\mu(d)\log(1/d).
\]

Expand
\[
\mu^2(N-n)=\sum_{b^2\mid N-n}\mu(b)
\]
and truncate
\[
B=(\log N)^{A+4}
\]
(or with any additional fixed logarithmic slack).

### 2.1 The `b>B` tail does not deteriorate at small fixed powers

Huang–Li's Section 3.1 gives the coarse absolute bound
\[
T_{b>B}\ll \frac{N(\log N)^4}{B}.
\]
Their derivation enlarges the `d`-range rather than exploiting `d<=alpha`, so this tail is no worse when `alpha=N^eta` is made smaller. After increasing the exponent of `B` if necessary, it is `O_A(N/log^A N)`.

### 2.2 Noncoprime progressions are power-negligible

After truncation, the terms with `(bd,N)>1` are supported on prime powers whose underlying prime divides `N`. Huang–Li bound this by
\[
\alpha B(\log N)^2.
\]
For every fixed `eta<1`,
\[
N^\eta(\log N)^{A+O(1)}=O_{A,\eta}(N/\log^A N)
\]
for sufficiently large `N`. Thus this term places no extra restriction beyond `eta<1`.

### 2.3 Classical BV is enough exactly when `eta<1/2`

For squarefree `b,d`, the prime modulus is
\[
q=[b^2,d]\le \alpha B^2
=N^\eta(\log N)^{2A+8}.
\]
Huang–Li group the `(b,d)` pairs by `q`, losing at most `tau_3(q)`, and then use Cauchy–Schwarz. The same calculation reduces the AP error to a standard maximal prime-distribution sum over `q`.

Fix the desired final saving `A`. Classical maximal Bombieri–Vinogradov gives, with a sufficiently large fixed modulus-loss exponent `C=C(A)`, arbitrary-log saving for
\[
q\le \frac{\sqrt N}{(\log N)^C}.
\]
If `eta<1/2` is fixed, then
\[
N^\eta(\log N)^{2A+8}
\le \frac{\sqrt N}{(\log N)^C}
\]
for all sufficiently large `N`, because the fixed power gap `N^{1/2-eta}` dominates every fixed power of `log N`.

Hence Huang–Li's Section 3.1 error calculation becomes unconditional for every fixed
\[
0<\eta<1/2.
\]

At `eta=1/2`, the displayed worst-case modulus is instead
\[
\sqrt N(\log N)^{2A+8},
\]
which lies on the wrong side of the classical BV boundary. Thus `eta<1/2` is not cosmetic: it is the sharp restriction of this particular classical-BV implementation.

### 2.4 The coefficient Euler product is valid at every fixed positive power

The main coefficient after AP replacement is
\[
\sum_{d\le N^\eta}\mu(d)\log(1/d)
\sum_{\substack{b\le B\\(bd,N)=1}}
\frac{\mu(b)}{\varphi([b^2,d])}.
\]

Huang–Li's Lemma `S11` states, for every fixed `A>0` and every fixed `0<theta<1`,
\[
\sum_{d\le N^\theta}\mu(d)\log(1/d)
\sum_{\substack{b\le B\\(bd,N)=1}}
\frac{\mu(b)}{\varphi([b^2,d])}
=
\mathfrak S(N)+O((\log N)^{-A}).
\]

Their proof is explicit:

1. extend `b` to infinity with an absolute tail;
2. collapse the full `b`-sum to
   \[
   \mathcal A(N)
   \sum_{\substack{d\le N^\theta\\(d,N)=1}}
   \frac{\mu(d)\log(1/d)g_N(d)}{\varphi(d)};
   \]
3. apply their Lemma 2, which gives
   \[
   \mathcal A(N)
   \sum_{\substack{d\le R\\(d,N)=1}}
   \frac{\mu(d)\log(1/d)g_N(d)}{\varphi(d)}
   =\mathfrak S(N)+O(e^{-c\sqrt{\log R}})
   \]
   whenever `log N << log R`.

For `R=N^eta` with fixed `eta>0`,
\[
\log R=\eta\log N,
\]
so the hypothesis holds with an implied constant depending on `eta`, and
\[
e^{-c\sqrt{\log R}}
=e^{-c\sqrt\eta\,\sqrt{\log N}}
=O_{A,\eta}((\log N)^{-A})
\]
for every fixed `A`.

This establishes the fixed-power coefficient completion.

### 2.5 Important uniformity qualification

The source proof of Huang–Li Lemma 2 contains `N`-dependent Euler factors. It bounds, for `sigma>=-1/4`,
\[
|h_N(s)|\ll e^{(\log N)^{1/4}},
\qquad
|h_N'(s)|\ll e^{(\log N)^{1/4}}\log N,
\]
and then absorbs these into an `R`-dependent zero-free-region contour estimate using the hypothesis
\[
\log N\ll\log R.
\]

Thus the correct statement is:

> For every **fixed** `eta>0`, the coefficient asymptotic has arbitrary logarithmic saving, with constants and an asymptotic threshold allowed to depend on `eta`.

It is not justified uniformly over all `eta>0` with one eta-independent constant as `eta\to0`.

Moreover, at `eta=0`, `alpha=1` and
\[
\sum_{d\le1}\mu(d)\log(1/d)(\cdots)=0,
\]
so the claimed main coefficient `\mathfrak S(N)` is actually false. Therefore the fixed-positive-power assumption is structurally necessary, not merely a technical convenience.

Combining Sections 2.1–2.4 gives
\[
\boxed{
S_1(N^\eta)
=\mathfrak S(N)N+O_{A,\eta}(N/\log^A N)
}
\]
for every fixed `0<eta<1/2`.

---

## 3. Exact triangular mean with a general `N^delta` split

After the exact complementary-divisor swap, put
\[
x_m=\left\lceil\frac m\alpha\right\rceil-1,
\qquad
\alpha=N^\eta.
\]
The mean coefficient is
\[
J_N(m)=
\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]

Fix any
\[
0<\delta<1-\eta.
\]

### 3.1 Large `x_m`

If
\[
x_m\ge N^\delta,
\]
then
\[
\log N\le \delta^{-1}\log x_m,
\]
so Huang–Li Lemma 1 applies uniformly over this range (with constants depending on the fixed `delta`). Decomposing
\[
\log\frac{k}{m}
=-\log\frac{x_m}{k}-\log\frac{m}{x_m}
\]
gives
\[
J_N(m)
=-\mathfrak S(N)
+O_\delta(\log N\,e^{-c_\delta\sqrt{\log N}}).
\]
The extra `log N` is harmless because `m/x_m` is at most a fixed-power quantity (indeed `O(alpha)` away from tiny endpoint cases).

Summing the error against `Lambda(N-m)` costs at most
\[
O_\delta(N\log N\,e^{-c_\delta\sqrt{\log N}})
=O_{A,\delta}(N/\log^A N)
\]
for every fixed `A`.

### 3.2 Small `x_m`

If
\[
x_m<N^\delta,
\]
then from the definition of the ceiling
\[
m<\alpha(N^\delta+1)
\ll N^{\eta+\delta}.
\]
The elementary bound
\[
\sum_{k\le x}\frac1{\varphi(k)}\ll\log(2x)
\]
gives
\[
J_N(m)\ll (\log N)^2.
\]
Hence this entire part of the actual mean is at most
\[
O(N^{\eta+\delta}(\log N)^3).
\]
Since `eta+delta<1`, this is
\[
O_{A,\eta,\delta}(N/\log^A N)
\]
for every fixed `A`.

To replace the remaining bulk by the complete shifted Möbius correlation
\[
C_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n),
\]
one also adds back:

- the same `m\ll N^{eta+delta}` range multiplied by `\mathfrak S(N)`;
- the originally omitted `m<=alpha` range.

Using the safe bound `\mathfrak S(N)\ll\log N`, both remain fixed-power-negligible.

Thus
\[
\boxed{
M_\triangle(N;N^\eta)
=-\mathfrak S(N)C_\mu(N)
+O_{A,\eta}(N/\log^A N)
}
\]
for any fixed `eta<1` after choosing a fixed `delta` with `0<delta<1-eta`.

A convenient symmetric choice is
\[
\delta=\frac{1-\eta}{2},
\]
for which
\[
\eta+\delta=\frac{1+\eta}{2}<1.
\]

No hidden loss of “arbitrary-log” occurs in the small-`x_m` split.

---

## 4. Route011 corrected coprime AP main term with lower endpoint `N^eta`

Consider a high complementary-modulus block
\[
H\ge \sqrt N(\log N)^{R(A)}
\]
within the nonempty range `H<K`, where
\[
K\asymp N^{1-\eta}.
\]
Set
\[
D=\frac NH.
\]
The physical squarefree expansion gives the exact prime modulus
\[
q=dgc^2,
\]
and after removing `(q,N)>1` one must retain
\[
(d,N)=1,
\qquad
(c,N)=1.
\]

The corrected full AP main term from Route011/G44 is
\[
P_{H,\mathrm{main}}^{\mathrm{corr}}
=-\mathcal A(N)
\sum_{\substack{\alpha<d<D\\(d,N)=1}}
\mu(d)h(d)\log d\,\frac{W_H(d)}d,
\]
where
\[
h(d)=
\prod_{p\mid d}
\left(1-\frac1{p(p-1)}\right)^{-1}
\]
for squarefree `(d,N)=1`.

Define
\[
U_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\mu(d)h(d)\log d,
\]
\[
V_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log d}{d}.
\]

For primes `p\nmid N`,
\[
\frac{h(p)}p
=\frac{p-1}{p^2-p-1}
=\frac{g_N(p)}{\varphi(p)}.
\]
Since the supported coefficients are squarefree and multiplicative, Huang–Li Lemma 2 gives
\[
\boxed{
V_N(R)=-\mathfrak S(N)
+O(e^{-c\sqrt{\log R}})
}
\]
whenever `log N << log R`.

### 4.1 Every nonempty lower endpoint is still a fixed power

Because the physical `d`-interval is
\[
\alpha<d<D,
\]
a nonempty block necessarily satisfies
\[
D>\alpha=N^\eta.
\]
Thus every endpoint at which `V_N` is used is one of
\[
\alpha,\quad D/2,\quad D,
\]
with `D/2` appearing only in the case `D>=2alpha`. Consequently every such nonempty endpoint is at least a fixed constant multiple of `N^eta`.

For fixed `eta>0`,
\[
\log N\ll_\eta \log R
\]
at all these endpoints. Hence
\[
V_N(R)=-\mathfrak S(N)
+O_{A,\eta}((\log N)^{-A})
\]
with arbitrary logarithmic saving.

### 4.2 The `U_N` endpoint estimate also survives

One can derive the needed `U_N` estimate directly from `V_N`, avoiding any additional unquoted coefficient theorem.

Let
\[
a_d=
\mathcal A(N)1_{(d,N)=1}
\frac{\mu(d)h(d)\log d}{d},
\qquad
V_N(R)=\sum_{d\le R}a_d.
\]
Then partial summation gives
\[
U_N(R)
=R V_N(R)-\int_1^R V_N(t)\,dt
\]
(up to the standard harmless endpoint convention).

Take `R_0=R^{1/2}`. On `[R_0,R]`, Huang–Li Lemma 2 applies uniformly whenever `R>=N^eta`, because then `t>=N^{eta/2}`. The constant `-\mathfrak S(N)` cancels between `R V_N(R)` and the integral, leaving only a boundary term of size
\[
\ll \mathfrak S(N)R_0.
\]
The short interval `[1,R_0]` is bounded trivially from the divisor-bounded coefficients. The result is
\[
U_N(R)
\ll_\eta
R e^{-c_\eta\sqrt{\log N}}
+R^{1/2}(\log N)^{O(1)}.
\]
Therefore for every fixed `A`, uniformly over all relevant `R>=N^eta`,
\[
U_N(R)=O_{A,\eta}(R/\log^A N).
\]

### 4.3 Exact constant cancellation in both interval geometries

If `D>=2alpha`, the corrected weighted `d`-sum is
\[
H\{U_N(D/2)-U_N(\alpha)\}
+N\{V_N(D)-V_N(D/2)\}
-H\{U_N(D)-U_N(D/2)\}.
\]
The two `-\mathfrak S(N)` constants in the `V_N` difference cancel exactly.

If
\[
\alpha<D<2\alpha,
\]
the sum is
\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\},
\]
and the same constant again cancels exactly.

All error multipliers are safe because
\[
HR\le HD=N
\]
for `R<=D`, and `H\alpha<N` for a nonempty block. Hence
\[
P_{H,\mathrm{main}}^{\mathrm{corr}}
=O_{A,\eta}(N/\log^A N).
\]

### 4.4 BV discrepancy and `g,c` tails do not depend on the lower endpoint

After the Route011 truncations
\[
G=(\log N)^u,
\qquad
C=(\log N)^v,
\]
the actual AP moduli satisfy
\[
q=dgc^2\le DGC^2.
\]
The condition
\[
H\ge\sqrt N(\log N)^{R(A)}
\]
forces `DGC^2` into the maximal-BV range after choosing `R(A)` large enough. The large-`g`, large-`c`, multiplicity, noncoprime, and moving-endpoint estimates are exactly those of repaired Route011 and do not worsen when the lower `d` endpoint is changed from root/polylogarithmic size to `N^eta`.

Thus
\[
\boxed{
H\ge\sqrt N(\log N)^{R(A)}
\Longrightarrow
\mathcal E_{\triangle,H}(N;N^\eta)
=O_{A,\eta}(N/\log^A N)
}
\]
for every fixed `0<eta<1/2` and every nonempty such block.

For `eta>=1/2`, `K=N^{1-eta+o(1)}` does not extend above the stated high-`k` threshold asymptotically, so the high-`k` lemma becomes empty/vacuous rather than providing a useful extension of the architecture.

---

## 5. Exact rough-composite zero

For squarefree `m>1`, define
\[
W_{\mathrm{low},\alpha}(m)
=-\sum_{\substack{d\mid m\\d\le\alpha}}
\mu(d)\log d,
\]
\[
W_{\mathrm{high},\alpha}(m)
=-\sum_{\substack{d\mid m\\d>\alpha}}
\mu(d)\log d.
\]
The von Mangoldt divisor identity gives exactly
\[
W_{\mathrm{low},\alpha}(m)
+W_{\mathrm{high},\alpha}(m)
=\Lambda(m).
\]

Suppose now that `m` is squarefree composite and
\[
P^-(m)>\alpha.
\]
Every nontrivial divisor of `m` is then greater than `alpha`. The only divisor in the low sum is `d=1`, and
\[
-\mu(1)\log1=0.
\]
Therefore
\[
W_{\mathrm{low},\alpha}(m)=0.
\]
Since `m` is composite,
\[
\Lambda(m)=0,
\]
so
\[
\boxed{
W_{\mathrm{high},\alpha}(m)=0.
}
\]

This is an exact pointwise identity. It uses neither BV nor a zero-free region nor averaging nor the fixed-power assumption.

A finite independent checker over multiple cutoffs and all squarefree `m<1000` verified the identity, the rough-composite zero, and the prime case. The first attempted checker used unavailable `sympy`; the pure-Python rerun passed. The computation is corroboration only; the proof above is algebraic.

### Centering warning

This zero applies to the **physical high-divisor coefficient**. It does not imply that the same rough-composite family contributes zero to the centered discrepancy `E_triangle`, because the subtracted triangular mean remains a shifted prime–Möbius correlation on that restricted family. Route059's warning on this point is necessary and correct.

---

## 6. Prime-complement and proper-prime-power bookkeeping on a counterexample

There are two different prime-power issues and they should not be conflated.

### 6.1 Proper-prime-power complements removed by `mu^2`

Huang–Li replace the original Goldbach convolution by the squarefree-complement convolution. Their primary source records that
\[
\Lambda(m)=\mu^2(m)\Lambda(m)
\]
except when `m` is a proper prime power. The total loss is bounded there by
\[
O(\sqrt N(\log N)^3).
\]
A sharper elementary count gives `O(sqrt N)` proper prime powers and hence `O(sqrt N log^2 N)` for a product of two von Mangoldt weights, but the coarser source bound is fully sufficient.

Thus the physical `S_1+S_2` package may be analyzed on squarefree complements at arbitrary logarithmic precision.

### 6.2 Prime complements in the physical high side

Let the squarefree complement itself be prime, `m=p`.

- If `p<=alpha`, both divisors `1,p` are on the low side, so
  \[
  W_{\mathrm{high},\alpha}(p)=0.
  \]
- If `p>alpha`, the only high divisor is `p`, so
  \[
  W_{\mathrm{high},\alpha}(p)
  =-\mu(p)\log p
  =\log p.
  \]

Now suppose `N` is a genuine Goldbach counterexample. A term with prime complement `p` and nonzero outer weight has
\[
\Lambda(N-p)\ne0.
\]
If `N-p` were prime, then `N=(N-p)+p` would be a Goldbach representation, contradicting the counterexample assumption. The alternative `N-p=1` has zero von Mangoldt weight. Hence every surviving such term has
\[
N-p=r^j,
\qquad j\ge2,
\]
a proper prime power.

The number of proper prime powers `<=N` is `O(sqrt N)`. For each one, the complement `p=N-r^j` is uniquely determined, and the physical weight is at most
\[
\Lambda(r^j)\log p\ll(\log N)^2.
\]
Therefore the entire prime-complement physical high mass on a counterexample is
\[
\boxed{
O(\sqrt N(\log N)^2)
}
\]
(and hence also within the project's standard `O(sqrt N log^3 N)` bookkeeping).

It follows that, modulo power-negligible proper-prime-power terms, a hypothetical counterexample's nonzero physical high-divisor support is indeed confined to
\[
\boxed{
\text{squarefree composite }m
\text{ with }P^-(m)\le N^\eta.
}
\]

This is a physical-support localization only; it is not a proof that this surviving sector is small.

---

## 7. Sharp eta assumptions by component

| Component | Sharp assumption supported by this audit | Reason |
|---|---|---|
| Huang–Li coefficient/Euler-product completion at `R=N^eta` | fixed `0<eta<1` in the source formulation | Lemma 2 needs `log N << log R`; `eta=0` actually gives the wrong low coefficient |
| Low-divisor prime AP error via **classical BV** | fixed `eta<1/2` | `q<=N^eta log^O(1)`, requiring a fixed power margin below `sqrt N` |
| Full low side `S_1` | fixed `0<eta<1/2` | intersection of the previous two requirements |
| Exact triangular mean | fixed `eta<1`, choose fixed `0<delta<1-eta` | small-`x_m` range is `N^{eta+delta}`; Lemma 1 handles the rest |
| Corrected Route011 AP main cancellation | fixed `eta>0` at each nonempty endpoint | `alpha,D/2,D` are then fixed powers; the `-S(N)` constants cancel |
| Nonempty high-`k` wedge above `sqrt N log^R` | relevant for `eta<1/2` | `K=N^{1-eta}` must extend above the square-root threshold |
| Rough squarefree-composite physical zero | no fixed-power restriction | exact divisor algebra for any `alpha>=1` |
| Counterexample prime-complement removal | no eta restriction beyond the chosen cutoff | proper-prime-power counting |
| **Combined Route059 architecture** | **fixed `0<eta<1/2`** | exactly the intersection needed for the nonvacuous unconditional low/high setup |

If one wants estimates simultaneously for a varying family of exponents, a safe reformulation is to fix constants
\[
0<\eta_0\le\eta\le\eta_1<1/2.
\]
Then all constants can be made uniform in that compact eta interval. Nothing audited here supplies uniformity when `eta_0\to0` with `N`.

---

## 8. Hostile failure modes checked

### 8.1 “Every eta>0 uniformly” interpreted literally

**Rejected.** The source condition `log N << log R` forces an eta-dependent comparison when `R=N^eta`. The correct statement is pointwise in each fixed eta, or uniform on a compact interval `eta in [eta_0,eta_1]` with `eta_0>0`.

### 8.2 Letting `eta=0`

**Refuted for the low coefficient.** At `alpha=1` the logarithmic low-divisor sum is zero. This is a genuine endpoint failure.

### 8.3 Letting `eta=1/2` while invoking ordinary BV exactly as before

**Not justified.** The truncated moduli can be `sqrt N` times a positive log power, whereas maximal BV requires a logarithmic loss below `sqrt N`. A new argument would be needed at the endpoint.

### 8.4 Small `x_m` destroying arbitrary-log saving

**Refuted.** Any fixed `delta<1-eta` makes the exceptional `m`-range a strict power `N^{eta+delta}` and therefore smaller than `N/log^A N` for every fixed `A`.

### 8.5 Route011's `V_N` partial sum tending to zero

**False, as already identified in the repaired route.** It tends to `-mathfrak S(N)`. The high-`k` main term survives because it is an endpoint **difference**, and that same constant cancels.

### 8.6 Lowering the Route011 endpoint from root/polylog to `N^eta` breaks the cancellation

**Refuted for fixed eta>0.** Both endpoints remain in the source's fixed-power zero-free-region regime, so the exact same constant appears at both.

### 8.7 Rough physical zero implies rough centered zero

**False.** The physical coefficient is zero but the subtracted mean on a restricted rough family is generally a shifted prime–Möbius correlation.

### 8.8 Prime complements can carry macroscopic high-side mass on a counterexample

**Refuted after proper-prime-power bookkeeping.** Every such nonzero term forces the other summand to be a proper prime power, giving only `O(sqrt N polylog N)` total weight.

---

## 9. Final classification

- `S_1(N^eta)=S(N)N+O_{A,eta}(N/log^A N)` for fixed `0<eta<1/2`: **proved from Huang–Li coefficient lemma + classical maximal BV**, subject only to standard cited literature inputs.
- Huang–Li coefficient/Euler-product completion at every fixed positive power: **source-supported / literature-dependent proved lemma**.
- eta-independent uniformity as `eta->0`: **not proved; wording must be qualified**.
- coefficient completion at `eta=0`: **refuted**.
- exact triangular mean arbitrary-log evaluation for fixed `eta<1`: **proved_lemma from Huang–Li Lemma 1 plus an elementary power-negligible split**.
- repaired Route011 AP-main cancellation with lower endpoint `N^eta`, fixed `eta>0`: **proved_lemma conditional only on the already-used Huang–Li coefficient lemma/standard zero-free region; no new obstruction found**.
- high-`k` BV wedge for fixed `0<eta<1/2`: **survives repaired Route011**.
- rough squarefree-composite physical annihilation: **proved exact algebraically**.
- prime-complement counterexample bookkeeping: **proved power-negligible**.
- counterexample physical high support localized to squarefree composites with `P^-(m)<=N^eta`, modulo proper prime powers: **proved consequence of the previous exact/support lemmas**.
- any claim that this localization itself controls the surviving centered/composite sector: **open / not supplied by Route059**.
- Goldbach conjecture: **open**.

## Bottom line

The independent G105 audit does **not** find a fatal defect in Route059's fixed-power foundations. The architecture is analytically sound in the precise regime
\[
\boxed{\text{fixed }0<\eta<1/2,}
\]
and no special value such as `eta=1/100` is required.

The one substantive correction is semantic but important: the Huang–Li zero-free-region estimates are not uniformly eta-independent all the way down to `eta=0`. They give arbitrary logarithmic saving for **each fixed positive eta** (or uniformly for eta bounded below by a fixed positive constant). With that qualification made explicit, the low-divisor main term, triangular mean, repaired high-`k` endpoint cancellation, rough-composite physical zero, and counterexample prime-complement removal all survive hostile checking.
