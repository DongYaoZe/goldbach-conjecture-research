# Route354 — candidate M2 prescribed composite-conductor factor deletion

Status: **NEW POSITIVE COMPONENT CANDIDATE from G695. Primary-source/independent audit required before promotion.** It does not cover unrestricted composite near-primitive conductors; M2 remains OPEN.

On the balanced M2 strip, group the two same-orientation physical prime polynomials into

\[
P_{1,\chi}P_{2,\chi}=\sum_{u\asymp U}c_u\chi(u),
\qquad U=P^2=QH,
\]

with

\[
\sum_u|c_u|^2\ll U(\log N)^{-2+C_0}.
\]

The opposite-orientation product `H_\chi P_{1,\chi}` is **not** a legal modulus-independent Dirichlet polynomial and must not be used for the prime-modulus large sieve.

Fix a deterministic squarefree conductor cell with one designated prime factor

\[
\boxed{p_0\asymp Q^{3/5}}
\]

and `J-1` additional conductor primes in prescribed positive-power windows. The length condition

\[
U<p_0^2Q^{-\varepsilon}
\]

has fixed margin throughout `4/7<beta<7/12` because `3/5>beta`.

Exact CRT writes `r=p_0s`, `chi=chi_0chi_s`. For fixed complementary `(s,chi_s)`, the coefficient `c_u chi_s(u)` is independent of the varying prime modulus `p_0`, so Iwaniec's prime-moduli large sieve can act without discarding the complementary character coordinate.

G695 obtains, on one normalized prescribed-factor cell,

\[
\boxed{
\mathfrak G_J
\ll Q^2H(\log\log Q)
(\log N)^{-(J+1)+C_{tens}}.
}
\]

After the inherited physical logarithm and exact normalizations, each additional prescribed conductor-prime scale contributes a genuine density logarithm. A clean `J=2` cell reaches `N(\log\log N)(\log N)^{-2}` before extra fixed restoration budgets, and sufficiently large fixed `J` gives arbitrary-log smallness on that prescribed component.

This is not a covering theorem: restoring free conductor-factor scales consumes the density logarithms, and the positive-density unrestricted squarefree composite near-primitive family remains critical. Positive vector norms also cannot exploit the outer `mu(r)`/root-number unit phase after norming.
