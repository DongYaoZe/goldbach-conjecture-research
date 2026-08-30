# Parent Route 052 — dual-modulus orientation is a localized prime detector, with a second circularity boundary

Date: 2026-08-29

Status: **[exact algebraic interface; full-shell rescue is circular, partial pre-Cauchy use remains open]**.

## 1. Two exact orientations of the same physical block

For a dyadic complementary-divisor shell `k~H`, Route018/019 gives

\[
P_H=-\sum_{d>\alpha}\mu(d)\log d
\sum_{k\sim H,\ dk<N}\mu^2(dk)\Lambda(N-dk).
\tag{1}
\]

Fixing `d` treats the reflected prime as a progression modulo the high divisor `d`.  This is the orientation behind the balanced-semiprime-modulus routes.

Alternatively put `m=dk=N-n`.  Then on the squarefree support

\[
\mu(k)\mu(dk)=\mu(d)\mu^2(dk),
\]
so (1) is equivalently the `k`-as-modulus Route006 shell

\[
P_H=
\sum_{k\sim H}\mu(k)
\sum_{n\equiv N\,(k)}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n},
\]
and because `N-n=kd`,
\[
\log\frac{k}{N-n}=-\log d.
\tag{2}
\]
Thus there is no independent `log k` in the exact shell; the logarithm belongs to the complementary high divisor.

## 2. Lambda*mu exposes the localized prime detector

Using the exact identity

\[
(\Lambda*\mu)(d)=-\mu(d)\log d,
\]
Route019 rewrites (1) as

\[
P_H=
\sum_{k\sim H}
\sum_{pb>\alpha}
(\log p)\mu(b)\mu^2(pbk)\Lambda(N-pbk).
\tag{3}
\]

For `m<N`, define

\[
C_H(m):=
\mu^2(m)
\sum_{\substack{k\mid m\\k\sim H\\m/k>\alpha}}
(\Lambda*\mu)(m/k).
\tag{4}
\]
Then exactly

\[
\boxed{P_H=\sum_{m<N}\Lambda(N-m)C_H(m).}
\tag{5}
\]

This is the same coefficient as Route018's `A_H(m)`, now interpreted as a dyadically localized convolutional prime detector on the complement variable.

## 3. Why complete shell recombination is circular

If the high/low cutoff is removed and all divisor shells are summed, then

\[
\sum_{k\mid m}(\Lambda*\mu)(m/k)
=((\Lambda*\mu)*1)(m)
=\Lambda(m),
\tag{6}
\]
because `mu*1=delta_1`.

Hence the completed complement coefficient is

\[
\mu^2(m)\Lambda(m),
\]
which equals `Lambda(m)` on its nonzero support. Inserting this into (5) reconstructs the weighted binary Goldbach convolution

\[
\sum_{m<N}\Lambda(m)\Lambda(N-m).
\tag{7}
\]

Therefore a strategy of the form

> switch from `d`-as-modulus to `k`-as-modulus, restore all divisor shells to exploit the exact `Lambda*mu` cancellation, and then estimate the result

is not a simplification: it reconstructs Goldbach itself.

This is a second circularity boundary, distinct from Route049's full stable-tail `Lambda*H^3` expansion.

## 4. What remains genuinely open

The dual orientation may still be useful **before** full shell recombination.  It changes where the difficult logarithm and parity sign live:

- `d`-as-modulus: semiprime/root modulus structure is explicit, but `-mu(d)log d` is a modulus coefficient;
- `k`-as-modulus: the logarithm is inside the complementary coefficient `C_H`, and the modulus is the Route006 `k`; after the `Lambda*mu` rewrite the surviving sign is carried by the inner `mu(b)` while `k` is squarefree-weighted.

Any real gain must therefore come from a partial, analytic estimate for the localized detector `C_H` or for the pre-modulus multilinear form (3), **without** summing enough shells to invoke (6).

Natural remaining possibilities are:

1. dispersion/Kuznetsov on (3) before choosing `d` or `k` as the modulus;
2. cancellation in the `mu(b)` variable across different products `m`, not within one divisor lattice;
3. a square-function estimate across a controlled packet of H-shells that gains before the full prime detector is reconstructed;
4. a sign-preserving Chen/Wu switching identity compatible with the Route006 moving boundary.

Routes018/019 already refute any automatic within-one-m shell cancellation. G74/G75 were dispatched to test the genuinely analytic partial-shell possibilities.

## 5. Classification

- exact log transfer `log(k/(N-n))=-log d`: **proved**;
- `d`-as-modulus and `k`-as-modulus are exact orientations of the same shell: **proved**;
- shell coefficient is the localized convolution `(Lambda*mu)*1_H`: **proved**;
- completing all shells gives `Lambda` on the complement: **proved**;
- complete-shell dual-modulus rescue avoids Goldbach circularity: **refuted**;
- partial-shell pre-Cauchy dispersion can never help: **not claimed / open**;
- Goldbach conjecture: **open**.
