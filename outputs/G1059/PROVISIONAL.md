# G1059 PROVISIONAL — strict-blind quarter-power endpoint

Date: 2026-09-01

This file freezes the STRICT-BLIND conclusion before reading G1000/G1001, Route430/433, or performing any broad repository search.

## Provisional verdict

At the exact matched physical scale `K \asymp q_*^{1/4}`:

1. Classical/Heath-Brown Burgess does **not** give a conductor-power saving. Substituting `H=q^{1/4}` into
   `H^{1-1/r} q^{(r+1)/(4r^2)+eps}` leaves relative factor `q^{1/(4r^2)+eps}`, so every fixed-`r` estimate is non-saving at the endpoint.
2. A genuine **logarithmic conductor saving** is nevertheless available for the synchronized exceptional quadratic character. Combine Granville–Soundararajan, *Large character sums: Burgess's theorem and zeros of L-functions*, Theorem 1.4 (current arXiv v2), with the current Benli–Goel–Twiss–Zaman v3 explicit Deuring–Heilbronn bound.
3. Write `\mathcal L=\log N`, `q=q_*`, `delta=1-beta_*`. Frozen G939/G999 give `delta \ll \mathcal L^{-73/100}`, `\log q \ll (\log \mathcal L)^4`, and `q \gg_C \mathcal L^C` for every fixed `C`.
4. BGTZ with fixed `T=4` implies every zero of `L(s,chi_*)` other than `beta_*` is separated from `1` by
   `\gg log(1/(delta log q))/log q \gg (log q)^(-3/4)`.
5. If for some `x \asymp q^{1/4}` one had `|S(x,chi_*)| >= x/(log x)^{1/100}`, then Granville–Soundararajan Theorem 1.4 with order `k=2` and `L_0 \asymp N_0^8`, `N_0=x/|S| <= (log x)^{1/100}`, would force `\gg L_0` zeros into a disk about `1` of radius
   `L_0 log q/(log x)^2 \ll (log q)^(-23/25)`,
   which is strictly smaller than the BGTZ repulsion radius `(log q)^(-3/4)`. Taking the fixed multiplicative constant in `L_0` large enough forces at least two zeros, contradicting the fact that only the simple exceptional zero can lie there.
6. Hence uniformly for `x \asymp q^{1/4}`,
   `|S(x,chi_*)| \ll x/(log q)^{1/100}`.
   Therefore arbitrary subintervals with both endpoints `\asymp q^{1/4}` obey the same bound by differencing two initial sums, and Abel summation transfers it to the literal G939 smooth physical `k` weight.
7. This yields a relative endpoint factor `(log q_*)^{-1/100}` (up to harmless fixed constants / endpoint conventions), but not `q_*^{-delta0}` for any fixed `delta0>0`.
8. The logarithmic saving does **not** close H4: `(log q_*)^{-1/100}` is far weaker than any required fixed power `(log N)^{-A}` because `log q_*` is only at most poly-`log log N`. The weakest clearly sufficient successor remains any relative saving `q_*^{-delta0}` with fixed `delta0>0`, or more generally any saving `E(q_*,N)` with `-log E / log log N -> +infinity` strongly enough to dominate the fixed restoration exponent.

Goldbach remains OPEN.
