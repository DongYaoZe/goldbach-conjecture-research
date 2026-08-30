# G106 RESULT — Route061 sharpened Huang--Li contour survives hostile audit

## Verdict

**SURVIVES, with two proof-level clarifications and no fatal loss.**

Starting from the cached Huang--Li v2 primary TeX, I independently rederived the actual-contour bounds used by `PARENT_ROUTE_061`. For even `N`, both

1. Huang--Li's coefficient Lemma 2 (`serieslemma`), and
2. the independently reconstructed analogue of their cited Goldston--Yildirim Lemma 1,

admit the uniform error shape

\[
O\!\left((\log R)^C(\log\log N)^C e^{-c\sqrt{\log R}}\right)
\]

on the Huang--Li contour, provided

\[
\sqrt{\log R}\ge K\log\log N
\]

for a fixed sufficiently large absolute `K` (or any equivalent fixed-slack formulation). The constants `c,C>0` may be chosen independently of `N,R` once that slack is fixed.

Consequently, for any fixed `A`, choosing

\[
\sqrt{\log R}\ge K_A\log\log N
\]

with `K_A` large enough gives `O_A((log N)^(-A))`. If one wants **one fixed function** `R(N)` to give every fixed logarithmic order `A`, one should require

\[
\frac{\sqrt{\log R}}{\log\log N}\to\infty.
\]

In particular

\[
\boxed{\alpha=\exp((\log\log N)^3)}
\]

safely gives arbitrary logarithmic saving in **both** coefficient lemmas.

This verifies the analytic coefficient core of Route061. It does **not** by itself verify the downstream centered-packet or multiple-small-factor closure, so it is not a proof of Goldbach.

---

## 1. What Huang--Li actually prove

Huang--Li define

\[
f_N(s)=\sum_{(d,N)=1}\frac{\mu(d)g_N(d)}{\varphi(d)d^s}
      =\zeta(1+s)^{-1}h_N(s),
\]

with

\[
h_N(s)=
\prod_{p\mid N}(1-p^{-1-s})^{-1}
\prod_{p\nmid N}
(1-p^{-1-s})^{-1}
\left(1-\frac{p-1}{(p^2-p-1)p^s}\right).
\]

Their Lemma 2 concerns

\[
f_N'(s)
=\sum_{(d,N)=1}
\frac{\mu(d)\log(1/d)g_N(d)}{\varphi(d)d^s}.
\]

They take

\[
\sigma_0=\frac1{\log R},\qquad
\sigma_1=-\frac{c_0}{\log T},
\]

and finally

\[
T=\exp(\sqrt{c_0\log R}).
\]

Hence the shifted line is only

\[
\sigma_1=-\delta,\qquad
\delta=\sqrt{\frac{c_0}{\log R}},
\]

not the whole strip `sigma>=-1/4` on which their published proof makes its crude `exp((log N)^(1/4))` estimate.

That observation is exactly the exploitable slack in Route061.

---

## 2. The prime-divisor bound is valid, but it needs a real proof

Let

\[
L=\log N,\qquad \ell=\log\log(3N).
\]

Assume `delta<=1/4` and `delta ell<=M` for a fixed constant `M`.

For `p|N` with `p<=2L`,

\[
p^\delta\le e^{\delta\log(2L)}\ll_M1,
\]

so

\[
\sum_{\substack{p\mid N\\p\le2L}}p^{-1+\delta}
\ll_M\sum_{p\le2L}\frac1p
\ll\log\log(2L)
\ll\log\ell,
\]

and

\[
\sum_{\substack{p\mid N\\p\le2L}}
\frac{\log p}{p^{1-\delta}}
\ll_M\sum_{p\le2L}\frac{\log p}{p}
\ll\log(2L)
\ll\ell.
\]

The omitted issue is the possible presence of prime divisors much larger than `2 log N`. Split them off. If there are `k` such primes, then their product divides `rad(N)<=N`, so

\[
k\log(2L)\le L,
\qquad
k\le\frac{L}{\log(2L)}.
\]

Since the relevant weights are decreasing for large `p`,

\[
\sum_{\substack{p\mid N\\p>2L}}p^{-1+\delta}
\ll \frac{L}{\log L}(2L)^{-1+\delta}
\ll \frac{L^\delta}{\log L}
\ll_M1,
\]

and similarly

\[
\sum_{\substack{p\mid N\\p>2L}}
\frac{\log p}{p^{1-\delta}}
\ll L(2L)^{-1+\delta}
\ll L^\delta
\ll_M1.
\]

Therefore

\[
\boxed{
\sum_{p\mid N}p^{-1+\delta}\ll_M\log\ell,
\qquad
\sum_{p\mid N}\frac{\log p}{p^{1-\delta}}\ll_M\ell.
}
\]

So Route061's intended product-constraint estimate is correct. The source/route should merely make the large-prime split explicit.

---

## 3. `h_N`, `H_N` and their derivatives really are only poly-`loglog N`

For the finite `p|N` product

\[
P_N(s)=\prod_{p\mid N}(1-p^{-1-s})^{-1},
\]

on `sigma>=-delta`, `delta<=1/4`, the denominators are uniformly separated from zero. Hence

\[
\log|P_N(s)|
\ll\sum_{p\mid N}p^{-1+\delta}
\ll\log\ell,
\]

and

\[
\left|\frac{P_N'(s)}{P_N(s)}\right|
\ll
\sum_{p\mid N}\frac{(\log p)p^{-1+\delta}}
{1-p^{-1+\delta}}
\ll\ell.
\]

Thus

\[
|P_N(s)|+|P_N'(s)|\ll\ell^C.
\]

There is no hidden growth in the generic Euler products. For Huang--Li's `h_N`, if `y=p^{-s}`, the generic local factor is

\[
G_p(s)=\frac{1-(p-1)y/(p^2-p-1)}{1-y/p},
\]

and exactly

\[
G_p(s)-1
=-\frac{y}{p(p^2-p-1)(1-y/p)}.
\]

On `sigma>=-1/4` this is `O(p^{-11/4})`, and its first derivative is `O((log p)p^{-11/4})`.

For the reconstructed Lemma 1,

\[
F_N(s)=\sum_{(d,N)=1}\frac{\mu(d)}{\varphi(d)d^s}
      =\zeta(1+s)^{-1}H_N(s),
\]

where

\[
H_N(s)=
\prod_{p\mid N}(1-p^{-1-s})^{-1}
\prod_{p\nmid N}(1-p^{-1-s})^{-1}
\left(1-\frac{p^{-s}}{p-1}\right).
\]

Its generic local factor satisfies exactly

\[
K_p(s)-1
=-\frac{p^{-s}}{p(p-1)(1-p^{-1-s})},
\]

hence `O(p^{-7/4})`, with derivative `O((log p)p^{-7/4})`, on the same strip.

Therefore, whenever `delta ell=O(1)`, both products satisfy

\[
\boxed{
|h_N(s)|+|h_N'(s)|+|H_N(s)|+|H_N'(s)|
\ll \ell^C.
}
\]

This is the main new uniformity claim of Route061, and it is correct.

---

## 4. Zero-free region: a minor source-level gap, not a failure

The Huang--Li TeX states, for `|t|>=2`,

\[
\frac1{\zeta(s)}\ll\log|t|,
\qquad
\frac{\zeta'(s)}{\zeta(s)}\ll\log|t|.
\]

One must not apply the second estimate literally near the pole at `s=1`. In the shifted variable used here, `zeta'/zeta(1+s)` behaves like `-1/s` near `s=0`.

The correct object is

\[
Z(s)=\frac1{\zeta(1+s)}.
\]

Inside a slightly narrowed classical zero-free rectangle,

\[
|Z(s)|\ll\log T,
\qquad
|Z'(s)|\ll(\log T)^2,
\]

for heights `2<=|t|<=T`; on `|t|<=2`, `Z(s)=s+O(s^2)` and both `Z,Z'` are bounded on a fixed compact neighborhood.

Thus throughout the contour

\[
f_N'(s)=Z(s)h_N'(s)+Z'(s)h_N(s)
\ll \ell^C(\log T)^2.
\]

So the low-height issue costs only powers of logarithms. It does not touch the decisive `exp(-c sqrt(log R))` factor.

---

## 5. Perron truncation does not reintroduce `N`

Huang--Li's Lemma 2 coefficient obeys

\[
|a_N(d)|
\le \frac{|\log d|}{\varphi(d)}
\ll\frac{(\log d)^2}{d}
\]

uniformly in `N`, because `0<g_N(d)<=1`. Their displayed truncated Perron estimate therefore remains

\[
E_N\ll\frac{(\log R)^3}{T}.
\]

For the reconstructed Lemma 1, with

\[
b_N(d)=1_{(d,N)=1}\frac{\mu(d)}{\varphi(d)},
\]

one similarly gets for the unweighted sharp sum

\[
E_0\ll\frac{(\log R)^2}{T}.
\]

For the logarithmically weighted sum, the `1/s^2` Perron integral is absolutely truncatable because the Dirichlet series is absolutely convergent on `sigma0>0`; at `sigma0=1/log R` its tail is also

\[
O((\log R)^2/T).
\]

No hidden derivative or truncation loss threatens the new range.

---

## 6. Residue constants are exactly right

For Huang--Li Lemma 2,

\[
f_N(s)=Z(s)h_N(s),\qquad Z(s)=s+O(s^2),
\]

so

\[
f_N'(0)=h_N(0).
\]

Direct local-factor comparison with Huang--Li's definitions of the singular series and `A(N)` gives

\[
\boxed{h_N(0)=\frac{\mathfrak S(N)}{\mathcal A(N)}}.
\]

Hence `f_N'(s)R^s/s` has the source residue `S(N)/A(N)`.

For reconstructed Lemma 1,

\[
F_N(s)=Z(s)H_N(s)=sH_N(0)+O(s^2),
\]

and for even `N`

\[
\boxed{H_N(0)=\mathfrak S(N)}.
\]

Therefore

\[
\operatorname{Res}_{s=0}\frac{F_N(s)R^s}{s^2}
=\mathfrak S(N),
\]

while

\[
\frac{F_N(s)R^s}{s}
\]

is analytic at zero and contributes no residue. Route061's signs and constants are correct.

---

## 7. The resulting strengthened lemmas

Choose the zero-free contour constant with fixed slack and put

\[
T=\exp(\sqrt{c_0\log R}),
\qquad
\delta=\frac{c_0}{\log T}
=\sqrt{\frac{c_0}{\log R}}.
\]

Then

\[
T^{-1}=R^{-\delta}=e^{-\sqrt{c_0\log R}}.
\]

All vertical, horizontal and Perron errors are powers of `log R` and `ell` times one of these two exponentials. Thus there are absolute constants `c,C>0` such that, under fixed slack `sqrt(log R)>=K ell`,

\[
\boxed{
\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)\log(1/d)g_N(d)}{\varphi(d)}
=
\mathfrak S(N)
+O\!\left((\log R)^C\ell^C e^{-c\sqrt{\log R}}\right),
}
\]

and

\[
\boxed{
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}\log\frac Rd
=
\mathfrak S(N)
+O\!\left((\log R)^C\ell^C e^{-c\sqrt{\log R}}\right),
}
\]

\[
\boxed{
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}
=
O\!\left((\log R)^C\ell^C e^{-c\sqrt{\log R}}\right).
}
\]

These are the sharpened coefficient statements Route061 needs.

---

## 8. Exact interpretation of the `sqrt(log R)` threshold

Route061 is correct, but the quantifiers matter.

The Euler-product control itself only needs

\[
\sqrt{\log R}\gg\log\log N
\]

with a fixed constant.

However, an error of order `(log N)^(-A)` means an exponential `e^{-A ell}`. Since the contour contributes `e^{-c sqrt(log R)}`, a **specified** `A` requires a sufficiently large proportionality constant:

\[
\sqrt{\log R}\ge C_A\ell.
\]

Equivalently, for that requested `A`,

\[
\log R=C_A'\ell^2
\]

with `C_A'` large enough is sufficient.

If `R(N)` itself is fixed once and for all and must give **every** fixed `A`, then fixed proportionality is not enough; one needs

\[
\frac{\sqrt{\log R}}{\ell}\to\infty.
\]

Thus Route061's stronger clean condition

\[
\log R\ge \ell^{2+\varepsilon}
\]

is valid and gives all logarithmic orders.

---

## 9. `alpha=exp((loglog N)^3)` is safe for both lemmas

For

\[
\alpha=\exp(\ell^3),
\]

we have

\[
\sqrt{\log\alpha}=\ell^{3/2},
\qquad
\frac{\sqrt{\log\alpha}}{\ell}=\ell^{1/2}\to\infty.
\]

Hence each coefficient error is

\[
\exp(-c\ell^{3/2}+O(\log\ell)),
\]

which is smaller than `e^{-A ell}=(log N)^(-A)` for every fixed `A` once `N` is large.

Therefore the answer to the task's key question is

\[
\boxed{\textbf{YES: }\alpha=\exp((\log\log N)^3)
\text{ gives arbitrary log saving in both coefficient lemmas.}}
\]

---

## 10. Classification

| Route061 claim audited here | G106 verdict |
|---|---|
| actual-contour `p|N` Euler-factor bound | **proved after explicit small/large-prime split** |
| derivative loss `sum (log p)p^{-1+delta} << loglog N` | **proved** |
| generic `h_N` product analytic/uniform near zero | **proved** |
| generic reconstructed `H_N` product analytic/uniform near zero | **proved** |
| Huang--Li Perron truncation remains uniform in `N` | **proved from their displayed formula and coefficient bound** |
| reconstructed Lemma 1 Perron truncation | **proved** |
| zeta zero-free contour | **valid with low-height repair using `1/zeta` and its derivative** |
| `h_N(0)=S(N)/A(N)` | **verified exactly** |
| `H_N(0)=S(N)` for even `N` | **verified exactly** |
| weighted Lemma 1 residue `S(N)` | **verified exactly** |
| unweighted Lemma 1 has no `s=0` residue | **verified exactly** |
| error `polylog * exp(-c sqrt(log R))` under fixed-slack threshold | **proved from standard zero-free/Perron inputs** |
| fixed `sqrt(log R) ~ C loglog N` gives every `A` at once | **false if `C` is fixed independent of `A`; Route061 itself does not need this** |
| `log R=C_A(loglog N)^2` gives requested order `A` | **yes** |
| `log R>=(loglog N)^(2+epsilon)` gives every fixed `A` | **yes** |
| `alpha=exp((loglog N)^3)` works in both lemmas | **yes** |
| downstream full Goldbach closure | **not audited here / still open** |

## Bottom line

The published condition `log N << log R` is substantially stronger than what Huang--Li's actual contour needs for these coefficient Euler products. Route061's sharpened uniformity is not an illusion caused by hidden derivatives or Perron constants. After repairing two presentation details, its coefficient-lemma core is rigorous with standard classical zeta zero-free-region input.

The safe parent-facing statement is:

> For even `N`, the Huang--Li Lemma 2 coefficient sum and the analogous Goldston--Yildirim coefficient sums admit `poly(log R,loglog N) exp(-c sqrt(log R))` errors whenever `sqrt(log R)` is at least a fixed constant times `loglog N`. Consequently `alpha=exp((loglog N)^3)` yields `O_A((log N)^(-A))` for every fixed `A` in all three coefficient estimates.

That analytic upgrade may be promoted. The remaining Route061 obstacles are downstream combinatorial/centering issues, not a failure of this contour audit.
