# G422 TRACE — H4 sparse/compressed `E>X` attack

Date: 2026-08-30
Durable child: `goldbach-g422-260830`
Logical session: `s_ea58ee885a6a67c483ff788d`

## 0. Constraints followed

- Read `tasks/G422.md` and `00_RESEARCH_PROTOCOL.md` first.
- Used a fresh durable Goal-mode LWS session and bound `goldbach-g422-260830` before substantive work.
- Wrote only under `outputs/G422`.
- No Lean/lake.
- No push.
- Goldbach treated as OPEN throughout.
- The G422 task did not impose an independent-duplicate ban on named sibling outputs. I used the hostile-certified parent Route171 as the theorem input and opened G398/G408 only to recover the exact certified `H,J,X` notation and detailed normalization; no unpromoted sibling theorem was imported.

## 1. Task target

The task asks for the Route171 normalized H4 sector where
\[
E>X=V/(HJ).
\]
In this regime the normalized free Möbius progression in `u` is empty or singleton, so the Route171 one-variable small-modulus estimate cannot give cancellation. The requested attack was to retain the exact outer signed families and test joint cancellation in `E`, target gcd layers, pivotal variables, residual `n`, and the singleton `u`, including large-sieve, dispersion, divisor-switching, and reciprocal-radical possibilities.

## 2. Project sources read

Current parent/project notes:

- `synthesis/PARENT_ROUTE_171_hostile_certified_H4_reduced_E_collar.md`
- `synthesis/PARENT_ROUTE_172_wave10_live_obstruction_map.md`
- `synthesis/PARENT_ROUTE_168_merged_global_live_obstruction_map.md`
- `synthesis/PARENT_ROUTE_165_wave9_live_obstruction_map.md`
- `synthesis/PARENT_ROUTE_164_candidate_H4_reduced_complementary_modulus_collar.md`
- `synthesis/PARENT_ROUTE_163_certified_H4_coprime_complementary_modulus_collar.md`
- `synthesis/PARENT_ROUTE_159_certified_H4_higher_pivotal_prime_power_deletion.md`
- `synthesis/PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`

Certified child normalizations consulted for exact notation:

- `outputs/G398/RESULT.md`, SHA-256 `4b1f414cbfcf852d96592a04517a869c9e626b2697a99a67fc58984c3d94a721`
- `outputs/G408/RESULT.md`, SHA-256 `b8a79a54a48cdae4f14ccc912ab6090d83ed59f719346d9ee74e7c7c2afa6710`

Adjacent task packets `G420.md`, `G421.md`, `G423.md` were read only to distinguish the populated large-`E`, ultra-short complete-packet, and M2 literature targets; no adjacent RESULT/TRACE was used.

## 3. Primary external source audit

Primary PDF:

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123.

Local file:

`literature/murty_vatwani_chowla.pdf`

SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`

Independently extracted printed p.115 Proposition 3. Its exact shape is the all-residue maximal Möbius Bombieri--Vinogradov estimate: for any requested exponent `A_1`, there is `B_1(A_1)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^{B_1}}
\max_{a\bmod q}\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv a(q)}\mu(n)\right|
\ll_{A_1}x(\log x)^{-A_1}.
\]
This theorem averages over the modulus, is uniform in every residue, and has a maximal endpoint. These are exactly the features needed by the residual-`n` orientation.

A first `Select-String` regex command failed because a backslash escape was malformed. I reran the source extraction with a simple literal search; no mathematical content depended on the failed command.

## 4. Exact normalization reconstructed

The hostile-certified pivotal representation is
\[
\sum_{p\le R}(\log p)
\sum_{e\ge1}
\sum_{R/p<v\le R,(v,p)=1}\mu(v)
\sum_{P^+(h)\le R,q=p^evh\le Q_\partial}
\sum_{dk+qm=N}^{\rm gate}\mu(d)\mu(m)\log k.
\]
Set
\[
A=p^eh,
\qquad g=(d,m),
\qquad d=gD,
\qquad m=gn.
\]
Then
\[
F=(D,A),
\quad D=FD_1,
\quad A=FA_0,
\]
\[
H=\gcd(D_1,N/(gF)),
\quad D_1=HE,
\quad v=Hw,
\]
and
\[
C=N/(gFH),
\quad Ek+A_0nw=C.
\]
Second normalization:
\[
T=(g,A),
\quad g=Tg_1,
\]
\[
J=(g_1,w),
\quad w=Ju,
\quad G=g_1/J.
\]
Thus
\[
Ek+A_0nJu=C,
\qquad q=AHJu,
\qquad d/(d,q)=GE.
\]
Exact sign:
\[
\mu(v)\mu(d)\mu(m)
=\mu(F)\mu(E)\mu(J)\mu(n)\mu(u).
\]
The reduced `u` congruence is
\[
u\equiv C(A_0nJ)^{-1}\pmod E.
\]
The key observation for G422 is the equally exact residual congruence
\[
\boxed{
n\equiv C(A_0Ju)^{-1}\pmod E.
}
\]
The extra gcd restriction is
\[
(n,gFHE)=1.
\]
The reduced residue already implies `(n,E)=1`, so the finite-prime deletion parameter is
\[
B=gFH.
\]

## 5. Finite algebra check

I independently wrote a finite checker over even targets `40<=N<=160`, small `R=7`, pivotal primes `p in {2,3,5,7}`, `e in {1,2}`, R-smooth `h`, squarefree `v,d,m`, and all exact positive solutions `dk+qm=N`.

Checked on 36,104 normalized tuples, of which 11,137 satisfied `E>X`.

Verified with zero failures:

1. normalized equation `Ek+A0*n*J*u=C`;
2. reducedness `(E,A0*n*C)=1`;
3. `u` congruence modulo `E`;
4. new residual `n` congruence modulo `E`;
5. actual modulus `d/(d,q)=GE`;
6. exact sign identity;
7. at most one normalized `u` solution in the `E>X` interval.

This is finite evidence only; the proof uses the exact normalization identities.

## 6. Free scales and the first strategic split

For a dyadic pivotal block `v~V`,
\[
X\asymp V/(HJ).
\]
For fixed `u`, positivity gives residual length
\[
Y\asymp N/(gAV).
\]
Hence
\[
XY\asymp N/(gAHJ).
\]
This identity exposes the reciprocal family weight that was invisible if one looked only at the singleton `u` progression.

The task's phrase “genuinely sparse `E` versus merely compressed `HJ`” becomes precise:

- merely compressed: `E>X` because `HJ` makes `X` tiny, but `E` is still below the square root of `Y`;
- genuinely sparse: `E` is beyond the residual-`n` square-root scale as well.

## 7. Residual-n Möbius-BV orientation

For fixed exact outer variables and fixed `u`, the residual sum has the shape
\[
\sum_{n\in I_{E,u}\atop n\equiv b_{E,u}(E),(n,B)=1}
\mu(n)W_{E,u}(n),
\]
where
\[
W_{E,u}(n)=\log((C-A_0Jun)/E)
\]
with interval cuts. Its supremum plus total variation is `O(log N)`.

The `E` selection retains:

- `E>X`;
- squarefree/reduced gcd exactness;
- the Route127 actual-modulus gate `GE>sqrt(N/q) log^{-B_partial}(N/q)`;
- physical slope constraints.

These depend on outer variables and `u`, not on `n`. Since Murty--Vatwani Proposition 3 already gives an `L^1` modulus sum with residue and endpoint maxima, the selected `E` family can remain intact until the theorem is invoked; only then is it enlarged to all `E<=Q`.

## 8. Finite-prime convolution and the outer-radical problem

Use the exact identity
\[
\mu(n)1_{(n,B)=1}=(\mu*\rho_B)(n),
\]
where `rho_B` is the indicator of the multiplicative semigroup generated by primes dividing `B`.

A finite checker for `B=2,6,30,42,210,2310` and `n<=400` found zero failures in the convolution identity.

Writing `n=tr` turns the inner sequence into ordinary `mu(r)` in a residue class mod `E`, since `(t,E)=1`.

A pointwise treatment of one fixed `B` would again force a long/compressed semigroup split similar to Route171. The new G422 mechanism is to sum the semigroup Rankin factor jointly with the exact reciprocal outer geometry.

Define
\[
R_\eta(B)=\prod_{\ell|B}(1-\ell^{-1+\eta})^{-1}.
\]
For `eta=1/2`, every prime `ell|B=gFH` is already paid by one reciprocal outer factor:

- `1/g` if `ell|g`;
- `1/H` if `ell|H`;
- `1/A` if `ell|F`, since `F|A`.

Therefore a selected local factor becomes
\[
1/[\ell(1-\ell^{-1/2})]=O(1/\ell).
\]
Dropping coprimality restrictions gives an Euler product with local factors `1+O(1/ell)`, so the full insertion costs only a fixed log power. The pivotal `p,e,h,F` choices give another fixed Euler power `(log R)^{O(1)}`. This proves the joint radical ledger
\[
\sum_{outer}
\frac{(\log p)R_{1/2}(gFH)}{gAHJ}
\ll (\log N)^{O(1)}.
\]

Finite sanity checks also verified the elementary Rankin inequalities
\[
\sum_{t>T,t\in S(B)}1/t
\le T^{-1/2}R_{1/2}(B)
\]
and
\[
\#\{t\le Y:t\in S(B)\}
\le Y^{1/2}R_{1/2}(B)
\]
for several sample radicals.

## 9. Quantitative proof ledger

Fix final saving `S`.

Choose large auxiliary `A_1`, get the Murty--Vatwani modulus exponent `B_1(A_1)`, then choose
\[
T=L^D,
\qquad
Q_n=Y^{1/2}L^{-C},
\]
with
\[
D\gg S+C_0,
\qquad
C>B_1+D/2+S+C_0.
\]

### Small t <= T

For every such `t`, `E<=Q_n` lies inside the MV square-root range for the scale `Y/t`. Proposition 3 plus Abel gives per fixed `u,t`
\[
\sum_{E<=Q_n}|sum_r|
\ll (Y/t)L^{1-A_1}.
\]
Summing `t` costs at most `R_{1/2}(B)`.

### Large t > T

Enlarge to all `E<=Q_n`; for a single residue class the trivial count is
\[
Y/(tE)+1.
\]
Hence per `u`, including the logarithmic weight,
\[
\ll
Y R_{1/2}(B)
(L^2T^{-1/2}+L^{1-C}).
\]
The first term uses the reciprocal semigroup tail. The second uses
\[
Q_n\#S_B(Y)
\le YL^{-C}R_{1/2}(B).
\]

### Restore u and outer families

There are `O(X)` `u` values. The product `XY=N/(gAHJ)` converts the inner estimate to the exact reciprocal outer scale. The joint radical Euler bound absorbs `R_{1/2}(B)` and all pivotal/gcd representation multiplicities at a fixed logarithmic cost. Spare choices of `A_1,D,C` yield `N L^{-S}`.

### Short residual Y

If `Y<N^delta`, then `q~AV=N^{o(1)}` forces `g>N^{1-delta-o(1)}`. A trivial `E`-progression count is already `O(XYL)`, and the `1/g` outer factor makes this power-saving. Therefore no residual-length exception remains in the final stated lemma.

## 10. New proved partial deletion

For every fixed final `S` there is a fixed `C_S` such that
\[
E>X,
\qquad
E<=sqrt(N/(gAV)) L^{-C_S}
\]
is arbitrary-log negligible after restoring the complete exact H4 pivotal/gcd family.

This is a genuinely new Route171 extension because it does not require `E<=(log V)^K` and does not require `V>=exp(C(loglog N)^2)`. It uses the `N`-scale residual variable and an `E`-average.

The remaining sparse sector is
\[
E>max(V/(HJ),sqrt(N/(gAV))L^{-C_S}).
\]

## 11. Other requested mechanisms

### Divisor switching

From the exact normalized equation, with
\[
M=C-A_0Jun>0,
\]
one has `E|M`, `k=M/E`. The selected `E` sum is a truncated large-divisor Möbius-log convolution. Completing all `E|M` gives
\[
sum_{E|M}mu(E)log(M/E)=Lambda(M),
\]
which destroys the exact `E` selection and returns a fixed-target prime--Möbius object. Switching to `k` gives `mu(M/k)log k`, a moving quotient coefficient. No unconditional new deletion follows from this completion.

### Large sieve / dispersion

The residual-`n` BV theorem reaches the natural square-root modulus. Beyond it, generic Cauchy/large-sieve has a modulus-square term at least as large as the residual length. Expanding dispersion gives off-diagonal product congruences
\[
n_1u_1\equiv n_2u_2\pmod E
\]
with two Möbius signs. This is a genuinely new two-sign correlation, not a one-dimensional AP problem.

### Reciprocal-radical summation

This is the successful mechanism. It is used to make the finite-prime convolution compatible with the full modulus average at only fixed logarithmic cost. The outer signs are preserved until the legal `L^1` modulus theorem; outer absolute restoration occurs only after the joint radical Euler factor has been incorporated.

## 12. Final classification

- Route171 normalization: hostile-certified project input.
- Residual `n mod E` orientation: proved exactly.
- Joint radical Euler ledger: proved by Euler-product majorization.
- Residual-`n` MV attachment through `E<=sqrt(Y)L^{-C_S}`: proved from primary Proposition 3.
- New `E>X` partial deletion: `proved_lemma`, pending independent hostile duplication before parent promotion.
- Genuinely sparse `E>sqrt(Y)` aggregate: open.
- Whole H4 derivative packet: open.
- Goldbach: OPEN.

## 13. Pre-freeze validation ledger

Before freezing `RESULT.md`:

- exact child-owned file set: `outputs/G422/RESULT.md`, `outputs/G422/TRACE.md` only;
- required RESULT sections present;
- no trailing whitespace in RESULT or TRACE;
- `git diff --check -- outputs/G422` passed;
- secret scan on `outputs/G422/**` found no findings;
- pre-freeze RESULT SHA-256: `5f55cf760bb94b13227981d975e10f238ffdd8d78652b8ecec9ac6a289358c11`.

`RESULT.md` is content-frozen after this ledger. Only TRACE metadata/hash may change during finalization.
