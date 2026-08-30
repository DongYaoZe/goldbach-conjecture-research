# G491 RESULT — hostile certification of Route206 polylog lift compression, with a strict-boundary repair

Date: 2026-08-30
Durable child: `goldbach-g491-260830`

## Verdict

**HOSTILE PASS with a theorem-statement repair. Goldbach remains OPEN.**

G491 audited G478/Route206 end to end: exact lift coefficient, induced-character multiplicity, prime-box coprimality, retained `(h,s)=1`, inverse-phi square mass, primitive large-sieve weights, dyadic conductor/lift families, Route125 `H^{-1}`, fixed-target uniformity, legal localizers, principal/zero terms, and the transition to G448.

No fatal missing factor was found. The core estimate

\[
\boxed{
\mathfrak G(S)
\ll Q^2H S^{-2}(\log N)^C
}
\tag{491.1}
\]

is correct on the G478 lift-diagonal range.

The required repair is that literal CRT diagonalization needs a **fixed support margin**:

\[
\boxed{
C_{\rm supp}S^2H<Q,
}
\tag{491.2}
\]

not merely an unqualified symbolic `S^2H<Q` all the way to the transition. The equality/bare-boundary case remains under G448.

This repair does not weaken the polylog compression. A clean quantitative handoff is to fix, for example,

\[
\boxed{\delta_0=1/3<5/12.}
\]

Then:

- G478 handles `log^B N<s<Q^{1/3}` with a fixed power margin in (491.2);
- G448 handles the complete `s>=Q^{1/3}` family with fixed-power saving.

Hence for every requested `A>0`, after choosing

\[
B>\frac{A+C_*}{2},
\]

the entire nonprincipal lift tail

\[
\boxed{s>(\log N)^B}
\]

is `O_A(N log^{-A}N)`. The theorem-facing critical conductor family can therefore be compressed to

\[
\boxed{1\le s\le(\log N)^B.}
\tag{491.3}
\]

The primitive face `s=1` and fixed small lifts remain critical. Route206 is a component reduction, not a deletion of M2 or Goldbach.

---

## 1. Exact conductor/lift coefficient

For squarefree

\[
q=rs,
\qquad(r,s)=1,
\]

and a character modulo `q` induced from primitive `chi* mod r`, on the critical primitive numerator layer `(Nh,q)=1`, G448 gives

\[
\tau_q(\chi;Nh)
=
\mu(s)\chi^*(s)\overline{\chi^*(Nh)}\tau_r(\chi^*).
\]

Since `mu(q)=mu(r)mu(s)`,

\[
\boxed{
\mu(q)\tau_q(\chi;Nh)
=
\mu(r)\chi^*(s)\overline{\chi^*(Nh)}\tau_r(\chi^*).
}
\tag{491.4}
\]

Thus the exact lift coefficient is

\[
\boxed{\chi^*(s)/\phi(s),}
\]

not a Möbius-signed lift coefficient.

No induced-character multiplicity is missing: every character modulo squarefree `q` has a unique primitive conductor `r|q` and therefore a unique lift quotient `s=q/r`. `CHECKER.py` verifies the exact counting identity

\[
\sum_{r|q}\phi^*(r)=\phi(q)
\]

for every squarefree `q<300`.

---

## 2. Prime-box restrictions are genuinely independent of s in the audited range

The exact conductor formula contains

\[
P_{i,\chi^*}^{(s)}
=
\sum_{p\asymp P_i\atop(p,s)=1}w_i(p)\chi^*(p).
\]

In Q-scale,

\[
P_i=Q^{\beta+o(1)},
\qquad4/7<\beta<7/12.
\]

For the fixed handoff `S<=Q^{1/3}`,

\[
S/P_i\le Q^{-5/21+o(1)}.
\]

Hence every prime in the prime box exceeds every prime divisor of `s`, uniformly for the legal fixed-width supports. Therefore

\[
\boxed{P_{i,\chi^*}^{(s)}=P_{i,\chi^*}}
\tag{491.5}
\]

throughout the G478 side of the handoff.

---

## 3. Lift-frequency energy and the strict margin

For fixed conductor `r`, G478 sums

\[
L_{r,\chi}
=
\sum_{s\asymp S}
\frac{W_r(s)\chi(s)}{\phi(s)}
\sum_{h\asymp H\atop(h,s)=1}
a_h\overline{\chi(h)}.
\]

Character orthogonality gives

\[
s_1h_2\equiv s_2h_1\pmod r.
\]

On the legal dyadic supports,

\[
|s_1h_2-s_2h_1|
\le C_{\rm supp}SH.
\]

Since `r~Q/S`, literal equality requires the fixed-margin condition (491.2). Once it holds,

\[
s_1h_2=s_2h_1.
\]

The retained exact coprimalities `(s_i,h_i)=1` make both fractions reduced, so

\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\tag{491.6}
\]

Thus the energy is purely diagonal even for arbitrary complex legal localizer coefficients.

For `S<=Q^{1/3}` and `beta<7/12`,

\[
S^2H/Q\le Q^{-1/6+o(1)},
\]

so every fixed support constant is absorbed. The repaired proof stays far from the true boundary `S=Q^{1-beta}`.

---

## 4. The inverse-phi mass is correct

G478 uses

\[
\boxed{
\sum_{s\asymp S}\frac1{\phi(s)^2}\ll S^{-1}.
}
\tag{491.7}
\]

This is valid. Writing

\[
g(n)=\left(\frac n{\phi(n)}\right)^2,
\]

one has `g=1*a` with multiplicative `a` supported on squarefree integers and

\[
a(p)=\frac{2p-1}{(p-1)^2}=O(1/p).
\]

Therefore

\[
\sum_d\frac{|a(d)|}{d}<\infty,
\qquad
\sum_{n\le X}g(n)\ll X,
\]

and (491.7) follows from `phi(s)^{-2}=g(s)s^{-2}` on `s~S`.

Squarefreeness, `(s,r)=1`, and the exact `rs~Q` subfamily only decrease this positive sum.

---

## 5. Primitive large-sieve weights: no missing conductor factor

The primitive multiplicative large sieve has the exact weight

\[
\sum_{r\le R}
\frac r{\phi(r)}
\sum_{\chi\bmod r}^{*}
\left|\sum_n c_n\chi(n)\right|^2
\ll
(R^2+U)\sum_n|c_n|^2.
\tag{491.8}
\]

For

\[
D_\chi=P_{1,\chi}P_{2,\chi},
\qquad
\sum|c_n|^2\ll U(\log N)^C,
\]

this gives

\[
\sum_{r\asymp R_c}
\frac1{\phi(r)}
\sum_{\chi}^{*}|D_\chi|^2
\ll
R_c^{-1}(R_c^2+U)U(\log N)^C.
\tag{491.9}
\]

The lift energy gives

\[
\sum_{r\asymp R_c}
\frac r{\phi(r)}
\sum_{\chi}^{*}|L_{r,\chi}|^2
\ll
R_c^2\frac HS(\log N)^C.
\tag{491.10}
\]

Because `|tau_r(chi*)|=sqrt(r)`, the exact Cauchy split is

\[
\frac{\sqrt r}{\phi(r)}
=
\left(\frac r{\phi(r)}\right)^{1/2}
\left(\frac1{\phi(r)}\right)^{1/2}.
\]

Hence

\[
\mathfrak G(S)
\ll
\left(R_c^2\frac HS\right)^{1/2}
\left(R_c^{-1}(R_c^2+U)U\right)^{1/2}L^C.
\]

In the first regime, with

\[
R_c=Q/S,
\qquad U=QH,
\qquad R_c^2\ge U,
\]

this is exactly (491.1). No `R_c`, `phi`, lift-count, or conductor-multiplicity factor is missing.

---

## 6. Route125 localizers and fixed N

G418 certifies that every legal transformed Route125 M2 localizer is a `log^C N`-controlled tensor superposition of one-variable weights in

\[
q,h,p_1,p_2,
\]

with arbitrary-power small truncation error.

After `q=rs`, the q-weight becomes a bounded coefficient `W_r(s)` for fixed `r`; the h- and prime-coefficients remain one-variable. The exact diagonal (491.6) handles arbitrary complex `W_r(s)` and `a_h` by absolute squares, while the large sieve is uniform in arbitrary semiprime coefficients with the prescribed `L^2` norm.

Therefore the result is uniform over the **legal normalized Route125 localizer class**. If its fixed bookkeeping exponent is `C_*`, the threshold is technically

\[
B=B(A,C_*).
\]

Route206's shorthand `B(A)` is valid only because that normalized localizer class is fixed. No claim is uniform over arbitrarily rescaled/unbounded “localizers”, which are outside the legal interface.

The target `N` remains fixed. On `(Nh,q)=1`, the phase `overline{chi*(N)}` has modulus one. No target average or exceptional-target set is used.

---

## 7. Route125 H^{-1} and the actual polylog compression

The physical M2 material-frequency block is

\[
\mathcal B=H^{-1}\mathfrak G.
\]

Since `Q^2=N`, (491.1) gives

\[
\boxed{
\mathcal B(S)
\ll N S^{-2}L^{C_*}.
}
\tag{491.11}
\]

There is no extra h-cardinality: the complete h-polynomial was inside the energy before Cauchy.

Choose `B>(A+C_*)/2`. For the G478 range,

\[
\sum_{L^B\lesssim S<Q^{1/3}}\mathcal B(S)
\ll
NL^{C_*-2B}
\ll_A NL^{-A}.
\tag{491.12}
\]

Each block already sums all literal lifts `s~S`, so no additional `S` or number-of-lifts factor is restored.

For the complementary range, G448 gives

\[
\mathcal B_{s\ge Q^{1/3}}
\ll N^{3/4+o(1)},
\tag{491.13}
\]

which beats `NL^{-A}` for every fixed `A`.

Thus G478 + G448 prove the fully quantitative global tail statement

\[
\boxed{
\mathcal B_{s>L^B}
\ll_A NL^{-A}.
}
\tag{491.14}
\]

This is the hostile-certified content of Route206.

---

## 8. Principal, zero, and component boundaries

The original principal character corresponds to conductor `r=1` and is not part of the near-primitive G478 block. G448 already gives

\[
H^{-1}\mathfrak G_{\rm princ}
\ll N^{\beta+o(1)},
\qquad\beta<7/12,
\]

a fixed-power saving.

The Route125 Poisson zero mode is a separate component. G478/Route206 concerns the **material nonzero-frequency M2 joint moment** and does not prove anything new about the zero mode.

Likewise the exact primitive-layer coefficient (491.4) must not be transferred to `(Nh,q)>1`; those numerator-gcd layers use the general Ramanujan factor and were already power-deleted in G418/Route190.

Therefore the final compression is a valid M2 component reduction, not a statement about every term of the original two-Möbius decomposition.

---

## 9. Final classification

| Interface item | G491 verdict |
|---|---|
| exact `chi*(s)/phi(s)` lift coefficient | **PASS** |
| hidden induced-character multiplicity | **NONE; PASS** |
| prime-box coprimality with `s` | **PASS in fixed-margin G478 range** |
| retained `(h,s)=1` | **PASS; essential** |
| bare `S^2H<Q` at transition | **REPAIR** |
| fixed-margin `C_supp S^2H<Q` | **PASS** |
| `sum phi(s)^(-2)<<1/S` | **PASS** |
| primitive large-sieve weights | **PASS** |
| dyadic conductor/lift family restoration | **PASS** |
| Route125 `H^{-1}` | **PASS** |
| legal normalized localizer uniformity | **PASS** |
| fixed adversarial `N` | **PASS** |
| principal character | **separately power-small** |
| Poisson zero mode | **outside Route206** |
| transition to G448 | **PASS via fixed `delta_0<5/12`** |
| compression to `s<=log^B N` | **HOSTILE-CERTIFIED** |
| primitive `s=1` deleted | **NO** |
| whole M2 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

The recommended parent repair is to state Route206 using a fixed support margin, or equivalently to formulate the proof with an explicit fixed handoff such as `Q^{1/3}` to G448. Under that repair, the polylog lift compression is sound.