# G1048 TRACE

Date: 2026-09-01 (+08:00)
Session: `s_4006c3a6a4c831ea6a0810fd`
Durable child: `goldbach-g1048-260901`

## T00 — task/protocol gate
Read `tasks/G1048.md` and `00_RESEARCH_PROTOCOL.md`. G1048 has no STRICT BLIND fence. Recorded hard requirements: one fixed adversarial even `N`, no target averaging, preserve one-count and Möbius/kappa/root-number/Buchstab chronology, no sign reuse after positivity, no Lean/lake, no push, writes only under `outputs/G1048`.

## T01 — frozen starting theorem
Read frozen G991. Extracted exact signed level family, common `p2` Cauchy, cross-level kernel, exact complete cross-Parseval level orthogonality, power-small diagonal, power-small `[D1,D2]<=P^2 L^C` family, and hard survivor `D1!=D2`, `[D1,D2]>P^2L^C`.

G991 RESULT hash/sidecar: `65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87`.

## T02 — surrounding frozen interfaces
Read frozen G988, G933, G872 and G876 with matching sidecars.

- G988: scalar composite-modulus Möbius reciprocal cancellation exists at a frozen theorem interface, but scalar restoration loses the physical `H` recovery. Used only as negative/context comparison in G1048, not as a newly imported positive external theorem.
- G933: pointwise reciprocal-prime insertion is destroyed by the full correlation-family restoration; joint/matrix cancellation is required.
- G872: once levels are placed in an orthogonal positive direct sum, `mu(D)` is a unitary sign gauge.
- G876: common physical coordinates produce a genuine signed cross-level covariance, not a free operator saving.

No external analytic theorem is newly used positively in G1048.

## T03 — super-lcm gcd/private-factor decomposition
For a hard pair set `g=(D1,D2)`, `D1=ga`, `D2=gb`. Squarefreeness gives pairwise coprime `g,a,b` and `M=[D1,D2]=gab`.

From `D_i in [X,2X]` and `M>P^2L^C`, derived

`g < 4X^2/(P^2L^C)`

and

`a,b > P^2L^C/(2X)`.

Using `X~Q/(sv)` and `P^2=QH`, obtained small shared gcd `g << Q/(Hs^2v^2L^C)` and large private factors `a,b >> sv H L^C`.

Checked separately that the coprime face `g=1` is itself hard because `X^2/P^2~Q/(Hs^2v^2)` is a fixed positive power modulo polylogs.

## T04 — product square-root wall
For `a,b<=2Q` and `beta>4/7>9/16`, derived `P>>a^(9/16),b^(9/16)`. From `g<<Q^(1-eta)L^O(1)`, `eta=2beta-1>1/7`, derived `P>>g^(3/5)L^A` for every fixed `A`.

In contrast the hard condition gives `P<sqrt(M)L^(-C/2)`. Therefore the square-root obstruction occurs only after multiplying the CRT factors.

## T05 — exact CRT phase factorization
Starting from G991's pulled common frequency

`Delta=c(b h1 inv(p1)-a h2 inv(p1')) mod M`,

applied exact CRT

`e_gab(z)=e_a(z inv(gb)) e_b(z inv(ga)) e_g(z inv(ab))`.

At `x=inv(p2)` this gives RESULT (1048.6): two private reciprocal factors at moduli `a,b` and one shared-g factor. On `g=1` the shared factor vanishes and the mandatory hard subcase is already a product of two reciprocal-prime phases at coprime private levels.

## T06 — sign chronology
Exact squarefree factorization gives

`mu(D1)mu(D2)=mu(ga)mu(gb)=mu(a)mu(b)`.

Thus the shared gcd has no Möbius sign in the quadratic covariance. At fixed `v`, `mu(v)` likewise squares after the common `p2` Cauchy. No root-number/kappa/Buchstab sign is recovered after positivity.

## T07 — common Hilbert norm and hard/full equivalence
Defined `V_D(p2)=rho_D b2,D(p2) A_D(inv p2)`. Then exactly

`E_sv=||sum_D mu(D)V_D||_2^2`.

Its pair expansion is G991's kernel. Since G991 proves the diagonal and small-lcm portions power-small relative to `B=X sum_D D E_D`, derived

`E_sv=C_hard+O(B Q^-c)`

on every fixed compact strict M2 cell. Hence for every fixed logarithmic demand the hard covariance target and the full signed Hilbert-norm target imply each other up to constants.

## T08 — additive reciprocity / vector Möbius coordinate
Applied the exact elementary identity

`e_D(Nh inv(u))=e(Nh/(Du)) e_u(-Nh inv(D))`, `u=sv p1 p2`.

This converts the common signed norm into a Hilbert/vector-valued Möbius reciprocal sum in `D`, retaining `p2` as common Hilbert coordinate and `h,p1` coherently in each coordinate.

## T09 — coordinatewise scalar no-go
In clean prime-indicator normalization set

`n~P/L`, `m~HP/L`, `B~X^3m`.

Even granting a scalar bound `|R_{h,p1,p2}|<<X L^-A0` for any fixed `A0`, generic Cauchy over the `m` coherent `(h,p1)` states and summation over `n` second primes yields

`E/B << sv H^2 L^(-2-2A0)`.

Since `H=Q^eta`, `eta>1/7`, the right side diverges by a fixed power for every fixed `A0`. This is an architecture obstruction only: it does not lower-bound the actual physical covariance.

## T10 — successor theorem
Recorded G1048-V: prove the full actual physical vector estimate

`||sum_D mu(D)V_D||_2^2 << X(sum_D D E_D)L^(-2A-Crest)`

with all legal masks and chronology retained. By T07 this is logarithmically equivalent to G991's hard super-lcm covariance and is the weakest clean successor identified by G1048.

## T11 — provisional sibling status
A contemporaneous G1052 RESULT was present but had no `RESULT.sha256` sidecar. It was read only after the independent G1048 common-Hilbert identity had been derived and was treated as explicitly provisional comparison evidence. No G1048 positive claim depends on it.

## T12 — diagnostics/completion
`CHECKER.py` is stdlib-only and tests finite instances of the gcd/lcm decomposition, CRT phase identity, Möbius sign identity, Hilbert norm expansion and exponent inequalities. Finite computation is diagnostic only.

Goldbach remains OPEN.
