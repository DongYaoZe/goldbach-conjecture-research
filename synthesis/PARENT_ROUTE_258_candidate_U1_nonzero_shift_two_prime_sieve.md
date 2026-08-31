# PARENT_ROUTE_258 — candidate U1 nonzero-shift two-prime sieve reduction

Date: 2026-08-31

Status: **ONE-CHILD STRUCTURAL/SELBERG-SIEVE CANDIDATE; AWAITING INDEPENDENT AUDIT. Equality nucleus OPEN.**

Source: G584; uses the hostile-certified centered incidence Route253.

For a fixed nonzero bounded shift

\[
h_2r_1p_1-h_1r_2p_2=kn,
\]

put `g=(h_2r_1,h_1r_2)`. Since `g<n` and `n` is prime, G584 proves

\[
\boxed{g\mid k.}
\]

Hence `(r_1,r_2)|k` and `(h_1,h_2)|k`, and `p_1\ne p_2`. On squarefree residual support, if `d=(r_1,r_2)|k`, `r_i=du_i`, then

\[
\mu(r_1)\mu(r_2)=\mu(u_1u_2),
\]

so only a bounded divisor of the shift loses its sign; the macroscopic residual Möbius sign survives.

After division by `g`, the primes satisfy two coprime linear forms

\[
a p_1-b p_2=(k/g)n.
\]

G584 applies a dimension-two Selberg upper-bound sieve and, after summing the exact `h,r` geometry, obtains the coefficient-blind support scale

\[
\boxed{\mathcal I_{n,k}^{\ne0}\ll P L^{-2}(\log\log N)^{O(1)}.}
\]

The centered zero-shift family instead has natural support scale `P`. Thus geometric centering has already removed the two prime-density logarithms. If the sieve ledger survives independent hostile replay, the genuinely new equality theorem needs only an extra fixed logarithmic gain over this two-prime sieve scale while preserving residual Möbius/root-number phases, rather than creating the whole `L^-2` from scratch.

This is not yet promoted: the singular-series/local-factor uniformity, summation over all physical selectors and the exact fixed-log restoration must be independently checked.

**Goldbach remains OPEN.**
