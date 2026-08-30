# Parent Route 065 — hyperbola-cutoff tradeoff: derivative gain versus rough-parity density

Date: 2026-08-29

Status: **quantitative design lemma / upper-sieve scale audit; no Goldbach closure.**

Routes059–064 show that lowering the hyperbola cutoff `alpha` has two opposing effects.

1. Least-prime face pairing reduces a derivative `log u` to `log p`, with `p<=alpha`.
2. The remaining quotient is `alpha`-rough, whose density is about `1/log alpha`; lowering `alpha` therefore makes the parity-bearing remainder denser.

This route records the resulting scale law so the parent does not optimize `alpha` in the wrong direction.

## 1. Unique-small-prime parity packet

In the canonical unique-small-prime sector
\[
m=pr,\qquad p=P^-(m)\le\alpha<P^-(r),
\]
G99 reduces the physical bulk coefficient to `log p`, while the centered bookkeeping exposes Möbius-prime correlations of the schematic form
\[
T_p(N;\alpha)
=\sum_{r<N/p\atop P^-(r)>\alpha}\mu(r)\Lambda(N-pr)\,w_{p,r}.
\]
The difficult sign is the parity of the rough squarefree `r`.

Ignoring signs and using the standard upper-sieve density for the pair of linear conditions `r` alpha-rough and `N-pr` prime gives the natural weighted scale
\[
\sum_{r<N/p\atop P^-(r)>\alpha}\Lambda(N-pr)
\ll
\mathfrak S_p(N)\frac{N}{p\log\alpha}
\]
(up to iterated-log/local-factor losses in a crude uniform statement). Summing over primes `p<=alpha` therefore gives
\[
\boxed{
\sum_{p\le\alpha}|T_p|
\lesssim
N\frac{\log\log\alpha}{\log\alpha}
}
\]
before exploiting Möbius cancellation.

This is an upper-sieve scale law, not an asymptotic and not a lower bound.

## 2. Compare to the parent global margin

The unconditional counterexample margin from Routes008–010 is only order
\[
N/\log N.
\]
Hence a purely absolute treatment of the rough Möbius packet misses the global target by the factor
\[
\boxed{
\mathcal P(\alpha)
\asymp
\frac{\log N\,\log\log\alpha}{\log\alpha}.
}
\]
This is the `parity tax` of the chosen cutoff.

Examples:

- `alpha=N^eta`, fixed `eta>0`:
  \[
  \mathcal P(\alpha)\asymp \eta^{-1}\log\log N.
  \]
  Only an iterated-log saving beyond absolute value is missing.

- `alpha=N^{1/loglog N}=exp(log N/loglog N)`:
  \[
  \mathcal P(\alpha)\asymp (\log\log N)^2.
  \]

- `alpha=exp((loglog N)^3)`:
  \[
  \mathcal P(\alpha)
  \asymp
  \frac{\log N\,\log\log\log N}{(\log\log N)^3},
  \]
  which is enormous. This cutoff is analytically legal by Route061/G106 but is a poor choice for any argument that treats the remaining Möbius packet near absolutely.

Thus the smallest admissible `alpha` is not automatically the strongest Goldbach architecture.

## 3. Derivative side of the tradeoff

The same least-prime pairing replaces an individual derivative of size `~log N` by
\[
\log p\le\log\alpha.
\]
The pointwise derivative-saving factor is therefore roughly
\[
\boxed{\mathcal D(\alpha)=\frac{\log N}{\log\alpha}.}
\]
Lowering `alpha` makes `D(alpha)` larger, but it also enlarges `P(alpha)` by essentially the same `log N/log alpha` factor. Up to the additional `loglog alpha`, the two effects compensate.

This explains why merely transporting the derivative to a short prime does not defeat parity by itself.

## 4. Strategic consequence

A successful use of the variable cutoff must exploit information stronger than absolute upper-sieve density. There are two realistic optimization regimes.

1. **Fixed-power cutoff (`alpha=N^eta`).** The rough parity packet is only an iterated-log factor above the parent margin. This is preferable if a dispersion/Möbius-correlation theorem can supply even a weak `1/(loglog N)^C` cancellation while preserving the least-prime packet.

2. **Subpower cutoff.** This gives extremely short coefficients and moduli, but demands much stronger cancellation in the rough Möbius packet. It is useful primarily if the shortness unlocks a theorem unavailable at fixed power (e.g. a large-shift bilinear theorem whose modulus-factor inequalities require `p=N^{o(1)}`).

Therefore Route061 should be viewed as an **available tuning range**, not as an instruction to take the smallest possible cutoff.

## 5. Next quantitative target

For candidate theorem families, define `Saving(alpha)` as the actual gain over the upper-sieve scale for the signed rough Möbius packet. A route can beat the global margin only if
\[
\boxed{
Saving(\alpha)
\gg
\frac{\log N\,\log\log\alpha}{\log\alpha}.
}
\]
For fixed `eta`, this asks only for `>>loglog N`; for `alpha=exp((loglog N)^3)` it asks for a near-logarithmic gain.

This criterion should be applied before declaring a modern dispersion estimate useful merely because the modulus geometry passes.

Goldbach remains open.
