# G1032 RESULT — post-peak two-Buchstab crossing below 1.751

Date: 2026-09-02  
Target: one fixed adversarial sufficiently large even integer `N`; no averaging over targets.

## Verdict

\[
\boxed{\textbf{CANDIDATE BREAKTHROUGH — INTERNALLY CERTIFIED, INDEPENDENT HOSTILE REVIEW REQUIRED}}
\]

G1032 finds a new **disjoint post-peak two-Buchstab gain region** which, using only the already audited Bado/Lichtman fixed-target architecture plus the standard linear-sieve differential equations, crosses the restricted-Goldbach threshold at the strict rational point

\[
\boxed{a=\frac{175099}{100000}=1.75099<1.751.}
\]

More precisely, conditional only on the cited published literature inputs already used in the frozen chain, the calculation proves the project proposition

> for every sufficiently large even integer `N`, there exist primes `P,q` and an auxiliary `r` equal to `1` or a prime such that
> \[
> N=P+rq,\qquad r\le q^{a-1},\qquad a=1.75099.
> \]

The finite coefficient inequality is independently reproducible from `outputs/G1032/checker.py`. The checker gives

\[
E_{\mathrm{post}}\ge
0.0006434415127279316397169033362990957\ldots
\]

and the frozen G896 outward evaluator gives

\[
K_{417}(1.75099)-1.9728\le
0.0006007536584346179147346796447363479\ldots .
\]

Hence

\[
\boxed{
E_{\mathrm{post}}-igl(K_{417}(1.75099)-1.9728\bigr)
\ge 0.0000426878542933137249822236915627479\ldots>0.}
\]

This is not binary Goldbach and is not a claim that the Goldbach conjecture has been solved.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

Because G1032 is the discovery child and has not yet survived an independent hostile duplicate, the correct project status is `candidate_breakthrough`, not `verified` or final promotion.

---

## 1. Evidence boundary and frozen inputs

G1032 writes only under `outputs/G1032`. It did not modify shared synthesis, task, literature, or sibling outputs.

The following positive project dependencies were checked for frozen/read-only status and matching SHA-256 sidecars before use:

- G851 — fixed-target Bado/Lichtman transfer: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G854 — proper-prime-power deweighting and terminal cleanup: `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`;
- G856 — repaired one-Buchstab coefficient architecture: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G894 — compact endpoint repair: `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`;
- G895 — fixed-N count bridge/normalization: `ce31d9e1342ff51cda13863dd5eb48b210f1a021d9863f61c28f89b2461ad515`;
- G896 — outward interval evaluator for the old coefficient: `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf`;
- G960 — independently repaired two-Buchstab source/moving-cutoff interface at the earlier point: `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

The task-owned checker imports only the frozen G896 coefficient evaluator. All new post-peak geometry and numerical saving are re-derived in G1032.

---

## 2. Primary/current literature recheck

### 2.1 Lichtman: fixed-residue well-factorable convolution estimate

Primary source archive:

`literature/lichtman_2309.08522_source.tar`.

The TeX source actually read in this audit was

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`, SHA-256

`8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

The proposition labelled `proposition:MainProp` (compiled Proposition 5.2) states the well-factorable convolution estimate with 1-bounded source coefficients and the literal restrictions

\[
Q_1<N/x^\varepsilon,
\]
\[
N^2Q_2Q_3^2<x^{1-8\varepsilon},
\]
\[
a^\theta NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon},
\]
\[
(NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon}.
\]

For the Kim--Sarnak exponent `theta=7/32`, the principal anatomy used in the repaired chain is

\[
\vartheta(t)=\min\left\{\frac{1+t}{2},\frac{32-34t}{39},\frac{57}{64}-\frac{3t}{2}\right\}.
\]

G1032 pays the same fixed total-level shrink as frozen G960,

\[
\varepsilon_0=10^{-10},\qquad \lambda=20\varepsilon_0=2\cdot10^{-9}.
\]

The current arXiv record for arXiv:2309.08522 was rechecked on 2026-09-02. The title/author record and current manuscript remain live; targeted searches found no correction, erratum, withdrawal, or retraction affecting Proposition 5.2.

### 2.2 Linear-sieve differential equations

Primary published text re-read:

K. Matomäki and S. Zuniga--Alterman, *Weighted sieves with switching*, Math. Proc. Cambridge Philos. Soc. 179 (2025), 351--372.

Local extracted text:
`outputs/G128/matomaki_zuniga_2405.19063.txt`, SHA-256
`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

Lines around equation (4) state

\[
(sF(s))'=f(s-1),\qquad (sf(s))'=F(s-1),
\]

with the usual initial pieces. With

\[
\phi(u)=\frac{f(u)}{2e^\gamma},\qquad
\Phi(u)=\frac{F(u)}{2e^\gamma},
\]

this gives

\[
(u\phi(u))'=\Phi(u-1).
\]

For `3<=u<=5`,

\[
\Phi(u)=\frac{1+\displaystyle\int_2^{u-1}\frac{\log(t-1)}t\,dt}{u}.
\]

The current Cambridge Core article remains published at volume 179, issue 2, pp. 351--372, DOI `10.1017/S0305004125000258`; targeted correction/erratum searches found no adverse notice.

### 2.3 Runbo Li: the fixed-target `1.9728` lower bound

Primary published PDF re-read:

`outputs/G806/sources/li_2026_published.pdf`, SHA-256
`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Theorem 1.1 states for sufficiently large even `N`

\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}.
\]

The current Romanian Academy Mathematical Reports record remains live for volume 28(78), nos. 1--2 (2026), pp. 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`; targeted searches found no correction or retraction.

The literature statements above are imported as literature, not re-proved here.

---

## 3. Where the new region comes from

Let the first and second exposed Buchstab primes be

\[
\ell\asymp x^s,\qquad p\asymp x^v,\qquad 0<v<s,
\]

and put `t=s+v`.

Frozen G960 used only the rising anatomy branch `t<=25/128`. G1032 instead takes a compact region **strictly after the peak**

\[
\frac{25}{128}<t<\frac{107}{480},
\]

where

\[
\vartheta(s)=\frac{1+s}{2},
\qquad
\vartheta(t)=\frac{57}{64}-\frac{3t}{2}.
\]

The two source-shrunk upper-sieve arguments are

\[
u_0(s,v)=\frac{\vartheta(s)-\lambda-s-v}{v}
=\frac{1-s-2v-2\lambda}{2v},
\]

\[
u_1(s,v)=\frac{\vartheta(s+v)-\lambda-s-v}{v}
=\frac{57/64-(5/2)s-(5/2)v-\lambda}{v}.
\]

Whenever `vartheta(s+v)>vartheta(s)`, one has `u1>u0`; since `Phi` decreases on the retained `3<u<5` branch, this gives a positive saving.

---

## 4. Exact retained post-peak core

Fix

\[
\delta=10^{-6},\qquad
s_0=\frac{11251}{100000},\qquad
s_1=\frac7{50}.
\]

The lower wall switches at

\[
s_\times=\frac{147}{1280}+\frac\lambda5.
\]

For `s0<=s<=s_cross`, take

\[
\frac{25}{128}-s+\delta\le v
\le \frac{25}{96}-\frac43s-\delta.
\]

For `s_cross<=s<=s1`, take

\[
\frac{19}{160}-\frac{s}{3}-\frac{2\lambda}{15}+\delta
\le v
\le \frac{25}{96}-\frac43s-\delta.
\]

The first lower wall is the strict post-peak condition. The second is the strict `u1<5` wall. The common upper wall is the strict gain condition `vartheta(s+v)>vartheta(s)`.

`checker.py` verifies by exact `Fraction` arithmetic:

- `a=1.75099<1.751`;
- `s0<s_cross<s1<25/128`;
- every retained second prime satisfies `p<ell`;
- a concrete Buchstab base `z=x^(1/20)` lies below every retained second-prime exponent;
- the strong-source anatomy gap has fixed lower margin
  \[
  \frac{3}{2}\delta=1.5\cdot10^{-6};
  \]
- the literal Proposition 5.2 source reserves are positive:
  \[
  2.8\cdot10^{-9},\quad 2.2\cdot10^{-9},\quad 3.0875\cdot10^{-9};
  \]
- the strong residual `Q3` positivity reserve is
  \[
  \frac{162479}{15000000000}
  =1.0831933333\cdot10^{-5}>0;
  \]
- the old level covers **all** second primes in every expanded first-prime cell with reserve
  \[
  \frac{74999999}{500000000}=0.149999998;
  \]
- the no-medium reserve remains
  \[
  \frac{53}{768}>0;
  \]
- the moving-`p` packet-freeze `+1` term is bounded by the fixed power
  \[
  s+2v<3s_1=\frac{21}{50}<1;
  \]
- the outer support remains below `1/a` with margin
  \[
  \frac{96785175099}{87549500000000}>0,
  \]
  and `1/a<29/50` with margin
  \[
  \frac{77871}{8754950}>0.
  \]

Thus no source equality face or endpoint patch is being used.

---

## 5. Physical chronology, signs, and one-count

The second Buchstab identity is formed at the positive physical counting level:

\[
S(A_\ell,\ell)
=S(A_\ell,z)-\sum_{z\le p<\ell}S(A_{\ell p},p).
\]

G1032 takes `z=x^(1/20)`, which the exact checker places strictly below the full retained `v` range.

The chronology is:

1. form the exact physical identity;
2. lower-sieve `S(A_ell,z)`;
3. upper-sieve every positive second term `S(A_{ell p},p)`;
4. only on the new post-peak cells replace the old upper level `vartheta(s)` by the stronger legal level `vartheta(s+v)`;
5. subtract these upper bounds from the first-layer lower bound;
6. the whole first Buchstab layer is then globally subtracted in the bad-semiprime upper bound.

Therefore strengthening the second-layer upper estimate decreases the final bad coefficient. No Möbius/Heath--Brown/root-number sign erased by a positive discrepancy norm is ever reused.

For the moving second cutoff, partition `p` into short multiplicative packets `Y<p<=Y(1+eta_B)`. Buchstab gives

\[
S(A_{\ell p},p)\le S(A_{\ell p},Y),
\]

in exactly the safe direction for the upper bound. The frozen residual sieve coefficient is then independent of the running `p`; every residual sieve prime is `<Y<p<ell`. Hence `ell,p` are the two largest physical prime factors and are uniquely recoverable. The source coefficient arrays remain 1-bounded.

The exact nonnegative freeze difference is

\[
S(A_{\ell p},Y)-S(A_{\ell p},p)
=\sum_{Y\le r<p}S(A_{\ell p r},r).
\]

Since `s+2v<21/50`, the fixed-box `+1` contribution is a strict subpower term. Taking packet width `(log x)^(-B)` after the desired error exponent makes the complete freeze loss `O_A(x(log x)^(-A))`. Thus it changes no fixed main coefficient.

---

## 6. Exact coefficient increment

Let

\[
d_s=\vartheta(s)-s,\qquad
H(v)=\frac{\phi(d_s/v)}v.
\]

The linear-sieve differential equation gives

\[
H'(v)=-\frac1{v^2}\Phi\left(\frac{d_s-v}{v}\right).
\]

Thus old second-stage terms reassemble the original one-stage `f` coefficient on each expanded first-prime cell. Replacing the old legal transfer level by the stronger legal level only on the retained cells produces the incremental gain density

\[
\frac{\Phi(u_0(s,v))-\Phi(u_1(s,v))}{s v^2}.
\]

The outer `L` integration contributes

\[
W(s)=\log\frac{1+s-2\lambda}{1-s+2\lambda},
\]

because throughout the retained strip `vartheta(s)-lambda<1/a`. Hence the new bad-coefficient saving is

\[
E_{\rm post}
=4\iint_{\mathcal R}
W(s)\frac{\Phi(u_0)-\Phi(u_1)}{s v^2}\,dv\,ds.
\]

The region `R` satisfies `s+v>25/128`, whereas the frozen G960 gain core satisfies `s+v<=25/128`. Consequently this is a genuinely disjoint extra saving, not reuse of the G960 coefficient.

---

## 7. Directed interval certificate

`checker.py` performs the load-bearing finite calculation.

### 7.1 `Phi` control

On `3<=u<=5`,

\[
\Phi(u)=\frac{1+I(u)}u,\qquad
I(u)=\int_2^{u-1}\frac{\log(t-1)}t\,dt,
\]

and

\[
-\Phi'(u)
=rac{1+I(u)-u\log(u-2)/(u-1)}{u^2}.
\]

The checker partitions `[3,5]` into 256 exact rational bins. On each bin it obtains an outward enclosure for `I(a)` by composite Simpson quadrature with an explicit interval fourth-derivative remainder, interval-evaluates the remaining factor on the full bin, and rounds the lower endpoint one additional binary ulp downward before converting it to an exact `Fraction`.

The weakest certified derivative lower bound over all 256 bins is

\[
\frac{1290972394438875}{1152921504606846976}
=0.0011197400597355535\ldots>0.
\]

Thus monotonicity is part of the same certificate rather than an unchecked numerical assumption.

### 7.2 Rational rectangle lower sum

The retained `(s,v)` core is divided into exact rational rectangles (`128 x 128` in each of the two `s` pieces). On each rectangle, monotonicity gives rigorous endpoint bounds for `u0,u1,W,1/s,1/v^2`. A rectangle whose common guaranteed interval `[u0_max,u1_min]` is empty is simply discarded; since the true density is nonnegative, this is safe.

The checker retains 31,774 rectangles and discards 994 boundary-gap rectangles. The retained exact rational area is

\[
\frac{1293762146855861179}{3200000000000000000000}
=0.0004043006708924566\ldots .
\]

It certifies

\[
\boxed{
E_{\rm post}\in
[0.0006434415127279316397169033362990957891\ldots,
 0.0006434415127279316397169033362990957892\ldots].}
\]

### 7.3 Old coefficient at the strict target point

The same checker invokes the frozen G896 outward evaluator (`96` Taylor cells) at

\[
a=\frac{175099}{100000}.
\]

It returns

\[
K_{417}(a)-1.9728\in
[0.0006007536584345903705975350665208728\ldots,
 0.0006007536584346179147346796447363479\ldots].
\]

Subtracting interval outward bounds gives

\[
\boxed{
E_{\rm post}-(K_{417}(a)-1.9728)
\ge
0.0000426878542933137249822236915627479\ldots>0.}
\]

The program terminates with

`G1032_A_1_75099_CERTIFICATE=PASS`.

---

## 8. Consequence

The repaired one-Buchstab architecture bounds the bad semiprime contribution by the old coefficient `K_417(a)`. The legal post-peak two-Buchstab replacement reduces that coefficient by at least `E_post`. Therefore at `a=1.75099`,

\[
K_{417}(a)-E_{\rm post}<1.9728.
\]

Runbo Li's published fixed-target lower bound supplies at least `1.9728` in the same normalization. The strict coefficient separation leaves a positive main term after all arbitrary-log errors. The frozen G895 count bridge then yields the claimed restricted representation for every sufficiently large fixed even `N`.

This is a **literature-dependent internally certified candidate theorem**. Under the project protocol, it must now be sent to an independent hostile checker before promotion.

---

## 9. What this does and does not prove

Proved inside this child from the stated frozen/literature inputs:

- exact post-peak geometry and source margins;
- exact sign chronology and one-count compatibility;
- negligible moving-cutoff freeze loss;
- a directed interval lower bound for the new gain;
- strict coefficient crossing at `a=1.75099`.

Still external/literature-dependent:

- Lichtman's Proposition 5.2;
- the published standard linear-sieve theorem/differential system;
- Runbo Li's Theorem 1.1;
- the frozen G851--G896 bridge and normalization chain.

Still required for project promotion:

- an independent blind/hostile audit of G1032, especially the post-peak source assignment, recurrence localization, and checker implementation.

Not proved:

- binary Goldbach;
- Proposition `(1+a)` for any materially smaller `a` beyond this certified point;
- optimality of `1.75099`.

The broad diagnostic post-peak region has noticeably more theoretical integral mass than the conservative rectangle certificate retained here, so further optimization may move the exponent lower. That is future work and is not used in this result.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
