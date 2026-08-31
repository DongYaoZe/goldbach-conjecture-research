# G654 PROVISIONAL — blind target-sieved Möbius BV audit

Date: 2026-08-31
Durable child: `goldbach-g654-260831`
Logical session: `s_2c3d761420d0e5afd3ad544b`

**BLINDNESS CERTIFICATE.** This provisional was written before reading `outputs/G644/*` or any synthesis explicitly derived from G644. Inputs used: `tasks/G654.md`, `00_RESEARCH_PROTOCOL.md`, Route287 and its pre-existing G612/G619 repair context, Murty–Vatwani, and an independent primary-source audit of Siebert–Wolke (1971) from the GDZ full text.

## Provisional verdict

No source-legal proof of the full Route287 theorem for arbitrary polynomial-size adversarial target `c` has been obtained. However the missing theorem is substantially narrowed.

There is an overlooked **positive printed theorem**: Siebert–Wolke Satz 1a already treats

\[
f_m(n)=f(n)1_{(n,m)=1}
\]

**uniformly in the auxiliary sieve target `m`**, provided

\[
\omega(m)\le A_1\log\log x.
\]

Taking `f=mu`, their beta is `1/2`, so Satz 1a gives exactly the desired root-minus-log maximal BV form for

\[
\mu(n)1_{(n,c)=1}
\]

whenever `omega(c)=O(log log x)`. Thus Route287 is not missing target-sieving per se; it is missing removal of the printed `omega(c)` restriction.

For a general polynomial-size adversarial `c`, `omega(c)` can be of order `log x/log log x`, so the printed theorem is insufficient.

## Exact Dirichlet-series anatomy

For `(q,c)=1`,

\[
F_c(s,\chi)
:=\sum_{n\ge1}\frac{\mu(n)1_{(n,c)=1}\chi(n)}{n^s}
=L(s,\chi)^{-1}P_c(s,\chi),
\]

where

\[
P_c(s,\chi)=\prod_{p|c}(1-\chi(p)p^{-s})^{-1}.
\]

Equivalently

\[
f_c=\mu*g_c,
\qquad
g_c(d)=1_{\{p|d\Rightarrow p|c\}}.
\]

Hence for `(q,c)=1`,

\[
\sum_{\substack{n\le y\\n\equiv a\pmod q}}f_c(n)
=
\sum_{\substack{d\le y\\p|d\Rightarrow p|c}}
\sum_{\substack{m\le y/d\\m\equiv a\bar d\pmod q}}\mu(m).
\tag{P1}
\]

This identity is exact.

## Where the Siebert–Wolke restriction enters

The GDZ primary scan of Satz 1a (printed p.329) defines the same target-sieved sequence `f_m` and states uniformity in `m` under `omega(m)<=A_1 log log x`. In Lemma 1 / pp.329–330 they factor the twisted Dirichlet series as

\[
F_m(s,\chi)=L(s,\chi)^{-\tau}G_m(s,\chi)
\]

and bound the finite Euler-factor part `G_m` pointwise by a fixed power of `log x`. Pages 334–336 then spend this pointwise bound before the large-sieve/Hölder steps.

For `f=mu`, the target part is precisely `P_c`. Near the root contour `sigma=1/2+o(1)`,

\[
|P_c(s,\chi)|
\le\prod_{p|c}(1-p^{-\sigma})^{-1}.
\]

For a primorial-type polynomial target (`log c \asymp z`, primes `p<=z`),

\[
\log\prod_{p|c}(1-p^{-1/2})^{-1}
\asymp \sum_{p\le z}p^{-1/2}
\asymp \frac{2\sqrt z}{\log z},
\]

so the direct pointwise loss may be

\[
\exp\!\left(O\!\left(\frac{\sqrt{\log x}}{\log\log x}\right)\right)=x^{o(1)},
\]

not `(log x)^{O(1)}`. The G654 task explicitly forbids spending such an `N^{o(1)}` factor against an arbitrary-log theorem. Therefore the naive “same Siebert–Wolke proof with `c` varying” is not source-legal.

## Exact small-divisor transfer and the mesoscopic obstruction

From (P1), fix `D=(log x)^C`. For `d<=D`, bare Möbius BV at length `x/d` applies to every global modulus

\[
q\le x^{1/2}(\log x)^{-B}
\]

provided `B` is enlarged by `C/2+O(1)`. Summing the resulting errors is cheap because

\[
\sum_{p|d\Rightarrow p|c}\frac1d
=\prod_{p|c}(1-p^{-1})^{-1}
=\frac{\operatorname{rad}(c)}{\varphi(\operatorname{rad}(c))}
\ll \log\log(3c).
\]

Thus the complete target-divisor range `d<=log^C x` is source-legally arbitrary-log negligible after reserving finitely many logarithms.

The obstruction is the **mesoscopic tail**

\[
(\log x)^C<d<x^\eta,
\qquad p|d\Rightarrow p|c.
\tag{P2}
\]

For these `d`, the inner Möbius variable has length `x/d`, whose own BV root is `x^{1/2}d^{-1/2}`. This no longer reaches the required global moduli `x^{1/2}log^{-B}x`. Triangle inequality over the target-divisor family is illegal at logarithmic precision: its multiplicity can be `x^{o(1)}`, and neither `sum 1/d` nor a fixed polylog cutoff makes the whole (P2) tail arbitrarily logarithmically small uniformly for primorial-type targets.

Polynomially large `d` can be paid against a fixed power, but (P2) has neither a fixed-power sparsity margin nor source-legal root coverage. This is the precise divisor-family gap in the direct inclusion–exclusion / convolution transfer.

## A promising but presently unproved repair

The pointwise Euler factor is large, but its coefficient **square mass** is only logarithmic. At

\[
\sigma=\frac12+\frac1{\log x},
\]

one has

\[
\sum_{d\ge1}\frac{g_c(d)^2}{d^{2\sigma}}
=
\prod_{p|c}(1-p^{-2\sigma})^{-1}
\le \zeta(2\sigma)
\ll \log x,
\tag{P3}
\]

uniformly in `c`.

Thus the natural successor is not another pointwise bound for `P_c`, but a **character-averaged mean-square/higher-moment insertion of the target Euler factor inside the Siebert–Wolke proof**. If one could replace their pointwise `G_m` expenditure by an averaged estimate retaining (P3), the forbidden `omega(c)` loss might collapse to a fixed logarithmic cost.

I have not completed that replacement. A standard finite Dirichlet-polynomial large sieve cannot simply be quoted for the infinite target-smooth Euler factor without controlling the truncation/length term; doing so naively reintroduces the same mesoscopic divisor tail. Therefore this remains a candidate theorem interface, not a proof.

## Provisional classification

- Siebert–Wolke Satz 1a gives target-sieved Möbius root-minus-log BV for `omega(c)=O(log log x)`: **literature / proved attachment**.
- Exact convolution (P1): **proved lemma**.
- `d<=log^C x` transfer from bare Möbius BV: **proved component**.
- Naive all-`c` extension of Siebert–Wolke by pointwise Euler-factor bounds: **refuted as an arbitrary-log argument**.
- Mesoscopic target-divisor family (P2): **open obstruction**.
- Mean-square Euler-factor identity (P3): **proved identity / candidate route**, not yet a BV theorem.

No whole Route287 or H4 closure follows. Goldbach remains OPEN.
