# G750 post-freeze comparison with G745

This file was written **after** `RESULT.md` had been SHA-256 hashed and set read-only. It does not alter the strict-blind evidence.

G745 `RESULT.md` SHA-256 observed during comparison: `ee1abb0a7215af41124c8576755a98bce83a6623f23d921f6b6d4d0b31019371`.

## 1. Strong agreement

The two independent derivations agree on the core exact coordinate:

- exact double expansion `Lambda(m)=-sum_{d|m} mu(d)log d` before positivity;
- compatibility iff `g=(d,e)` divides the fixed target `N`;
- on nonzero Möbius support, `d=ga,e=gb` with `(a,b)=1`, `(ab,g)=1`, and the common `mu(g)^2` sign cancels legitimately;
- the descended incidence is one exact lattice/residue count for `ax+by=M=N/g`;
- nonzero finite modes retain a reciprocal/CRT phase with the fixed target in the numerator;
- individual residue discrepancies are elementary, while the unresolved theorem is global signed cancellation before positivity;
- an order-`N` positive lower bound for the von-Mangoldt convolution beats the proper-prime-power contamination.

The different Fourier formulas are equivalent coordinate choices. G745 completes in `x` modulo `b`, with `T=floor((M-1)/a)`; G750 completes the descended variable `m` directly modulo `ab`. Their zero-mode pieces differ by explicit floor/endpoint terms, while the exact totals agree. This supports G750's independent observation that the finite `zero mode + remainder` split is not canonical.

## 2. Important clarification: finite zero mode versus analytically completed zero mode

The apparent disagreement about the singular series is resolved by distinguishing two objects.

### A. Literal finite Fourier zero mode

G750's frozen `Z(N)` is the `h=0` term of an **exact finite** completion after gcd descent, with hard restrictions `ga,gb<=N-1` and interval length `M-1`. This finite boxed sum is not identically `N * mathfrak S(N)`.

That strict-blind conclusion remains correct.

### B. Completed Euler zero mode

G745 introduces a further analytic completion. For fixed squarefree `g`, define for `Re s, Re t > 1`

\[
F_g(s,t)=
\sum_{\substack{(a,b)=1\\(ab,g)=1}}
\frac{\mu(a)\mu(b)}{a^s b^t}
=
\prod_{p\nmid g}(1-p^{-s}-p^{-t}).
\]

Then

\[
(\log g-\partial_s)(\log g-\partial_t)F_g(s,t)
\]

is the completed signed generating series for `mu(a)mu(b)log(ga)log(gb)`.

Factoring

\[
F_g(s,t)=\zeta(s)^{-1}\zeta(t)^{-1}H_g(s,t)
\]

shows that at `(1,1)` all terms except the mixed derivative vanish, so the completed coefficient is

\[
\mathcal C(g)=H_g(1,1).
\]

Direct local-factor verification gives

\[
\mathcal C(g)=0\quad(g\text{ odd}),
\]

and

\[
\mathcal C(g)=4C_2
\prod_{\substack{p\mid g\\p>2}}\frac{p}{p-2}
\quad(2\mid g).
\]

Summing the natural scale `N/g` over squarefree `g|N` gives exactly

\[
\sum_{\substack{g\mid N\\\mu^2(g)=1}}
\frac Ng\,\mathcal C(g)
=
2NC_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
=N\mathfrak S(N).
\]

I independently checked this algebra after reading G745. It is correct.

Therefore the precise two-level answer to G750's question is:

- **NO**: the literal finite `h=0` Fourier term does not equal the singular-series main exactly.
- **YES**: after a further legitimate Dirichlet/Euler completion, the completed zero-mode coefficient sums **exactly** to `N mathfrak S(N)`.

The price is an explicit truncation/endpoint correction. The completed Euler identity is a structural identity, not a bound for the original finite convolution.

## 3. Unified exact remainder target

Let `Z_fin(N)` be G750's frozen finite zero mode and `F_fin(N)` its exact finite-frequency correction. Define

\[
T_{comp}(N)=Z_{fin}(N)-N\mathfrak S(N).
\]

Then, identically,

\[
R_\Lambda(N)
=N\mathfrak S(N)+\bigl(F_{fin}(N)+T_{comp}(N)\bigr).
\]

This is the same conceptual decomposition as G745's

\[
R_\Lambda(N)-N\mathfrak S(N)=D(N)+T_{trunc}(N),
\]

with boundary terms distributed differently because the finite completion coordinates differ.

Thus the genuine theorem target is not “show each residue discrepancy is small.” It is a single fixed-target signed estimate for the **combined finite-frequency + truncation/boundary correction**.

For weighted positivity, the exact one-sided threshold is

\[
F_{fin}(N)+T_{comp}(N)>-N\mathfrak S(N).
\]

For actual Goldbach, retaining G750's proper-prime-power contamination `B(N)`, the exact threshold is

\[
\boxed{
F_{fin}(N)+T_{comp}(N)
>
B(N)-N\mathfrak S(N).
}
\]

Any `o(N)` bound is convenient and sufficient for large `N`, but is stronger than this one-sided threshold.

## 4. Net assessment of the blind replay

**Outcome: high-value independent replication with one terminology-level repair after comparison.**

G750 independently reproduced the finite gcd-incidence coordinate and found a useful invariant warning: finite zero modes depend on the completion coordinate. It also sharpened the sufficiency statement by explicitly subtracting proper prime powers.

The blind RESULT under-described one additional analytic step discovered in G745: the infinite Dirichlet/Euler completion does reconstruct the Hardy–Littlewood singular series exactly. This does not invalidate G750's finite-zero-mode calculation; it refines the dictionary:

`finite h=0 mode` != `completed Euler zero mode`.

No new bound on the combined correction was found. Goldbach remains **OPEN**.
