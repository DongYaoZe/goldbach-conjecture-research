# G474 TRACE — prime-factor descent of composite q for Bourgain–Garaev multilinear input

Date: 2026-08-30
Durable child: `goldbach-g474-260830`
Logical session: `s_4e796ccbd7eaff4373099106`

## 0. Scope and source fence

Task: on the certified post-9/16 residual-free U1 balanced Type-III cell, exploit squarefree composite
`q` by selecting one prime factor `r|q`, use CRT to expose a prime-field three-inverse phase, quantify
an **explicit** saving threshold, count how much of the q-family has such a factor, and test whether the
all-small-factor complement can be handled recursively.

Read project protocol and the following parent inputs independently:

- Route125: exact fixed-target reciprocal phase / gcd normalization;
- Route169: hostile-certified T0 wall at beta=9/16;
- Route188: hostile-certified residual-free U1 through beta<9/16 and exact top deficit;
- Route198: signed q x h theorem target;
- Route200: certified balanced Type-III geometry;
- Route203: current Wave16 live map.

No frozen RESULT existed for G465/G467/G470/G471/G472/G473 when checked, so none was imported.

Primary theorem audit:

1. J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear
   Kloosterman sums*, arXiv:1211.4184v1 (2012), especially Theorem 13 and Lemma 1.
   The paper explicitly restricts this theorem family to **prime modulus**. Theorem 13 permits
   arbitrary unary coefficients of modulus <=1 and gives a relative `p^{-delta}` saving under the
   product-entropy condition `prod |I_i| > p^(1/2+epsilon)`, but only states
   `delta=delta(epsilon,n)>0`. Lemma 1 gives a schematic quantitative dependence
   `delta'>(delta/n)^(C n)` with an unspecified absolute C; this does not furnish a usable numerical
   exponent for the G474 target.
2. J. Bourgain and M. Z. Garaev, *On a variant of sum-product estimates and explicit exponential
   sum bounds in prime fields*, Math. Proc. Camb. Phil. Soc. 146 (2009), Theorem 1.2 / published
   explicit trilinear bound:
   `(XYZ)^(13/16) p^(5/18+o(1))` for bounded weights.
3. G. Petridis and I. E. Shparlinski, *Bounds on trilinear and quadrilinear exponential sums*,
   arXiv:1604.08469v4 / J. d'Analyse Math., Theorem 1.1:
   `p^(1/4) X^(3/4)Y^(3/4)Z^(7/8)` for `X>=Y>=Z` and bounded weights.

The last two are used only as explicit numerical comparison inputs; neither is claimed to be an
exhaustive 2026 literature audit.

## 1. Exact inherited Type-III target

Route200 leaves, for

`Q=N^(1/2)`, `P=N^beta`, `9/16<beta<7/12`,

a balanced weighted Type-III cell with three physical scales

`T=P^(1/3)=N^(beta/3)`

and reciprocal phase

`e_q(K * inverse(d l k mod q))`,  with `d,l,k ~ T`.

The inherited fixed-power deficit over the bilinear shadow is

`Delta_N(beta)=(16 beta-9)/24`.

Thus an extra relative factor `N^(-Delta_N(beta)-epsilon)` is sufficient. Equivalently a direct
`T^(-delta)` gain needs `delta > 2-9/(8 beta)`; at beta=7/12 the required top gain is
`N^(-1/72)=P^(-1/42)=T^(-1/14)`.

G474 only treats this nonzero reciprocal component. Principal/zero pieces and inherited
nonprimitive-numerator descents are not silently re-proved.

## 2. Deterministic one-count prime-factor selector

Because q is primitive squarefree in this atom, select

`r=P^+(q)`, `s=q/r`.

This gives one representation per q. Since q is squarefree,

`mu(q)=-mu(s)`.

Work first on the inherited primitive phase piece `(K d l k,q)=1`. Nonprimitive numerator/gcd
pieces stay under the already-existing Route125/188 descent ledger; G474 makes no new claim for a
piece on which the prime-field numerator is zero.

Write

`q=r s`, `(r,s)=1`.

CRT gives exactly, for every q-unit z,

`e_(rs)(K z^{-1})
 = e_r(K s^{-1} z^{-1}) * e_s(K r^{-1} z^{-1})`,

where each inverse and coefficient is interpreted in the indicated modulus.

This exposes the desired prime-modulus phase modulo r, but the s-phase is still coupled in the
product z=d l k. Treating it as an arbitrary coefficient would violate Bourgain–Garaev's unary
coefficient hypothesis.

## 3. Exact multiplicative-character separabilization of the complementary modulus

For fixed s let `G_s=(Z/sZ)^*` and

`F_s(z)=e_s(c z^{-1})`, `c=K r^{-1} (mod s)`.

Fourier inversion on the finite abelian group gives

`F_s(z)=1/phi(s) sum_{chi mod s} hat F_s(chi) chi(z)`

(up to the harmless conjugation convention), with

`hat F_s(chi)=sum_{u in G_s} F_s(u) conjugate(chi(u))`.

Because `chi(d l k)=chi(d)chi(l)chi(k)`, every character term is now a legal prime-field
three-inverse sum modulo r with **separate unary coefficient twists**. This is the key positive
structural lemma: there is no need to split each Type-III variable into residue classes modulo s.

Parseval is exact:

`sum_chi |hat F_s(chi)|^2 = phi(s)^2`,

because `|F_s|=1` on `G_s`. Therefore Cauchy gives the coefficient-uniform restoration ledger

`1/phi(s) sum_chi |hat F_s(chi)| <= phi(s)^(1/2) <= s^(1/2)`.

For a prime complementary modulus this square-root L1 scale is the natural Gauss-sum scale, so it
cannot simply be declared subpower when s has fixed-power size.

An L2 treatment of the character family merely replaces this L1 restoration by a six-variable
multiplicative-product energy. Without a new subdiagonal estimate for that energy, the uniform
Bourgain–Garaev bound again restores the same `sqrt(phi(s))` factor. Hence no free improvement is
claimed from character orthogonality.

## 4. Prime-field theorem application and source legality

For one character chi, Bourgain–Garaev Theorem 13 applies to the r-phase with three intervals of
physical length T (split into O(1+T/r) interval pieces if necessary) and bounded unary weights.
The entropy hypothesis is

`T^3=P > r^(1/2+epsilon)`.

In the only quantitatively useful sector r is close to q~N^(1/2), so throughout beta>9/16 this
has a large fixed margin; entropy is not the bottleneck.

Suppose an **explicit** prime-field exponent eta is available on the chosen fixed-margin cell:

`|A_r(chi)| <= r^(-eta) T^3 N^o(1)`.

After restoring the complementary character family, one fixed q satisfies

`|A_q| <= s^(1/2) r^(-eta) T^3 N^o(1)`.

No q-sign cancellation was used: `mu(q)` is preserved through the exact decomposition and absolute
values are taken only after the prime-field estimate.

## 5. Exact exponent ledger and required size of the selected prime

Write

`r=N^rho`, `s=N^(1/2-rho+o(1))`, `0<rho<=1/2`.

Relative to the trivial Type-III volume, the CRT/character/BG factor is

`s^(1/2) r^(-eta)
 = N^(1/4-rho/2-rho eta+o(1))`.

To pay Route200's deficit it is necessary and sufficient at fixed-power level that

`rho(eta+1/2) > 1/4 + Delta_N(beta)`.

Equivalently

`eta > eta_req(beta,rho)
     = (16 beta-3)/(24 rho) - 1/2`,

or

`rho > rho_req(beta,eta)
     = (16 beta-3)/(24(eta+1/2))`.

Relative to `Q=N^(1/2)`, write `r=Q^vartheta`, so `vartheta=2rho`. Then

`vartheta > vartheta_req(beta,eta)
 = (16 beta-3)/(12(eta+1/2))`.

The best possible one-prime case is `rho=1/2-o(1)` (r=q times a subpower complement). It still
requires

`eta > (16 beta-9)/12`.

Thus a numerical eta can reach at most

`beta < 9/16 + 3 eta/4`.

At the hostile top beta=7/12 one needs strictly

`eta>1/36`.

At eta=1/36 the top is only equality, not a theorem point. Sample exact thresholds checked by
rational arithmetic:

- eta=1/100: best beta<57/100; at beta=9/16 need `r>Q^(50/51)`;
- eta=1/50: best beta<231/400; at beta=9/16 need `r>Q^(25/26)`;
- eta=1/36: best beta<7/12; at beta=9/16 need `r>Q^(18/19)`, at beta=23/40 need `r>Q^(93/95)`, and the hostile top requires r=Q at equality;
- eta=1/24: at beta=7/12 it suffices conditionally to have `r>Q^(38/39)`.

This is the explicit G474 theorem-interface ledger requested by the task.

## 6. Why the existential Theorem-13 delta is insufficient for the requested certification

Bourgain–Garaev Theorem 13 gives some `eta=eta(epsilon,3)>0`. In the present geometry epsilon can
be fixed with plenty of room. Qualitatively, therefore, Theorem 13 plus the descent would imply
some nonempty, unspecified-width sector immediately above 9/16 among moduli having an extremely
large prime factor.

But the paper does not print a numerical lower bound for eta. Its supporting entropy lemma has a
schematic `delta'>(delta/n)^(C n)` with C not numerically specified. Consequently one cannot check
whether eta exceeds, for example, 1/100, 1/50, or the hostile-top 1/36 threshold.

The G474 instruction explicitly forbids replacing the required saving by an existential delta.
Therefore **no explicit post-9/16 beta interval is certified from Theorem 13 as printed**.

## 7. Explicit published trilinear bounds checked here do not rescue the descent

### 7.1 Bourgain–Garaev 2009 explicit trilinear bound

For equal cardinalities T, the source gives

`|A_r| <= T^(39/16) r^(5/18+o(1))`.

Relative to T^3 and after the s-character restoration the exponent is

`N^(1/4 - 3 beta/16 - 2 rho/9 + o(1))`.

Paying the Route200 deficit would require

`rho > 3(23 beta-6)/32`.

Already at beta=9/16 this is `rho>333/512=0.65039...`, impossible because rho<=1/2. Thus this
explicit Bourgain–Garaev estimate opens no G474 sector.

### 7.2 Petridis–Shparlinski Theorem 1.1

For equal T the source gives

`|A_r| << r^(1/4) T^(19/8)`.

After s-character restoration the relative exponent is

`N^(1/4-rho/4-5 beta/24)`.

Paying Route200's deficit requires

`rho > (11 beta-3)/6`.

At beta=9/16 the right side is `17/32>1/2`; at beta=7/12 it is `41/72>1/2`. Therefore this explicit
improvement also fails throughout the full post-9/16 strip under the present one-prime descent.

These are targeted explicit checks, not a claim that every possible modern finite-field theorem has
been exhausted.

## 8. How often does a sufficiently large selected prime exist?

Fix any `vartheta` with `1/2<vartheta<1`. Among squarefree `q in [Q,2Q]`, the sector

`P^+(q)>Q^vartheta`

has positive fixed density in the coarse sense

`# {q~Q squarefree: P^+(q)>Q^vartheta} >>_vartheta Q`.

Proof sketch sufficient for the anatomy: restrict to squarefree
`s <= c Q^(1-vartheta)` and primes `r` in a fixed short multiplicative interval around `Q/s`.
For large Q, `r>s`, hence r is automatically the unique largest prime and q=rs is squarefree.
PNT gives `>>Q/(s log Q)` choices for r uniformly on this restricted range, while
`sum_{s<=S} mu(s)^2/s >> log S`; summing gives `>>_vartheta Q`. Thus whenever
`vartheta_req(beta,eta)<1`, the conditional G474 deletion would remove a genuine positive-proportion
modulus component, not a negligible curiosity.

However the complementary all-small sector is not power-sparse. For every fixed vartheta>1/2 it
contains squarefree semiprimes

`q=p1 p2`, `p1,p2 ~ Q^(1/2)`,

of cardinality `>>Q/log^2 Q = Q^(1-o(1))`; both prime factors are `<Q^vartheta` for large Q.
Hence deleting the large-prime-factor component would not be a whole-q theorem.

## 9. Recursive all-small anatomy: no-go for direct one-prime reuse

For a fixed explicit eta the usable gain function before the Route200 deficit is

`G(rho)=rho(eta+1/2)-1/4`,

which is strictly increasing in rho. Therefore the deterministic choice `r=P^+(q)` is already the
best **single-prime** descent. If the largest prime fails the threshold, every smaller prime fails it
more strongly.

There is also a theorem-interface obstruction to naive recursion. To apply the prime-field theorem
at one factor r, the entire complementary additive phase modulo s must be converted into legal unary
coefficients. The exact multiplicative-character expansion does this, but in doing so it consumes the
whole s-phase; there is no residual additive reciprocal phase modulo a second prime factor to which
Theorem 13 can simply be applied again. Leaving a second prime additive would make it a coupled
three-variable coefficient and violate the source hypothesis.

Thus the all-small complement is **not recursively closed by repeated one-prime Bourgain–Garaev
applications**. A successful recursion would require a genuinely new simultaneous/tensor CRT theorem,
or a character-averaged prime-field estimate whose gain survives the complementary character energy,
before absolute values. This is a theorem-interface no-go, not an impossibility theorem for all future
multilinear methods.

## 10. Classification reached before writing RESULT

- CRT factorization: proved exact.
- deterministic largest-prime one-count selector and `mu(q)=-mu(s)`: proved exact.
- complementary multiplicative-character separabilization: proved exact.
- normalized coefficient L1 restoration `<=sqrt(phi(s))`: proved exact by Parseval/Cauchy.
- explicit conditional threshold in `(beta,rho,eta)`: proved algebraically and rationally checked.
- positive-proportion large-prime-factor sector for any fixed `vartheta<1`: proved from PNT + squarefree harmonic mass.
- all-small complement power-negligible: false; semiprime family gives `Q^(1-o(1))` examples.
- direct recursive one-prime BG closure: negative theorem-interface certificate.
- BG 2012 Theorem 13 supplies a numerical eta sufficient for an explicit beta endpoint: not certified from the printed theorem.
- BG 2009 and Petridis–Shparlinski explicit checked bounds: quantitatively insufficient even at beta=9/16 after complement restoration.
- Goldbach: OPEN.

## Freeze record

RESULT.md frozen read-only before digest. SHA-256: `806757ebe9ee4e9d2ba3adaff87d1bc15fe8c29699cadc0b2057b849c076173e`.
No subsequent RESULT.md edits permitted for this child.

