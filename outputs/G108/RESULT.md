# G108 RESULT — Route062 identity survives, but prime-selection multiplicity and centered-block scope must be explicit

Date: 2026-08-29

Durable child: `goldbach-g108-260829`

Logical session: `s_2c06767af6fb52d49d6e60a8`

Status: **hostile audit complete.** Route062 formulas (2.1) and (2.2) are exact under the intended hypothesis that `p` is a **prime** divisor. The strict boundary and moving-endpoint bookkeeping are correct. Two non-cosmetic qualifications are required: a multiple-small-prime complement needs a canonical/weighted choice of `p` to avoid multiplicity, and Route011 may only be invoked on the full unfiltered centered `k`-block, not on a factor-restricted boundary subblock. For the subpower cutoff `alpha=exp((loglog N)^3)`, the low-`k` boundary **physical** packet is in fact power-negligible by support alone. I also checked the previously only-candidate subpower extension of the repaired Route011 high-`k` wedge; it survives after one top-block correction described below. Goldbach remains open.

## Executive verdict

Let `alpha>=1` be real, let `m` be squarefree composite, and let

\[
m=pr,
\qquad p\mid m,
\qquad p\le \alpha,
\qquad r>1,
\qquad (p,r)=1.
\]

The intended Route062 statement must additionally say

\[
\boxed{p\text{ is prime}.}
\]

Under that hypothesis,

\[
H_\alpha(m):=-\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d
\]

satisfies exactly

\[
\boxed{
H_\alpha(pr)
=(\log p)
\sum_{\substack{e\mid r\\e>\alpha/p}}\mu(e)
+
\sum_{\substack{e\mid r\\\alpha/p<e\le\alpha}}
\mu(e)\log e
}
\tag{G108-1}
\]

and, because `r>1`,

\[
\boxed{
H_\alpha(pr)
=-(\log p)
\sum_{\substack{e\mid r\\e\le\alpha/p}}\mu(e)
+
\sum_{\substack{e\mid r\\\alpha/p<e\le\alpha}}
\mu(e)\log e.
}
\tag{G108-2}
\]

These are Route062 (2.1),(2.2), with no floor or endpoint correction.

The exact boundary incidence is

\[
\boxed{
\alpha/p<e\le\alpha,
\qquad d=pe,
\qquad k=\frac{m}{d}=\frac re.
}
\tag{G108-3}
\]

For a Route011 threshold

\[
K_{\rm BV}:=\sqrt N(\log N)^R,
\]

every such boundary incidence has the exact support dichotomy

\[
\boxed{
k\ge K_{\rm BV}}
\quad\text{or}\quad
\boxed{
 m=dk < pe\,K_{\rm BV}\le p\alpha K_{\rm BV}\le \alpha^2K_{\rm BV}.
}
\tag{G108-4}
\]

For

\[
\alpha=\exp((\log\log N)^3),
\]

the second box is

\[
m\le N^{1/2+o(1)}.
\tag{G108-5}
\]

Consequently the complete **physical** low-`k` boundary packet is `N^{1/2+o(1)}` after all divisor/logarithmic multiplicities are restored, hence

\[
\boxed{P_{\rm bdry,low-k}=O_A(N/\log^A N)}
\tag{G108-6}
\]

for every fixed `A`. This is stronger than Route062's wording that such a treatment is merely “suggested”. It does **not** license a factor-restricted centered Route011 estimate.

---

## 1. Exact independent derivation of (2.1)

Fix one prime divisor `p` of squarefree `m` and write `m=pr`. Every divisor of `m` lies in exactly one of the two disjoint sets

\[
\{e:e\mid r\},
\qquad
\{pe:e\mid r\}.
\]

Therefore

\[
H_\alpha(pr)
=-\sum_{\substack{e\mid r\\e>\alpha}}\mu(e)\log e
-
\sum_{\substack{e\mid r\\pe>\alpha}}\mu(pe)\log(pe).
\]

Because `p` is prime and `p\nmid r`,

\[
\mu(pe)=-\mu(e).
\]

Hence

\[
H_\alpha(pr)
=-\sum_{e>\alpha}\mu(e)\log e
+
\sum_{e>\alpha/p}\mu(e)(\log p+\log e).
\]

The difference of the two `log e` tails is exactly the half-open boundary interval

\[
\alpha/p<e\le\alpha.
\]

This gives (G108-1).

There is no assumption here that `p` is the unique prime factor below `alpha`. Once a **single** `p` has been selected, the two-coset divisor partition is exact whether or not `r` itself has many prime factors at or below `alpha`.

### Setup defect in Route062

Route062's title and prose repeatedly call `p` a “small prime”, but Section 1 literally states only `p|m`, `p<=alpha`, `(p,r)=1`. The displayed step `mu(pe)=-mu(e)` does not follow from those written hypotheses if `p` is allowed to be a composite squarefree divisor. Thus the setup should be repaired to say explicitly:

> `p` is a prime divisor of `m` with `p<=alpha`.

This is a presentation/hypothesis omission, not a failure of the intended prime-factor identity.

---

## 2. Exact derivation of (2.2)

Because `m` is squarefree and `p` is a prime divisor, `r` is squarefree. Since `r>1`,

\[
\sum_{e\mid r}\mu(e)=0.
\]

Therefore

\[
\sum_{\substack{e\mid r\\e>\alpha/p}}\mu(e)
=-
\sum_{\substack{e\mid r\\e\le\alpha/p}}\mu(e),
\]

which transforms (G108-1) into (G108-2) exactly.

The hypothesis `r>1` is genuinely used here. Formula (2.1) itself still makes sense for `r=1`, but Route062 intentionally excludes the prime-complement case.

---

## 3. The exact lattice trichotomy

For each `e|r`, put

\[
h:=r/e.
\]

There are precisely three cases.

### Case A: `e>alpha`

Then both divisors

\[
d_1=e,
\qquad d_2=pe
\]

are high. Their complementary moduli are

\[
k_1=ph,
\qquad k_2=h.
\]

The two physical coefficients are

\[
-\mu(e)\log e,
\qquad
-\mu(pe)\log(pe)=\mu(e)(\log p+\log e),
\]

and hence pair to

\[
\boxed{\mu(e)\log p.}
\]

This is the Route060 interior dilation pair.

### Case B: `alpha/p<e<=alpha`

Then

\[
e\le\alpha<pe.
\]

The `e` orientation is low, while the `pe` orientation is high. The only high physical divisor from this pair is

\[
d=pe
\]

with coefficient

\[
\boxed{\mu(e)(\log p+\log e).}
\]

This is exactly the Route062 boundary contribution: the `log p` portion is included in the first sum of (2.1), and the `log e` portion is the second sum.

### Case C: `e<=alpha/p`

Then

\[
e\le\alpha,
\qquad pe\le\alpha,
\]

so neither orientation is high and the pair contributes zero to `H_alpha`.

This trichotomy is exhaustive and is the cleanest way to read (2.1).

---

## 4. Moving endpoints and strict inequalities are exactly correct

Route006 converts a high divisor `d` of a fixed complement `m=N-n` into its complementary modulus `k=m/d`. The exact equivalence is

\[
d>\alpha
\iff
k<\frac m\alpha
\iff
n<N-\alpha k.
\tag{G108-7}
\]

For the two orientations above,

\[
d_1=e,\quad k_1=ph,
\qquad
 d_2=pe,\quad k_2=h.
\]

Thus

\[
e>\alpha
\iff
n<N-\alpha ph,
\]

and

\[
pe>\alpha
\iff
n<N-\alpha h.
\]

The boundary behavior is therefore exact:

- if `e=alpha`, then `n=N-alpha ph`, so the strict Route006 endpoint excludes the `e` orientation;
- if `e=alpha/p`, then `pe=alpha` and `n=N-alpha h`, so the strict Route006 endpoint excludes the `pe` orientation;
- hence the boundary interval must be **strict** at `alpha/p` and **closed** at `alpha`, precisely as Route062 writes.

No moving-endpoint error was found.

---

## 5. Multiple small primes: the identity is exact, but a summation over `p` is not multiplicity-free

This is the main combinatorial qualification missing from Route062.

Let

\[
\mathcal P_\alpha(m):=\{p:p\mid m,\ p\text{ prime},\ p\le\alpha\},
\qquad
s_\alpha(m):=|\mathcal P_\alpha(m)|.
\]

For **each** `p` in this set, the right-hand side of (2.1) equals the same complete quantity `H_alpha(m)`. Therefore

\[
\boxed{
\sum_{p\in\mathcal P_\alpha(m)}\operatorname{RHS}_{p}(2.1)
=s_\alpha(m)H_\alpha(m).
}
\tag{G108-8}
\]

So one must not turn “choose one small prime” into “sum over all small primes” without compensating weights.

A legal global packetization has to use one of the following.

1. **Canonical selection**, for example
   \[
   p=P^-(m).
   \]
   Then every complement belongs to exactly one `p`-packet, at the cost of a least-prime restriction in the analytic weight.

2. **Partition of unity**: choose weights `rho_p(m)` supported on small prime divisors with
   \[
   \sum_{p\in\mathcal P_\alpha(m)}\rho_p(m)=1.
   \]
   Then average the exact `p`-identities with those weights.

3. The simple uniform choice `rho_p=1/s_alpha(m)` is algebraically valid but introduces the arithmetic coefficient `1/s_alpha(m)`.

### Boundary divisors themselves can also be multiply represented

A single high divisor `d` may satisfy

\[
d=pe,
\qquad e\le\alpha<pe
\]

for several small primes `p|d`. For example, with

\[
m=15,
\qquad \alpha=10,
\qquad d=15,
\]

the same boundary divisor is represented as

\[
15=3\cdot5=5\cdot3.
\]

Thus a “sum all boundary pairs over all small `p`” overcounts even before centering. The exact finite stress test below also gives `m=30, alpha=10`, where `d=15` is boundary for both `p=3` and `p=5`.

This multiplicity issue does **not** refute (2.1); it refutes only an unweighted many-`p` aggregation of complete `p`-identities.

---

## 6. Special cases

### 6.1 Rough remainder: Route060 recovered

If

\[
P^-(r)>\alpha,
\]

then every nontrivial divisor of `r` exceeds `alpha`. Since `p<=alpha`, the boundary interval is empty and

\[
H_\alpha(pr)
=(\log p)\sum_{\substack{e\mid r\\e>1}}\mu(e)
=-\log p.
\]

Route060 is recovered exactly.

### 6.2 Two prime factors, both small, product high

Let `m=pq` with

\[
p,q\le\alpha<pq.
\]

The only high divisor is `pq`, so directly

\[
H_\alpha(pq)=-\log(pq).
\]

Choosing `p`, the divisor `e=q` lies in `alpha/p<q<=alpha`, and (2.1) gives

\[
-\log p-\log q=-\log(pq).
\]

Choosing `q` gives the same complete answer again; summing both choices would double it, illustrating (G108-8).

### 6.3 Two small primes whose product is still low

If

\[
pq\le\alpha,
\]

then no divisor of `pq` is high and `H_alpha(pq)=0`. In (2.1), `q<=alpha/p`, so both displayed sums vanish.

### 6.4 One small and one rough prime

If

\[
p\le\alpha<q,
\qquad m=pq,
\]

then the direct high divisors are `q,pq` and

\[
H_\alpha(pq)=+\log q-\log(pq)=-\log p,
\]

again matching the rough-remainder formula.

### 6.5 No small prime

If `P^-(m)>alpha` and `m` is squarefree composite, Route062 does not apply because there is no admissible `p`. Route059's direct identity gives `H_alpha(m)=0`.

---

## 7. Exact boundary support dichotomy

Take one **selected** small prime `p`, one boundary divisor

\[
\alpha/p<e\le\alpha,
\qquad
 d=pe,
\qquad
 h=r/e,
\qquad
 k=h.
\]

Then

\[
\alpha<d=pe\le p\alpha\le\alpha^2.
\tag{G108-9}
\]

Fix the Route011 high-`k` threshold

\[
K_{\rm BV}=\sqrt N(\log N)^R.
\]

The classification is literally determined by the single inequality `h>=K_BV`.

### High-`k` boundary

\[
\boxed{
h\ge K_{\rm BV}.}
\]

Then the boundary term lies in the geometric high-`k` wedge. If dyadic blocks are anchored at `K_BV`, it belongs to some interval

\[
[2^jK_{\rm BV},2^{j+1}K_{\rm BV})
\]

whose lower endpoint satisfies Route011's hypothesis. This is an exact way to avoid an irrelevant factor-of-two ambiguity from a dyadic partition that straddles the threshold.

### Low-`k` boundary

\[
\boxed{
h<K_{\rm BV}.}
\]

Then

\[
m=dk=peh
<peK_{\rm BV}
\le p\alpha K_{\rm BV}
\le\alpha^2K_{\rm BV}.
\tag{G108-10}
\]

This is the exact support reduction. No divisor estimate or distribution theorem is used.

For a fixed-power cutoff `alpha=N^eta`, the crude worst-case bound is

\[
m\le N^{1/2+2\eta}(\log N)^R.
\]

Thus support alone is power-negligible whenever `eta<1/4`; in particular Route059's stress value `eta=1/100` is safely in that regime. For `eta>=1/4`, this worst-case support estimate alone is not enough.

For the Route061/062 subpower choice

\[
\alpha=\exp((\log\log N)^3),
\]

we obtain

\[
\log(\alpha^2K_{\rm BV})
=\frac12\log N
+2(\log\log N)^3
+R\log\log N
=\left(\frac12+o(1)\right)\log N,
\]

hence

\[
\boxed{m\le N^{1/2+o(1)}.}
\]

---

## 8. The low-`k` boundary physical packet is genuinely negligible

Route062 stops at a “suggesting power-negligible treatment” statement. Under the subpower cutoff one can prove this for the **physical** packet immediately.

For a boundary incidence,

\[
|\log d|\le \log(p\alpha)\le2\log\alpha.
\]

For a fixed complement `m`, the number of divisor incidences is at most divisor-function size. Even allowing a noncanonical all-small-prime bookkeeping before applying a bounded partition of unity costs at worst

\[
\omega(m)\tau(m)=N^{o(1)}
\]

uniformly for `m<N`.

Also

\[
\Lambda(N-m)\le\log N.
\]

Therefore, with

\[
M_*:=\alpha^2K_{\rm BV}=N^{1/2+o(1)},
\]

the absolute physical boundary mass below the high-`k` wedge is bounded by

\[
\ll
M_*\,N^{o(1)}\,\log N\,\log\alpha
=N^{1/2+o(1)}.
\]

Since `N^{1/2+o(1)}=O_A(N/log^A N)` for every fixed `A`, (G108-6) follows.

This estimate is robust: no prime distribution theorem is needed, and no cancellation in `mu` is used.

---

## 9. Subpower Route011 high-`k` wedge: a top-block caveat and a repair

Route061 called the subpower extension of Route011 “candidate/probable”. G106 audited the Huang–Li coefficient core but explicitly did not certify every downstream Route011 claim. G108 checked this interface because it is needed to classify the high-`k` boundary safely.

### 9.1 Mean and BV error are unchanged

For a block `k in [H,2H)` with

\[
H\ge\sqrt N(\log N)^R,
\]

Route011's mean cancellation uses initial `k`-sums with cutoffs `asymp H`, so Huang–Li/Goldston–Yildirim Lemma 1 is in its original fixed-power range. This part is independent of how small `alpha` is.

On the physical side,

\[
D:=N/H\le\sqrt N(\log N)^{-R}.
\]

After the same `g,c` polylog truncation, all prime-progression moduli still satisfy

\[
q=dgc^2\le D(\log N)^{O_A(1)},
\]

so the repaired G44 maximal-BV argument is unchanged. The large-`g`, large-`c`, and noncoprime tails only improve or remain the same when the lower `d` cutoff is decreased.

### 9.2 A sentence in Route061 is too optimistic

Route061 says that in the corrected Route011 main term the lower `alpha` endpoint enters only through `U_N(alpha)` because the case `D>=2alpha` is “automatic here”. That is not true for the top `k` blocks.

If

\[
\frac N{2\alpha}<H<\frac N\alpha,
\]

then the block is nonempty but

\[
\alpha<D=N/H<2\alpha.
\]

So the corrected Route011 top-block formula is genuinely

\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\}.
\tag{G108-11}
\]

Both lower-endpoint sums must therefore be controlled at subpower scale.

G106 already supplies the required strengthened estimate for `V_N(R)` at every `R>=alpha` when

\[
\alpha=\exp((\log\log N)^3).
\]

It remains to check `U_N`.

### 9.3 The missing `U_N` bound follows from the same zero-free mechanism

Recall

\[
U_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\mu(d)h(d)\log d,
\]

where, for `p\nmid N`,

\[
a_p:=1-\frac1{p(p-1)},
\qquad
h(p)=a_p^{-1}=1+O(p^{-2}).
\]

For `Re(s)>1`, define

\[
B_N(s)
:=\mathcal A(N)
\sum_{(d,N)=1}\frac{\mu(d)h(d)}{d^s}.
\]

Then

\[
B_N(s)=\mathcal A(N)\zeta(s)^{-1}J_N(s),
\]

with

\[
J_N(s)=
\prod_{p\mid N}(1-p^{-s})^{-1}
\prod_{p\nmid N}
\frac{1-h(p)p^{-s}}{1-p^{-s}}.
\tag{G108-12}
\]

For the generic factors,

\[
\frac{1-h(p)p^{-s}}{1-p^{-s}}-1
=-\frac{(h(p)-1)p^{-s}}{1-p^{-s}}
=O(p^{-2-\sigma}),
\]

so the generic Euler product and its first derivative are absolutely convergent in a fixed neighborhood of `sigma=1`.

The only growing `N`-dependence is the finite product over `p|N`, exactly the type handled in G106. On a classical zero-free contour

\[
\sigma=1-\delta,
\qquad
\delta\asymp1/\sqrt{\log R},
\]

G106's small/large-prime split gives, whenever

\[
\delta\log\log N=O(1),
\]

\[
|J_N(s)|+|J_N'(s)|\ll (\log\log N)^C.
\]

Perron applied to `-B_N'(s)` and the usual zero-free shift therefore yields

\[
\boxed{
U_N(R)
\ll
R\,(\log R)^C(\log\log N)^C
 e^{-c\sqrt{\log R}}.
}
\tag{G108-13}
\]

For every `R>=alpha=exp((loglog N)^3)`, this is smaller than

\[
R(\log N)^{-A}
\]

for every fixed `A`.

Combining (G108-13) with G106's strengthened `V_N` estimate repairs both the `D>=2alpha` and `alpha<D<2alpha` formulas. Since `HR<=N` for every `R` among the relevant `alpha,D,D/2` endpoints, every `H U_N(R)` term is `O_A(N/log^A N)`, while the singular-series constants in the `N V_N` differences cancel exactly as in G44.

### 9.4 Verdict on the whole-block wedge

Thus the repaired Route011 statement extends to the safe subpower cutoff:

\[
\boxed{
\alpha=\exp((\log\log N)^3),\quad
H\ge\sqrt N(\log N)^{R(A)}
\Longrightarrow
\mathcal E_{\triangle,H}(N;\alpha)
=O_A(N/\log^A N),
}
\tag{G108-14}
\]

for the **whole original unfiltered block**, using standard maximal BV, G44's corrected coprime main-term organization, G106's strengthened `V_N`, and (G108-13).

This closes the specific “subpower high-`k` wedge” gap needed for the boundary dichotomy. It does not yield a factor-restricted version of Route011.

---

## 10. Centering: what can and cannot be removed

This is where an otherwise correct boundary argument can become circular or false.

### What Route011 controls

Route011 controls

\[
\mathcal E_{\triangle,H}=P_H-M_H
\]

for the **entire** original `k` block. Its proof uses two whole-block cancellations:

1. the mean is a difference of unfiltered initial `k`-sums whose common `-S(N)` constant cancels;
2. the physical AP main term is a full `d,g,c` family whose corrected `V_N` constants cancel between interval endpoints.

A restriction such as

\[
d=pe,
\qquad p\le\alpha,
\qquad e\le\alpha<pe,
\]

or the stronger canonical condition `p=P^-(m)` changes these coefficient families. The Route011 proof does not say that the restricted main term still has the same constants.

### Illegal inference 1: factor-restricted Route011

One may **not** define a boundary-only centered block

\[
P_H^{\rm bdry}-M_H^{\rm bdry}
\]

and cite Route011 to conclude it is small. Route011 is not monotone under removing physical terms, and its mean is not naturally indexed by a divisor `d=m/k` because in the mean progression condition has been removed and `k` need not divide `m=N-n`.

This is exactly the type of centered-sector mistake exposed by G91.

### Illegal inference 2: centered `p`-dilation pairing

The exact physical pair

\[
e\leftrightarrow pe,
\qquad
ph\leftrightarrow h
\]

reduces two physical logarithms to `mu(e)log p` when both are high. It does not produce an identity between Route006 centered discrepancies at `h` and `ph`. The means have different denominators

\[
1/\varphi(h),
\qquad
1/\varphi(ph),
\]

and different moving endpoints. Route060/G91's warning remains fully valid.

### Illegal inference 3: sum all small primes

Even before centering, summing complete Route062 identities over every small `p|m` multiplies `H_alpha(m)` by `s_alpha(m)`. A canonical choice or partition of unity is mandatory.

### Safe operation A: dispose of whole high-`k` blocks first

Apply (G108-14) to the complete unfiltered blocks with `k>=K_BV`. Boundary terms in those blocks are then already included in a legal whole-block estimate. Do not isolate them afterward and claim a second centered estimate.

### Safe operation B: remove only the low-`k` boundary physical packet, keeping the old mean

After the whole mean/block organization is fixed, (G108-6) proves that the remaining low-`k` boundary **physical** mass is `O_A(N/log^A N)`. Therefore one may delete that physical subset while retaining the original mean `M` unchanged. This changes the global centered scalar by exactly the same negligible physical amount.

This is the safe G91-style bookkeeping principle:

> keep the original whole mean; reorganize or remove only a physical subset whose total size has been proved small.

No new factor-restricted mean estimate is needed.

---

## 11. Exact finite stress test

G108 created

- `outputs/G108/check_boundary_identity.py`;
- `outputs/G108/check_boundary_identity.txt`.

The script represents every logarithmic coefficient exactly as an integer vector in the basis `{log q : q prime}`. Thus there is no floating-point tolerance.

It exhaustively tested squarefree composite `m<=5000`, integer cutoffs `2<=alpha<=30`, and every prime `p|m` with `p<=alpha`.

Results:

- **87,362** exact comparisons of direct `H_alpha(m)` against both (2.1) and (2.2);
- **354,908** exact checks of the two moving-endpoint equivalences and boundary inequalities;
- all checks passed.

The script also verifies the multiplicity identity (G108-8) on explicit examples. Its output includes

- `m=15, alpha=10`, two small primes, where summing the two complete `p` representations doubles `H_alpha` and the boundary divisor `15` has multiplicity two;
- `m=30, alpha=10`, three small primes, where the sum of the three complete `p` representations is three times `H_alpha` and boundary divisors are multiply represented.

Finite computation is corroboration only; the proofs above are exact for all admissible inputs.

---

## 12. Classification

| Claim | G108 verdict |
|---|---|
| Route062 (2.1) for a selected **prime** `p<=alpha` | **proved exact** |
| Route062 (2.2), `r>1` | **proved exact** |
| written Setup is sufficient without saying `p` prime | **false as written**; add `p` prime |
| no uniqueness of the small prime is needed for one selected-`p` identity | **correct** |
| one may sum the complete identity over all small primes with unit weight | **refuted**; multiplies by `s_alpha(m)` |
| divisor lattice pairing for fixed `p` has multiplicity | **no**; it is a bijective two-coset partition |
| boundary interval is `alpha/p<e<=alpha` | **proved exact** |
| equality `e=alpha` belongs to boundary | **yes**; `e` low, `pe` high |
| equality `e=alpha/p` belongs to boundary | **no**; `pe=alpha` is low |
| moving Route006 endpoint introduces an extra error | **no**; exact strict equivalence |
| rough remainder gives `H=-log p` | **proved exact** |
| two-small-prime cases are handled by (2.1) | **proved exact** |
| boundary high divisor satisfies `alpha<d<=p alpha<=alpha^2` | **proved exact** |
| boundary complement modulus is `k=r/e` | **proved exact** |
| low-`k` boundary satisfies `m<=p alpha K_BV<=alpha^2K_BV` | **proved exact** |
| with subpower `alpha`, low-`k` boundary physical packet is automatically arbitrary-log negligible | **proved** by support/divisor bound |
| Route011 may be cited for a factor-restricted boundary centered block | **refuted / unsupported** |
| Route011 may be applied to the whole unfiltered high-`k` block containing boundary terms | **yes** |
| Route061 statement that `D>=2alpha` is automatic for subpower high-`k` blocks | **false** for top blocks `N/(2alpha)<H<N/alpha` |
| subpower Route011 whole-block wedge nevertheless survives | **yes**, after strengthened `U_N` plus G106 `V_N` control |
| physical `p`-dilation cancellation implies centered `h/ph` cancellation | **false** |
| Goldbach conjecture | **open** |

## Bottom line

Route062's central algebra is sound and useful, but it must be stated with the correct quantifiers:

> For each squarefree composite complement `m` and each **selected prime** divisor `p<=alpha`, formulas (2.1),(2.2) are exact. If more than one such `p` exists, choose one canonically or use a partition of unity; do not sum complete identities with unit weight.

The boundary terms have a sharper fate than the parent note currently records. For `d=pe` with `alpha/p<e<=alpha`, the complement modulus is exactly `k=r/e`. Whole blocks with `k>=sqrt(N)log^R N` are legally handled by the repaired Route011 mechanism, which extends to `alpha=exp((loglog N)^3)` after treating the top `D<2alpha` case correctly. Every remaining boundary physical term has total complement `m<=N^{1/2+o(1)}`, so the entire low-`k` physical boundary packet is trivially arbitrary-log negligible.

What is **not** removed is the centered multiple-small-factor problem in the interior `e>alpha`: Route011 is unfiltered, the physical dilation identity does not center termwise, and any future packet theorem still has to preserve the whole mean bookkeeping. Thus G108 strengthens and cleans Route062, but it does not close the Goldbach argument.

No Lean/lake command was run. No push was performed.
