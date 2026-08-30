# G244 TRACE

Date: 2026-08-30
Durable child: `goldbach-g244-260830`
Logical session: `s_85a4b0054868e3d3167d4792`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## 0. Scope and execution constraints

Task G244 asks for a theorem search **outside** the provisional Baker polygon of Route115, in the ordinary Route106 double giant-boundary block
\[
17/33<t_i<9/17,
\quad T=\max(t_1,t_2),\quad S=\min(t_1,t_2),
\]
with special Poisson modulus `q=p*m`, where `p` is the unique giant prime and `m<=R` is subpower.  The search is specifically for legal theorem attachments **before Cauchy**, with the full outer special-modulus family restored or averaged by the theorem itself.

I started a new Local Shell MCP durable Goal session, bound `goldbach-g244-260830` to session `s_85a4b0054868e3d3167d4792`, and used no Lean/lake and no push.  All writes are confined to `outputs/G244`.

## 1. Project-source audit

I independently read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G244.md`
- `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md`
- `synthesis/PARENT_ROUTE_114_Baker_prime_prime_strip.md`
- `synthesis/PARENT_ROUTE_115_Baker_Route106_boundary_sector_candidate.md`
- `outputs/G206/RESULT.md` and `outputs/G206/TRACE.md`
- `outputs/G230/RESULT.md` and `outputs/G230/TRACE.md`
- Baker 2012 primary text in `outputs/G206/sources/baker_2012.txt`

Relevant current local primary sources were also read:

- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.
- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, local source `literature/blomer_pascadi_2607.24311/main.tex`.
- Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv:2505.00653v2, local text `outputs/G38/pascadi_2505.00653.txt`.

Current primary-source/web audit additionally checked:

- M. A. Korolev, *Kloosterman sums with primes to composite moduli*, arXiv:1911.09981.
- M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Math. Notes 108 (2020), Theorem 1; MathNet full PDF was inspected.
- Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550.
- Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445.
- Zongkun Zheng, *Primes in simultaneous arithmetic progressions*, arXiv:2512.22798.
- Julia Stadlmann, *On primes in arithmetic progressions and bounded gaps between many primes*, arXiv:2309.00425.

The current-literature search was performed on 2026-08-30; no post-2020 direct prime-reciprocal theorem was found that supplies a stronger complete near-prime modulus-family average than Baker 2012 in the present near-diagonal regime.

## 2. Route115 normalization and exact complement

Route115's theorem-facing normalization is
\[
Q=N^{T+o(1)},\qquad X=N^{S+o(1)},
\]
with all subpower cofactor counts absorbed into `N^{o(1)}`.  Baker 2012 Theorem 2 states, for `Q^{1/2}<=X<=2Q`,
\[
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;X)|
\ll
\left(Q^{11/10}X^{4/5}+QX^{11/12}\right)Q^\varepsilon.
\]
Hence the two exponents are
\[
B_1=\frac{11}{10}T+\frac45S,\qquad
B_2=T+\frac{11}{12}S.
\]
The central corridor has
\[
\frac ST>\frac{289}{297}>\frac67,
\]
so
\[
B_2-B_1=-\frac{T}{10}+\frac{7S}{60}
=\frac{7S-6T}{60}>0.
\]
Therefore the second term is always binding and the residual region is exactly
\[
T+\frac{11}{12}S\ge1.
\]
Exact landmarks:

- diagonal frontier `T=S=12/23`;
- at `S=17/33`, frontier `T=209/396`;
- `9/17-209/396=1/612`;
- `12/23-17/33=5/759`.

This removes a possible ambiguity in the task wording “or the other Baker term failing”: in this corridor, failure of the first term can only occur where the second has already failed.

## 3. Baker's other theorem and pre-Baker prime-variable bounds

### 3.1 Baker Theorem 1

Baker Theorem 1 writes `q=uv`, `u` squarefree and `v` squarefull, and for `v<=X^{1/4}`, `0<delta<=1/24`, gives a pointwise power saving in the range
\[
vq^{1/2+\delta}\le X\le q^{3/4+\delta}.
\]
Even with `v=1` and maximal `delta=1/24`, the upper exponent is `19/24`, whereas
\[
S/T>289/297\approx0.973064.
\]
Thus it is not applicable in G244.

Baker Theorems 3–4 are downstream applications, not stronger family averages for the prime-reciprocal sum.

### 3.2 Fouvry–Shparlinski average

The earlier family estimate quoted by Baker is
\[
\sum_{q\asymp Q}\max_a |S_q(a;X)|
\ll
Q^{13/10}X^{3/5}+Q^{13/12}X^{5/6}.
\]
Its exponents are
\[
F_1=\frac{13}{10}T+\frac35S,
\qquad
F_2=\frac{13}{12}T+\frac56S.
\]
Comparison with Baker is exact:
\[
F_1-B_1=\frac{T-S}{5}\ge0,
\qquad
F_2-B_2=\frac{T-S}{12}\ge0.
\]
So Baker dominates termwise.

The pointwise Fouvry–Shparlinski/Garaev estimate
\[
S_q(a;X)\ll X^{15/16}+q^{1/4}X^{2/3}
\]
requires restoration of the outer family, producing
\[
T+\frac{15}{16}S,\qquad \frac54T+\frac23S.
\]
These exceed `B_2` by `S/48` and `(T-S)/4` respectively.

## 4. Later direct prime-Kloosterman refinements

### 4.1 Korolev 2018 homogeneous composite-modulus theorem

Korolev's homogeneous arbitrary-composite bound is
\[
W_q(a;X)\ll X^{32/37}q^{7/74+\varepsilon}
=X(q^{7/10}X^{-1})^{5/37}q^\varepsilon.
\]
It is valid in our range because `S/T>0.97>7/10`.  Restoring all `q\asymp N^T` gives
\[
K_{Kor}=T+\frac{32}{37}S+\frac{7}{74}T
=\frac{81}{74}T+\frac{64}{74}S.
\]
Subtracting Baker's binding exponent,
\[
K_{Kor}-B_2
=\frac{42T-23S}{444}>0.
\]
Thus the direct composite-modulus theorem is strictly weaker than Baker throughout the G244 corridor.

### 4.2 Changa–Korolev 2020, Theorem 1 — important later check

This was a necessary audit because the abstract advertises arbitrary modulus and length down to `q^{1/2+eps}`.

Theorem 1 bounds the von-Mangoldt reciprocal sum `T_q(X)` by `X q^delta Delta`, with five piecewise branches.  In our corridor
\[
X=q^{S/T+o(1)},\qquad S/T>289/297>12/13,
\]
so the final branch applies:
\[
\Delta=X^{-1/16}.
\]
Hence, after harmless dyadic/partial summation to prime support,
\[
S_q(a;X)\ll X^{15/16}q^{o(1)}.
\]
The full outer-family exponent is
\[
K_{CK}=T+\frac{15}{16}S.
\]
Since
\[
K_{CK}-B_2=\frac{S}{48}>0,
\]
this 2020 arbitrary-modulus refinement cannot enter the Baker complement.  It does improve earlier pointwise ranges but not Baker's complete-modulus `L^1` average in the present normalization.

The 2019 prime-modulus *Short Kloosterman Sums with Primes* is therefore not a route to the full `q=pm` family; the later arbitrary-modulus theorem already provides the relevant direct comparison.

## 5. FKM trace-functions-over-primes check

G206 independently extracted the Fouvry–Kowalski–Michel prime-trace theorem.  For prime modulus `p` and `X<=p`, its relevant scale may be written pointwise as
\[
|S_p(a;X)|\ll X(1+p/X)^{1/6}p^{-1/24+o(1)}.
\]
In the current `X<=p` range this is at best
\[
p^{1/8}X^{5/6+o(1)}.
\]
After restoring the outer prime family,
\[
K_{FKM}=\frac98T+\frac56S,
\]
and
\[
K_{FKM}-B_2=\frac{3T-2S}{24}>0.
\]
Thus even the `m=1` prime-modulus slice does not beat Baker here.  For `m>1`, FKM's prime-modulus trace theorem does not directly apply to modulus `pm`; CRT introduces a second short-modulus phase rather than simply reducing the theorem to modulus `p`.

## 6. DFI / Bettin–Chandee / Wright

Route094 records the direct Bettin–Chandee complete-shell polygon, in ordered coordinates,
\[
19T+14S<17.
\]
At `T=S=17/33` this is equality.  Since G244 is open to the right, there is no intersection.  The older raw Deng/DFI reciprocal polygon includes
\[
4T+6S<5,
\]
but the lower-corner value is `170/33>5`, so it also has no central overlap.

Wright 2026 improves Bettin–Chandee when a denominator has a fixed factor, and derives an improved Fouvry–Radziwill dispersion theorem.  Its progression theorem has first regime
\[
N_{short}\le Q^{-33/28}X^{17/28-\varepsilon}
\]
and alternate modulus range `Q<=X^{45/89-eps}`.  In the G244 global normalization `Q=N^T`; even optimistically taking the shortest surviving macroscopic factor as `N^{1-T}`, the first-regime right exponent
\[
17/28-33T/28
\]
is `0` at `T=17/33` and negative thereafter, while `1-T>0`.  The alternative cutoff also fails since
\[
45/89<17/33.
\]
The older Fouvry–Radziwill theorem has the analogous first exponent `17/36-11T/12`, again `0` at `T=17/33`, and alternate cutoff `53/105<17/33`.

So the special subpower cofactor is too small to make Wright's fixed-factor theorem create a new fixed-power region.

## 7. 2025–2026 classical-Kloosterman bilinear literature

### 7.1 Milićević–Qin–Wu 2025

Theorem 1.1 gives all-modulus bilinear bounds for normalized classical Kloosterman sums and saves a power around the square-root length.  Its kernel is `Kl_2(cmn;q)`, not the incomplete prime-reciprocal sum `sum_{r prime} e_q(A\bar r)`.  Reaching it from the G244 pre-Cauchy object requires decomposing the prime variable, completion, and/or Cauchy.  It is therefore not a direct legal attachment at the requested interface.

### 7.2 Pascadi 2025 non-abelian amplification

Pascadi's strongest critical-range gain for composite moduli exploits genuine medium factorization; for products of two comparable primes the saving is `c^{-1/12}`.  The paper explicitly distinguishes near-primes, where that favorable factorization is unavailable.  G244 has
\[
q=p m,\qquad p=N^{T+o(1)},\quad m=N^{o(1)},
\]
so it is a near-prime modulus in exactly this sense.

### 7.3 Blomer–Pascadi 2026

The July 2026 result is currently stronger in the balanced critical range and applies to all moduli.  For equal bilinear lengths `L` it gives
\[
\|\alpha\|\|\beta\|Lq^{1/2+o(1)}
\left(q^{13/32}L^{-7/8}+q^{5/16}L^{-11/16}+q^{1/9}L^{-1/3}\right).
\]
At `L=q^{1/2}` it saves `q^{-1/32}`.

This still has the same fundamental kernel mismatch.  To quantify how far away it is, I granted an unrealistically favorable lossless transfer through a balanced Heath–Brown split of the prime variable, so `L=X^{1/2}=q^{S/(2T)}`.  In `S/T<=1`, the first relative term is binding and yields hypothetical saving
\[
\delta_{BP}=\frac{14(S/T)-13}{32}.
\]
Even if that saving could be attached directly to the prime sum, restoring the outer family would give
\[
K_{BP}^{optimistic}=\frac{45}{32}T+\frac{9}{16}S.
\]
The corresponding polygon is
\[
45T+18S<32.
\]
At the lower corner its left side is `1071/33>32`; therefore it has no intersection with the open central G244 block.  This is only a stress test, not an application of the theorem; the actual theorem already fails the interface requirement.

## 8. Distribution-of-primes and spectral-large-sieve routes

Pascadi 2025 proves exponent `5/8-o(1)` for primes with triply-well-factorable modulus weights.  The exact definition requires a three-fold factorization for every prescribed level split.  A selector supported on
\[
q=p m,\qquad p\asymp N^T,\quad m\le N^{o(1)},
\]
has no medium factors: any divisor is either subpower or contains the giant prime.  Taking a balanced three-way split of the level already shows this selector is not triply-well-factorable.

The same structural issue blocks Maynard's well-factorable/triply-well-factorable distribution theorems.  Stadlmann's smooth-modulus theorem is inapplicable because `P^+(q)=p` has fixed-power size.

Zheng 2025 treats primes in two simultaneous arithmetic progressions via spectral and q-van-der-Corput methods, but its theorem retains a well-factorable slot and concerns congruence discrepancy, not a full special-family reciprocal exponential average with the Route106 varying numerator.  No direct conversion before Cauchy was found.

Deshouillers–Iwaniec/Kuznetsov and newer exceptional-spectrum large sieves are powerful after dispersion has produced sums of classical Kloosterman sums.  The G244 object is earlier: an incomplete reciprocal exponential sum over primes with a near-prime modulus family.  Using those spectral results requires exactly the completion/Cauchy/dispersion transformations that the task asks not to hide, and the known theorem statements do not pay restoration of the complete special outer family at this stage.

## 9. Subpower cofactor experiment

The special modulus has the useful exact CRT factorization
\[
e_{pm}(A\bar r)
=e_p(A\bar m\,\bar r)e_m(A\bar p\,\bar r),
\qquad (p,mr)=1.
\]
This was tested as a possible route to sum over `m` before applying Baker.

However,
\[
R=\exp((\log\log(3N))^3)=N^{o(1)}.
\]
Therefore:

1. Trivial, square-root, or even fixed-power-in-`R` cancellation in the `m` family is only `N^{o(1)}` and cannot alter any fixed exponent inequality in `(T,S)`.
2. Completion of the `m`-sum modulo `p` is badly unbalanced: native length `R=p^{o(1)}` versus modulus `p=N^{T+o(1)}`.  Standard completion cannot beat the already tiny trivial length uniformly.
3. The CRT phase couples `m` through both `\bar m mod p` and a separate modulus-`m` phase, so the cofactor is not a passive fixed multiplier that can simply be stripped off.
4. Route115's provisional zero mode depends on signed `mu(m_1)mu(m_2)` reciprocal-zeta cancellation.  Taking absolute values or Cauchy in `m` before zero/off-zero separation would erase that sign structure.

It is legal in principle to keep the zero mode untouched and seek cofactor cancellation only in the nonzero Poisson part.  But then point (1) remains decisive for fixed-power polygons, and no theorem was found that averages the resulting twisted giant-prime family with a fixed-power gain.

Thus no new region comes from cofactor dualization.  The only conceivable benefit would be logarithmic at the exact Baker boundary, and no current uniform theorem was located for that purpose.

## 10. Missing theorem design

Let `S_q(a;X;V)` denote the smoothly weighted prime reciprocal sum.  The natural special-family average is
\[
\mathcal A_R(Q,X)=
\sum_{m\le R}\sum_{p:\,pm\asymp Q}
\max_{(a,pm)=1}|S_{pm}(a;X;V_{p,m})|,
\]
where `V_{p,m}` has normalized sup norm and total variation `N^{o(1)}`.  The full Route106 theorem may be weaker still by retaining the actual `mu(m)` signs and averaging the Poisson frequency `h` with its `H^{-1}` normalization rather than inserting absolute values termwise.

For a fixed cell, the exact missing statement is
\[
\mathcal A_R(N^T,N^S)\ll N^{1-\eta(T,S)}.
\]
A simple uniform theorem sufficient for every central cell is
\[
\mathcal A_R(Q,X)\ll QX^{8/9-\eta},
\qquad Q^{289/297+o(1)}\le X\le Q.
\]
At the hardest corner `T=S=9/17`, the exponent without `eta` is
\[
\frac9{17}+\frac89\frac9{17}=1.
\]

To measure the gap directly against Baker, it would also suffice to improve **both** Baker terms by
\[
Q^{-1/36-\eta}.
\]
Indeed, at the top diagonal Baker's second exponent is `69/68`; subtracting `(1/36)(9/17)` gives exactly `1`.  The first exponent `171/170` needs only `Q^{-1/90}` there, so the second term sets the uniform `1/36` target.

This is the weakest clean fixed-power benchmark I found that preserves the correct outer-family normalization.  A signed theorem specialized to the actual Route106 weights could be weaker and would be preferable if one wants to exploit the cofactor Möbius signs without disturbing the zero-mode mechanism.

## 11. Exact arithmetic verification

A Local Shell Python rational check verified:

- `S/T >= 289/297` at the extreme ordered corner;
- at `17/33`: Baker `B1=323/330`, `B2=391/396`;
- at `9/17`: Baker `B1=171/170`, `B2=69/68`;
- Korolev restored exponent at the lower diagonal: `2465/2442>1`;
- FKM restored exponent at the lower diagonal: `799/792>1`;
- optimistic Blomer–Pascadi exponent at the lower diagonal: `357/352>1`;
- Baker-shaped uniform extra `Q^{-1/36}` is exactly critical for the second term at `T=S=9/17`;
- the corresponding first-term requirement there is only `Q^{-1/90}`.

## 12. Source hashes recorded before writing

- `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3` — `00_RESEARCH_PROTOCOL.md`
- `85DC5A3D0B69969E8E53B369CA7A0F19A489D1ABEB04E884D628656A24469C0D` — `tasks/G244.md`
- `81C3A9C53F595003F64712D7792D07BFA390F88C3C745A328D43629E51A3C8B0` — Route106
- `26EC8ECE6BF4ED6DBDCF8EC0C6B0C1F919A67788B0A89AA6686344A4BD9EB3C5` — Route114
- `71474A6A88695B1B37B39454CC818E62B720A3103BEC0B299678769918D13747` — Route115
- `9C2613D868394A190E82182ED2B70B80A490F7C554FC838235A34C4403E6EF17` — G206 RESULT
- `ECE40A1396BC4555A037111DA0B2354AD4A3C9CAC9A20DB926F49A22F34E864B` — G230 RESULT
- `A5A1B4B338A9645DC2B15BD02B1C9B914F7657FA737376D13BA3B0FB5FCBF8F6` — Baker 2012 text
- `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F` — Wright 2026 source
- `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400` — Blomer–Pascadi 2026 source
- `B08981CB2A2122AE77B025C9979EFAA97E91EDB17C24E48F619DF170E89DA23A` — Pascadi 2025 text

Final conclusion before validation: no audited theorem extends the provisional Route115 Baker polygon; the unresolved central frontier remains `T+11S/12=1`.  Goldbach remains OPEN.
