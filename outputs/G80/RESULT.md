# G80 RESULT — the Route053 low-complement remainder is genuinely main-scale; uniform little-o is false

Date: 2026-08-29
Durable child: `goldbach-g80-260829`
Logical session: `s_b611dadc8252682b6001db4a`

**Status: proved obstruction / exact structural progress. The isolated canonical low-complement physical remainder is not uniformly `o(N/log^2 N)` over even `N`. An adequate counterexample-specific one-sided constant or cross-sector cancellation remains open. This is not a proof of Goldbach.**

No Lean/lake command was run. No push was performed. This child wrote only under `outputs/G80/`.

## 1. Executive verdict

Route053 correctly turns the mutual-high canonical `Omega=3` pair into the small first difference

`log(p3/(p1p2))`.

The large derivative is not destroyed. For the same squarefree ordered complement

`m=p1 p2 p3`, `p1<p2<p3`,

the three remaining physical terms with complementary moduli

`k=1, p1, p2`

combine **exactly** to

`-log p3`.

Thus, after the whole centered block mean has been dealt with globally as Route053 requires, the canonical low-complement physical remainder is

`L_low(N) = - sum Lambda(N-p1p2p3) log p3`,

where the sum retains the canonical order, squarefree support, root-band conditions, and exact moving endpoint.

There are three decisive consequences.

1. **The low remainder is sign-definite.** Once `k=1,p1,p2` are recombined, there is no residual Möbius sign on which an FI/dispersion cancellation can act.
2. **A direct prime-pair upper sieve lands exactly at `N/log^2 N`.** Fixing `p1,p2` leaves the two linear forms `p3` and `N-p1p2p3`; the dimension-two sieve recovers the reflected-prime logarithm, but there is no fourth explicit prime to give the spare logarithm that made Route035/G57's `Omega=4` cell little-o.
3. **More strongly, a uniform little-o theorem for this isolated physical remainder is false.** An elementary PNT averaging construction gives infinitely many even `N` for which

   `L_low(N) <= -c N/log^2 N`

   with some absolute fixed `c>0`.

This third point is an unconditional theorem about the all-even-`N` family; it avoids the fixed-target parity problem by varying `N` and defining it from four independent primes.

It does **not** prove that the same lower bound occurs on the hypothetical subsequence of Goldbach counterexamples. A counterexample-specific support-coupled estimate remains logically possible. What G80 rules out is the proposed unconditional strategy of deleting the canonical low-complement physical remainder in isolation by proving a uniform `o(N/log^2 N)` estimate.

The parent route must therefore do something genuinely different: retain cancellation with other physical sectors, exploit counterexample-specific support information, or prove a sufficiently sharp one-sided constant after a larger signed reorganization.

---

## 2. Exact coefficient identity for `k=1,p1,p2`

On Route006 squarefree support, for an ordered factorization

`m=kd`,

the physical coefficient is

`-mu(d) log d`.

Take

`m=p1 p2 p3`,

with `p1<p2<p3`, and suppose `p1p2>alpha` and `p3>alpha`, where

`alpha=sqrt(N)/(log N)^L`.

### Mutual-high pair

The two complementary root factorizations are

- `k=p3`, `d=p1p2`, giving `-log(p1p2)`;
- `k=p1p2`, `d=p3`, giving `+log p3`.

Their exact sum is

`log(p3/(p1p2))`.

This is Route053's legal physical involution.

### Low-complement terms

The other high divisors have complementary moduli `1,p1,p2`:

- `k=1`, `d=p1p2p3`, and `mu(d)=-1`, hence coefficient `+log(p1p2p3)`;
- `k=p1`, `d=p2p3`, and `mu(d)=+1`, hence coefficient `-log(p2p3)`;
- `k=p2`, `d=p1p3`, hence coefficient `-log(p1p3)`.

Therefore

`+log(p1p2p3) - log(p2p3) - log(p1p3) = -log p3`.

So the low-complement remainder has the exact physical form

`L_low(N) = - Σ_C Lambda(N-p1p2p3) log p3`,

where `C` is the canonical ordered `Omega=3` root sector.

No inequality is used here. In particular, no Wu certificate is multiplied by a signed weight and no factor-restricted centered mean is invented.

The complete fixed-`m` high-divisor coefficient is then

`log(p3/(p1p2)) - log p3 = -log(p1p2)`,

reproducing G54/G70 exactly.

---

## 3. The moving endpoint does not thin the low remainder

The exact Route006 triangular condition for `m=kd` is equivalent to

`d>alpha`.

In the critical geometry

`p1,p2 ~ N^(1/4)`, `p3 ~ N^(1/2)`,

the three low-complement high divisors are

- `d=m ~ N` for `k=1`;
- `d=p2p3 ~ N^(3/4)` for `k=p1`;
- `d=p1p3 ~ N^(3/4)` for `k=p2`.

Hence all three exceed `alpha` by a power of `N`. They are not a narrow endpoint phenomenon and are not removed by keeping the moving cutoff exactly.

The mutual-high pair itself only requires

`p1p2>alpha` and `p3>alpha`,

which is precisely the Route053 root sector.

Thus the low derivative is not an artifact of rectangularizing the moving endpoint. It survives the exact triangular support.

---

## 4. Direct prime-pair sieve: exact critical scale and singular factor

Fix `p1,p2` and put

`A=p1p2 ~ sqrt(N)`.

The proper-prime part of the low remainder asks simultaneously for

`t=p3` prime,

and

`N-At` prime.

Assume first `(A,N)=1`. For the sieve polynomial

`F(t)=t(N-At)`,

the local root counts are exactly

- `rho(2)=1`;
- for odd primes `ell`, `rho(ell)=2` if `ell` does not divide `AN`;
- `rho(ell)=1` if `ell|AN`.

Therefore the two-dimensional Selberg/Brun upper sieve has singular factor

`S(A,N) = 2 C2 product_{ell|AN, ell>2} (ell-1)/(ell-2)`.

The factors coming from the two quarter-size primes in `A` are `1+o(1)`. The part coming from `N` is the standard Goldbach local correction; uniformly it is `O(log log N)`, and along primorial-like targets it is not bounded by an absolute constant.

On a fixed multiplicative root box, with the exact product cutoff merely shortening the allowed `p3` interval, the standard upper sieve gives

`# {p3 in J : p3 prime, N-Ap3 prime}`

`<< S(A,N) P3/(log P3)^2`.

Now restore the two physical logarithmic weights:

- `log p3 ~ log N`;
- `Lambda(N-Ap3) <= log N`.

They cost `log^2 N`. Summing the two free quarter-scale primes `p1,p2` contributes their two prime-density factors, `1/log^2 N`. Since `P1 P2 P3 ~ N`, the resulting fixed-box upper bound is only

`|L_low(box)| << S(A,N) N/log^2 N`.

This is the exact endpoint predicted by support counting. It does not yield little-o.

Compare Route035/G57: there the canonical `Omega=4` cell has one more explicit quarter-scale prime. The same two-form sieve then leaves an additional `1/log N`, producing `N(loglog N)^O(1)/log^3 N = o(N/log^2 N)`. That extra prime is absent here.

### Prime-power and nonprimitive contamination

These do not alter the endpoint conclusion.

If

`N-Ap3 = ell^e`, `e>=2`,

then `ell<=sqrt(N)`. The congruence

`ell^e = N (mod A)`

has at most `e^2` unit roots modulo the squarefree `A=p1p2`. Since `A=N^(1/2+o(1))`, each residue class contributes only a polylogarithmic number of possible `ell`; summing over `e` remains polylogarithmic per fixed pair. After the two quarter-prime sums and logarithmic weights, this is `N^(1/2+o(1))`.

If a quarter-size prime in `A` also divides `N`, then nonzero von Mangoldt weight forces the reflected value to be a power of that same large prime. Only `O(1)` such large divisors of `N` exist in the shell and the resulting contribution is again power-negligible. A variable `p3|N` is similarly isolated.

Hence the critical `N/log^2 N` piece is the ordinary coprime proper-prime pair, not a prime-power or gcd pathology.

---

## 5. A PNT averaging theorem: the all-even-`N` little-o claim is false

The direct upper sieve only says the natural scale is critical. We can go further and prove that the isolated low remainder really attains that scale for infinitely many even targets.

The key is that a fixed arbitrary `N` would require a difficult prime-correlation lower bound, but an all-`N` uniform little-o can be tested by averaging over `N`.

Let `X` tend to infinity. Choose primes independently in the four fixed intervals

`I1 = [0.60 X^(1/4), 0.61 X^(1/4)]`,

`I2 = [0.70 X^(1/4), 0.71 X^(1/4)]`,

`I3 = [0.45 X^(1/2), 0.46 X^(1/2)]`,

`Iq = [1.00 X, 1.01 X]`.

For every quadruple `(p1,p2,p3,q)` in these intervals define

`N = p1 p2 p3 + q`.

### Exact support checks

The complement satisfies

`0.189 X <= m=p1p2p3 <= 0.199226 X`,

so

`1.189 X <= N <= 1.209226 X`.

For large `X`:

- all four primes are odd, hence `N` is even;
- `p1<p2<p3`, because the first two are quarter-scale and `p3` is half-scale;
- the ranges for `p1,p2` are disjoint, so the canonical ordered factorization is unique;
- `m` is squarefree;
- `p1p2` lies in `[0.42,0.4331] sqrt(X)`;
- `p3` lies in `[0.45,0.46] sqrt(X)`;
- since `alpha(N)=sqrt(N)/(log N)^L`, both `p1p2` and `p3` exceed `alpha(N)` for every fixed `L` once `X` is large;
- the low high divisors `m,p2p3,p1p3` exceed `alpha(N)` by a power;
- `q>X>m`, hence `(m,N)=(m,q)=1` and `N-m=q` is a genuine proper prime.

Moreover

`1.039 < p3/(p1p2) < 1.096`.

So on this selected family the Route053 mutual-high coefficient `log(p3/(p1p2))` is already `O(1)`, while the low remainder coefficient is `-log p3 = -(1/2+o(1))log X`.

Every quadruple contributes exactly

`-(log p3)(log q)`

to `L_low(N)`.

### Sum over the target interval

Because every selected tuple produces an even `N` in the displayed interval,

`Σ_{1.189X <= N <= 1.209226X, N even} (-L_low(N))`

is at least

`(# primes in I1)(# primes in I2)`

`* (Σ_{p3 in I3} log p3)(Σ_{q in Iq} log q)`.

The prime number theorem in fixed-ratio intervals gives

`#(I1 primes) = (0.04+o(1)) X^(1/4)/log X`,

`#(I2 primes) = (0.04+o(1)) X^(1/4)/log X`,

`Σ_{p3 in I3} log p3 = (0.01+o(1)) X^(1/2)`,

`Σ_{q in Iq} log q = (0.01+o(1)) X`.

Therefore

`Σ_N (-L_low(N)) >= (1.6e-7+o(1)) X^2/log^2 X`.

The interval for `N` contains only

`(0.010113+o(1)) X`

even integers. Hence some even `N` in it satisfies

`-L_low(N) >= (1.58e-5+o(1)) X/log^2 X`.

Since `N` and `X` differ by a fixed factor, there is an absolute `c>0` and an infinite sequence of distinct even `N` such that

`L_low(N) <= -c N/log^2 N`.

Equivalently,

`limsup_{N even} [(-L_low(N)) log^2 N / N] > 0`.

This is a proved endpoint obstruction.

### What this does and does not refute

It refutes the unconditional all-even-`N` statement

`L_low(N)=o(N/log^2 N)`.

It does **not** exhibit Goldbach counterexamples, nor does it prove that hypothetical Goldbach counterexamples must lie in this lower-bound subsequence. A theorem whose hypotheses explicitly include “`N` is a Goldbach counterexample” could in principle use extra support information absent from this averaging construction.

That distinction matters for the parent strategy.

---

## 6. Why the listed AP / switching / dispersion tools do not delete this cell

### 6.1 Sub-root Bombieri–Vinogradov is aimed at the wrong object

For `k=p1` or `p2`, the modulus is only `N^(1/4)`, well below the square-root barrier. But the canonical cell is not the whole progression

`n = N (mod p1)`.

It additionally requires

`(N-n)/p1 = p2 p3`

with an ordered quarter/half prime factorization, while `n` itself has von Mangoldt weight. Plain BV can evaluate the discrepancy of the full progression. It does not say the positive prime-factor subfamily has zero main term.

And `k=1` has no modulus at all. Any argument that estimates only the two prime-modulus pieces separately misses the term which is essential to the exact coefficient `-log p3`.

### 6.2 Uniform Titchmarsh/divisor switching preserves a main term

Assing–Blomer–Li's uniform dual Titchmarsh theorem gives, for the full divisor weight, an explicit nonzero main term with an arbitrary logarithmic saving in the error. This is precisely the behavior one should expect from divisor switching: it can evaluate a shifted prime/divisor correlation very accurately, but it does not make its natural density vanish.

Our ordered prime-factor cell is not literally the `tau` weight in their theorem, so that theorem does not give an asymptotic for `L_low`. But it supplies no mechanism for the desired deletion; the structural main term is the obstacle, not a weak error estimate.

### 6.3 Maynard DoubleDivisor does not turn the prime pair into a divisor pair

Maynard's `lmm:DoubleDivisor` states that two interval variables with product `~x` are uniformly distributed modulo `q<=x^(2/3-epsilon)` with error `O_A(x/(q log^A x))`.

That is highly effective in Route042/F4, where after fixing two factors the remaining object is divisor-like. Here fixing `p1,p2` leaves two simultaneous prime conditions

`p3 prime`, `N-p1p2p3 prime`.

Using upper sieve weights to impose those two primality conditions returns the dimension-two bound of Section 4 and exactly the critical scale.

### 6.4 Fouvry–Radziwill controls semiprime discrepancy, not the shifted prime main density

Fouvry–Radziwill prove strong average distribution results for `Omega(n)=k`, `k>=2`, including semiprimes, to moduli beyond `x^(1/2)`. The theorem is centered: it says the AP error is little-o relative to the natural almost-prime density.

The G80 term is instead a fixed-target shifted correlation in which the reflected variable is prime. Even perfect equidistribution of the semiprime quotient would leave a nonzero main density. It also provides no operation on the `k=1` physical term.

### 6.5 True-order prime-modulus large sieve controls fluctuations, not the sign-definite main term

Iwaniec's 2022 theorem improves quadratic large-sieve constants for prime moduli under rough-support conditions. Theorem 2 has constant `Q^2/log D`, with `D=Q/sqrt(length)`, and Theorem 4 reaches the endpoint `Q^2/log Q` only after inserting the crop `1-log n/log N`.

Those endpoint restrictions already prevent a naive black-box “free logarithm” at some natural tensor lengths, as Route043 records. For G80 there is an even more basic obstruction: the combined physical low remainder has a genuine nonzero main-scale density. A quadratic discrepancy theorem cannot cancel that density by itself.

Route027's one-point diagonal test independently shows that a generic quadratic family constant cannot beat true family size by another logarithm. Any further gain must be special to a larger signed multilinear structure, not merely to prime-modulus sparsity.

---

## 7. One-sided constants and the parent Route010/014 margin

G80 does **not** prove that every even `N` has a low remainder whose negative constant exceeds the Route010 witness constant

`2 e^gamma log 2 = 2.46909...`.

The averaging construction only gives some fixed positive lower constant on an infinite sequence, enough to refute little-o. Its explicit constant was chosen for convenience, not optimized.

Conversely, the direct two-form Selberg upper sieve does not furnish an adequate universal parent-facing constant either. Its natural bound contains

`2 C2 product_{ell|N, ell>2} (ell-1)/(ell-2)`,

which can grow with the small-prime support of `N`; in black-box `<<` form it cannot be compared with the sharp universal `2.46909...` dyadic witness.

Therefore the status of a sufficiently sharp **counterexample-specific** one-sided constant is still open. Route014-style support information could in principle change the budget in special `N` regimes.

The proved conclusion is narrower but decisive:

> The canonical low-complement remainder cannot be disposed of as a uniformly negligible physical error term.

---

## 8. Consequence for Route053

Route053's reciprocal involution remains valuable. It genuinely removes the derivative logarithm from the mutual-high pair before Cauchy. But G80 shows exactly where that logarithm went:

- mutual-high `P2 x P1` pair: `log(p3/(p1p2))`, bounded on self-reciprocal factor boxes;
- low complementary moduli `1,p1,p2`: `-log p3`, sign-definite and genuinely main-scale on average.

In the explicit PNT family of Section 5, `p3/(p1p2)` stays between `1.039` and `1.096`, so the mutual coefficient is uniformly bounded while the low coefficient grows like `(1/2)log N`. The paired part is one logarithm smaller on average than the low remainder.

Thus the reciprocal pairing is a **transport** of the derivative, not a hidden deletion. A successful continuation must preserve a cancellation that crosses this low remainder with other physical sectors, or exploit a property special to hypothetical counterexamples.

Trying to prove the isolated low remainder `o(N/log^2 N)` is now a dead end.

---

## 9. Primary-source disposition

The theorem interfaces checked in this child are consistent with the obstruction rather than closing it.

- **Assing–Blomer–Li, Uniform Titchmarsh divisor problems.** Theorem `thm-a` gives a uniform dual shifted prime/divisor asymptotic with a nonzero main term; Theorem `PrimeAp` gives strong residue-uniform prime AP distribution. Neither says an ordered prime-factor subcell has zero main density.
- **Maynard, Primes in arithmetic progressions to large moduli III.** Lemma `lmm:DoubleDivisor` gives the exact two-divisor AP estimate used in Route042-type arguments, but does not supply simultaneous-prime cancellation for `p3` and `N-Ap3`.
- **Fouvry–Radziwill.** Their `Omega=k` corollary gives strong centered AP distribution for `k>=2`; it explicitly does not solve the analogous prime distribution problem and leaves the natural almost-prime main term intact.
- **Iwaniec, The large sieve with prime moduli.** Theorems 2/4 give true-order quadratic estimates under rough-support / crop conditions. They are discrepancy bounds and do not remove the physical main density proved here by averaging.

No conjectural distribution theorem was used in the PNT average obstruction.

---

## 10. Parent-facing classification

| Claim | G80 verdict |
|---|---|
| Low complementary moduli are exactly `k=1,p1,p2` | **verified** |
| Their exact combined Route006 coefficient is `-log p3` | **proved** |
| Moving endpoint suppresses these terms in the critical root geometry | **refuted** |
| Recombined low remainder retains a useful Möbius sign | **refuted** |
| Fixing `p1,p2` gives a dimension-two prime-pair sieve | **proved** |
| Exact coprime local factor is `2 C2 product_{ell|AN,ell>2}(ell-1)/(ell-2)` | **proved / standard sieve calculation** |
| Proper prime powers or `(A,N)>1` create the critical mass | **refuted; power-negligible** |
| Direct upper sieve gives `o(N/log^2 N)` | **refuted at scaling level; only critical-scale upper bound** |
| Uniform all-even-`N` `L_low=o(N/log^2 N)` | **false; rigorously refuted by PNT averaging** |
| There are infinitely many even `N` with `L_low <= -cN/log^2 N` | **proved** |
| Those `N` are Goldbach counterexamples | **not claimed / almost certainly not generally** |
| A counterexample-restricted little-o or sharp constant is impossible | **not proved** |
| Ordinary BV alone deletes the canonical low cell | **no** |
| Titchmarsh/divisor switching deletes its natural main density | **no** |
| Maynard DoubleDivisor supplies the missing logarithm here | **no** |
| Fouvry–Radziwill semiprime distribution deletes the shifted prime correlation | **no** |
| Prime-modulus true-order LS alone deletes the physical main term | **no** |
| A larger signed/counterexample-coupled reorganization could still work | **open** |
| Goldbach conjecture | **open** |

## Bottom line

**G80 closes the proposed “low moduli are individually easy, therefore the Route053 remainder is little-o” escape hatch.** The low terms are easy only as arithmetic-progressions/discrepancies if one forgets their physical main density. Legally recombined, they equal the negative shifted prime correlation with coefficient `-log p3`. Standard two-form sieve puts it exactly at `N/log^2 N`, and a simple PNT average proves that this scale is genuinely attained for infinitely many even targets.

Therefore the derivative transported by Route053 cannot be erased by treating `k=1,p1,p2` as an isolated negligible error. The next viable parent step must be cross-sector or counterexample-specific, not another black-box low-modulus BV/dispersion deletion.
