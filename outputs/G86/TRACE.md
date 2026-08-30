# G86 TRACE — cross-sector cancellation audit for the Route053 low-complement derivative

Date: 2026-08-29
Durable child task: `goldbach-g86-260829`
Logical session: `s_e49642c9ce7a27843fb5e3d1`

## 0. Scope and discipline

Task: search for an exact pre-absolute-value cancellation of the Route053 canonical `Omega=3` low-complement coefficient `-log p3` against other Route006 physical sectors, while checking Route038/040/049/050, Wu/Chen ordering, Bonferroni/Buchstab identities, and complement-parity recombination. A cancellation that merely rebuilds the second `Lambda` is not admissible as a new Goldbach argument.

I used only `outputs/G86` for writes. No Lean/lake and no push.

The calculations below concern the **physical Route006 high-divisor sum**. They are not asserted pointwise for the centered progression error: Route053 correctly warns that the root-band mean must be handled as a whole before physical reciprocal/factor-lattice cancellation is used.

## 1. Inputs actually read

Project protocol and task packet:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G86.md`

Required parent routes:

- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_038_partial_cross_j_positive_m_slots.md`
- `synthesis/PARENT_ROUTE_040_effective_factor_parity_compression.md`
- `synthesis/PARENT_ROUTE_049_stable_tail_tau3_Goldbach_circularity.md`
- `synthesis/PARENT_ROUTE_050_Omega4_binary_Mobius_kernel.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`

Required prior audits:

- G54, G57, G60, G63, G70, G74, G78, G79, G80, G81 (`RESULT.md`; G80/G81 traces inspected in detail)

Primary-source calibration:

1. J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764. I inspected Lemma 2.2 and the proof around (2.3)--(2.6). In particular (2.2) is the one-sided certificate
   `4D_{1,2} >= 3U1+U2-U3-U4+U5+U6-2U7-U8-U9-U10-U11 + error`,
   and the proof explicitly drops a nonnegative term in (2.3) before later Buchstab manipulations.
2. Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II* (2026), especially (26)--(28). I checked the displayed switching identity for `S11`: it is moved to a switched set `A'`, and the later alternating Buchstab primes factor the switched variable, not the original Route006 complement.
3. Local primary-source TeX archives for Maynard and Lichtman containing the Heath--Brown identity. The local source print has the already-audited sign/index transcription issue noted by G60; for algebra I use Route040's corrected standard normalization. The support fact used below is sign-independent: on a proper prime input larger than the HB cutoff, every positive Möbius slot is forced to be `1`.

## 2. Route006 fixed-complement coefficient

Let `m=N-n` be squarefree. In the physical high-divisor form of Route006, the fixed-`m` coefficient is

`H_alpha(m) = - sum_{d|m, d>alpha} mu(d) log d`.

The low-divisor part has fixed-`m` coefficient

`L_alpha(m) = sum_{d|m, d<=alpha} mu(d) log(1/d)
            = - sum_{d|m, d<=alpha} mu(d) log d`.

For every `m>1`, Möbius inversion gives

`Lambda(m) = - sum_{d|m} mu(d) log d`,

so `H_alpha(m)+L_alpha(m)=Lambda(m)` on the squarefree cell. This identity is useful as a circularity detector: if a proposed cancellation uses exactly the missing low divisors to finish the full divisor sum, it has simply rebuilt the second prime detector.

## 3. Canonical Omega=3 geometry and complete coefficient table

Take the G78/G80 canonical ordered cell

`m = p1 p2 p3`, `p1<p2<p3`,

with the root-band inequalities

`p1,p2 < alpha`, `p1 p2 > alpha`, and `p3 > alpha`.

Then the high divisors are exactly

`p3, p1p2, p1p3, p2p3, m`.

Writing `Li=log pi`, their Route006 coefficients `-mu(d)log d` are:

| high divisor d | complement k=m/d | coefficient vector in (L1,L2,L3) |
|---|---|---|
| `m` | `1` | `(1,1,1)` |
| `p2p3` | `p1` | `(0,-1,-1)` |
| `p1p3` | `p2` | `(-1,0,-1)` |
| `p1p2` | `p3` | `(-1,-1,0)` |
| `p3` | `p1p2` | `(0,0,1)` |

This was independently checked by `coefficient_probe.py`.

The total is

`H_alpha(m) = (-1,-1,0) = -log(p1p2)`.

This agrees with G54/G78 but the useful new point is how the five terms can be partitioned.

## 4. Exact high-side face cancellation: the G86 target is attainable

Route053 groups the two mutual-high reciprocal factorizations

- `(d,k)=(p1p2,p3)`, coefficient `-log(p1p2)`,
- `(d,k)=(p3,p1p2)`, coefficient `+log p3`,

into

`C_mut = log(p3/(p1p2))`.

The remaining three low-complement factorizations `k=1,p1,p2` give

`C_low = +log m - log(p2p3) - log(p1p3) = -log p3`.

The key observation is that the positive `+log p3` vertex need not be spent in the reciprocal pair. Pair it instead with the entire G80 low remainder:

`C_low + C_{d=p3,k=p1p2} = -log p3 + log p3 = 0`.

Equivalently, the four high divisors containing `p3` cancel exactly:

`[-mu(p3)log p3]
 +[-mu(p1p3)log(p1p3)]
 +[-mu(p2p3)log(p2p3)]
 +[-mu(p1p2p3)log(p1p2p3)] = 0`.

After this cancellation the **only** canonical high-divisor term left is

`(d,k)=(p1p2,p3)` with coefficient `-log(p1p2)`.

Thus G86 does find a legal, physical, same-`m`, pre-absolute-value cancellation of the isolated Route053/G80 `-log p3` remainder. It does not use `S1`, HB completion, or a sieve inequality.

But it is a coordinate exchange, not a size saving:

`log(p3/(p1p2)) - log p3 = -log(p1p2)`.

The single positive vertex `+log p3` can be spent either

1. against `-log(p1p2)` in Route053's reciprocal pairing, producing a small log-ratio but leaving `-log p3`, or
2. against the low-complement remainder, annihilating `-log p3` but leaving the bare semiprime coefficient `-log(p1p2)`.

It cannot do both.

## 5. General Möbius face-cancellation lemma

The preceding four-term identity is a special case of a clean Boolean-face identity.

Let `p` be prime, `(p,A)=1`, `A>1`, and suppose `p>alpha`. Since every divisor `pe` with `e|A` is then automatically high, the contribution of the full divisor face containing `p` is

`F_p(A) := - sum_{e|A} mu(pe) log(pe)`.

Because `mu(pe)=-mu(e)`, this is

`F_p(A) = sum_{e|A} mu(e)(log p + log e)`
`       = log p sum_{e|A}mu(e) + sum_{e|A}mu(e)log e`
`       = -Lambda(A)`.

Therefore

`H_alpha(pA) = H_alpha(A) - Lambda(A)`

whenever the fixed complement is squarefree so that the Route006 physical cell is present.

Consequences:

- If `A` is squarefree composite, `Lambda(A)=0`, hence
  `H_alpha(pA)=H_alpha(A)`.
- If additionally `A<=alpha`, then `H_alpha(A)=0`, so the entire high tail vanishes.
- In the canonical G86 cell, `A=p1p2>alpha` with `p1,p2<alpha`, so the only high divisor of `A` is `A` itself and
  `H_alpha(p3 A)=H_alpha(A)=-log A=-log(p1p2)`.
- If `A` is prime, the face does **not** vanish: it equals `-Lambda(A)=-log A`. This checks that compositeness of the cofactor is essential.

`face_probe.py` checked representative cases numerically, including the canonical `A>alpha` semiprime case, the `A<alpha` semiprime case, and the prime-cofactor failure case.

This lemma is non-circular because it cancels only a complete **high-side face** and leaves `H_alpha(A)` visible; it never inserts the missing low divisors.

## 6. Why this does not improve the canonical scale

The surviving term is exactly the old critical semiprime high-divisor cell:

`d=p1p2`, `k=p3`, coefficient `-log(p1p2)`.

This is the Route026/G54 balanced semiprime-modulus obstruction in its canonical ordered form. The exact face cancellation has therefore returned Route053 to the earlier semiprime coordinate.

Moreover the G80 averaging construction transfers immediately to this survivor. On G80's selected boxes,

`p1,p2 ~ X^(1/4)`, `p3 ~ X^(1/2)`, `q=N-p1p2p3 ~ X` prime,

so uniformly

`log(p1p2) = (1/2+o(1))log X`,
`log p3     = (1/2+o(1))log X`.

Hence the magnitude of the surviving weight `log(p1p2) log q` is `(1+o(1))` the magnitude of G80's low-remainder weight `log p3 log q` on exactly the same quadruples. The same PNT averaging argument therefore yields infinitely many even targets on which this isolated collapsed semiprime physical sector is also of order `N/log^2 N` with negative sign. So face cancellation does **not** turn the canonical sector into uniform `o(N/log^2 N)`.

This is the sharp conservation law for the cell:

`Route053 small mutual derivative + main-scale low derivative`

and

`G86 zero low derivative + main-scale semiprime derivative`

are algebraically equivalent decompositions of the same invariant coefficient `-log(p1p2)`.

## 7. Attempt to use Route006 S1: exact but circular

On the same canonical `m`, the only nonzero low-divisor derivative terms in `S1` are `d=p1,p2`:

`C_S1 = +log p1 + log p2 = +log(p1p2)`.

Therefore after the G86 face collapse,

`C_S1 + H_alpha(m) = log(p1p2)-log(p1p2)=0`.

Equivalently in Route053 coordinates,

`C_S1 + C_mut = log p3`,

which cancels `C_low=-log p3`.

This is **not** a new usable cancellation. It is exactly

`L_alpha(m)+H_alpha(m)=Lambda(m)=0`

for the composite squarefree `m=p1p2p3`. Applying it globally is simply the original divisor identity for the second von Mangoldt factor; after summing against `Lambda(N-m)` it reconstructs the Goldbach convolution (up to the already-known prime-power/squarefull bookkeeping in Route006). This is the forbidden circular closure.

Thus the G86 high-face cancellation is the maximal non-circular same-`m` deletion available from the divisor lattice on this cell: deleting the final `-log(p1p2)` by the missing low face is precisely the step that rebuilds `Lambda(m)`.

## 8. Heath--Brown cross-j sectors: no matching support on the main-scale prime tuples

G80's lower-bound averaging family can be restricted to proper primes

`n=q=N-m`.

Take such a tuple with `q` larger than the HB Möbius cutoff `U`. In the exact HB identity, every positive Möbius slot `a_i>1` must divide `q`; since `q` is prime and `a_i<=U<q`, this is impossible. Hence every Route038 sector with `t>=1` positive Möbius slots is **pointwise absent** on these tuples.

So the useful Route038 cross-`j` cancellation (`t=2` killing residual `Omega<=3`, first survivor `Omega=4`) has no coefficient available to cancel the G86 residual on the proper-prime support responsible for the main-scale averaging obstruction.

For the pure sector of Route040, if `q` is prime then

`F_1(q)=log q`,
`F_s(q)=0` for every `s>=2`.

Thus there is no `F4` or higher effective-factor partner on the same tuple. Full pure-sector recombination just gives `Lambda(q)=log q`, which is the original prime weight, not a new zero.

This support argument is stronger than a constant comparison: on the explicit proper-prime tuples, the neighboring positive-slot/composite HB sectors literally have coefficient zero.

## 9. Route049 stable tail and Route050 Omega=4 kernel

For a proper prime `q`, Route049's stable tail

`Q(q)=(Lambda*H^{*3})(q)`

vanishes pointwise. The closed formula confirms it:

`tau_3(q)=3`, `tau_2(q)=2`, `Lambda(q)=log q`,

so

`Q(q)=log q -3log q +3log q -log q=0`.

Therefore the stable tail cannot be the same-support exact compensator of the G86 semiprime coefficient on the G80 proper-prime family. Trying to use the full Route049 closed form instead introduces the explicit `-Lambda` term and, after reflection, the Goldbach convolution exactly as Route049/G63 warn.

Route050's `t=2, Omega(R)=4` survivor requires a prime-side factorization `n=A R` with nontrivial positive Möbius-slot factor `A>1` and nontrivial residual `R>1`. It therefore also has no support when `n=q` is proper prime. Its physical complementary kernel is just the same high-divisor derivative `H_alpha(m)`, to which the face lemma above applies; it supplies no independent second coefficient.

## 10. Wu/Chen ordering and Bonferroni/Buchstab identities

Wu 2008 Lemma 2.2 does exhibit the exact **point coefficient** zero on the canonical ordered residual-prime `Omega=3` cell computed in G54:

`3+1-2-2=0` from `U1,U2,U3,U7`.

But this does not yield an equality for Route006's `-log(p1p2)` term.

Reasons rechecked against the primary source:

1. Lemma 2.2 is a one-sided weighted-sieve inequality for `4D_{1,2}`. Its proof already drops a nonnegative term in equation (2.3). It is not an identity that can be added to Route006 as zero.
2. The exact Buchstab identities inside the proof reorganize sieve counts with residual-roughness conditions; they do not produce the Route006 logarithmic Möbius derivative coefficient.
3. Li's equations (26)--(28) switch `S11` to a new set `A'`. The later alternating primes factor the switched variable `a'`, not the original complement `m` and not `d=p1p2`. They are therefore not same-`m` high-divisor vertices.
4. Multiplying/reweighting the full certificate so that its canonical zero becomes a cancellation for the centered Route006 functional would require a new transport theorem preserving the sign and the root-band centering. No such equality appears in Wu or Li; G54/G70's warning survives this audit.

Hence the Wu zero remains structurally suggestive but does not cancel the final G86 survivor by exact algebra.

## 11. Complement parity and why the G86 face identity is distinct

Route074's reciprocal involution pairs a divisor with its complementary divisor. For odd `Omega(m)` it turns a pair into a log **ratio**; for even `Omega(m)` it leaves a log **product**. The G86 face cancellation is different: it sums an entire Boolean face of divisors sharing a large prime factor.

For `m=p3(p1p2)` with `p3>alpha`, the full `p3`-face lies inside the high side and vanishes because the cofactor `p1p2` is composite. This is why the low-complement derivative can be canceled exactly.

For a balanced `Omega=4` complement with all primes near `N^(1/4)`, no single prime itself exceeds `alpha~N^(1/2)/polylog`, so the analogous prime-containing face is truncated by the high cutoff; the face identity cannot simply be imported. This is consistent with G57/G74: the even-parity and endpoint sectors require separate treatment.

## 12. Cross-m / neighboring complement sectors

An exact coefficient cancellation between different complements `m` and `m'` would compare terms weighted by `Lambda(N-m)` and `Lambda(N-m')`. The listed routes provide no involution preserving these independent prime weights unless `m=m'`. Therefore there is no further **termwise exact** cross-complement cancellation supplied by Routes038/040/049/050 or Wu/Li.

This does not rule out a genuinely analytic, target-dependent cancellation after summing over different `m`; G86 was asked to search exact pre-absolute-value structure, and such an analytic theorem would be new input rather than an algebraic identity.

Also, G57's canonical balanced `Omega=4` complement sector is absolutely `o(N/log^2 N)`, so that particular neighboring sector cannot by itself compensate the main-scale survivor exposed above.

## 13. Final classification

### Proved exact in G86

**High-face lemma.** If `p>alpha`, `(p,A)=1`, and the physical fixed complement is squarefree, then

`H_alpha(pA)=H_alpha(A)-Lambda(A)`.

For squarefree composite `A`, this reduces to `H_alpha(pA)=H_alpha(A)`.

**Canonical Omega=3 corollary.** Under `p1,p2<alpha<p1p2` and `p3>alpha`,

`C_low + C_{d=p3,k=p1p2}=0`,

and the full high side collapses exactly to

`H_alpha(p1p2p3) = -log(p1p2)`

carried solely by `(d,k)=(p1p2,p3)`.

This is a genuine non-circular pre-absolute-value cancellation of the Route053/G80 low derivative.

### No-go / limitation proved

- The cancellation gives **no coefficient or logarithmic saving overall**: it trades the main-scale `-log p3` remainder for the main-scale semiprime derivative `-log(p1p2)`.
- On G80's proper-prime averaging support, Route038 positive HB slots, Route040 `F_s (s>=2)`, Route049 stable tail, and Route050 `t=2,Omega4` all vanish pointwise, so none is a matching exact partner.
- The only same-`m` completion that cancels the remaining `-log(p1p2)` is the Route006 low-divisor coefficient `+log(p1p2)`, which is exactly the full Möbius inversion reconstructing `Lambda(m)` and hence is circular for Goldbach.
- Wu's canonical zero is in a one-sided sieve certificate, not an equality for the Route006 derivative; Li's switched factors are on the wrong variable for same-`m` cancellation.

### Strategic consequence

Route053 and the G86 face collapse are two coordinate systems for the same canonical invariant. Route053 replaces a bare semiprime derivative by a small reciprocal log-ratio plus a low-complement derivative; G86 can erase that low derivative exactly, but doing so restores the bare semiprime derivative. Therefore a successful continuation must bring genuinely new analytic/counterexample-specific cancellation to the surviving canonical semiprime term, or prove a transport of the Wu ordered zero to the actual centered Route006 functional. Pure divisor-lattice/HB recombination cannot erase it without restoring the original prime detector.

## 14. Dependency-free probes

- `coefficient_probe.py` / `.txt`: exact coefficient-vector enumeration for the five canonical high divisors and the S1 low terms.
- `face_probe.py` / `.txt`: numerical sanity checks of the general face identity, including the prime-cofactor failure case.

No numerical probe is used in place of the algebraic proof above.
