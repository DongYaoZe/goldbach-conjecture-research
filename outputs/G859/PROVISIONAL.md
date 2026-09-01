# G859 PROVISIONAL — strict-blind beta=4/7 endpoint audit

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g859-260901`
Logical session: `s_83e28ffecd04d778155c7996`

## Blind fence

This file is written **before reading any G817 output**. The independent inputs used are the task/protocol, primary Irving source, primary Fouvry--Shparlinski source for explicit reciprocal/Vaughan logarithms, and frozen pre-G817 project interfaces such as G815/G816/Route291/Route301/G720/G721/G747. G817 has not been read.

## Independent provisional verdict

At beta=4/7 the power exponent is exactly critical. A literal endpoint proof must therefore keep all fixed logarithms.

The physical hard modulus family is not an unweighted prime family: after the maintained reassembly the live reciprocal packet contains a genuine von-Mangoldt factor `Lambda(n)` on the hard prime `n~P`. Hence:

- in Type I, a direct prime-modulus incomplete reciprocal estimate must include this `Lambda(n)` weight; a sharp-interval completion logarithm cannot simultaneously be cancelled by the prime-count logarithm unless the long-variable completion is sharpened/smoothed;
- in Type II, Irving's theorem averages over all integer moduli. After legal modulus separation, passing from the physical `Lambda(n)`-weighted prime modulus family to the source integer-modulus average costs at least one fixed factor `log P ~ log N` unless a genuinely new prime-modulus weighted Irving theorem is proved.

For the prescribed J=7 component the certified visible ledger is

`-7` from residual one-count and `+3` from complete linear restoration.

If a logarithmic Type-II lower synthetic factor is `S=(log N)^s`, the critical second Irving branch contributes the scale saving `S^{-1/4}`. Under the conservative source replay loss `+(7/2)+o(1)` and the newly charged hard-`Lambda(n)` cost `+1`, the restored Type-II exponent is

`-7 + 3 + 7/2 + 1 - s/4 = 1/2 - s/4`.

To be strictly `o(N/log N)` this requires `s>6`.

On the other hand the Type-I critical power identity is `P^(3/2) R = N`. With a small-factor threshold `T=(log N)^t`, even the optimistic zero-extra-source-log Type-I ledger is

`-7 + 3 + t = t-4`,

so strict `o(N/log N)` requires `t<3` (and a sharp incomplete interval with the hard Lambda charged naively is worse, requiring `t<2`). The Vaughan overlap promotion cannot make the Type-II lower edge uniformly exceed the Type-I threshold: the W4 factors are only known to exceed their U,V cutoffs and the smaller factor controls the critical Irving branch. Thus the conservative source normalization gives no admissible logarithmic window.

This is a **FAIL-to-certify**, not yet a theorem that every refined endpoint replay fails. The only identified escape is to exploit the *actual* Vaughan coefficient structure (rather than `|beta_m|<=tau(m)` crudely) and/or a smoother Type-I completion strongly enough to recover at least one full logarithm in the Type-II source ledger. Primary Fouvry--Shparlinski's analogous W4 calculation displays `L^(5/2)` rather than the conservative `L^(7/2)`, so this escape is numerically plausible but has not yet been proved to attach to the Irving averaged-modulus geometry in the blind phase.

Goldbach remains OPEN.
