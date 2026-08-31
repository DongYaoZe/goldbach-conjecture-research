# Route331 — hostile-certified H4 primitive-determinant cleanup

Status: **HOSTILE-CERTIFIED STRUCTURAL COMPONENT after G659 + strict-blind G668, strengthened by exact same-side gcd peeling.** Whole H4 remains OPEN.

On one surviving target-gcd state, the tau-Plancherel off-diagonal packet has

\[
E'=E+ar,\qquad n'=n-kr,
\qquad En'-E'n=-c_2r,
\]

with four physical Möbius signs retained.

Put

\[
g=(E,E'),\qquad h=(n,n').
\]

On the exact populated selector domain,

\[
\boxed{(g,h)=1,\qquad r=ghs}
\]

for a nonzero primitive determinant parameter `s`. After peeling the common factors, the reduced pairs are coprime on each side and the primitive determinant is `-c_2s`.

Before spending any Möbius sign one may delete, with arbitrary logarithmic strength:

1. logarithmically large same-side gcd layers `g` or `h`;
2. the entire logarithmically thin **primitive determinant** band
   \[
   \boxed{0<|s|\le T(\log N)^{-B(A)}}.
   \]

This strictly strengthens the earlier raw-`r` small-determinant deletion, because raw `r=ghs` can be macroscopic while the reduced determinant `s` is still small.

The hard ordinary-H4 core therefore has small/polylog same-side gcds and macroscopic primitive determinant, while retaining the exact target-sieve/localizer kernel and all four endpoint Möbius signs. Route329's large-ratio deletion is imposed independently on the outer `(d,e)` state.
