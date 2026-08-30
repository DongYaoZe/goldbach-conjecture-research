# G54 TRACE — Chen/Wu ordered-factor map vs Route028 missing-log semiprime layer

Status: completed. No Lean/lake. No push. Only `outputs/G54/` was written.

Durable LWS logical session: `s_172e1e625b886c72257271e6`, active run `r_f0c371fb9c44dba12585d8fc`, bound to child `goldbach-g54-260829`.

## 1. Inputs and source normalization

Read project protocol, `tasks/G54.md`, `outputs/G39/TRACE.md`, `outputs/G05/RESULT.md`, Routes006/019/025/026/027/028 and Route009; Route023 was also read to avoid overclaiming against known cross-layer cancellation.

Primary sources inspected:

- J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, arXiv:0709.3764 / Acta Arith. 131 (2008), especially Lemma 2.2 and equations (2.3)–(2.6).
- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), especially Lemma 3.1 and equations (26)–(29).

Wu parameters specialized by Li:

`a=kappa1=1/11.49=0.0870322019...`,
`b=kappa2=1/6.18=0.1618122977...`,
`g=1/2-3a=0.2389033943...`.

The balanced quarter exponent lies strictly inside Wu's `Upsilon7` range: `1/4-g=0.0110966057...`; also `1/4<1/3` and `1/4+2(1/4)=3/4<1`.

## 2. Exact Wu certificate and where the four-factor terms come from

Wu Lemma 2.2 gives

`4 D_{1,2}(N) >= 3U1+U2-U3-U4+U5+U6-2U7-U8-U9-U10-U11 + O(N^(1-a))`.

The exact proof matters. The `-2U7` term is already present in equation (2.3), coming from Chen's first weighted inequality at `(kappa,sigma)=(b,g)`. It survives unchanged through (2.4) and (2.6). The explicit four-extracted-factor terms `-U10-U11` do **not** arise by expanding or switching `U7`. They arise later when the residual triple-factor quantity `Delta2` in (2.6) is bounded below by differences of sieve thresholds and then by four-factor Buchstab cells. Thus `U10/U11` are not an exact compensator for `U7`.

Wu's ranges:

- `U7`: `N^g <= p1 < p2 < (N/p1)^(1/2)`, sieve residual by `P(N p1)` below `p2`; coefficient `-2`.
- `U10`: `N^a <= p1<p2<p3<p4<N^b`, sieve residual below `p2`; coefficient `-1`.
- `U11`: `N^a <= p1<p2<p3<N^b <= p4 < N^(1/2-2a)/p3`, sieve residual below `p2`; coefficient `-1`.

Hence the explicit `U10/U11` cells require at least the first three ordered extracted factors below `N^b`, far from the balanced quarter-factor geometry `N^(1/4+o(1))` because `b=0.1618...`.

## 3. Correct ordered-factor semantics on squarefree Route006 support

Route006 has `mu^2(dk)`, so in the critical sector the complement `m=dk` is squarefree and `(d,k)=1`. Write its ordered prime factors `q1<q2<...`.

For a Wu term `S(A_{p1 p2};P(N p1),p2)`, the extracted factors are not re-sieved; the sieve applies to the residual cofactor. On squarefree support, if `(m,N)=1`, `U7` therefore forces `p1=q1`, `p2=q2`: any unextracted prime below `p2` would violate the residual sieve. Thus the `U7` multiplicity for a fixed squarefree complement is **one**, when `q1>=N^g` and `q2<(N/q1)^(1/2)`.

For `U3`, if all prime factors exceed `N^a`, the point multiplicity is the number of prime factors lying in `[N^a,N^(1/3))`, because after extracting any such factor the residual remains `N^a`-rough.

For `U10`, once `p1=q1,p2=q2`, later `p3,p4` need not be consecutive ordered factors because the residual sieve threshold is only `p2`. If `h=#{i>=3:q_i<N^b}`, the raw `U10` multiplicity is `C(h,2)` (subject to the displayed ranges). `U11` similarly chooses one later factor below `N^b` and one qualifying factor above `N^b` under its cap; it can have multiplicity >1. This matters: the final Wu terms are signed sieve counts, not pointwise 0/1 witnesses.

## 4. Critical Route028 semiprime modulus -> Wu `U7/S11`

Take Route028's balanced squarefree high divisor

`d=pr ~ x^(1/2)`, `p<r`, `p,r~x^(1/4)`.

Write the complementary factor as `k=(N-n)/d`. In the ordered subcell where `p,r` are the two smallest prime factors of `dk`, equivalently `P^-(k)>r` on squarefree support, the exponent conditions place `(p,r)` inside Wu `U7` with fixed margin. Li's partition calls this term `S11` and gives it coefficient `-2`.

Because `r>N^g>N^(1/5)`, Li notes that every such residual `k` is a prime or a `P2`. Thus the critical semiprime-*modulus* layer naturally splits into:

- residual prime `k=q3`: total complement has `Omega=3`;
- residual semiprime `k=q3 q4`: total complement has `Omega=4`.

These are higher-Omega complement configurations even though the extracted modulus `d=pr` itself has `Omega(d)=2`.

## 5. Exact point coefficients in the balanced higher-Omega cells

### 5a. `Omega=3`: `q1,q2~N^(1/4)`, `q3~N^(1/2)`

For a squarefree complement with `q1<q2<N^(1/3)<q3` and `q1,q2> N^g`:

- `U1=1`, `U2=1`;
- `U3=2` (the two quarter-size factors);
- `U4=U5=U6=0`;
- `U7=1` (the canonical ordered pair `q1,q2`);
- `U8=U9=0` because any attempted extraction involving `q3` leaves the other quarter-factor below the sieve threshold;
- `U10=U11=0` since the quarter factors exceed `N^b`.

Therefore the exact Wu coefficient is

`3+1-2-2 = 0`.

So the leading residual-prime branch of the balanced semiprime-modulus cell is **combinatorially annihilated in the full Wu certificate**. This cancellation is across `U1/U2/U3/U7`, not from `U10/U11`.

### 5b. `Omega=4`: `q1,q2,q3,q4~N^(1/4)`

All four factors lie in `[N^g,N^(1/3))`. Then

- `U1=U2=1`;
- `U3=4`;
- `U7=1` (again only the two smallest factors);
- all of `U4,U5,U6,U8,U9,U10,U11` vanish in this balanced cell.

Hence the exact Wu coefficient is

`3+1-4-2 = -2`.

Thus after the `Omega=3` branch cancels, a balanced `Omega=4` residual-`P2` branch survives with negative coefficient. Importantly, it is **not** one of Wu's explicit `U10/U11` cells; it remains inside the `U7/S11` geometry and is offset partly by the multiplicity-four `U3` term.

This is already a sharp geometric mismatch with any story saying “the four-prime `U10/U11` terms cancel the balanced `U7` semiprime layer.” They do not even meet that exponent box.

## 6. Li's switching map for `S11`: which variable acquires the extra factors

Li equation (26) rewrites

`S11 = S(A';P(N),N^(1/2))`,

where

`A'={N-p1 p2 m : N^g <= p1<p2<(N/p1)^(1/2), every prime p'|m has p'>p2 or p'=p1}`.

On our squarefree support the exceptional `p'=p1` does not occur, so `m` is `p2`-rough and is `P1` or `P2`.

This is a genuine switching: the original sieve on the residual cofactor is replaced by a sieve for the **switched variable** `a'=N-p1p2m` (the original Goldbach prime candidate). Li then Buchstab-expands from `N^(1/500)` up to `N^(25/128)`:

`S(A';z1) = S(A';z0) - sum_{p1'} S(A'_{p1'};z0) + sum_{p2'<p1'} S(A'_{p1'p2'};z0) - sum_{p3'<p2'<p1'} S(A'_{p1'p2'p3'};p3')`,

with `z0=N^(1/500)`, `z1=N^(25/128)`.

The signs are `+,-,+,-`. The primes `p_i'` factor the **switched variable `a'`**, not the original complement `p1 p2 m` and not the Route006 modulus `d=p1p2`. Consequently these alternating switched cells are analytically useful for upper-bounding `S11`, but they are not pointwise higher-`Omega(d)` compensators. Li obtains `S11 <= 1.30656 C(N)N/(log N)^2` using the switched distribution theorem, linear sieve, and this Buchstab expansion.

## 7. Exact Route006 high-divisor cancellation test

For a squarefree complement `m=p1...p_R`, suppose the Route006 cutoff `alpha=sqrt(x)/(log x)^L` lies above every singleton prime factor and below every pair product. This holds with fixed power margin for a fully balanced four-prime complement `p_i~x^(1/4)`.

Then the full high-divisor tail over this *fixed m* is

`H(m)=sum_{d|m,d>alpha} mu(d) log(1/d)`.

All subsets of size at least 2 occur. The layer of divisors with exactly `ell` prime factors contributes

`(-1)^(ell+1) C(R-1,ell-1) log m`.

Hence

`H(m)=sum_{ell=2}^R (-1)^(ell+1) C(R-1,ell-1) log m = -log m`.

Numerically checked coefficients:

- `R=3`: pair layer `-2 log m`, triple layer `+log m`, total `-log m`;
- `R=4`: pair layer `-3 log m`, triple layer `+3 log m`, four-factor layer `-log m`, total `-log m`.

Thus **higher divisor layers do cancel the large combinatorial multiplicity of the semiprime-divisor layer, but they do not remove the logarithmic derivative itself**. Exact divisor-lattice regrouping transfers the surviving `log m` to the top layer. Any claimed “free missing logarithm” from same-`m` Mobius cancellation is therefore false.

This does not rule out analytic savings after the transfer (the top layer may be easier), nor cross-H/cross-j cancellation; Route023 already shows such cancellation can be real. It only identifies what exact combinatorics does and does not buy.

## 8. Current decision checkpoint

Two different phenomena must not be conflated:

1. **Wu-certificate cancellation:** in the balanced ordered `U7` cell, the residual-prime (`Omega=3`) branch has exact net Wu weight zero, while the residual-`P2` (`Omega=4`) branch survives with weight `-2`. This can supply an *extra prime-density logarithm structurally* if one can transport the cancellation to the Route006 analytic object.
2. **Route006 divisor-tail cancellation:** summing the actual `-mu(d)log d` coefficients over higher divisor layers cancels multiplicities but leaves a `-log m` tail. It does **not** itself supply the missing logarithm.

The unresolved bridge is therefore not a generic semiprime large sieve. It is an exact/analytic transport problem: can the ordered-factor cancellation which kills the `P1` residual branch be implemented for the Route006 centered, `log d`-weighted fixed-target discrepancy without reconstituting the original prime problem or losing the sign?

Further adversarial work will isolate the precise surviving balanced `P2` cell and required log-scale estimate.

## 9. Adversarial correction: the `Omega=4` critical cell is a logarithmic endpoint, not a fixed-power open box

The representative exponent vector `(0.247,0.249,0.251,0.253)` used above is valid for checking the Wu point coefficient, but it is **not** itself a Route006 high-divisor witness for asymptotically large `x`: its smallest pair has exponent `0.496`, whereas `alpha=x^(1/2)/(log x)^L` has exponent `1/2-o(1)`, so that pair eventually lies below `alpha`.

For an ordered four-prime complement `q1<q2<q3<q4` with product `<=x`, one has `q1q2<=x^(1/2)`; a fixed power gap below `x^(1/2)` cannot cross `alpha`. Therefore the overlap of

- the canonical Wu pair `d=q1q2`, and
- the Route006 high-divisor transition `d>alpha`

is necessarily a **logarithmic endpoint layer**:

`q_i=x^(1/4+o(1))` and `q1q2` is between `x^(1/2)/(log x)^L` and a constant multiple of `x^(1/2)`.

This does not change the Wu coefficient calculation. Since `1/4-g` is a fixed positive margin and `1/3-1/4` is fixed, throughout this logarithmic shell all four primes remain in `[N^g,N^(1/3))`; hence `U1=U2=1`, `U3=4`, `U7=1`, the other terms vanish, and the net coefficient remains `-2`.

This endpoint correction is important: any claimed power-saving region for the surviving `Omega=4` cell would be false. The possible gain is logarithmic, exactly matching the Route026/027 problem.

## 10. Exact ordered partition of the critical semiprime divisor

Fix a Route006 squarefree semiprime divisor `d=pr`, `p<r`, with `p,r~x^(1/4)` and `d~x^(1/2)`. Write the residual cofactor as `k=(N-n)/(pr)`.

There is an exact first split by the least prime factor of `k`.

### 10a. Canonical ordered cell: `P^-(k)>r`

Then `p,r` are the two smallest prime factors of the full complement. This is precisely the residual-cofactor condition represented by Wu `U7` / Li `S11` on squarefree support.

Since `r>=N^g` and `g>1/5`, while `k<N/(pr)<=N^(1-2g+o(1))`, `k` cannot have three prime factors all exceeding `r`: `3g>1-2g` is equivalent to `5g>1`. Thus `k=P1` or `P2`, exactly as Li states.

### 10b. Noncanonical cells: `P^-(k)<=r`

Then the displayed semiprime divisor `pr` is **not** the first-two-prime Buchstab cell. Extract the least residual prime first. If it lies below `p`, the ordered start is `(P^-(k),p)`; if it lies between `p` and `r`, the ordered start is `(p,P^-(k))`. Repeating this factor extraction assigns the term to neighboring one-/two-/three-factor Buchstab cells. It must not be counted pointwise as another copy of `U7`.

For a fully balanced four-prime complement `q1<q2<q3<q4~x^(1/4)`, Route006's semiprime-divisor layer contains all six pair divisors, whereas `U7` contains only the canonical pair `q1q2`. The other five pair choices have a smaller unextracted residual factor and therefore belong to the noncanonical Buchstab descendants. This is a concrete multiplicity mismatch between a generic semiprime-modulus large sieve and the ordered Chen/Wu decomposition.

## 11. Where the missing logarithm actually sits

Inside a fixed multiplicative dyadic balanced box, the canonical ordered cell has two possibilities.

### 11a. Residual `P1`: the `Omega=3` branch is exactly the bad `x/log x` scale

Take `p,r~x^(1/4)` and a residual prime `s~x^(1/2)`. Before using the reflected-prime condition, the number of triples `(p,r,s)` in fixed dyadic windows is

`O(x/(log x)^3)`

by the prime number theorem/Chebyshev upper bounds. The Route006 physical coefficient contributes `log(pr)`, and `Lambda(N-prs)<=log x`, so a completely unsigned estimate is only

`O(x/log x)`.

This is exactly Route026's one-log-too-large scale.

But in the full Wu coefficient this same balanced ordered `Omega=3` branch has

`3U1+U2-U3-2U7 = 3+1-2-2 = 0`.

Thus the Chen/Wu signed combinatorics kills **precisely the branch whose naive Route006 size is `x/log x`**.

### 11b. Residual `P2`: the surviving `Omega=4` branch has the missing prime-density logarithm

After the preceding cancellation, the canonical residual-composite case has four prime factors in the logarithmic balanced endpoint. In fixed multiplicative dyadic windows, the number of ordered quadruples is

`O(x/(log x)^4)`.

Even with the two crude logarithmic weights `log(pr)` and `Lambda(N-prst)<=log x`, this gives

`O(x/(log x)^2)`.

The full Wu point coefficient is `-2`, a bounded constant, so coefficient multiplicity does not change the log scale.

Therefore, **at the scaling/combinatorial level, the higher-Omega structure supplies exactly the one logarithm missing from Route026**: cancellation deletes the three-prime residual branch, and the first surviving balanced branch has one additional explicit prime factor.

This conclusion is stronger than a constant heuristic but weaker than an analytic theorem: the PNT/Chebyshev factor count only applies after one has legitimately transported the Wu ordered cancellation into the Route006 block before absolute values/Cauchy.

## 12. Why the published Wu/Li argument does not yet transport this saving to Route006

Three losses prevent an immediate theorem.

1. **Different linear functional.** Route006 is the centered fixed-target high-divisor functional with coefficient `-mu(d)log d`; Wu Lemma 2.2 is a weighted lower-bound certificate for `4D_{1,2}`. There is no identity in either source equating the Route006 discrepancy to the Wu certificate.

2. **Termwise estimation destroys the key zero.** Li estimates `S11` (`U7`) from above after switching, while the positive base terms and the `U3` pieces are estimated separately. The exact `3+1-2-2=0` cancellation on the balanced `Omega=3` cell is therefore not retained as an analytic cancellation between errors. Multiplying Li's unweighted `S11 << N/log^2 N` by a Route006-sized `log d` would return the unwanted `N/log N` scale.

3. **The switched Buchstab factors are on the wrong object for a pointwise modulus cancellation.** In Li (27), `p1',p2',p3'` factor the switched variable `a'=N-p1p2m`. They do not factor `d=p1p2` or the residual `m`. Their alternating signs are essential to estimating `S11`, but they are not same-complement higher-`Omega(d)` terms that cancel `-mu(d)log d`.

The explicit Wu `U10/U11` terms do not repair this: their factor ranges require the first three/four extracted primes below `N^b`, while the balanced quarter factors are `N^(1/4+o(1))>N^b`.

## 13. Sharp mismatch certificate / required new estimate

The critical new object is the **ordered, centered, log-weighted residual-P2 cell**, after the residual-P1 branch has been canceled algebraically before taking absolute values. Schematically one needs a fixed-target estimate of the form

`E_bal,4(N) = sum_{p<r ~ x^(1/4)} log(pr) sum_{k=st, P^-(k)>r, st~x^(1/2)} [prime-reflection discrepancy at N-prst]`

with the exact Route006 dyadic cutoffs, squarefree/coprimality restrictions, local main term, and any Heath--Brown coefficients retained, satisfying the universal dyadic target

`E_bal,4(N) = o(x/(log x)^2)`

(or an explicit one-sided constant bound strong enough for the Route014 support margin).

At pure size level the four-prime support is already `O(x/log^2 x)` after the two logarithmic weights, so the **missing logarithm is present in the support**. What is not proved is the uniform centered/sign-sensitive estimate with sufficient `o`/constant margin, nor the exact regrouping that transfers the Wu zero to Route006 without recreating the original prime indicator.

For noncanonical cells `P^-(k)<=r`, a complete proof must also run the Buchstab extraction and dispatch the resulting unbalanced higher-Omega geometries by Type-I/structured-modulus estimates or retain their signed coupling. Route028 explicitly did not claim those regions were harmless.

## 14. Decision

- “A generic quadratic large sieve for balanced semiprime moduli can produce the third logarithm”: **refuted by Route027 and unchanged here**.
- “Wu's explicit four-factor terms `U10/U11` compensate the critical balanced `U7` semiprime layer”: **refuted by disjoint factor ranges and proof provenance**.
- “Li's switched `p_i'` cells are pointwise higher-`Omega(d)` compensation”: **refuted; they factor the switched variable**.
- “The full ordered Wu coefficient cancels the critical balanced residual-prime (`Omega=3`) branch”: **proved combinatorially**, coefficient exactly zero.
- “The first surviving balanced canonical branch is `Omega=4`, coefficient `-2`, and has one extra prime-density logarithm, reducing the crude weighted scale from `x/log x` to `x/log^2 x`”: **proved scaling statement for fixed balanced dyadic support**.
- “Existing Wu/Li estimates therefore prove the Route006 missing-log bound”: **false/open**. The required pre-estimation signed regrouping/centered estimate is not in the cited sources.

This answers G54's main question in the qualified sense: **yes, the higher-Omega signed architecture contains the missing logarithm structurally, but no, the published switching estimates do not currently deliver it to Route006.** The bottleneck has moved from a generic semiprime large sieve to an ordered pre-Cauchy cancellation/transport theorem.

## 15. Direct critical-`Omega=3` same-`m` check

The generic identity in §7 assumed every singleton divisor lies below `alpha`. That hypothesis does **not** hold for the critical three-prime geometry `q1,q2~x^(1/4)`, `q3~x^(1/2)`: the large singleton `q3` is itself above `alpha`.

Recomputing with the actual high-divisor set (assuming the transition pair `q1q2>alpha`):

- singleton `q3`: `+log q3`;
- all three pair divisors: `-2log m` in aggregate;
- triple `m`: `+log m`.

The total is

`-log m + log q3 = -log(q1q2)`.

So the same-complement Route006 divisor lattice leaves **exactly the logarithm of the critical semiprime pair**. This strengthens the mismatch certificate: the missing log cannot be attributed to an omitted high-divisor same-`m` cancellation in the `Omega=3` witness. It must come from the ordered Wu cross-cell cancellation (or another genuinely analytic/cross-decomposition mechanism).


## 16. Completion record

`RESULT.md` SHA-256:

`50EF49F0911B63C830DF4A956FE8A13B3A41BACB029033F3E674256F48FC6A42`

Final scoped check: `outputs/G54/` contains exactly `TRACE.md` and `RESULT.md`; both have zero trailing-whitespace lines. No Lean/lake and no push were run.
