# G54 RESULT — ordered Chen/Wu cancellation contains the missing log, but Route006 transport remains open

**Status: open / structural progress, not a proof of Goldbach.**

No Lean/lake compilation was run. No push was performed. This child wrote only under `outputs/G54/`.

## 1. Executive conclusion

The Route026/027 balanced-semiprime obstruction is real for a **generic quadratic character large sieve**: for

`d=pr ~ x^(1/2)`, `p,r~x^(1/4)`,

a true-family-size quadratic estimate gives an unweighted `x/log^2 x` scale, but Route006's coefficient `-mu(d)log d` spends one logarithm and leaves `x/log x`. Route027's diagonal point-mass test prevents a generic third large-sieve logarithm.

The Chen/Wu ordered-factor architecture does contain a different source of exactly that logarithm.

For Li's parameters

`a=1/11.49`, `b=1/6.18`, `g=1/2-3a=0.238903394...`,

the balanced quarter-size pair lies in Wu's `Upsilon7` / Li's `S11` cell. On squarefree support, `Upsilon7` is not an arbitrary semiprime divisor: its residual sieve forces the extracted pair to be the **two smallest prime factors** of the complement. Write the remaining cofactor as `k`.

Because `g>1/5`, this canonical cell has only two possibilities:

- `k=P1`, so the complement has `Omega=3`;
- `k=P2`, so the complement has `Omega=4`.

The exact Wu point weights in the balanced cell are:

| configuration | `U1` | `U2` | `U3` | `U7` | `U10,U11` | total Wu weight |
|---|---:|---:|---:|---:|---:|---:|
| quarter, quarter, half (`Omega=3`) | 1 | 1 | 2 | 1 | 0 | `3+1-2-2=0` |
| four quarter factors (`Omega=4`) | 1 | 1 | 4 | 1 | 0 | `3+1-4-2=-2` |

Thus the full Wu signed certificate **exactly annihilates the canonical residual-prime branch**. That is precisely the branch whose crude Route006 weighted dyadic size is only `O(x/log x)`: three explicit prime factors give `O(x/log^3 x)` tuples, while `log d` and `Lambda(N-dk)` can cost two logarithms. After cancellation, the first surviving fully balanced branch has four explicit prime factors, hence crude weighted size `O(x/log^2 x)`. At the bare support/scaling level, the higher-`Omega` architecture therefore supplies **exactly the missing logarithm**.

However, this is **not yet a Route006 estimate**. Wu's certificate and Route006's centered `-mu(d)log d` discrepancy are different linear functionals. Li estimates `S11` separately after switching, which loses the exact `U1/U2/U3/U7` zero. No identity or published estimate located here transports that cancellation into the Route006 fixed-target discrepancy before Cauchy/absolute values. The remaining target is an ordered, pre-Cauchy signed regrouping/transport theorem.

So the answer to G54 is:

> **Yes structurally; no analytically with the currently cited theorems.** The higher-`Omega` signed cells contain the missing one-log mechanism, but the published Wu/Li switching argument does not by itself prove the missing-log Route006 bound.

## 2. Primary-source reconstruction

### 2.1 Wu 2008

Primary source: J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), 367–387; arXiv:0709.3764, `https://arxiv.org/pdf/0709.3764`.

Wu Lemma 2.2 states, for `kappa2>kappa1>1/18`, `3kappa1+kappa2<1/2`, `3kappa1-kappa2<1/6`,

`4D_{1,2} >= 3U1+U2-U3-U4+U5+U6-2U7-U8-U9-U10-U11 + O(N^(1-kappa1))`.

The critical term is

`U7 = sum S(A_{p1p2};P(Np1),p2)`

with

`N^(1/2-3kappa1) <= p1<p2<(N/p1)^(1/2)`.

The explicit four-factor cells are

- `U10`: `N^kappa1 <= p1<p2<p3<p4<N^kappa2`;
- `U11`: `N^kappa1 <= p1<p2<p3<N^kappa2 <= p4 < N^(1/2-2kappa1)/p3`.

The proof provenance is decisive. The coefficient `-2U7` is already present in Wu equation (2.3). The terms `-U10-U11` appear only later when a residual `Delta2` in equation (2.6) is bounded below by differences of sieve thresholds. Therefore `U10/U11` are **not** an exact Buchstab expansion of `U7` and are not its pointwise compensator.

### 2.2 Li 2026

Primary source: Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39–61; author PDF `https://runbolicarey.com/assets/downloads/On_Chen_s_theorem__Goldbach_s_conjecture_and_almost_prime_twins_II.pdf`.

Li takes

`kappa1=1/11.49`, `kappa2=1/6.18`

in Wu Lemma 2.2. His `S11` is exactly the `U7` range. Equation (26) switches

`S11 = S(A';P(N),N^(1/2))`,

where

`A'={N-p1p2m : g<=log_N p1<log_N p2, p2<(N/p1)^(1/2), p'|m => p'>p2 or p'=p1}`.

Li explicitly notes that every such `m` is a prime or `P2`, since `g>1/5`.

Equation (27) then Buchstab-expands the **switched variable** from `N^(1/500)` to `N^(25/128)` with signs

`+,-,+,-`.

The new primes `p1',p2',p3'` factor `a'=N-p1p2m`; they do **not** factor the original modulus `p1p2` or residual `m`. Li finally obtains `S11 <= 1.30656 C(N)N/log^2 N`.

This switching is a valid analytic upper-bound device, but it is not a pointwise same-modulus higher-`Omega` cancellation.

## 3. Correct ordered-factor semantics

G39 correctly rejected the naive interpretation that a final term `S(A_d;P,z)` re-sieves the already extracted factors. The sieve applies to the **residual cofactor**.

On Route006 squarefree support `mu^2(dk)=1`, write a complement as

`m=q1 q2 ...`, `q1<q2<...`.

For `U7`, the condition `S(A_{p1p2};P(Np1),p2)` forces, away from primes dividing `N`,

`p1=q1`, `p2=q2`.

Any unextracted prime below `p2` would violate the residual sieve. Thus `U7` has multiplicity one for a fixed squarefree complement in its range.

This immediately shows why a generic semiprime-modulus family is larger than the ordered cell. For a balanced four-prime complement `q1<q2<q3<q4`, Route006 sees all six semiprime divisors `qiqj`; `U7` sees only the canonical pair `q1q2`. The other five have a smaller unextracted residual prime and belong to other Buchstab descendants after correct ordering.

## 4. Exact balanced weights

Let `g=1/2-3/11.49`. Since

`g=0.238903... < 1/4 < 1/3`

with fixed margins, quarter-size primes are inside the stable `U7/U3` geometry.

### 4.1 Residual prime: `Omega=3`

Take ordered factors

`q1,q2 ~ N^(1/4)`, `q3 ~ N^(1/2)`.

Then:

- `U1=U2=1`;
- `U3=2`, from `q1,q2`;
- `U4=U5=U6=0`;
- `U7=1`, from the unique ordered pair `(q1,q2)`;
- `U8=U9=U10=U11=0`.

Hence

`w_3 = 3+1-2-2 = 0`.

This is exact combinatorics, not a numerical-constant heuristic.

### 4.2 Residual `P2`: logarithmic balanced `Omega=4` endpoint

For Route006 one must be careful: if `q1<q2<q3<q4` and `q1q2` is a high divisor above

`alpha=sqrt(N)/(log N)^L`,

then the four-prime overlap is a logarithmic endpoint, not a fixed power-asymmetric box. Necessarily

`qi=N^(1/4+o(1))`.

Throughout that logarithmic shell the Wu indicators are stable:

- `U1=U2=1`;
- `U3=4`;
- `U7=1`;
- all other displayed terms vanish, in particular `U10=U11=0` because `1/4>b=1/6.18`.

Therefore

`w_4 = 3+1-4-2 = -2`.

The negative sign is important: higher-`Omega` cells are not nonnegative witnesses. Their role is cancellation/pruning inside a signed certificate.

## 5. The missing-log calculation

Work in fixed multiplicative dyadic windows at the balanced endpoint.

### `Omega=3`

The number of triples

`p,r~x^(1/4)`, `s~x^(1/2)`

is `O(x/log^3 x)`. In Route006 the physical weight contains `log(pr)` and `Lambda(N-prs)`, each at most `O(log x)`. Therefore a purely unsigned estimate gives only

`O(x/log x)`.

This is exactly the Route026 one-log deficit.

### `Omega=4`

After the exact Wu cancellation of the preceding branch, the first balanced canonical residual-composite cell has four prime factors. Fixed dyadic prime counting gives

`O(x/log^4 x)`

quadruples. The same two logarithmic weights give

`O(x/log^2 x)`.

Thus one extra explicit prime factor is exactly one extra global logarithm after the two weights. This is the logarithm a generic semiprime quadratic large sieve cannot obtain from its family-size constant.

This is a **support/scaling theorem**, not a centered discrepancy theorem. Extra divisor-bounded localization losses, boundary summation, and the one-sided constant required by the parent margin still have to be controlled.

## 6. Why same-`m` Möbius cancellation alone is insufficient

For a squarefree

`m=p1...p_R`

in a fully balanced cell where every singleton divisor is below `alpha` and every divisor of at least two primes is above `alpha`, Route006's exact high-divisor coefficient is

`H(m)=sum_{d|m,d>alpha} mu(d) log(1/d)`.

The divisors with exactly `ell` prime factors contribute

`(-1)^(ell+1) C(R-1,ell-1) log m`.

Hence

`H(m)=-log m`.

Examples:

- `R=3`: pair layer `-2log m`, triple layer `+log m`, total `-log m`;
- `R=4`: pair `-3log m`, triple `+3log m`, four-factor `-log m`, total `-log m`.

So higher divisor layers cancel multiplicities but **do not erase the derivative logarithm**. The useful missing-log mechanism is the ordered Wu cancellation of the `Omega=3` branch before absolute values, not a free divisor-lattice identity.

For the *critical* three-prime geometry `m=q1q2q3` with `q1,q2~x^(1/4)` and `q3~x^(1/2)`, the singleton `q3` itself is also above `alpha`. Assuming the transition pair `q1q2>alpha`, the high divisors are `q3`, all three pairs, and `m`, and their exact total coefficient is

`+log q3 - 2log m + log m = -log(q1q2)`.

Thus even after summing **all** same-`m` high divisors in the critical `Omega=3` configuration, the logarithm attached to the quarter-size semiprime pair survives exactly; there is no hidden Möbius cancellation of the Route026 derivative cost.
## 7. Sharp mismatch certificate

The following tempting identifications are false:

1. `U10/U11` cancel the balanced `U7` cell — **false**. Their prime ranges are disjoint from quarter-size factors, and their origin in Wu's proof is a different residual inequality.
2. Li's switched primes `p_i'` are extra factors of `d` or `m` — **false**. They factor the switched variable `N-p1p2m`.
3. A generic quadratic semiprime large sieve can be sharpened by one more log — **false in that architecture** by Route027's family-size diagonal lower bound.
4. The full Route006 divisor tail cancels `log d` — **false**; it leaves `-log m`.

What would be enough is an estimate after the exact residual-`P1` cancellation has been retained **before Cauchy/absolute values**. Schematically the surviving balanced cell is

`E_bal,4(N) = sum_{p<r~x^(1/4)} log(pr) sum_{k=st, P^-(k)>r, k~x^(1/2)} Delta_N(prst)`,

where `Delta_N` denotes the exact centered prime-reflection discrepancy and all Route006 squarefree, coprimality, dyadic, and Heath--Brown factors are retained.

The required universal scale is

`E_bal,4(N)=o(x/log^2 x)`

or a sufficiently small explicit one-sided constant at `x/log^2 x` to beat the parent support margin.

The bare four-prime support already sits at `O(x/log^2 x)` after the two log weights. The unresolved theorem is the uniform signed/centered transport with sufficient margin.

## 8. Noncanonical and unbalanced cells

This child does **not** prove that every semiprime divisor `d=pr` is harmless.

If `P^-(k)<=r`, then `pr` is not the two-smallest-factor cell. Correct Buchstab ordering extracts the smaller residual factor and moves the term into neighboring higher-factor geometries. If that factor is power-sized, an extra prime-density logarithm may be visible; if it is very small, the appropriate mechanism is Type-I/structured-modulus treatment rather than the balanced count above.

A complete Goldbach argument must control all of these regions and preserve any useful signs. Route028 already warned that unbalanced higher-`Omega` layers were not removed by its scaling lemma.

## 9. Relation to Li's `1.9728`

No inference here uses the numerical closeness of `1.9728` to `2`. That constant is a lower bound for a `P2` count and does not quantify a “0.0272 parity gap.” G39/Route009 already show that the Wu/Li certificate is signed and can give semiprimes the same point weight as primes in other regions.

The G54 mechanism is instead an exact local coefficient identity in the balanced ordered factorization.

## 10. Classification and parent-facing decision

- Wu/Li residual-cofactor semantics and ordered `U7` multiplicity: **proved from primary-source definitions**.
- `U10/U11` provenance and disjointness from balanced quarter factors: **proved from Wu Lemma 2.2 and its proof**.
- balanced canonical `Omega=3` coefficient `0`: **proved combinatorially**.
- logarithmic balanced canonical `Omega=4` coefficient `-2`: **proved combinatorially**.
- crude weighted scales `Omega=3 -> O(x/log x)`, `Omega=4 -> O(x/log^2 x)` in fixed balanced dyadic support: **proved scaling/counting statement**.
- same-`m` high-divisor tail equals `-log m`: **proved exact identity in the stated balanced cutoff geometry**.
- published Wu/Li switching already proves the Route006 centered missing-log estimate: **false / not found**.
- a new ordered pre-Cauchy transport estimate could recover the missing log: **concrete open target**.
- strong Goldbach conjecture: **open**.

### Bottom line

The generic semiprime large-sieve barrier is **not the end of the route**. Wu's ordered signed architecture exhibits a real loophole: it kills the only canonical balanced three-prime branch that naturally remains at `x/log x`, leaving a four-prime branch at the desired `x/log^2 x` scale. But converting this local exact cancellation into Route006's centered fixed-target discrepancy is a new analytic problem; neither Wu 2008 nor Li 2026 supplies that transport theorem.

