# PARENT_ROUTE_154 — theorem-good-prime selector for component-to-anatomy recombination

Date: 2026-08-30
Status: **PROVED SELECTOR/INTERFACE LEMMA; ANATOMY APPLICATION CANDIDATE pending hostile duplicates. Goldbach OPEN.**

Input: frozen G385 plus certified Route153 tagged component theorem. This route is deliberately not yet called hostile-certified.

For any deterministic union `G` of theorem-good prime cells and squarefree `u>1`, let
\[
\Omega_G(u)=\#\{p\mid u:p\in G\}.
\]
Define for `p|u`
\[
\lambda_p(u)=
\begin{cases}
1_G(p)/\Omega_G(u),&\Omega_G(u)>0,\\
1/\omega(u),&\Omega_G(u)=0.
\end{cases}
\]
Then `sum_{p|u} lambda_p(u)=1` and, because `kappa(u)=-2kappa(u/p)` on squarefree support,
\[
\kappa(u)=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
\]
If `p in G` and `u=pr`, then
\[
\lambda_p(pr)=\frac1{1+\Omega_G(r)},
\]
so the residual coefficient is
\[
\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)},
\]
which is independent of the outer prime `p`, the modulus, and the Poisson frequency, and is divisor-bounded. Thus it fits the arbitrary inner coefficient class of Fouvry--Shparlinski Lemma 2.4 exactly.

Consequently, if every prime cell in `G` has a fixed-power tagged estimate uniform for divisor-bounded residual coefficients, then the entire squarefree anatomy `Omega_G(u)>0` is deleted: all theorem-bad tags of the same `u` receive selector weight zero rather than needing separate estimates.

Conditional on combining this selector with the currently certified tagged-scale union Route153+Baker+Route143:

- for `10/19<beta<15/28`, with `a=3beta-3/2`, every surviving primitive squarefree `u~N^beta` must have all prime factors `<=N^{a+margin}`. Thus only an ultra-smooth tiny-prime core remains;
- for `15/28<beta<13/24`, let `b=3/2-2beta`, `c=12beta-6`. Every survivor has either only tiny primes `<=N^{a+margin}`, or exactly one prime in the medium survivor collar `[N^{b-margin},N^{c+margin}]` times a residual product `<=N^{a+margin}`. There is at most one such medium prime because `2b>beta`.

The same selector can be combined with later beta intervals after the exact survivor tag sets are classified.

Largest-prime and first-crossing selectors are *not* substitutes: they impose outer-prime-dependent residual support and therefore fail the literal Lemma-2.4 coefficient interface. The uniform good-divisor selector avoids this.

Promotion blockers: independent blind derivation, hostile check of partition-of-unity under dyadic boundary collars, compatibility with Route153's exact weight class, Baker/Route143 reweighting, squarepart and nonprimitive descent, and complete anatomy bookkeeping.

**Goldbach remains OPEN.**
