# G456 RESULT — hostile PASS for the H4 signed conductor-lift joint-square-root corridor

Date: 2026-08-30
Status: **PASS with exact lower-gate clarification. Goldbach OPEN.**

## Verdict

The Route195/G453 signed conductor-lift mechanism survives an independent blind hostile derivation.

Starting only from hostile-certified Routes171/183 and primary large-sieve / zeta zero-free-region inputs, I independently recover that the normalized H4 product-congruence packet can be deleted past the residual square root and up to the **joint square root**.

The key is to retain the exact imprimitive-character lift sign.

For squarefree `E`, write
\[
E=rs,
\]
where `r` is the primitive conductor and `s=E/r` the lift quotient. Then
\[
\boxed{
\frac{\mu(E)}{\phi(E)}
=
\frac{\mu(r)}{\phi(r)}
\frac{\mu(s)}{\phi(s)}.
}
\tag{1}
\]
The induced character is
\[
\chi(m)=\chi^*(m)1_{(m,s)=1},
\]
and the reduced target character value depends only on `chi*`, not on `s`.

This converts the imprimitive repetitions from a loss into a signed lift sum.

## 1. Primitive large-sieve block

At Route183 scales
\[
X\asymp V/(HJ),
\qquad
Y\asymp N/(gAV),
\qquad
XY\asymp N/(gAHJ),
\]
a dyadic primitive-conductor block `r~Q` satisfies
\[
\boxed{
B(Q)
\ll
L^{O(1)}
\frac{\sqrt{XY(Q^2+X)(Q^2+Y)}}{Q},
}
\tag{2}
\]
with `L=log N`.

The factor `1/Q` is forced by converting the H4 weight `1/phi(r)` to the primitive-large-sieve weight `r/phi(r)`.

Hence
\[
\boxed{
\frac{B(Q)}{XY}
\ll L^{O(1)}
\left(
\frac1Q+rac1{\sqrt X}+rac1{\sqrt Y}+rac Q{\sqrt{XY}}
\right).
}
\tag{3}
\]

The lift family may be restored absolutely here because
\[
\sum_{s\asymp S}\frac1{\phi(s)}\ll1.
\]
Thus all conductors `Q>=L^D` are arbitrary-logarithmically negligible provided
\[
X,Y\ge L^{2D},
\qquad
E\le\sqrt{XY}L^{-D}.
\]

Equation (3) also proves that ordinary large-sieve energy stops at `E~sqrt(XY)`: the primitive `s=1` family already loses the factor `E/sqrt(XY)` beyond that point.

## 2. Small conductors and the exact lift Dirichlet series

For `r<=L^D`, the lift sign must be used before absolute values. For fixed outer data, primitive character, `u`, and `n`, the lift is
\[
H_K(S)=
\sum_{s\asymp S\atop(s,K)=1}
\frac{\mu(s)}{\phi(s)}F(s/S),
\qquad K=N^{O(1)}.
\]
Its exact Dirichlet series is
\[
\boxed{
\sum_{(s,K)=1}\frac{\mu(s)}{\phi(s)s^z}
=
\zeta(1+z)^{-1}G_K(z),
}
\tag{4}
\]
where the Euler product `G_K` is uniformly only polylogarithmically large in the required zero-free strip; all coprimality factors are retained exactly.

The Vinogradov–Korobov zero-free region therefore gives arbitrary log saving. A simple hostile-safe sufficient condition is
\[
\boxed{
S\ge T_0:=\exp((\log L)^2).
}
\tag{5}
\]
Consequently all small conductors are negligible if
\[
\boxed{E/L^D\ge T_0.}
\tag{6}
\]

The stronger VK exponent permits a somewhat smaller `T_0`; (5) is retained because it is already sufficient for the corridor.

## 3. Exact corridor

Route183 already deletes
\[
E\le X
\quad\text{or}\quad
E\le Y^{1/2}L^{-C_0}.
\]
Therefore the exact hostile-safe **new** conductor-lift corridor is
\[
\boxed{
\max\left\{
X,
Y^{1/2}L^{-C_0},
L^D\exp((\log L)^2)
\right\}
< E
\le
\sqrt{XY}L^{-D},
}
\tag{7}
\]
with
\[
\boxed{X,Y\ge L^{2D}}
\tag{8}
\]
and fixed logarithmic margins. Here `D=D(S)` is chosen large enough for any prescribed final saving exponent `S`.

Equivalently, G453/Route195's cleaner displayed corridor
\[
\max\{X,Y^{1/2}L^{-C_0}\}<E\le\sqrt{XY}L^{-D}
\]
is correct **when read together with its stated lower-size conditions**. Equation (7) is the one-line hostile version making the small-lift gate explicit.

At fixed powers
\[
X=N^x,
\qquad Y=N^y,
\qquad E=N^\rho,
\]
all logarithmic side conditions disappear and the corridor is exactly
\[
\boxed{
\max\{x,y/2\}<\rho<(x+y)/2.
}
\tag{9}
\]
It is nonempty exactly when
\[
\boxed{0<x<y.}
\tag{10}
\]

Thus the method genuinely extends Route183 whenever the normalized H4 packet has a nontrivial short-long separation, while in subpower `X` states the available width may be only subpower/logarithmic or empty.

## 4. Full H4 restoration

The conductor argument already sums the complete `E` family:

- small conductors sum the signed lift `mu(s)/phi(s)` internally;
- medium/large conductors sum primitive conductors by the large sieve and lifts by `sum 1/phi(s)<<1`.

Therefore there is no later `#E`, `#r`, or `#s` factor.

The normalized mass remains
\[
XY\asymp N/(gAHJ),
\]
exactly as in Route183. Its hostile-certified reciprocal Euler/harmonic outer ledger therefore restores the complete H4 packet to
\[
\boxed{
O_S(N(\log N)^{-S})
}
\]
on the corridor (7), after requesting spare local logarithmic powers.

The adversarial Goldbach target `N` remains fixed throughout; no target averaging is introduced.

## 5. Hostile comparison and classification

The blind provisional was frozen before G443/G453/Routes192/195 were read, with SHA-256

`920af12b0522f139a43696a9f0984834a85f6a65442f1d35085e14b2a76cc88f`.

Post-freeze comparison shows:

- G443 correctly identified imprimitive conductor repetition as the missing theorem interface; it stopped before the decisive small-/large-conductor split.
- G453 resolves that exact issue: only polylogarithmically small primitive conductors need the retained `mu(s)` sign; larger conductors may restore lifts absolutely.
- My blind derivation independently recovered the same conductor normalization and joint-root frontier.
- Two statement repairs were needed in my own provisional: restore the inherited `E>X` live barrier, and express the small-conductor requirement as the direct lift gate (6), rather than imposing an unnecessarily strong global lower bound on `Y`.

### Final classification

| Item | G456 verdict |
|---|---|
| exact `E=rs` conductor decomposition | **PASS** |
| `mu(E)/phi(E)` factorization | **PASS** |
| coprime lift Dirichlet series (4) | **PASS** |
| primitive large-sieve `1/Q` normalization | **PASS** |
| small-conductor signed-lift cancellation | **PASS** |
| `X/Y` lower-length conditions | **PASS with explicit gate clarification** |
| full H4 outer restoration | **PASS** |
| Route195/G453 joint-root corridor | **PASS** |
| extension beyond `sqrt(XY)` | **FAIL for this architecture / OPEN mathematically** |
| Goldbach conjecture | **OPEN** |

Finite guardrails in `checker.py` verified 2,825 exact squarefree conductor/lift weight factorizations, 10,411 rational power-corridor cases, the dyadic `1/phi` mass numerically, and the large-sieve normalization inequality grid.

No Lean/lake. No push.

**Goldbach remains OPEN.**
