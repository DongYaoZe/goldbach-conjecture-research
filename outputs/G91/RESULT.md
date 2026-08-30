# G91 RESULT — Route056 physical sector excision survives; centered transport needs explicit mean discipline

Date: 2026-08-29
Durable child: `goldbach-g91-260829`
Logical session: `s_0fa7feb4a8947591dc6f281d`

**Status: the exact Route056 composite-sector excision lemma survives hostile audit and may be promoted as a proved algebraic lemma. The canonical `Omega=3` signs also survive. A centered-sector zero is false, but Route056 can still be used after mean evaluation if the original whole mean is kept unchanged. The required analytic price bound `S_{1,B_3^{root}}=o(N/log N)` remains open. Goldbach remains open.**

No Lean/lake command was run. No push was performed. All G91-created artifacts are under `outputs/G91/`.

## 1. Exact theorem that survives

Let `m=N-n>1` and define

\[
W_{\rm low}(m):=-\sum_{\substack{d\mid m\\ d\le\alpha}}\mu(d)\log d,
\qquad
W_{\rm high}(m):=-\sum_{\substack{d\mid m\\ d>\alpha}}\mu(d)\log d.
\]

The low/high conditions partition all divisors exactly, so

\[
W_{\rm low}(m)+W_{\rm high}(m)
=-\sum_{d\mid m}\mu(d)\log d
=\Lambda(m).
\tag{1}
\]

Hence for every **squarefree composite** `m`,

\[
\boxed{W_{\rm low}(m)+W_{\rm high}(m)=0.}
\tag{2}
\]

If `B_N` is any selected set of squarefree composite complements, with arbitrary dependence on `N`, factor geometry and `alpha`, then the same reflected weight multiplies both pieces:

\[
S_i^B=\sum_{m\in B_N}\Lambda(N-m)W_i(m).
\]

Therefore

\[
\boxed{S_1^B+S_2^B=0.}
\tag{3}
\]

This is pointwise in `m` and uses no distribution theorem. I found no counterexample because (3) is an immediate exact consequence of (1).

Accordingly Route056's raw physical sector-excision principle is correct:

\[
\widetilde r(N)
=S_1^{\neg B}+S_2^{\neg B}+
\text{the same squarefree/prime-power bookkeeping error}.
\tag{4}
\]

## 2. Prime powers and primes: the exact exceptions

The squarefree-composite hypothesis must not be blurred.

For a prime `p`,

\[
W_{\rm low}(p)+W_{\rm high}(p)=\log p,
\]

so prime complements are precisely the sector that does **not** cancel.

For a proper prime power `m=p^a`, `a>=2`, the raw divisor identity is again

\[
W_{\rm low}(m)+W_{\rm high}(m)=\log p\ne0.
\]

What removes such reflected complements from `S1+S2` is instead the prefactor `mu^2(m)=0` in the squarefree replacement. They belong to the usual proper-prime-power bookkeeping when comparing back with the original Goldbach convolution.

The finite probe checks `m=49` and gets raw total `log 7`, while `mu^2(49)=0`.

Thus an extension of Route056 saying "every composite has raw zero" would be false. The stated squarefree-composite version is correct.

## 3. gcd and reflected weight

Neither `gcd(m,N)>1` nor a proper-prime-power value of `N-m` breaks the **raw** cancellation, because `Lambda(N-m)` is a common factor.

For example the probe takes

\[
N=24,\quad m=15,\quad N-m=9,
\]

so `(m,N)=3` and `Lambda(N-m)=log 3`; nevertheless the weighted low/high sum is exactly zero.

There is one procedural qualification. Route006 later discards `(k,N)>1` complementary moduli as a negligible prime-power/gcd error before defining its primitive centered scalar. Once that deletion has been made, the remaining primitive high part of a general `B` no longer equals `-S1^B` exactly. Therefore exact sector excision should be done **before** the nonprimitive `k` sector is removed, or the discarded error must be carried explicitly. If `(m,N)=1`, all complementary divisors are primitive and no issue arises.

## 4. Strict cutoff audit

The split

\[
d\le\alpha \quad\text{versus}\quad d>\alpha
\]

is exact. Equality belongs to the low side.

After writing `m=kd`,

\[
d>\alpha\iff k<m/\alpha,
\]

also strictly. This is exactly the repaired triangular Route006 condition; there is no hidden equality term.

The finite probe confirms that if a canonical divisor lands exactly at `alpha`, the **total** still cancels but the advertised canonical split changes. Thus the strict assumptions in Route056 are necessary, not cosmetic.

## 5. Canonical `Omega=3` formula is correct

For

\[
m=p_1p_2p_3,\qquad p_1<p_2<p_3,
\]

in the Route056 root geometry, the asymptotic scales imply `p1,p2<alpha`, while the sector explicitly assumes

\[
p_1p_2>\alpha,\qquad p_3>\alpha.
\]

Hence the low divisors are exactly `1,p1,p2`, and

\[
\boxed{W_{\rm low}(m)=\log(p_1p_2).}
\tag{5}
\]

The high divisors are

\[
p_1p_2,\ p_3,\ p_1p_3,\ p_2p_3,\ p_1p_2p_3.
\]

Their coefficients are

\[
-\log(p_1p_2),\quad +\log p_3,\quad
-\log(p_1p_3),\quad -\log(p_2p_3),\quad +\log(p_1p_2p_3),
\]

which sum to

\[
\boxed{W_{\rm high}(m)=-\log(p_1p_2).}
\tag{6}
\]

This reconciles exactly with G70/G80:

\[
\underbrace{\log\frac{p_3}{p_1p_2}}_{\text{mutual-high reciprocal pair}}
+
\underbrace{(-\log p_3)}_{\text{low-complement high terms}}
=-\log(p_1p_2).
\]

No sign error was found.

A concrete diagnostic `m=3*5*17=255`, `alpha=10` gives

`W_low=log 15=2.708050201102`,

`W_high=-log 15=-2.708050201102`.

At the equality boundaries `alpha=17` or `alpha=15`, the canonical formula changes exactly as it should because the equal divisor belongs to the low side.

## 6. Important qualification: arbitrary `S1^B` is not always a positive price

The exact excision lemma applies to any squarefree composite `B`, but a general low-side partial divisor sum can have either sign.

The probe gives

\[
m=30,\quad \alpha=10:
\qquad
W_{\rm low}=-\log2,\quad W_{\rm high}=+\log2.
\]

So one should not call `S1^B` a nonnegative removal price for arbitrary `B` without a separate sign argument.

For the canonical `Omega=3` sector Route056 does have that sign argument: (5) is positive and `Lambda(N-m)>=0`. Thus its displayed

\[
S_{1,B_3^{root}}
=\sum_{m\in B_3^{root}}\Lambda(N-m)\log(p_1p_2)
\]

is nonnegative.

## 7. Centering: the physical zero does **not** become a pointwise centered zero

This is the most important hostile qualification.

Route006 ultimately writes the exact high physical sum schematically as

\[
P=M+\mathcal E,
\tag{7}
\]

where `M` is an unpartitioned `1/phi(k)` mean and `E` is the signed discrepancy.

For the physical `B` sector,

\[
P_B=S_2^B=-S_1^B.
\tag{8}
\]

But the mean has no pointwise complementary divisor: for fixed `k`, its `-1/phi(k)` contribution exists even when `k` does not divide the selected `m`. Therefore there is no identity

`M_B=0` or `E_B=0`.

The finite probe gives a direct counterexample. With

\[
N=266,\quad B=\{255\},\quad \alpha=10,\quad N-255=11,
\]

it finds

\[
S_1^B=+6.493620775724,\qquad
P_B=S_2^B=-6.493620775724,
\]

but a natural `B`-restricted Route006-style mean is

\[
M_B=+4.436499217672,
\]

and its discrepancy is

\[
E_B=P_B-M_B=-10.930119993396.
\]

Thus the physical sector cancellation is **not** a centered pointwise cancellation. This agrees with the G70/G74/Route053 warning.

## 8. Nevertheless, excision can be used after mean evaluation — in one precise way

The centering qualification does **not** kill Route056's intended use.

Keep the original whole mean `M` unchanged and delete only the physical sector `P_B`. Then

\[
P_{\neg B}-M
=(P-M)-P_B
=\mathcal E+S_1^B.
\tag{9}
\]

So if the canonical sector price satisfies the proposed estimate

\[
S_{1,B_3^{root}}=o(N/\log N),
\tag{10}
\]

then a Route008/010 counterexample deficit of size `-cN/log N` survives physical excision with the same leading constant. Dyadically, if `P_H`, `M_H` are the old blocks, set

\[
\mathcal E_H^{\neg B}:=P_H^{\neg B}-M_H.
\]

Their total is the old `E` plus the small scalar `S1^B`, so a negative block still exists by pigeonhole. Every physical block is now free of `B`.

What one may **not** do is silently define a new factor-restricted mean `M_{\neg B}` and assume the old Huang-Li/Route006 mean estimate still holds. The missing restricted mean can be large; the finite example above proves it is not algebraically forced to vanish.

Therefore:

> **Deleting before or after the mean decomposition is equivalent for the total only if the mean bookkeeping is explicit. The safe post-centering operation is to retain the original whole mean and remove `B` only from the physical part.**

This is exactly compatible with Route053's rule: handle the whole mean first, then reorganize the physical sum.

## 9. What G91 does and does not validate in Route056

### Validated

1. The exact pointwise squarefree-composite identity.
2. Excision of any selected squarefree composite physical sector from `S1+S2`.
3. Independence from the common reflected `Lambda(N-m)` weight.
4. Strict low/high cutoff bookkeeping.
5. Canonical `Omega=3` equations (5)–(6).
6. The claim that, **if** the canonical low-side price is `o(N/log N)`, removing that physical sector costs only `o(N/log N)` in the global Route008/010 deficit, provided the original whole mean is retained.

### Qualified / refuted overextensions

1. Prime complements do not cancel.
2. Proper prime powers do not have zero raw divisor sum; `mu^2` removes them instead.
3. Exact excision should precede the later `(k,N)>1` deletion unless its error is restored.
4. Arbitrary composite low-side prices are not sign-definite.
5. There is no pointwise centered-sector cancellation.
6. A newly re-centered `B`-free sequence does not inherit the old mean estimate for free.

### Still open

The crucial analytic estimate

\[
\boxed{S_{1,B_3^{root}}=o(N/\log N)}
\]

is not proved by the algebra and is not established in G91. Route056 therefore remains a **promising exact reduction plus open sieve estimate**, not a Goldbach proof.

## 10. Reproducibility

G91 created:

- `outputs/G91/TRACE.md` — chronological hostile audit;
- `outputs/G91/sector_excision_probe.py` — dependency-free finite diagnostics;
- `outputs/G91/sector_excision_probe.txt` — captured successful output;
- `outputs/G91/RESULT.md` — this result.

The probe exhaustively checks `2<=m<=400` across several cutoffs and all assertions pass. The exact proof, not the finite range, establishes the sector identity.

## Bottom line

**Route056's central physical algebra is correct.** A squarefree composite complement has exactly zero complete Möbius-log divisor weight, so any chosen such physical sector can be removed from the simultaneous low/high split without changing the weighted Goldbach sum. The canonical quarter-quarter-half `Omega=3` signs are also correct: the removed low weight is `+log(p1p2)` and the removed high weight is `-log(p1p2)`.

The only serious trap is centering. The zero is a physical divisor identity, not a zero of factor-restricted centered discrepancies. Route056 remains usable because one may keep Route006's original unpartitioned mean fixed and remove only the physical sector, shifting the global discrepancy by exactly `+S1^B`. Therefore the proposed `o(N/log N)` low-side price would indeed preserve the Route008/010 counterexample margin. But proving that price bound is the unresolved analytic task.
