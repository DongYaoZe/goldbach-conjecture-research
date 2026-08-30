# G505 RESULT — G489 tensor-CRT hostile PASS, with a stronger two-variable split and one integration repair

Date: 2026-08-31  
Durable child: `goldbach-g505-260830`  
Verdict: **G489 CORE PASS + NEW STRENGTHENING; G505 BLIND PROVISIONAL REQUIRES ONE REPAIR. Goldbach OPEN.**

Blindness was obeyed. `PROVISIONAL.md` was frozen read-only before G489 / Route217 / Route220 were opened; its SHA-256 is

`1A6C4891311F7E1E7E1459BC335AF7E3F09086FE3B0E9B70687D024B60917971`.

## 1. G489's tensor-CRT lemma survives blind hostile duplication

On the Route205/213 balanced Type-III core,

\[
q=pr\asymp N^{1/2},\qquad
r=N^{\rho+o(1)},\qquad
p=N^{1/2-\rho+o(1)},
\]

\[
\frac9{16}<\beta<\frac7{12},
\qquad
0\le\rho\le\lambda:=2\beta-1,
\qquad
T=P^{1/3}=N^{\beta/3},
\]

the packet is

\[
\mathcal T_{pr}(K)=
\sum_{d,\ell,k\asymp T}
\mu(d)\Lambda(\ell)c(k)
 e_{pr}(K\overline{d\ell k}).
\]

For unit `x`, CRT gives

\[
e_{pr}(K\bar x)
=e_p(K\bar r\bar x)e_r(K\bar p\bar x).
\]

Splitting all three variables modulo `r`,

\[
d=a_1+rm_1,\quad \ell=a_2+rm_2,\quad k=a_3+rm_3,
\]

and setting `y_i=m_i+a_i r^{-1}` in `F_p` yields

\[
\boxed{
 e_{pr}(K\overline{d\ell k})
 =e_r(K\bar p\bar a_1\bar a_2\bar a_3)
 e_p(Kr^{-4}\bar y_1\bar y_2\bar y_3).}
\]

The residual phase is constant on each residue triple, and Bourgain--Garaev Theorem 13 applies to the translated prime-field intervals with the inherited bounded unary coefficients.

If `M_i(a)` is the actual number of supported points in residue class `a`, then exactly

\[
\sum_{a_1,a_2,a_3}M_1(a_1)M_2(a_2)M_3(a_3)
=\prod_i\sum_{a_i}M_i(a_i)\le T^3.
\]

Thus the residue blocks restore with **no positive power of `r`**. The apparent `r^3` block count is canceled by the actual block volumes. This part of G489 is a hostile **PASS**.

The full-split entropy condition is

\[
(T/r)^3>p^{1/2+\varepsilon},
\]

with formal boundary

\[
\boxed{\rho<(4\beta-1)/10.}
\]

This also passes.

## 2. New strengthening: split only two Type-III variables

G505 finds that the full split is unnecessarily expensive in entropy. Split only

\[
d=a+rm,\qquad \ell=b+rn,
\]

and leave `k` unsplit. With `y_1=m+a r^{-1}`, `y_2=n+b r^{-1}`,

\[
\boxed{
 e_{pr}(K\overline{d\ell k})
 =e_r(K\bar p\bar a\bar b\bar k)
 e_p(Kr^{-3}\bar y_1\bar y_2\bar k).}
\tag{1}
\]

The residual phase in (1) is now a **unary coefficient in `k`**. Since Bourgain--Garaev Theorem 13 permits arbitrary separate coefficients of modulus at most one, it is absorbed as

\[
\alpha_3(k)=c(k)1_{(k,r)=1}
 e_r(K\bar p\bar a\bar b\bar k).
\]

The two split variables retain the legal coefficients `mu(d)` and normalized `Lambda(ell)`. Smooth unary weights and unit masks are also legal.

The actual residue-block volumes again sum to at most `T^3`; hence there is still **no `r^c` restoration cost**. But the prime-field product length improves from `P/r^3` to

\[
\boxed{P/r^2.}
\]

Therefore the entropy condition becomes

\[
P/r^2>p^{1/2+\varepsilon},
\]

with formal boundary

\[
\boxed{
\rho<\rho_2(\beta):=\frac{4\beta-1}{6}.}
\tag{2}
\]

Since

\[
\boxed{
\rho_2-(2\beta-1)=\frac{5-8\beta}{6}>0
}
\]

for every `beta<7/12`, **every physical Route213 residual cell `0<=rho<=2beta-1` is entropy-legal under the two-variable split.**

The margin is uniform: throughout the whole strip,

\[
\frac{\beta-2\rho}{1/2-\rho}\ge\frac34.
\]

Hence one may fix, for example, `epsilon_BG=1/5`, and obtain one uniform existential

\[
\eta_0=\delta_{BG}(1/5,3)>0
\]

from the printed prime-field theorem.

This strengthening is absent from G489, Route217 and Route220. It removes their **entropy** obstruction for the tensor interface, but it does not make the existential BG exponent numerical.

## 3. One-variable splitting is not free

If only one Type-III variable is split, the residual phase has the form

\[
e_r(C\bar\ell\bar k),
\]

a joint coefficient of the two unsplit variables. Theorem 13 does not allow an arbitrary joint mask. Multiplicative-character separation reintroduces square-root mass: on a prime residual, the normalized Fourier `L^1` mass of `u\mapsto e_r(c\bar u)` is

\[
r^{1/2}(1+o(1)).
\]

So **two variables are the minimal zero-positive-power split** available from the printed unary-coefficient theorem.

## 4. Repair: the correct prime-saving threshold is G489's direct Route200 threshold

The blind provisional incorrectly inserted the tensor `p^{-eta}` gain into Route213's hard Irving branch and therefore claimed an automatic collar near `rho=lambda` for each fixed `beta`. That insertion is not justified by the black-box theorem.

The tensor estimate is instead a direct second estimate on the original balanced Type-III packet. The correct deletion threshold is

\[
\boxed{
\eta>\eta_{\rm direct}(\beta,\rho)
:=\frac{16\beta-9}{24(1/2-\rho)}.}
\tag{3}
\]

This is exactly G489's threshold and receives a hostile **PASS**.

The smaller/larger Route213 branch target

\[
\frac{2\beta-1-\rho}{4(1/2-\rho)}
\]

remains only an **ideal future insertion threshold** unless a theorem is proved inside the Irving branch itself. The two thresholds cross at

\[
\rho_\times=(3-4\beta)/6.
\]

Because Bourgain--Garaev prints only an existential exponent, (3) gives no explicit numerical post-`9/16` polygon.

## 5. Stronger qualitative consequence near the wall

The two-variable split nevertheless has a real consequence. Its BG entropy condition holds uniformly for **all** `0<=rho<=lambda`. Let `0<eta_*<eta_0` absorb logarithmic/subpower losses. The worst direct threshold over the entire residual strip is

\[
\eta_{\max}(\beta)
=
\frac{16\beta-9}{24(3/2-2\beta)}
\longrightarrow0
\qquad(\beta\downarrow9/16).
\]

Therefore, for some fixed but non-effective `c>0`, the entire Route213 residual exponent strip of this balanced Type-III structural core is directly power-saving whenever

\[
\boxed{
\frac9{16}<\beta<\frac9{16}+c.
}
\tag{4}
\]

Equivalently, in terms of the unknown fixed `eta_*`, it is enough that

\[
\boxed{
\beta<\frac{9+36\eta_*}{16+48\eta_*}.}
\tag{5}
\]

This strengthens G489's fixed-`rho_0` qualitative post-wall component to a **whole residual-strip component statement**, but it is deliberately classified as a literature-dependent candidate, not a certified numerical parent polygon. A further independent audit of the new two-split attachment is appropriate before promotion.

## 6. Hostile scope audit

- **Arbitrary squarefree `r`:** two-split uses the full residual directly; no divisor/factorability hypothesis on `r` is needed.
- **Nonunits:** the inherited inverse packet already has `(d ell k,pr)=1`; only unit residue classes are used.
- **Weights:** Bourgain--Garaev allows arbitrary unary bounded coefficients. `mu`, normalized `Lambda`, `c(k)`, unit masks, and separate smooth weights are legal.
- **Prime powers:** `Lambda` prime powers may remain in the bounded coefficient; modulus prime powers are absent because the Route205 core is squarefree.
- **Fixed `N`:** no target averaging is used.
- **Frequencies:** for nonzero material `h`, `K=Nh`; throughout the target `H=N^{beta-1/2}<p` with exponent margin at least `1/4`. Thus `p|K` can only occur through the exceptional fixed-target giant primes `p|N`, of which there are only `O_beta(1)` and which are isolated separately.
- **Zero/principal:** `h=0` is not covered. G505 remains an off-zero balanced Type-III component theorem.
- **Signs:** `mu(q)=-mu(r)` is retained. No cancellation credit is taken from it.
- **Family restoration:** “no positive `r` power” refers to the CRT residue blocks only; inherited modulus/residual/frequency restoration remains exactly as in Route200/213.
- **Transition collars:** Route205/216 equality/factorization collars outside the strict structural core remain live.

## 7. Final classification

| Claim | Verdict |
|---|---|
| G489 three-split CRT identity | **PASS / proved_lemma** |
| G489 no-positive-`r` residue restoration | **PASS / proved_lemma** |
| G489 entropy line `(4beta-1)/10` | **PASS** |
| G489 direct threshold (3) | **PASS** |
| G505 provisional Route213-internal collar | **REPAIRED / unsupported insertion withdrawn** |
| two-variable CRT split (1) | **proved_lemma** |
| two-split entropy line `(4beta-1)/6` | **proved_lemma from BG13 hypothesis** |
| BG source-legal over entire Route213 residual strip | **proved component interface** |
| one-variable zero-cost split | **refuted for current theorem interface** |
| non-effective whole-residual post-wall interval (4) | **candidate_breakthrough / literature-dependent** |
| explicit numerical post-wall endpoint from BG13 | **OPEN** |
| whole U1 / Goldbach | **OPEN** |

### Parent-facing reusable update

> **G505 hostile verdict on G489:** the full three-variable tensor-CRT lemma, its no-`r^c` restoration ledger, and its entropy line are correct. However the entropy wall is not intrinsic. Splitting only two balanced Type-III variables modulo the full residual leaves the residual CRT phase as a unary coefficient on the third variable, which Bourgain--Garaev Theorem 13 permits. Hence the zero-positive-power tensor interface is source-legal on the entire Route213 residual strip, with block entropy `P/r^2` and formal line `rho<(4beta-1)/6`. The correct direct deletion threshold remains `(16beta-9)/(24(1/2-rho))`; one may not multiply the tensor saving into Route213's Irving branch without a new insertion theorem. Because the BG exponent is existential, no numerical polygon follows, but a non-effective whole-residual component interval immediately above `beta=9/16` does follow at the theorem-interface level.

**Goldbach remains OPEN.**
