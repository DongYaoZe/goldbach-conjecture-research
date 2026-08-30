# G81 RESULT — low-complement canonical Omega=3 remainder remains at the two-prime endpoint

Date: 2026-08-29  
Durable child: `goldbach-g81-260829`  
Logical session: `s_277991c2be41123613e3a693`

**Status: negative theorem-interface result / exact obstruction; G80 remains open; no Goldbach proof.**

No Lean/lake command was run. No push was performed. All G81 research files are under `outputs/G81/`.

## Executive verdict

The Route053 reciprocal pairing genuinely removes the full derivative logarithm from the *mutual-high* canonical `Omega=3` pair, but it transfers that logarithm into the low complementary moduli `1,p1,p2`. On a squarefree canonical complement

\[
m=p_1p_2p_3,
\qquad p_1<p_2<p_3,
\qquad p_1,p_2=N^{1/4+o(1)},\quad p_3=N^{1/2+o(1)},
\]

the three low-complement physical coefficients combine **exactly** to

\[
\boxed{-\log p_3}.
\]

Hence the remaining canonical low-`k` physical mass is, schematically,

\[
\boxed{
R_{\rm low}(N)
=-\!\sum_{\rm canonical}
\log p_3\,\Lambda(N-p_1p_2p_3),
}
\tag{1}
\]

with the exact Route006 product cutoff, root band, ordering, squarefreeness and coprimality restrictions retained. It is termwise nonpositive. There is no further same-`m` cancellation among `k=1,p_1,p_2` to exploit.

A standard two-linear-form Selberg/Brun upper sieve, after fixing `A=p_1p_2`, treats the two prime forms

\[
t,\qquad N-At.
\]

It gives the correct natural endpoint but **not an extra logarithm**. After restoring the two logarithmic weights `log p_3` and `Lambda(N-Ap_3)` and summing the two quarter-size prime variables, a fixed canonical factor box is bounded at the scale

\[
\boxed{O(N/\log^2N)}
\]

(up to the usual local factors and polylogarithmic shell losses). This is precisely the endpoint G80 needs to beat.

I checked the most relevant published interfaces: uniform Titchmarsh, BFI/Fouvry--Radziwill dispersion, Maynard large-modulus theorems II/III, Runbo Li's 2026 flexible-modulus theorem, Chen/Wu/Li switching, and the project's Route033 ABL/Bettin--Chandee implementation. None can be quoted to turn (1) into

\[
o(N/\log^2N),
\]

and none yields a correctly normalized uniform upper constant below the Route010 counterexample-block threshold

\[
2e^\gamma\log2=2.4690906498\ldots .
\]

The obstruction is sharp at the theorem-interface level:

- results allowing **flexible prime/semiprime modulus weights** generally assume a **fixed residue**;
- results allowing the **Goldbach-sized varying residue `a=N`** require a convenient small factor / three-factor modulus geometry absent from the rough balanced semiprime `p_1p_2`;
- ordinary uniform AP theorems count all quotients `(N-n)/(p_1p_2)`, whereas G80 requires that quotient itself be the prime `p_3`;
- restoring that primality condition returns exactly to the two-linear-form endpoint.

Thus G81 does **not** prove that the low-`k` remainder is large; a lower bound of order `N/log^2N` for this exact fixed-target cell would itself require parity-sensitive positive information not supplied by present sieve technology. The statement `R_low=o(N/log^2N)` is therefore not mathematically refuted. What is refuted is the hope that the checked off-the-shelf Titchmarsh/Chen/current dispersion inputs already prove it.

The canonical low-complement remainder remains an open analytic bottleneck.

---

## 1. Exact low-`k` algebra

Start with the Route006 physical coefficient for a squarefree factorization `m=kd`:

\[
-\mu(d)\log d,
\qquad d>\alpha,
\qquad \alpha=\frac{\sqrt N}{(\log N)^L}.
\]

For

\[
m=p_1p_2p_3,
\]

the canonical root geometry has the mutual-high pair

\[
d=p_1p_2,\quad k=p_3
\]

and its reciprocal. Route053 already proves that those two actual physical terms have total coefficient

\[
\log\frac{p_3}{p_1p_2},
\]

which is only `O_L(loglog N)` throughout the root band and `O(1)` in a self-reciprocal dyadic factor box.

The other high divisors correspond to low complementary moduli `1,p_1,p_2`. Their coefficients are:

| complementary modulus `k` | high divisor `d=m/k` | `mu(d)` | Route006 coefficient `-mu(d)log d` |
|---|---|---:|---:|
| `1` | `p1 p2 p3` | `-1` | `+log(p1p2p3)` |
| `p1` | `p2 p3` | `+1` | `-log(p2p3)` |
| `p2` | `p1 p3` | `+1` | `-log(p1p3)` |

Therefore

\[
\begin{aligned}
C_{\rm low}
&=\log(p_1p_2p_3)-\log(p_2p_3)-\log(p_1p_3)\\
&=\boxed{-\log p_3}.
\end{aligned}
\tag{2}
\]

This agrees with Route053's reconciliation of the full fixed-`m` high-divisor coefficient:

\[
\log\frac{p_3}{p_1p_2}-\log p_3
=-\log(p_1p_2).
\]

Equation (2) has an important consequence: after legal reciprocal pairing, the low-`k` canonical branch is no longer a signed combination whose three pieces should be estimated independently. It is one **sign-definite negative physical mass**. Any proof of smallness must show that the underlying prime representation count is small, or couple this cell to some *other* physical cell before absolute values. There is no hidden cancellation left among `1,p_1,p_2` themselves.

---

## 2. The direct upper-sieve calculation lands exactly at `N/log^2 N`

Fix a multiplicative box for `p_1,p_2,p_3` inside the canonical polylogarithmic root shell, and put

\[
A=p_1p_2,
\qquad t=p_3.
\]

Ignoring only conditions whose removal enlarges a nonnegative upper bound, the proper-prime part asks that

\[
t\in J,\qquad t\ \text{prime},\qquad N-At\ \text{prime},
\]

where `J` has length `P_3=N^{1/2+o(1)}`.

For `(A,N)=1`, the standard dimension-two upper sieve for the primitive linear forms

\[
t,\qquad N-At
\]

gives

\[
\#\{t\in J:t,N-At\in\mathbb P\}
\ll
\frac{P_3}{(\log P_3)^2}
\prod_{\substack{\ell\mid AN\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\tag{3}
\]

This is the same local sieve mechanism used successfully for the canonical `Omega=4` sector in Route035. Here, however, there are only two remaining quarter-size prime sums rather than three.

The two weights in (1) satisfy

\[
\log p_3\asymp\log N,
\qquad
\Lambda(N-Ap_3)\le \log N.
\]

Thus the two sieve logarithms in (3) are spent by the two arithmetic logarithmic weights. Summing

\[
p_1\asymp P_1,\quad p_2\asymp P_2,
\quad P_1P_2P_3\asymp N,
\]

with

\[
\#\{p_i\asymp P_i\}\ll P_i/\log N
\]

leaves

\[
|R_{\rm low,box}|
\ll
\frac{N}{(\log N)^2}
\times(\text{local factor}).
\tag{4}
\]

There is no spare prime-density logarithm. This is the exact contrast with Route035's `Omega=4` sector: the fourth explicit prime supplied the extra `1/log N` which made that branch `o(N/log^2N)` even after the derivative weight was restored.

Proper reflected prime powers are still power-negligible, but the `Omega=3` proof needs a small adaptation of Route035 rather than the literal `ell<A` shortcut used there.  If

\[
N-Ap_3=\ell^e,\qquad e\ge2,
\]

then `ell<=sqrt N` and, on `(A,N)=1`,

\[
\ell^e\equiv N\pmod A.
\]

For squarefree `A=p_1p_2`, the number of roots modulo `A` is at most `e^2`.  Since `A>=sqrt(N)/(log N)^{O_L(1)}`, the interval `ell<=sqrt N` contains only `(log N)^{O_L(1)}` complete residue periods.  Summing `2<=e<=log_2N` therefore leaves only `polylog(N)` possible reflected prime powers per fixed pair `(p_1,p_2)`.  After the two quarter-prime sums and both logarithmic weights this is `N^(1/2+o(1))`, hence negligible compared with `N/log^2N`.  The sector `(A,N)>1` degenerates similarly: a quarter-size prime shared with `N` must also divide the nonzero prime power `Lambda`-argument, leaving only `N^{o(1)}` exponent/factor possibilities (indeed only `O(1)` relevant exponents and a divisor-counting number of factor pairs).

Thus proper prime powers do not create the endpoint; the proper-prime sector is the true obstruction.

The `N`-dependent local product in (3) has only a crude universal bound of order `loglog N`, and the complete root shell has only polylogarithmically many factor boxes. Therefore the direct sieve is not even a clean route to a universal numerical constant below the parent threshold without much sharper normalized local analysis.

---

## 3. Uniform Titchmarsh theorems do not impose the prime quotient

### 3.1 Assing--Blomer--Li

I checked the primary TeX of

E. Assing, V. Blomer, J. Li, **Uniform Titchmarsh divisor problems**, *Advances in Mathematics* 393 (2021), arXiv:2005.13915.

Their Theorem `thm-a` gives, uniformly in a long additive shift `f`, an asymptotic of the shape

\[
\sum_{Y<n\le X}\Lambda(n)\tau(\sigma n+f)
=\text{explicit main term}+O_A(X(\log X)^{-A}).
\]

This is powerful enough to handle a Goldbach-sized shift. But `tau` counts **all divisors** of the shifted prime; it does not require a selected complementary quotient to be prime. Replacing the condition

\[
(N-n)/(p_1p_2)=p_3\in\mathbb P
\]

by a divisor weight enlarges the problem by far too much and loses the exact canonical factor cell.

Their Theorem `PrimeAp` is also notable: it permits a numerator `a_1` as large as `x^(1+delta)`, so the large residue itself is not an obstruction. But its displayed conclusion is an unweighted signed sum over all `q<=Q`, not an arbitrary `lambda_q` estimate isolating the rough balanced semiprimes `q=p_1p_2`. Restricting a signed total discrepancy to such a subset is not legitimate.

Even a hypothetical perfect AP theorem for those moduli would still count every quotient `(N-n)/q`. The primality of that quotient is an additional sieve condition, and applying it returns to (3)--(4).

**Verdict:** uniform Titchmarsh solves the large-shift/divisor-average problem, not the prime-quotient problem in (1).

---

## 4. Flexible modulus weights versus a varying Goldbach residue

There is a clean complementary mismatch in the strongest large-modulus results checked.

### 4.1 Maynard II: strong well-factorable weights, fixed residue

J. Maynard, **Primes in arithmetic progressions to large moduli II: Well-factorable estimates**, Theorem 1.1, gives an arbitrary-log saving for triply well-factorable weights up to level `x^(3/5-eps)`.

However the paper explicitly states that the residue `a` is viewed as a **fixed positive integer throughout**, and implied constants may depend on `a`.

G80 has `a=N`, varying with the asymptotic parameter and of size comparable to `x`. Therefore this theorem cannot simply be invoked with `a=N`.

### 4.2 Runbo Li 2026: bilinear modulus coefficients, still fixed residue

I also checked the cached primary text of Runbo Li, **Primes in arithmetic progressions to large moduli and refinements of Harman's sieve** (2026), arXiv:2602.20917.

Its Theorem 1.1 allows divisor-bounded product coefficients

\[
\lambda_{1,q_1}\lambda_{2,q_2}
\]

under explicit bilinear modulus inequalities, but the theorem again states **for any fixed nonzero integer `a`**.

Thus this theorem has the right type of modulus selector but not the needed uniformity in the Goldbach target.

### 4.3 Classical BFI / Fouvry--Radziwill

The same issue occurs in the standard BFI and Fouvry--Radziwill dispersion formulations relevant here: they give strong factorable/unbalanced modulus averaging for a fixed nonzero residue. They cannot be promoted to a uniform `a=N` statement merely by noting that `(N,q)=1` on the primitive sector.

**Verdict:** these theorems solve the flexible-modulus half of the interface, not the varying-target half.

---

## 5. Maynard III has the target uniformity, but the canonical modulus has the wrong divisor geometry

This is the most important potential loophole, and it fails for a precise reason rather than because of residue uniformity.

Primary source checked: J. Maynard, **Primes in arithmetic progressions to large moduli III: Uniform residue classes**.

### 5.1 Theorem 1.1

The theorem has complete `sup_a` uniformity for two-factor moduli `q=q_1q_2`, but assumes

\[
Q_1\le \frac{x^{1/10-3\delta}}{(\log x)^C},
\qquad
Q_2\le x^{4/10+4\delta}(\log x)^C.
\tag{5}
\]

Maynard explicitly summarizes this as requiring a factor of size close to `x^(1/10)`.

For the canonical G80 modulus

\[
q=p_1p_2=x^{1/2+o(1)},
\qquad p_1,p_2=x^{1/4+o(1)},
\]

the divisors are `1,p_1,p_2,q`. Neither nontrivial prime factor can play the `x^(1/10)` role in (5). Taking `q_1=1` would force `q_2=q` at size `x^(1/2)`, beyond the displayed `x^(2/5+o(1))` second-factor range. Relabeling does not help.

Moreover Theorem 1.1 only gives a **weak** `O(delta)` gain over the trivial total, not an arbitrary-log error. Even if its factor geometry matched, a fresh normalization/constant calculation would still be required for G80.

### 5.2 Theorem 1.2

The good-error theorem requires a genuine three-factor modulus

\[
q=q_1q_2q_3,
\]

with

\[
x^{40\delta}<Q_2<x^{1/20-7\delta}
\]

and a compatible small `Q_3` window. A rough product of two quarter-size primes contains no such third small factor.

### 5.3 Prime minorant theorem

The uniform minorant theorem requires a divisor in a range beginning around `x^(2/5)`. Again `p_1p_2` has no divisor in that intermediate range: its proper nontrivial divisors are only about `x^(1/4)`.

Therefore Maynard III gives exactly the feature missing from Maynard II -- **complete uniformity in the residue class** -- but trades it for a factorization condition which the balanced semiprime G80 modulus does not satisfy.

This is a sharp theorem-interface obstruction, not a vague appeal to the square-root barrier.

---

## 6. Chen switching and Wu/Li double sieve do not give the derivative-weighted bound

The relevant primary combinatorial source is

Jie Wu, **Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2**, *Acta Arithmetica* 131 (2008), arXiv:0709.3764, especially Lemma 2.2 and equations (2.3)--(2.6), together with the modern Runbo Li refinements already audited in G54/G70/Route009.

Chen's switching principle absolutely is relevant in spirit: it upper-bounds dangerous `p+P3` configurations by reversing the prime/almost-prime roles and applying a sieve to a structured convolution. But three distinctions matter here.

### 6.1 The classical switched `P3` region is not literally this factor box

Standard Chen decompositions isolate ordered factor ranges different from the balanced quarter-quarter-half cell. One cannot quote a switched-error constant for that classical region as if it were already a theorem for

\[
p_1,p_2=x^{1/4+o(1)},\qquad p_3=x^{1/2+o(1)}.
\]

### 6.2 Wu/Li's broader `U7` does contain the canonical pair, but its zero is one-sided

G54 verified that the Wu certificate assigns the balanced canonical residual-`P1` configuration the point weight

\[
3+1-2-2=0.
\]

But G70 independently located the fatal transport error: Wu Lemma 2.2 is a **one-sided lower-bound certificate**, not an arithmetic-function equality. It cannot be multiplied by Route006's changing-sign `-mu(d)log d` or by a centered discrepancy kernel.

Route053's reciprocal physical identity is the legal replacement, and it is precisely that identity which leaves (2).

### 6.3 The published `S11` numerical constant has the wrong normalization

The modern Li/Wu analysis gives a numerical bound of the form

\[
S_{11}\le 1.30656\,C(N)\frac{N}{\log^2N}
\]

for its own one-sided sieve quantity. It is tempting to compare `1.30656` to Route010's `2.46909...`, but that comparison is invalid:

- `S11` is not the physical quantity (1);
- it does not carry both `log p_3` and `Lambda(N-p_1p_2p_3)`;
- it covers a different switched/sifted support;
- its singular normalization `C(N)` is not the universal Route010 block normalization;
- the Wu inequality cannot be multiplied by the missing derivative weight.

Therefore no parent-budget closure follows from the inequality `1.30656<2.46909`.

**Verdict:** Chen/Wu switching supplies a genuine structural analogy and powerful upper bounds, but no published estimate checked here has the exact support, weight and normalization needed for (1).

---

## 7. Broad `p+P2` / `p+P3` representation theorems do not isolate the canonical cell

Chen's theorem and its refinements give strong lower bounds for representations `N=p+P2`.  Recent work such as Runbo Li, **A remark on large even integers of the form p + P3** (arXiv:2403.09691), gives lower bounds for broad `p+P3` representation sets, including short-prime/short-interval variants.  These results are important background for the switching technology, but they do not impose simultaneously

\[
p_1,p_2=N^{1/4+o(1)},\qquad p_3=N^{1/2+o(1)},
\]

with the Route006 root-band/order constraints and derivative weight.  A lower bound for the broad union of `P3` factor geometries gives no lower bound for this one balanced cell, and an upper bound for the broad union is far too coarse after the `log p_3 Lambda(n)` weights are restored.

So existing `p+P2`/`p+P3` representation theorems neither prove the desired little-`o` nor rigorously refute it for the exact canonical subcell.

---

## 8. Why Route033's successful large-residue dispersion does not transfer

Route033 is important because it proves that "balanced semiprime modulus + residue of size `x`" is not intrinsically impossible. Its localized proposition permits arbitrary bounded coefficients on

\[
q=pr\asymp x^{1/2},
\qquad p,r\ge x^{1/4-\rho},
\]

with a Goldbach-sized residue `a\asymp x`, using the ABL phase decomposition and Bettin--Chandee.

But the theorem has an additional decisive variable:

\[
s\asymp S,\qquad
\exp((\log x)^{1/10})\le S\le x^{1/100},
\]

a genuinely **short prime convolution**, with the other variable of length `M\asymp x/S`.

That short variable is what makes the dispersion variance beat the diagonal and produces a fixed power saving.

In G80 the complementary prime is instead

\[
p_3=x^{1/2+o(1)}.
\]

It cannot be inserted into Route033's short `s` slot. If one drops its primality and uses ordinary AP distribution for `n` modulo `p_1p_2`, the quotient becomes unrestricted; restoring the condition that it is prime again yields the pair of prime linear forms in Section 2.

Thus Route033 demonstrates a nearby solvable architecture, but not this one.

---

## 9. The parent constant budget is not met

Route010 proves that a sufficiently large counterexample forces at least one dyadic Route006 block to satisfy

\[
\mathcal E_{\triangle,H}(N)
\le
-\bigl(2e^\gamma\log2-o(1)\bigr)
\frac{N}{(\log N)^2},
\]

where

\[
2e^\gamma\log2=2.46909064980598\ldots .
\]

A useful alternative to little-`o` would therefore be a correctly normalized one-sided upper bound for the dangerous canonical negative mass with a constant strictly below the available parent margin, while simultaneously controlling the remaining cells.

No checked theorem provides such a constant for (1).

The direct two-form upper sieve contains the singular correction

\[
\prod_{\substack{\ell\mid AN\\\ell>2}}
\frac{\ell-1}{\ell-2},
\]

whose `N`-part is only crudely bounded uniformly by `O(loglog N)`. The canonical root band also has logarithmic shell multiplicity. Those losses are harmless for proving a spare full `1/log N`, as in `Omega=4`, but they are fatal to a naive universal-constant comparison at the endpoint.

The much smaller numerical constants in published Chen/Wu tables refer to different sieve functionals and cannot legally replace this calculation.

---

## 10. What has actually been proved and what has not

| Claim | G81 verdict |
|---|---|
| low `k=1,p1,p2` coefficients combine to `-log p3` | **proved exact** |
| canonical low-`k` physical remainder is termwise nonpositive | **proved exact** |
| there is hidden cancellation among the three low-`k` terms | **refuted** |
| standard two-linear-form upper sieve gives a spare logarithm | **refuted; it lands at `N/log^2 N`** |
| proper reflected prime powers create the endpoint | **no; power-negligible by the Route035-type CRT argument** |
| ABL uniform Titchmarsh directly counts prime quotient `p3` | **no** |
| ABL `PrimeAp` has the needed arbitrary semiprime modulus selector | **no in its displayed theorem** |
| Maynard II handles growing Goldbach residue `a=N` uniformly | **no; `a` fixed** |
| Runbo Li 2026 flexible bilinear theorem handles `a=N` uniformly | **no; `a` fixed** |
| Maynard III permits growing/arbitrary residue | **yes** |
| Maynard III Theorem 1.1 covers `p1p2` with both factors `x^(1/4)` | **no; it requires an `x^(1/10)`-scale factor** |
| Maynard III good-error theorem covers a rough 2-prime modulus | **no; it requires 3-factor geometry** |
| Chen/Wu/Li `S11` constant can be compared directly with `2e^gamma log2` | **no; wrong functional/weights/normalization** |
| Route033 large-residue balanced-semiprime result applies with `p3~sqrt x` | **no; it needs a short prime convolution** |
| checked published inputs prove `R_low=o(N/log^2N)` | **no** |
| checked published inputs give a valid uniform constant below the Route010 budget | **no** |
| `R_low` is rigorously `Omega(N/log^2N)` for every fixed target | **not proved; parity/prime-pair positivity remains** |
| mathematical possibility of a new cancellation theorem | **open** |
| Goldbach conjecture | **open** |

---

## 11. Minimal genuinely new theorem that would close this subproblem

A direct closure would require a theorem for the exact fixed-target weighted cell, for example a uniform estimate of the shape

\[
\sum_{\substack{p_1,p_2\in\text{quarter root shell}\\
                 p_3\in\text{root shell}\\
                 p_1p_2p_3<N}}
\log p_3\,\Lambda(N-p_1p_2p_3)
=o\!\left(\frac{N}{\log^2N}\right),
\tag{6}
\]

with the canonical ordering and Route006 cutoffs retained, or a sufficiently small explicit one-sided constant in place of little-`o`.

But (6) is stronger than what the natural two-linear-form density suggests. For a fixed multiplicative factor box lying inside the canonical root shell, the usual Hardy--Littlewood/sieve heuristic predicts a positive mass of order

\[
N/\log^2N
\]

after the two logarithmic weights are restored. Consequently an actual little-`o` theorem should not be expected merely from improved AP error terms; it would need an additional structural depletion imposed by the exact canonical inequalities, or a signed coupling with another Route006 physical sector **before** absolute values.

A more realistic analytic target is therefore one of:

1. a new transpose/cross-cell signed identity which cancels (1) against another physical cell;
2. a fixed-target dispersion theorem for the simultaneous prime pair `p_3, N-p_1p_2p_3` averaged over rough balanced semiprime coefficients, with an explicit main term showing enough parent-budget margin;
3. a Chen-style switching theorem tailored to the quarter-quarter-half cell and retaining the Route006 derivative normalization throughout, rather than estimating an unweighted `S11` surrogate.

None of these is presently available in the checked route chain.

---

## Bottom line

**The Route053 gain is real but stops one step short of closure.** It changes the mutual-high canonical `Omega=3` coefficient from `Theta(log N)` to `O(loglog N)`, but the missing derivative reappears exactly as the sign-definite low-complement coefficient `-log p_3`.

For that remainder, the obvious prime-pair upper sieve is already at its natural `N/log^2N` endpoint. The literature audit finds a precise crossed mismatch:

- flexible modulus weights + fixed residue (BFI/Fouvry--Radziwill, Maynard II, Runbo Li 2026), versus
- varying/uniform residue + conveniently factorable modulus (Maynard III),

while ABL's uniform Titchmarsh theorem has the wrong arithmetic weight and Route033 needs an extra short convolution variable.

So **G80 is not solved by existing off-the-shelf prime×P2/Titchmarsh/Chen/current-dispersion technology checked here**. No valid extra logarithm and no valid constant below the parent margin was found. The correct status is an endpoint obstruction / new-theorem target, not a Goldbach proof and not a proof that the desired little-`o` estimate is false.
