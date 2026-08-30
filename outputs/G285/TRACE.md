# G285 TRACE — Cauchy-generated second-variable exploration

Date: 2026-08-30
Durable child: `goldbach-g285-260830`
Logical session: `s_fc814bba2a311a53c73233fc`
Run: `r_3a08c7a22a7e43ff5db2efe2`

## Discipline / provenance

Read independently:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G285.md`;
- parent Routes 111, 116, 117, 118, 120, 121, 122.

No sibling G28x RESULT/TRACE was read. No Lean/lake. No push. Child writes are confined to `outputs/G285`.

No external theorem is used as an input to the proved algebraic/no-go statements below. Mentions of “large sieve”, “Chowla-type”, etc. are theorem-interface diagnostics unless explicitly marked otherwise.

## Core dyadic box

Use the Route122 model, with a bounded cutoff `W` absorbing dyadic/end-point details:

\[
C_{A,B}(N)=\sum_{a\asymp A}\sum_{b\asymp B}
\mu(a)\mu(N-ab)(\log b)W(a,b),\qquad AB\asymp N.
\]

Route111 leaves `a` above the square-root Möbius-BV collar, so schematically

\[
A\gtrsim N^{1/2}L^{-B_0},\qquad B\lesssim N^{1/2}L^{B_0},\qquad L=\log N.
\]

The full target is `o(N/L)`; dyadic summation needs spare logarithms, but first audit the raw target scale.

---

## Attack 1 — Cauchy in the long divisor `a`

Cauchy removes the original `mu(a)` sign:

\[
|C_{A,B}|^2\le A\,M_a,
\]
where
\[
M_a:=\sum_{a\asymp A}
\left|\sum_{b\asymp B}(\log b)\mu(N-ab)W(a,b)\right|^2.
\]

Expansion gives
\[
M_a=\sum_{b_1,b_2\asymp B}(\log b_1)(\log b_2)
\sum_{a\asymp A}
\mu(N-ab_1)\mu(N-ab_2)W_1W_2.
\]

Thus the generated conjugate family is `(b1,b2)`, or `h=b1-b2`. The price is exact: the `mu(a)` sign is discarded, and the new theorem target is an averaged family of **two affine Möbius correlations** sharing the fixed intercept `N`.

At `AB\asymp N`, the raw goal `|C|=o(N/L)` requires
\[
M_a=o\!\left(\frac{N^2}{A L^2}\right)
=o\!\left(\frac{A B^2}{L^2}\right).
\]
The termwise weighted bound is `M_a\ll A B^2(\log B)^2`; hence this requires a factor `L^2(\log B)^2` beyond termwise control.

A square-root-size second moment
\[
M_a\ll AB(\log B)^2L^{-K}
\]
would imply
\[
|C_{A,B}|\ll \frac{N\log B}{\sqrt B\,L^{K/2}}.
\]
So such a theorem would close any region satisfying
\[
B L^K\gg L^2(\log B)^2.
\]
For `K=0`, this is roughly `B\gg L^2(\log B)^2`. This is a genuine partial-region interface, not a proved estimate.

Grouping by `h=b_1-b_2` gives inner sums
\[
\sum_a \mu(N-ab)\mu(N-a(b+h)).
\]
The reflected separation is `ah`, not a fixed additive shift. Fixed `N` is not averaged. The audited all-residue Möbius-BV theorem from Route111 also does not apply to these two-sign correlations; moreover the `a`-moduli are precisely beyond the collar already deleted.

**Assessment:** this is the most promising Cauchy orientation because one original Möbius sign really disappears, but the resulting second moment is still a fixed-`N` two-affine-Möbius family rather than a one-Möbius large-sieve object.

---

## Attack 2 — Cauchy in the short quotient `b`

Using
\[
\sum_{b\asymp B}(\log b)^2\ll B(\log B)^2,
\]
Cauchy gives
\[
|C_{A,B}|^2\ll B(\log B)^2\,M_b,
\]
where
\[
M_b:=\sum_{b\asymp B}
\left|\sum_{a\asymp A}\mu(a)\mu(N-ab)W(a,b)\right|^2.
\]

Expansion gives
\[
M_b=\sum_{a_1,a_2\asymp A}\mu(a_1)\mu(a_2)
\sum_{b\asymp B}\mu(N-a_1b)\mu(N-a_2b)W_1W_2.
\]

The original Möbius sign has **not** disappeared; it doubles to `mu(a1)mu(a2)`. Grouping by `h=a_2-a_1` exposes the four-sign pattern
\[
\mu(a)\mu(a+h)\mu(N-ab)\mu(N-ab-hb).
\]

For the raw `o(N/L)` target, one needs
\[
M_b=o\!\left(\frac{N^2}{B(\log B)^2L^2}\right)
=o\!\left(\frac{A^2B}{(\log B)^2L^2}\right).
\]
A random-scale moment `M_b\ll AB L^{-K}` would give
\[
|C_{A,B}|\ll \frac{N\log B}{\sqrt A\,L^{K/2}},
\]
which is far below `N/L` throughout the square-root-collar region because `A\ge N^{1/2-o(1)}`. But proving such an `M_b` estimate is already a strong averaged form of the original fixed-target two-Möbius problem. For a singleton `b` block it is literally the square of one hard affine correlation.

**Assessment:** excellent numerically if a random-scale moment were available, but Cauchy in `b` does not simplify the arithmetic sign structure. It is not a one-sign progression theorem.

---

## Attack 3 — Cauchy in selector `q`: exact atom barrier

Route118 writes the selector face as
\[
\mathcal P_R(N)=\sum_q c_R(q)T_q(N),
\qquad c_R(1)=1,
\]
with support `q=1` or `q>R` and no support in `2\le q\le R`.

For any positive weights `w_q`, the standard weighted Cauchy majorant is
\[
\left|\sum_q c_R(q)T_q\right|^2
\le
\left(\sum_q |c_R(q)|w_q\right)
\left(\sum_q |c_R(q)|\frac{|T_q|^2}{w_q}\right).
\]
But the product of the two positive sums is automatically at least its `q=1` atom:
\[
\boxed{
Q_w\ge |c_R(1)T_1|^2=|T_1|^2.
}
\]
This is exact for **every** positive choice of Cauchy weights.

Therefore Cauchy across the selector family destroys all signed `c_R(q)` cancellation (including the reciprocal zero moment of Route120) and forces a separate estimate of the `q=1` hard core. It cannot exploit the fixed signed aggregate that Route121 says is the only theorem interface genuinely weaker than localization-uniform control.

---

## Attack 4 — Cauchy in `k` inside `q=1`: second atom barrier

Inside `q=1`, write schematically
\[
T_1=\sum_{k\ge2}(\log k)U_k.
\]
For positive weights `v_k`, weighted Cauchy produces a quadratic majorant which satisfies
\[
\boxed{
Q_v\ge (\log2)^2|U_2|^2.
}
\]
So Cauchy over `k` discards cross-`k` cancellation and forces the fixed `k=2` slice.

Route121 identifies that slice, after the square-root collar, as
\[
T_2(N)=-(\log2)\sum_{D<d<N/2}
\mu(d)\mu(N/2-d)1_{N/2-d\text{ odd}},
\qquad D=N^{1/2}L^{-B}.
\]
This is a parity-restricted fixed-target additive two-Möbius correlation.

---

## Attack 5 — direct Cauchy on the `k=2` atom

Put `M=N/2`, `X=M-D`. Direct Cauchy gives
\[
|T_2|\le (\log2)
\left(\sum_{D<d<M}\mu^2(d)\right)^{1/2}
\left(\sum_{0<y<X\atop y\text{ odd}}\mu^2(y)\right)^{1/2}.
\]

The two positive energies are both linear-size by elementary union bounds.

For ordinary squarefrees,
\[
\#\{n\le M:\mu^2(n)=1\}
\ge M\left(1-\sum_p\frac1{p^2}\right)
\ge \left(2-\frac{\pi^2}{6}\right)M.
\]
Hence
\[
\sum_{D<d<M}\mu^2(d)
\ge \left(2-\frac{\pi^2}{6}\right)M-D\gg N.
\]

For odd squarefrees, an odd nonsquarefree integer is divisible by `p^2` for an odd prime `p`, so
\[
\#\{y\le X:y\text{ odd},\mu^2(y)=1\}
\ge
\frac X2\left(1-\sum_{p\ge3}\frac1{p^2}\right)-O(\sqrt X)
\]
and
\[
\sum_{p\ge3}\frac1{p^2}
\le \sum_{n\ge3}\frac1{n^2}
=\frac{\pi^2}{6}-\frac54<1.
\]
Thus the second energy is also `\gg N`.

Consequently the **Cauchy certificate itself** has size `\gg N`, not `o(N/L)`. This does not lower-bound the signed sum; it proves that direct positive-energy Cauchy has thrown away the required logarithmic cancellation.

If one now tries to recover cancellation by differencing, the exact square expansion/van der Corput correlations are
\[
\mu(d)\mu(d+h)\mu(M-d)\mu(M-d-h)
\]
(up to the parity indicator). The newly generated shift `h` therefore comes with a **four-Möbius fixed-target parallelogram correlation**. Fixed `N` remains explicit and the correlation order has increased.

---

## Attack 6 — Cauchy after additive-share reassembly

Route117 reassembles
\[
\mathcal R(N)=\sum_{x+y=N}F_Q(x)\mu(y),
\qquad
F_Q(x)=\sum_{a\mid x,\,a>Q}\mu(a)\log(x/a).
\]

Cauchy in the additive share gives only
\[
|\mathcal R(N)|^2\le
\left(\sum_x|F_Q(x)|^2\right)
\left(\sum_y\mu^2(y)\right).
\]
This removes the entire reflected Möbius sign and creates no independent averaging variable. It replaces the problem by an `L^2`-energy requirement on `F_Q`, not by a progression/correlation estimate. Structurally this is the least useful orientation.

---

## Fixed-N audit

- Cauchy in `a`: averaging source `(b1,b2)` / `h`; common fixed intercept `N` survives.
- Cauchy in `b`: averaging source `(a1,a2)` / `h`; fixed `N` survives and Möbius complexity doubles.
- Cauchy in selector `q`: positive quadraticization destroys signed cross-`q` cancellation and dominates `q=1`.
- Cauchy in `k`: positive quadraticization dominates the fixed `k=2` atom.
- Direct Cauchy on `k=2`: no generated family; only linear-size positive energies remain.
- Differencing `k=2`: generated `h` is accompanied by a four-Möbius fixed-target correlation.
- Cauchy in additive share: no generated family at all.

At no stage does fixing `N` cease to matter. The only genuinely new family that looks potentially useful is the `(b1,b2)` family from Cauchy in the long variable, and even there the resulting theorem is an averaged fixed-`N` two-affine-Möbius estimate, not an audited large-sieve theorem.

---

## Finite diagnostic (not proof)

For `N=200000`, `a in [512,1024)`, `b in [128,256)`, an exact Möbius sieve gave:
- `C = 882.638...`;
- `N/log N = 16385.29...`;
- Cauchy-in-a RHS `12897.998...`;
- Cauchy-in-b RHS `8491.887...`.

For the localized `k=2` slice with `D=floor(sqrt N)`, the raw signed sum was `289` over `49777` eligible indices, while the direct positive-energy Cauchy scale was order `49777`, larger than the corresponding theorem target after the `log 2` factor. Small-shift quartic correlations were nonzero. These are anatomy checks only.

---

## Provisional conclusion

Cauchy/dispersion does create new variables on large dyadic boxes, but ordinary positive quadraticization over the selector or slope families destroys exactly the signed aggregate one would need. The only orientation that actually removes one Möbius sign (Cauchy in `a`) produces a new averaged two-affine-Möbius theorem target; it does not turn the fixed target into an ordinary large-sieve problem. Localization to the isolated `q=1,k=2` atom removes the generated family entirely, and differencing that atom raises the problem to a four-Möbius fixed-target correlation.

## Finalization evidence

- `RESULT.md` was reread in full, then frozen read-only; no edits were made after freezing.
- Frozen RESULT SHA-256: `ae717ebbd772fe1b58c7b4909ad153a2e16064dcacae3328a1d428a993edb08c`.
- `outputs/G285` contains exactly `RESULT.md` and `TRACE.md`.
- Scope-restricted `git status --short -- outputs/G285` reports only `?? outputs/G285/`; `git diff --check -- outputs/G285` is clean.
- Secret scan over `outputs/G285` returned zero findings.
- No Lean/lake and no Git push/reset/rebase/clean were run.
