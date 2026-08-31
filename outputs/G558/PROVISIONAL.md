# G558 PROVISIONAL — blind fixed-small-m material-frequency Poisson replay

Date: 2026-08-31  
Durable child: `goldbach-g558-260831`  
Status before unblinding: **BLIND POSITIVE STRUCTURAL LOCALIZATION / TOP-DUAL BAND REMAINS CRITICAL. M2 OPEN. Goldbach OPEN.**

## 0. Blindness fence

This provisional result was derived **without reading G551 RESULT/TRACE and without reading Route239/240**. The only mathematical project inputs used before this freeze were hostile-certified G517, blind-confirming G535, and hostile-certified Route237, plus `00_RESEARCH_PROTOCOL.md` and `tasks/G558.md`.

Fix one literal squarefree proper quotient
\[
 m=m_0>1,
\]
with the main test case `m_0=3`. Throughout `m_0` is fixed, so constants depending on it do not change any `N`-power exponent.

## 1. Accepted fixed-m proper-projector packet

From G517/G535/Route237, one fixed-`m` component has the form
\[
\mathcal C_m
=
\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp D}^{sf}\mu(d)
\sum_{u=p_1p_2\asymp U}
\sum_h
1_{(h,d)=1}
W_{d,u}(h)
 e_d\!\left(Nh\overline{mu}\right),
\tag{1}
\]
with inherited unit/coprimality conditions, where
\[
D=Q/m,
\qquad Q=N^{1/2},
\qquad H=N^{\beta-1/2+o(1)},
\qquad U=P_1P_2=QH=N^{\beta+o(1)},
\]
\[
\frac47<\beta<\frac7{12}.
\tag{2}
\]
The material `h`-weight is supported on `h\asymp H` (or one signed dyadic analogue) and has the inherited Route125 smooth derivative bounds. The M2 unit layer has `(mu,d)=1`; squarefreeness gives `(m,d)=1`.

The theorem-facing critical scale before the original `H^{-1}` Route125 prefactor is
\[
\boxed{Q^2H}.
\tag{3}
\]

## 2. Exact gcd descent in the material frequency

Expand
\[
1_{(h,d)=1}=\sum_{g\mid(h,d)}\mu(g).
\tag{4}
\]
Write
\[
d=g d',\qquad h=g\ell.
\]
Because `d` is squarefree, `(g,d')=1`, and
\[
e_{gd'}\!\left(Ng\ell\overline{mu}\right)
=e_{d'}\!\left(N\ell\overline{mu}\right).
\tag{5}
\]
The coefficient sign simplifies exactly:
\[
\boxed{\mu(d)\mu(g)=\mu(d').}
\tag{6}
\]
Thus the gcd branch does **not** create an extra absolute divisor weight; it leaves the signed modulus coefficient `mu(d')`.

Since the original `h` support is away from zero, a populated branch has
\[
g\ll H.
\tag{7}
\]

## 3. Exact Poisson transform and divisor survivor

For one normalized smooth `h` localizer, let `L_g=H/g` and use
\[
\widehat w(\xi)=\int_{\mathbb R}w(x)e(-x\xi)\,dx.
\]
Poisson gives
\[
\sum_{\ell\in\mathbb Z}w(\ell/L_g)
 e_{d'}\!\left(N\ell\overline{mu}\right)
=
L_g
\sum_{\substack{k\in\mathbb Z\\
 k\equiv N\overline{mu}\pmod{d'}}}
\widehat w\!\left(-\frac{L_gk}{d'}\right).
\tag{8}
\]
The congruence is exactly equivalent to
\[
\boxed{d'\mid N-mku,\qquad u=p_1p_2.}
\tag{9}
\]
Moreover
\[
\boxed{
\frac{L_g}{d'}=
\frac{H/g}{d/g}=rac Hd,
}
\tag{10}
\]
so the dual scale is independent of the gcd branch. The effective dual length is
\[
K_d\asymp \frac dH\asymp\frac{Q}{mH}.
\tag{11}
\]
For fixed `m=m_0`, this is precisely
\[
\boxed{K_d\asymp Q/H=N^{1-\beta+o(1)}}
\tag{12}
\]
in `N`-power notation.

Consequently the exact transformed fixed-`m` packet is schematically
\[
\boxed{
\mathcal C_m
=
\frac{\mu(m)}{\phi(m)}
\sum_{\substack{g d'\asymp D\\(g,d')=1}}^{sf}
\mu(d')\frac Hg
\sum_{u=p_1p_2}
\sum_{\substack{k\in\mathbb Z\\d'\mid N-mku}}
\widehat W_{g,d',u}\!\left(\frac{Hk}{gd'}\right),
}
\tag{13}
\]
with the inherited support/coprimality conditions. Rapid decay makes `|k|\gg K_dN^\varepsilon` negligible for every fixed requested power/logarithmic accuracy.

This proves the task's proposed exact survivor and dual scale.

## 4. Nonresonant divisor-incidence bound

Put
\[
F=N-mku.
\tag{14}
\]
For `F\ne0` and `|k|\ll K N^\varepsilon`, one has `|F|\ll N^{1+\varepsilon}`. Hence
\[
\#\{d':d'\mid F\}\le \tau(|F|)=N^{o(1)}.
\tag{15}
\]
For each fixed `(u,k)`, summing the Poisson amplitude over populated gcd branches gives
\[
\sum_{g\ll H}\frac Hg\,N^{o(1)}
\ll HN^{o(1)}.
\tag{16}
\]
The semiprime family has at most `UN^{o(1)}` members, with bounded ordered-factor multiplicity.

Therefore a dual family containing `K_*` integers `k` has the robust bound
\[
\boxed{
\mathcal C_m(K_*)
\ll H U K_* N^{o(1)}
}
\tag{17}
\]
away from the exact resonance `F=0`.

## 5. Every fixed-power subtop dual band is negligible

Let `eta>0` be fixed and restrict
\[
|k|\le K N^{-\eta},
\qquad K\asymp Q/H.
\tag{18}
\]
For sufficiently large `N` (with fixed dyadic support constants and fixed `m`), this band cannot contain the equality `N=mku` except for separately isolated endpoint/support accidents; in any case the exact resonance is handled in Section 7 below.

Using `U=QH` and `K=Q/H`,
\[
HUK=H(QH)(Q/H)=Q^2H.
\tag{19}
\]
Thus (17) yields
\[
\boxed{
\mathcal C_m\bigl(|k|\le KN^{-\eta},\ F\ne0\bigr)
\ll Q^2H\,N^{-\eta+o(1)}.
}
\tag{20}
\]
This is a genuine fixed positive power saving. All polylogarithmic physical weights and Route125 smooth-separation costs are absorbed.

Hence **every strict fixed-power band below the top Poisson frequency is deleted**.

## 6. The zero dual frequency is harmless

At `k=0`,
\[
F=N.
\]
The same divisor bound applies directly. There is only one dual frequency, so
\[
\mathcal C_m(k=0)
\ll H U N^{o(1)}
=QH^2N^{o(1)}.
\tag{21}
\]
Relative to `Q^2H`,
\[
\frac{QH^2}{Q^2H}=rac HQ=N^{\beta-1+o(1)}
\le N^{-5/12+o(1)}.
\tag{22}
\]
Thus the zero mode is fixed-power negligible even without using any stronger primitive-numerator coprimality. On the strict primitive numerator layer, inherited `(N,d)=1` makes it smaller still.

## 7. Exact resonance is also harmless

The resonance is
\[
F=0,
\qquad N=mku.
\tag{23}
\]
Because `u=p_1p_2`, each resonant `u` is a divisor of the fixed target `N/m`; the number of such semiprime divisors, including ordered prime-box representations, is `N^{o(1)}`. Then `k=N/(mu)` is fixed by `u`.

When `F=0`, the divisor condition no longer restricts `d'`, so bound the complete `(g,d')` family trivially:
\[
\sum_{g\ll H}\frac Hg
\#\{d'\asymp D/g\}
\ll
\sum_{g\ll H}\frac Hg\frac Dg
\ll HD.
\tag{24}
\]
Hence
\[
\boxed{
\mathcal C_m(F=0)
\ll HD\,N^{o(1)}
\asymp QH\,N^{o(1)}.
}
\tag{25}
\]
Relative to `Q^2H`, this gains
\[
\boxed{Q^{-1}=N^{-1/2}.}
\tag{26}
\]
So the exact resonance is not the top-frequency obstruction.

## 8. The top dual band is genuinely critical for this architecture

For the remaining nonresonant band
\[
|k|\asymp K\asymp Q/H,
\tag{27}
\]
the divisor-incidence estimate (17) gives only
\[
\boxed{
HUK\,N^{o(1)}=Q^2H\,N^{o(1)}.
}
\tag{28}
\]
There is **no fixed positive power left** in the counting ledger. This does not prove a lower bound for the signed top band; it proves that the exact Poisson/gcd/divisor-incidence architecture saturates there.

Thus the fixed-small-`m` proper-projector obstruction localizes sharply to a top-dual-frequency theorem:
\[
\boxed{
|k|\asymp Q/H,
\qquad
 d'\mid N-m_0k p_1p_2,
\qquad
\text{retaining }\mu(d').
}
\tag{29}
\]
Any further deletion must exploit the signed correlation in `mu(d')`, the semiprime factors, or the fixed-target shifted product, rather than only divisor counting.

## 9. Principal/nonunit/prime-power guardrails

- `m=m_0` and `d` are squarefree in the Route237 proper-projector coordinate, so `(g,d')=1` and the sign simplification (6) is exact.
- The reciprocal phase in (1) is only on the inherited unit layer `(mu,d)=1`; nonunit descendants were already part of the hostile-certified Route237 ledger and are not reintroduced by Poisson.
- The balanced M2 selector has distinct prime factors `p_1,p_2`. If the square diagonal `p_1=p_2` is temporarily inserted for separation, its family size is only `P` instead of `U=P^2`; even the top-dual counting bound then gains a fixed factor `P^{-1}` relative to the semiprime family.
- The additive `k=0` term is the only Poisson zero mode and is handled in Section 6. There is no new multiplicative-character principal term in the additive coordinate (13).
- The exact equality `N=mku` is isolated before any divisor bound on `F` and is handled in Section 7; one must not write `tau(F)=N^{o(1)}` at `F=0`.

## 10. Finite checker

A dependency-free checker written under `outputs/G558/checker.py` verifies before unblinding:

1. `mu(d)mu(g)=mu(d')` for squarefree `d=gd'`;
2. `k == N*(mu)^(-1) (mod d')` iff `d'|N-mku`;
3. the Gaussian Poisson identity for the gcd-expanded `h` sum on four squarefree test moduli.

Output:

```text
G558 CHECK PASS
exact sign/congruence checks: 17184
gaussian Poisson cases: 4
max Poisson numerical error: 3.517e-13
scale ledger: H*U*K = Q^2*H; zero H*U/(Q^2*H)=H/Q; resonance H*D/(Q^2*H)=1/Q
```

The numerical Poisson test is only a sign/orientation sanity check; the infinite formulas above follow from exact Möbius inclusion and Poisson summation.

## 11. Blind provisional verdict

Before reading G551 or Route239/240, G558 independently obtains:

- exact survivor `d'|N-m_0 k p_1p_2`: **PASS**;
- dual length `K\asymp Q/H` for fixed `m_0`: **PASS**;
- gcd branch changes the sign to `mu(d')` and does not change `K`: **PASS**;
- zero frequency: **fixed-power negligible**;
- exact resonance `N=m_0ku`: **fixed-power negligible**;
- every strict band `|k|<=K N^{-eta}`: **fixed-power negligible**;
- top band `|k|\asymp K`: **critical at the divisor-incidence scale**;
- full fixed-small-`m` component deleted: **NO**;
- whole proper projector / primitive M2 / Goldbach: **OPEN**.

The sharp successor is a signed fixed-target top-dual-frequency divisor/semiprime theorem for (29), not another low-frequency estimate.
