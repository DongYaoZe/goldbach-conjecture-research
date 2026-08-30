# G501 PROVISIONAL — mesoscopic first-high bridge beyond Route179

Date: 2026-08-30  
Durable child: `goldbach-g501-260830`  
Logical session: `s_51837f3016cc766c403f03e7`

**BLINDNESS FENCE:** this provisional derivation was frozen before reading `outputs/G481/*`.

## Provisional verdict

There is a genuine covered `nu -> 0` bridge that is not stated in Route196's fixed-positive-power packaging.

Let
\[
R=\exp((\log\log(3N))^3),\qquad P=N^{\alpha+o(1)},\qquad \alpha>1/2,
\]
and localize the Route179 first-high prime to a dyadic block `s~S` whose support is pointwise `s>R`.

For every fixed compact interval
\[
\boxed{\frac{17}{33}+\delta_0\le \alpha\le \frac{10}{19}-\delta_1}
\]
(and in fact for any compact `1/2<alpha<10/19`), the complete first-high block remains negligible uniformly for every mesoscopic/subpower scale
\[
\boxed{R\lesssim S=N^{o(1)}}
\]
subject only to the harmless Irving range `S<=P^{1/2}` (automatic for subpower `S`). Thus the gap between Route179's `alpha<17/33` subpower theorem and Route196's fixed-positive-power theorem is filled throughout the fixed-alpha exterior strip `17/33<alpha<10/19`.

The proof is an actual-scale replay of the hostile-certified Route196 architecture with the Route166/I29D endpoint repairs restored where fixed-positive-power shortcuts were previously used.

## 1. Irving at actual S scale

Route196's primitive off-zero second moment is
\[
T_{\rm off}^{\rm prim}\ll N^{o(1)}S B_I(SP,P),
\]
against target `NS`, where Irving Theorem 1.1 gives
\[
B_I(Q,x)=Q^{5/4}x^{5/8}+Qx^{9/10}+Q^{7/6}x^{13/18}.
\]
With `Q=SP`, `x=P`,
\[
B_I(SP,P)
=S^{5/4}P^{15/8}+SP^{19/10}+S^{7/6}P^{17/9}.
\tag{1}
\]
The source range `Q^{2/3}<=x<=Q^{3/2}` becomes `S<=P^{1/2}` plus an automatic lower inequality; this holds for every `S=N^{o(1)}` in a fixed post-root cell.

For `S=N^{o(1)}` the three N-exponents are
\[
\frac{15}{8}\alpha+o(1),\qquad \frac{19}{10}\alpha+o(1),\qquad \frac{17}{9}\alpha+o(1).
\]
Since
\[
\frac{15}{8}<\frac{19}{10},\qquad \frac{17}{9}<\frac{19}{10},
\]
the middle Irving term is binding. Therefore every fixed `alpha<10/19` has a fixed power reserve
\[
B_I(SP,P)\ll N^{1-c(\alpha)}
\]
uniformly over all subpower S. The outer Cauchy step then leaves a fixed power saving.

More sharply, if
\[
\sigma=\frac{\log S}{\log N},
\]
the actual-scale Irving envelope in the exterior region `alpha>=17/33` is
\[
\boxed{\sigma<\frac{10-19\alpha}{10}}
\tag{2}
\]
up to the fixed epsilon collar. The other two inequalities are strictly weaker there for subpower sigma.

At `alpha=17/33`, (2) gives `sigma<7/330`, exactly matching Route196's positive-power height. As `alpha->10/19`, the permitted positive-power height tends to zero.

## 2. Why the easy sectors survive when S loses fixed positive power

Route196 used several fixed-positive-power shortcuts. For `S>R` they can be replaced as follows.

### Diagonal s1=s2

The certified bound is
\[
D_{\rm diag}\ll NS^{-1/2+o(1)}.
\]
Since `S>=R` and
\[
R^{-1/2}=\exp\!\left(-\tfrac12(\log\log(3N))^3\right),
\]
this beats every fixed negative power of `log N`. Thus no fixed `nu>0` is needed.

### Squarefree s|ell repair

The fixed-positive-power shortcut `S^{-1}` must not be used at the literal endpoint. Restore the hostile-certified I29D/Route166 two-level repair:

- an `s^2` secondary component;
- an absolute remainder `O(NR/S^2)`.

At `S>=R`, the remainder is at most `O(N/R)`, hence arbitrary-log negligible. In the secondary component the reciprocal-prime theorem sees a modulus enlarged by only a subpower factor `S` relative to the main mesoscopic block; for fixed `alpha<10/19` the same Irving power reserve absorbs it.

### s1|N' and s1|h

For `s1|N'`, the number of S-block prime divisors of the fixed adversarial target is at most
\[
\frac{\log N}{\log S}\le \frac{\log N}{\log R},
\]
a polylogarithmic/subpower factor. The descended Irving bound is `S B_I(P,P)` with
\[
B_I(P,P)\ll P^{19/10+o(1)},
\]
so fixed `alpha<10/19` absorbs this factor.

For `s1|h`, frequency descent again costs only the full material-frequency count, not an extra S family, and the same `B_I(P,P)` reserve applies.

### Giant-target divisor and floor/mean sectors

The `p2|N'` exceptional prime is singleton, and the relative floor/mean scale is
\[
PS/N=N^{\alpha-1+o(1)},
\]
which is fixed-power small uniformly in the whole bridge. The `p1=p2` primitive hard-hard term still vanishes by the same `|s1-s2|<p` argument because subpower `S<P` by a fixed power.

### Principal term and zero frequency

The principal prime-progression part stays under Route179 weighted-Mobius BV; its proof is localized on macroscopic long scales and uniform in the scalar `u` family. The centered zero-frequency prime kernels still cancel pointwise. Neither uses `nu>0`.

Hence every place where Route196 wrote "fixed-power small for fixed nu>0" has an endpoint-safe replacement once the literal first-high condition `S>R` is restored.

## 3. Baker and Fouvry-Shparlinski do not improve the bridge

For the same `Q=SP`, `x=P` orientation, the primary average bounds are
\[
B_{FS}=Q^{13/10}P^{3/5}+Q^{13/12}P^{5/6}
=S^{13/10}P^{19/10}+S^{13/12}P^{23/12},
\]
and
\[
B_{Baker}=Q^{11/10}P^{4/5}+QP^{11/12}
=S^{11/10}P^{19/10}+SP^{23/12}.
\]
Both retain the same `P^{19/10}` zero-height wall and attach a larger positive power of S to that term than Irving; their second terms have the worse zero-height wall `alpha<12/23`. Thus neither gives a better mesoscopic envelope.

## 4. No fixed-alpha exterior beyond 10/19 from S-only cancellation

At `alpha>10/19` fixed, Irving's binding term has fixed excess
\[
SP^{19/10}/N=N^{(19\alpha/10)-1+o(1)}.
\]
Any gain obtained solely from cancellation in a mesoscopic `S=N^{o(1)}` family is at most `S^{-c}=N^{o(1)}` and cannot offset this fixed positive N exponent. In particular retaining extra `s1/s2` cancellation cannot by itself create a fixed-alpha cell to the right of `10/19` unless the theorem yields a genuine P-power improvement.

A theorem replacing the balanced Irving term `QP^{9/10}` by
\[
QP^{9/10-\kappa}
\]
would cover fixed alpha satisfying
\[
\alpha(19/10-\kappa)<1.
\]
For `alpha=10/19+\Delta`, the required first-order improvement is approximately
\[
\kappa>\frac{361}{100}\Delta.
\]
This is the natural exterior theorem target if no additional fixed-power arithmetic factor is available.

## 5. Vanishing distance to the 10/19 wall

Ignoring theorem epsilon-loss for calibration only, (2) says
\[
S\lesssim N^{(10-19\alpha)/10}.
\]
At the minimal first-high scale `S~R`, the formal nonempty condition is
\[
\frac{10}{19}-\alpha
\gtrsim
\frac{10}{19}\frac{\log R}{\log N}
=\frac{10}{19}\frac{(\log\log(3N))^3}{\log N}.
\]
However Irving's published theorem has a `Q^epsilon` loss for fixed epsilon. Therefore this vanishing-margin collar is **not** certified by the published statement: one cannot let epsilon shrink with N. The rigorous new bridge claimed above keeps alpha a fixed distance below `10/19`, for which the epsilon factor is harmless.

A quantitatively explicit Irving-strength theorem with polylogarithmic (or sufficiently controlled subpower) loss would be needed to certify the moving-alpha collar down to the formal R-scale threshold.

## Provisional classification

- Fixed `alpha` with `17/33<alpha<10/19`, all first-high `R<S=N^{o(1)}` blocks: **COVERED BRIDGE, pending hostile comparison**.
- `alpha=10/19` or fixed `alpha>10/19`: **NOT covered** by Irving/Baker/FS or any S-only mesoscopic cancellation.
- Moving `alpha(N)->10/19^-` at distance comparable to `(log log N)^3/log N`: **formal scale identified but not certified because of theorem epsilon-loss**.
- Goldbach: **OPEN**.
