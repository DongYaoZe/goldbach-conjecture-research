# PARENT_ROUTE_133 — joint `gd` zero-mode optimization, superseded by G323

Status: **PARENT-DERIVED PRECURSOR, NOW SUPERSEDED/ABSORBED BY HOSTILE-CERTIFIED G323.** Goldbach remains OPEN.

Starting from G302's exact Route125 zero-mode factorization, the parent independently noticed that the nonoptimal remainder `N^{31/32+o(1)}` came from cutting the gcd variable `g` and coprimality divisor `d` separately, even though the surviving Möbius length is controlled by their product
\[
X_{g,d}\asymp A/(gd)
\]
and the absolute arithmetic weight retains the favorable geometry
\[
\frac1g\frac1{d^2}.
\]

A joint split in `gd` therefore gives a much better complementary tail than two separate `N^{1/16}` cutoffs. The parent's first version used a fixed Rankin exponent and obtained the provisional strengthening
\[
Z^{(0)}(N)\ll_{J,\varepsilon}N(\log N)^{-J}+N^{1/2+\varepsilon}.
\]
This already showed that the `31/32` exponent was not intrinsic.

G323 subsequently implemented the same structural idea optimally and independently. It sets
\[
E_J=\exp(C_J(\log\log N)^2),\qquad T=A/E_J,
\]
uses arbitrary-log harmonic Möbius cancellation for `gd<=T`, and in the complementary range uses a slowly varying Rankin exponent
\[
\eta=1/(4\log\log N).
\]
The exact reciprocal `1/(gd^2)` Euler-product geometry then gives
\[
T^{-\eta}(\log\log N)^{O(1)}\ll_J(\log N)^{-J},
\]
so the whole zero mode satisfies the stronger hostile-certified estimate
\[
\boxed{Z^{(0)}(N)\ll_J N(\log N)^{-J}.}
\]

Thus Route133 is retained only as an independent parent precursor that identified the correct joint-product bookkeeping. Its quantitative conclusion is superseded by G323 and incorporated into hostile-certified Route128 / Route135.

This does not enlarge the Bettin--Chandee off-zero polygon. The first live Route125 obstruction is now the large-`M`/short-`f` nonzero-frequency exterior, not the zero mode.
