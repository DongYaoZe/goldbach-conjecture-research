# G642 PROVISIONAL — blind split-selector audit before unblinding

Status: **BLIND PROVISIONAL FROZEN BEFORE G633/Route297/298 COMPARISON. I30 OPEN. Goldbach OPEN.**

Starting only from hostile-certified Routes252/269/290, let

\[
a=b+d,\qquad (a,b)=1,\qquad c=ab=b(b+d),
\]

and use the exact common-reciprocal kernel

\[
\frac{P}{ab}S(A\bar d,k;b)S(A\bar d,k;a)
\]

with balanced product coefficients retained.

## 1. The quadratic selector is split

The selector polynomial is

\[
X^2+dX-c.
\]

On the physical orbit,

\[
\boxed{d^2+4c=(2b+d)^2=(a+b)^2.}
\]

Setting `t=a+b=2b+d`,

\[
\boxed{t^2-d^2=4c=(t-d)(t+d)},
\]

and conversely

\[
b=(t-d)/2,\qquad a=(t+d)/2.
\]

Moreover `(a,b)=1` implies `(t-d,t+d)=2`, and

\[
\boxed{X^2+dX-c=(X-b)(X+a).}
\]

Thus the quadratic algebra `Q[X]/(X^2+dX-c)` is split (`Q x Q`) on every positive physical selector point. The sparse selector is a square-discriminant split hyperbola, not an irreducible quadratic orbit.

## 2. Exact orbit/common-modulus identity

CRT gives

\[
\boxed{S(Ad,k;c)=S(A\bar d,k;a)S(A\bar d,k;b).}
\]

Finite diagnostics checked the split-orbit identities on 151,831 coprime positive tuples and the Kloosterman identity on 5,194 tuples with numerical error below `5e-13`.

## 3. Literal DFI-delta + Kuznetsov audit

### Product-level delta

Compressing to `c=ab` gives one Kloosterman sum `S(Ad,k;c)` but a sparse modulus weight

\[
1_{d^2+4c=\square}
\]

and balanced coefficient evaluated at `(t+d)/2,(t-d)/2`. Detecting

\[
t^2-d^2-4c=0
\]

by a DFI delta symbol introduces a quadratic Gauss sum in `t`, but the `c`-sum then has an additive twist in the modulus. Classical one-level Kuznetsov does not literally attach to that moving delta-modulus twist with the full sparse coefficient. Factoring the split orbit `(t-d)(t+d)=4c` simply returns the original two moduli `2b,2a`.

### Two-level delta

Detecting `a-b-d=0` keeps

\[
S(A\bar d,k;a),\qquad S(A\bar d,k;b).
\]

The delta symbol separates the additive shift but does not produce fixed Kloosterman arguments across the varying moduli. Indeed

\[
S(A\bar d,k;a)=S(A,k\bar d;a),
\]

where `bar d` still depends on the varying modulus `a`; using `d=a-b` restores the opposite-modulus inverses. Therefore **two ordinary independent Kuznetsov formulas do not literally attach** without freezing an opposite modulus and losing the simultaneous long average.

This is a no-go for that literal pipeline only, not for every possible new sparse spectral formula.

## 4. Energy target and diagonal

The inherited sufficient energy target is

\[
\boxed{\mathcal E\ll P^{11/2-2\delta+o(1)}}.
\]

The same-`b` diagonal is

\[
\boxed{\mathcal E_{b=b'}\ll P^{5+o(1)}}.
\]

Hence for every fixed `0<delta<1/4`, the same-`b` diagonal lies strictly below the sufficient target. It is **not** the obstruction; the missing quarter-power is off-diagonal.

## 5. Blind provisional verdict

- split discriminant/orbit identity: **proved_lemma**;
- selector irreducible: **NO**;
- literal DFI-delta + two ordinary Kuznetsov closure: **NO / theorem-shape mismatch**;
- same-`b` diagonal obstructs target: **NO**;
- needed object: off-diagonal shifted two-level Kloosterman covariance with shared reciprocal parameter, or a genuinely new sparse square-discriminant modulus Kuznetsov theorem retaining both balanced coefficients;
- I30: **OPEN**;
- Goldbach: **OPEN**.
