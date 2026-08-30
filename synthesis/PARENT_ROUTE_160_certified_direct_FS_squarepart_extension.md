# PARENT ROUTE 160 — certified direct-FS squarepart extension

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED COMPONENT EXTENSION. Goldbach OPEN.**

## Statement

On cube-free `kappa=mu*mu` support write uniquely
\[
m=u v^2,
\qquad u,v\text{ squarefree},\qquad(u,v)=1.
\]
Then exactly
\[
\boxed{\kappa(m)=\kappa(u).}
\]

At the Route153 root scale
\[
Q=A=N^{1/2},\qquad M=N^\beta,
\]
peel a prime from `u=pr` and put
\[
V=N^\nu,\qquad P=N^\tau,\qquad
R=N^{\beta-2\nu-\tau}.
\]

For each fixed `v`, primary Fouvry–Shparlinski Lemma 2.4 applies with the signed residual retained in the arbitrary inner coefficient slot. Restoring the **complete** `v~V` family yields the four physical exponents
\[
\boxed{
E_1=\frac58+\frac34\beta-\frac12\nu-\frac14\tau,
\qquad
E_2=\frac12+\frac34\beta-\frac12\nu+\frac14\tau,
}
\]
\[
\boxed{
E_3=\frac58+\frac12\beta+\frac14\tau,
\qquad
E_4=\frac12+\beta-\nu-\frac14\tau.
}
\]
Relative to the squarefree `nu=0` Route153 face, the shifts are
\[
\boxed{(-\nu/2,-\nu/2,0,-\nu).}
\]
Thus squarepart restoration never worsens the direct-FS power ledger; three terms improve and one is neutral.

## Exact component windows

The first asymmetric FS orientation is legal and power-saving when
\[
\boxed{
\max\!\left(0,\beta-2\nu-\frac12,3\beta-2\nu-\frac32\right)
<\tau<
\min\!\left(\frac12,\beta-2\nu,2-3\beta+2\nu\right).
}
\]

The second orientation is legal and power-saving when
\[
\boxed{
\max\!\left(0,\beta-2\nu-\frac12,4\beta-4\nu-2\right)
<\tau<
\min\!\left(\frac12,\beta-2\nu,\frac32-2\beta\right).
}
\]
All inequalities are strict fixed-margin conditions.

Projecting over `tau`, a nonempty direct-FS squarepart component exists exactly in
\[
\boxed{
\frac12<\beta<\frac34,
\qquad 0\le\nu<\frac\beta2,
\qquad \nu>\frac32\beta-\frac78.
}
\]

Consequences:
- for `beta<7/12`, `nu=0` recovers Route153;
- at `beta=7/12`, any sufficiently positive fixed squarepart satisfying the projection reopens a direct-FS cell;
- for `7/12<beta<3/4`, squarepart cells genuinely extend beyond the squarefree ceiling.

## Trivial squarepart collars

Let the squarefree kernel scale be
\[
U=PR=N^{\beta-2\nu}.
\]
Absolute family counting gives
\[
N^{1/2+\nu+\beta-2\nu+o(1)}
=N^{1/2+\beta-\nu+o(1)},
\]
so the tagged squarepart family is already power-saving when
\[
\boxed{\nu>\beta-1/2.}
\]

At the degenerate endpoint `u=1`, `m=v^2` and `kappa(m)=1`; there is no prime peel. Direct counting gives
\[
\boxed{N^{1/2+\beta/2+o(1)}},
\]
power-saving for every fixed `beta<1`.

## Exact theorem interface

For fixed `v`,
\[
e_q(K\overline{prv^2})
=e_q(K\overline{v^2}\,\overline p\,\overline r).
\]
Since `(v,q)=1`, multiplying the phase numerator by `\overline{v^2}` preserves primitivity.

The inner sequence may contain
\[
\kappa(r)1_{(r,v)=1}
\]
and the Route153 bounded-variation smooth mode; the outer `(p,v)=1` restriction may be enlarged away only after the inner absolute value. The `p|r` diagonal is separately power-saving.

The Route125 material-frequency length depends on the total `m` scale `N^beta`, not on the squarefree kernel scale, so no hidden second `V` factor enters through Poisson-frequency restoration.

## Nonprimitive descent compatibility

Exact numerator descent (Route156) commutes with fixed squarepart because multiplication by `v^{-2}` does not alter the phase gcd. Good descent layers retain the negative `d^{-5/4}` / `d^{-1}` powers.

After restoring `V`, the large-gcd tail is
\[
\boxed{
T_{\rm bad,sq}
\ll N^{\beta-\nu+\max(\tau,\beta-2\nu-\tau)+o(1)}.
}
\]
Every legal Route160 cell lies strictly in its power-saving region. Hence numerator nonprimitivity does not shrink the squarepart component theorem.

## Evidence / promotion gate

- **G384**: original squarepart extension, frozen RESULT SHA-256
  `e780165e144816487b3c1d0fe9e62a16823f74ae57de2093f0a533b368026e3a`.
- **G392**: blind hostile duplicate; independently checked primary FS pp.294–296 and rederived the complete v-family ledger before reading G384. Frozen RESULT SHA-256
  `bd86836348a7aa987f9c43dd649c7f5e2d77fab1bf1c0cc52270681fb300d7e0`.
- The two lines agree on `kappa(m)=kappa(u)`, all four exponents, exact source-length windows, projection, large-squarepart trivial collar, `u=1`, and numerator-descent compatibility.

## Scope guardrail

Route160 is a **tagged peeled-prime component theorem on the Route153-style reciprocal layer**. It does not by itself promote to whole cube-free anatomy.

The separate Route158 selector may be combined only after checking that the good set is frozen compatibly across squarepart/descent blocks; G393 is the interaction audit for that composition.

Original modulus overlap `(q,m)>1`, the no-good selector core, and complete H5 remain separate.

**Goldbach remains OPEN.**
