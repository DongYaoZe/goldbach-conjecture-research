# G243 RESULT — reflected prime-selector face: exact q-compression, Type-I elimination, and the surviving selector-weighted Type-II core

Date: 2026-08-30  
Durable child: `goldbach-g243-260830`  
Logical session: `s_b7fcaa43fe1bee2e6d4ac12c`

## Verdict

Let
\[
L:=\log(3N),\qquad \ell:=\log\log(3N),\qquad R:=\exp(\ell^3),
\]
\[
\nu_R(n):=\mu(n)1_{s_R(n)\le R}.
\]
Route116 reduces the surviving centered nonboundary contribution to
\[
\mathcal P_R(N):=(\Lambda\oplus\nu_R)(N)
=\sum_{m<N}\Lambda(N-m)\nu_R(m),
\]
up to arbitrary logarithmic error; proper prime powers are `o(N/L)`, so this is equivalent at the target scale to the genuine-prime sum
\[
\sum_{p<N}(\log p)\nu_R(N-p).
\]

G243 obtains a sharper unconditional reduction than the pointwise target
`sum_m mu(m)Lambda(N-qm) << N/(qL^A)`.

### Main new conclusions

1. **[proved_lemma] Exact selector compression in the coefficient `q`.**  Put
   \[
   h_R(h):=1_{P^+(h)\le R},\qquad
   c_R:=b_R*h_R,
   \quad b_R(s)=\mu(s)1_{s\le R}.
   \]
   Since Route109/G236 gives `nu_R=b_R*(h_R*mu)`, associativity gives the exact factorization
   \[
   \boxed{\nu_R=c_R*\mu.}
   \tag{G243.1}
   \]
   Explicitly,
   \[
   \boxed{
   c_R(q)=1_{P^+(q)\le R}\sum_{\substack{s\mid q\\s\le R}}\mu(s).
   }
   \tag{G243.2}
   \]
   Therefore
   \[
   \boxed{
   \mathcal P_R(N)=\sum_{q<N}c_R(q)S_q(N),
   \qquad
   S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
   }
   \tag{G243.3}
   \]
   This is the correct way to preserve the `q=sh` average: first combine all representations of the same `q`, rather than triangle-summing `(s,h)`.

2. **[proved_lemma] A whole low-`q` range disappears exactly.**  If `q>1` and `rad(q)\le R`, then every squarefree divisor contributing nontrivially to (G243.2) is `<=R`, so
   \[
   c_R(q)=\sum_{s\mid q}\mu(s)=0.
   \]
   In particular,
   \[
   \boxed{c_R(q)=0\qquad(2\le q\le R).}
   \tag{G243.4}
   \]
   More generally the support is
   \[
   q=1\quad\text{or}\quad P^+(q)\le R\ \text{and}\ \operatorname{rad}(q)>R.
   \tag{G243.5}
   \]
   Thus estimating every small `S_q` separately is structurally wrong: the selector has already annihilated all `2<=q<=R` after exact aggregation.

3. **[proved_lemma] All sufficiently large `q` are arbitrary-log negligible by the smooth reciprocal tail.**  For every fixed `A>0` there is a constant `C_A` such that with
   \[
   \boxed{
   Q_A:=R\exp\!\big(C_A\log(2R)\log L\big)
   =\exp\big(O_A((\log\log N)^4)\big)=N^{o(1)},
   }
   \tag{G243.6}
   \]
   one has
   \[
   \boxed{
   \sum_{q>Q_A}c_R(q)S_q(N)=O_A(NL^{-A}).
   }
   \tag{G243.7}
   \]
   Therefore, after exact low-`q` cancellation and a rigorous high-`q` truncation, the only coefficients that can matter are
   \[
   \boxed{
   q=1\quad\text{or}\quad
   R<q\le Q_A=N^{o(1)},\quad P^+(q)\le R,\quad\operatorname{rad}(q)>R.
   }
   \tag{G243.8}
   \]
   This is a genuine nontrivial `q`-range reduction.

4. **[proved_lemma] Expanding `Lambda` before Cauchy removes the complete Type-I part by maximal Möbius BV.**  The elementary exact identity
   \[
   \Lambda(n)=\sum_{dk=n}\mu(d)\log k
   \tag{G243.9}
   \]
   gives
   \[
   \boxed{
   S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
   }
   \tag{G243.10}
   \]
   Fix `q,d`, put `g=(d,q)` and
   \[
   a_d:=\frac d{(d,q)}.
   \]
   If `g\nmid N` there are no solutions.  If `g\mid N`, then `m` runs in one (not necessarily primitive) residue class modulo `a_d`.  The weight
   `log((N-qm)/d)` is monotone with total variation `O(L)`.  Murty--Vatwani Proposition 3 (Siebert--Wolke), which is maximal in the endpoint and over **all** residue classes, therefore applies after Abel summation.

   For `X_q=N/q`, let `B=B(C)` be the exponent supplied by that theorem.  The aggregate portion with
   \[
   \boxed{
   a_d=\frac d{(d,q)}
   \le \frac{X_q^{1/2}}{(\log X_q)^B}
   }
   \tag{G243.11}
   \]
   is `O_A(NL^{-A})` for every fixed `A`, after summing the selector weights.

5. **[proved_lemma / open remainder] The prime-selector face is reduced to one precise selector-weighted Type-II theorem.**  Combining (G243.4), (G243.7), and the Type-I elimination gives, for suitable `B=B(A)`,
   \[
   \boxed{
   \begin{aligned}
   \mathcal P_R(N)
   &=\sum_{q\le Q_A}c_R(q)
   \sum_{\substack{dk+qm=N\\
   d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
   \mu(d)\mu(m)\log k\\
   &\qquad +O_A(NL^{-A}),
   \qquad X_q=N/q.
   \end{aligned}
   }
   \tag{G243.12}
   \]
   The `q`-sum in the displayed main term is in fact only over the support (G243.8).

   Hence a **strictly weaker and sharper missing theorem** than pointwise control of every `S_q` is simply
   \[
   \boxed{
   \sum_{q\le Q_A}c_R(q)
   \sum_{\substack{dk+qm=N\\
   d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
   \mu(d)\mu(m)\log k
   =o(N/L)
   }
   \tag{G243.13}
   \]
   uniformly for every fixed even target `N` tending to infinity.  This formulation preserves the signed selector cancellation across `q`; it does **not** ask for an estimate for each slope separately.

6. **[literature/open] Lichtman's averaged shifted-prime theorem does not supply the needed averaging after any direct change of variables.**  The exact geometry is
   \[
   S_q(N)
   =\sum_{\substack{p<N\\p\equiv N\pmod q}}
   \Lambda(p)\mu\!\left(\frac{N-p}{q}\right).
   \tag{G243.14}
   \]
   Writing `N=qM+r` and `p=qn+r` gives
   \[
   S_q(N)=\sum_{0\le n<M}\Lambda(qn+r)\mu(M-n).
   \tag{G243.15}
   \]
   Lichtman's theorem averages an **additive shift in the Möbius argument**, e.g. `mu(p+h)`, over many `h`; here varying `q` changes a dilation/slope, a residue class, and the length, while the Möbius factor remains the single reflected target `mu(M-n)`.  The selector's `q` average is a divisor-of-the-gap average with signed coefficient `c_R(q)`, not an additive-shift average.  The higher-correlation version likewise averages the Möbius shifts while keeping the `Lambda(n+a_i)` offsets fixed; it does not provide growing coefficients `Lambda(qn+r)` for every fixed target.

7. **[open] Current AP-dispersion theorems do not close (G243.13).**  Lichtman's large-modulus prime theorem, Fouvry--Radziwiłł, and Wright control outer averages of arithmetic-progression discrepancies for fixed convolutions/sequences.  After (G243.9), our post-BV piece contains the two coupled signs `mu(d)mu(m)` on the linear equation `dk+qm=N`.  Treating `q` or the actual progression modulus independently discards exactly the cancellation one would need.  No audited current theorem was found that is uniform for every fixed `N` and controls (G243.13).

**Goldbach remains OPEN.**

---

## 1. Exact `q` compression of the special selector

Route109 proves
\[
\nu_R=b_R*a_R,
\qquad
b_R(s)=\mu(s)1_{s\le R},
\qquad
a_R(u)=\mu(u)1_{P^-(u)>R}.
\]
G236 records the equally exact identity
\[
a_R=h_R*\mu,
\qquad h_R(h)=1_{P^+(h)\le R}.
\]
Thus
\[
\nu_R=(b_R*h_R)*\mu=c_R*\mu,
\]
which proves (G243.1).

For fixed `q`, a representation `q=sh` with `s<=R` and `h` `R`-smooth exists only if `q` itself is `R`-smooth.  Hence
\[
c_R(q)=1_{P^+(q)\le R}
\sum_{s\mid q,\ s\le R}\mu(s).
\]
Substitution into the additive convolution and setting `y=qm` proves (G243.3) coefficientwise.

This grouping is more than bookkeeping.  Since `mu(s)` is zero off squarefree `s`, if `rad(q)<=R` all possible nonzero divisor terms occur, and the familiar identity
\[
\sum_{s\mid q}\mu(s)=0\qquad(q>1)
\]
applies.  This proves (G243.4)--(G243.5).

The reciprocal size of the grouped coefficients is also benign.  By undoing the grouping only inside an absolute majorant,
\[
\sum_q\frac{|c_R(q)|}{q}
\le
\sum_{s\le R}\frac{|\mu(s)|}{s}
\sum_{P^+(h)\le R}\frac1h
\ll (\log R)^2,
\tag{G243.16}
\]
and, using `tau(sh)<=tau(s)tau(h)`,
\[
\boxed{
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
}
\tag{G243.17}
\]
These are the precise aggregate bounds needed below.

---

## 2. High-`q` tail: a selector-specific subpower cutoff

Trivially
\[
|S_q(N)|\le \frac{N}{q}L+O(L).
\tag{G243.18}
\]
Instead of estimating `c_R(q)` separately, expand its `(s,h)` representations only for this absolute error.  If `sh>Q`, then `h>Q/R`, so
\[
\sum_{q>Q}|c_R(q)S_q(N)|
\ll NL
\sum_{s\le R}\frac{|\mu(s)|}{s}
\sum_{\substack{h>Q/R\\P^+(h)\le R}}\frac1h.
\tag{G243.19}
\]
A standard Rankin estimate for the reciprocal tail of `R`-smooth integers gives
\[
\sum_{\substack{h>T\\P^+(h)\le R}}\frac1h
\ll (\log R)^{O(1)}
\exp\!\left(-c\frac{\log T}{\log(2R)}\right).
\tag{G243.20}
\]
(The same stronger form was used independently in G236.)

Take `T=exp(C_A log(2R) log L)` with `C_A` sufficiently large in terms of `A`; (G243.19) then proves (G243.7).  Since
\[
\log R=\ell^3,\qquad \log L\asymp\ell,
\]
we have `log Q_A=O_A(ell^4)=o(log N)`, establishing the subpower assertion in (G243.6).

This truncation is substantially shorter than the earlier convenience cutoff `h<=N^{1/8}`.  For the prime face itself, one needs only `q<=N^{o(1)}` once the reciprocal smooth tail is used optimally.

---

## 3. Expand `Lambda` first: exact affine two-sign form

Rather than apply Cauchy directly to the prime sum, use
\[
\Lambda=\mu*\log.
\]
Then
\[
S_q(N)
=\sum_m\mu(m)
  \sum_{dk=N-qm}\mu(d)\log k
=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]
This is (G243.10).

This identity is the simplest legal `Lambda` decomposition for the present purpose.  A Vaughan or Heath--Brown identity further partitions the same divisor geometry into Type-I/II pieces; it cannot remove the second Möbius sign generated here.  The benefit of (G243.10) is that the Type-I range can be identified with no Cauchy loss at all.

For fixed `q,d`, set
\[
g=(d,q),\quad d=ga,\quad q=gb,
\quad(a,b)=1.
\]
If `g` does not divide `N`, the equation has no solutions.  Otherwise
\[
a k+b m=N/g,
\]
so `m` lies in one residue class modulo `a=d/(d,q)`.  The endpoint is at most `X_q=N/q`.

For a fixed pair `(q,a)`, the possible `g` values are divisors of `q`; indeed `d=ag` and the exact gcd condition merely further restricts these divisors.  Hence there are at most `tau(q)` such `d`-families.  The residue class need not be coprime to `a`, which is why the **all-residue** formulation of Murty--Vatwani Proposition 3 is essential.

Finally, over the admissible interval of `m`,
\[
w(m):=\log\frac{N-qm}{d}
\]
is monotone and has size plus total variation `O(L)`.  Abel summation therefore bounds each weighted progression by `O(L)` times the maximal unweighted Möbius progression sum.

---

## 4. Maximal Möbius BV removes all actual-modulus Type I

Murty--Vatwani Proposition 3, citing Siebert--Wolke, states that for every fixed `C>0` there exists `B=B(C)` such that
\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\bmod a}\max_{Y\le X}
\left|\sum_{\substack{m\le Y\\m\equiv r\pmod a}}\mu(m)\right|
\ll_C \frac{X}{(\log X)^C}.
\tag{G243.21}
\]

Apply this with `X=X_q=N/q` to the portion (G243.11).  The preceding gcd grouping and Abel summation give
\[
|S_q^{\rm I}(N)|
\ll_C
L\tau(q)\frac{X_q}{(\log X_q)^C}.
\tag{G243.22}
\]
For `q<=Q_A=N^{o(1)}`, `log X_q\asymp L`.  Summing (G243.22) with the selector coefficients and using (G243.17),
\[
\begin{aligned}
\sum_{q\le Q_A}|c_R(q)S_q^{\rm I}(N)|
&\ll_C
N L^{1-C}
\sum_q\frac{|c_R(q)|\tau(q)}q\\
&\ll N L^{1-C}(\log R)^4.
\end{aligned}
\tag{G243.23}
\]
Choosing `C` with spare logarithmic powers proves an `O_A(NL^{-A})` bound for every prescribed `A`.

Thus ordinary one-Möbius progression technology is not merely insufficient in the abstract: G243 exhausts it in the exact transformed sum and identifies precisely what survives beyond its square-root modulus range.

---

## 5. Anatomy of the surviving Type-II core

On the complement of (G243.11),
\[
\frac d{(d,q)}>rac{X_q^{1/2}}{(\log X_q)^B}.
\tag{G243.24}
\]
Since `(d,q)<=q`, one should not replace this by the stronger false statement `d>sqrt(Nq)`; the exact actual modulus (G243.24) is the invariant that matters for BV.  Nevertheless `d>=d/(d,q)`, so
\[
k\le \frac Nd
<\sqrt{Nq}\,(\log X_q)^B.
\tag{G243.25}
\]
Because `q<=Q_A=N^{o(1)}`, the `k` variable is at most `N^{1/2+o(1)}`.  The complementary divisor variable has crossed the square-root threshold relative to the Möbius progression length `X_q`.

The slice `q=1` is especially revealing:
\[
\sum_{\substack{dk+m=N\\ d>\sqrt N/L^{O(1)}}}
\mu(d)\mu(m)\log k,
\qquad k<\sqrt N L^{O(1)}.
\tag{G243.26}
\]
This is the same square-root-scale affine two-Möbius obstruction isolated independently in Route117/G238, now arising from the reflected prime-selector face after `Lambda=mu*log`.

For `q>1`, the selector does give additional structure, but only in the **signed aggregate**: `q` is `R`-smooth, has `rad(q)>R`, lies in the narrow subpower band (G243.8), and carries the Möbius-divisor coefficient `c_R(q)`.  Any step that replaces the `q` sum by `sum |c_R(q)S_q|` loses the most distinctive feature of the selector and leaves the hard `q=1` slice untouched.

This is why (G243.13), rather than a pointwise theorem for `S_q`, is the natural minimal interface.

---

## 6. Exact comparison with Lichtman's shifted-prime averaging

Lichtman, *Averages of the Möbius function on shifted primes* (Q. J. Math. 73 (2022), arXiv:2009.08969), proves cancellation after averaging the **additive shift** in sums of the schematic form
\[
\sum_{p\le X}\mu(p+h),
\]
with an average over many `h`; his higher-correlation theorem similarly averages Möbius shifts `h_j` while allowing fixed von-Mangoldt offsets.

Our individual affine correlation has two equivalent forms:
\[
S_q(N)
=\sum_m\mu(m)\Lambda(N-qm)
=\sum_{p\equiv N\pmod q}\Lambda(p)
 \mu\!\left(\frac{N-p}{q}\right).
\]
If `N=qM+r`, then after `p=qn+r`,
\[
S_q(N)=\sum_{n<M}\Lambda(qn+r)\mu(M-n).
\]
Thus:

- the target `M` in the Möbius reflection is fixed once `q` is fixed;
- varying `q` changes `M=floor(N/q)`, the dilation `qn+r`, the residue `r`, and the summation length simultaneously;
- there is no family of independent additive shifts `h` through which the same prime variable runs;
- the selector weights `c_R(q)` arise from divisors of the reflected gap, not from a translation parameter.

Consequently the `q` average in (G243.3) cannot be re-labelled as Lichtman's shift average.  Even for `q=1`, one has one distinguished reflection `mu(N-p)`, not an average over many shifts.

The condition in Lichtman's qualitative theorem that the shift range `H` itself tends to infinity sufficiently rapidly is therefore not cosmetic: it is the averaging variable that produces the result, and G243 has no matching variable after the exact change of variables.

---

## 7. Why prime-AP dispersion results still miss the core

Three primary theorem interfaces were checked independently.

### Lichtman, large moduli / Goldbach beyond square root

Lichtman's arXiv:2309.08522 proves prime distribution beyond `1/2` with triply well-factorable or related sieve weights.  Its Type-II input concerns discrepancies of a bilinear product `nm` in a residue class modulo an outer modulus.  The proof expands `Lambda` with Heath--Brown's identity and then uses dispersion/Kloosterman estimates.

This is very close in *method*, but not in *object*.  In G243, after the exact expansion of `Lambda`, the problematic object is the additive linear equation
\[
dk+qm=N
\]
with both `d` and `m` carrying Möbius signs.  In the Type-I range, this really is a Möbius progression problem and is already removed by (G243.21).  Outside that range, one does not have a fixed coefficient sequence whose AP discrepancy is being averaged: the second sign remains coupled to the quotient determined by the fixed target.

### Fouvry--Radziwiłł

Their unbalanced-convolution theorem controls
\[
\sum_{q\sim Q}\left|
\sum_{mn\equiv a\pmod q}\alpha_m\beta_n
-\text{expected main term}
\right|
\]
under size and Siegel--Walfisz hypotheses.  The averaging is over **outer AP moduli** and the convolution coefficients are fixed independently of that congruence.

### Wright 2026

Wright's refinement improves the dispersion/Kloosterman-fraction bounds and resulting ranges for the same AP-discrepancy geometry.  It does not turn a selected fixed-target affine two-Möbius correlation into such a discrepancy.

Thus these results are relevant templates for an eventual dispersion attack on (G243.13), but none is a theorem that can currently be substituted into the remaining line.

---

## 8. Prime-variable beta sieve and the exact parity defect

G236 successfully beta-sieved an **R-rough indicator** because its sieve depth satisfies
\[
\frac{\log D}{\log R}\to\infty,
\]
so upper and lower beta-sieve weights give a genuinely tiny absolute approximation error.  That use is compatible with a signed Möbius partner because absolute values are taken only in the approximation error.

Trying to beta-sieve the prime variable in G243 is different.  Detecting primality by a linear sieve reaches the parity barrier: at the critical sieve parameter the lower-sieve function vanishes, so upper/lower inequalities do not give a two-sided pointwise/`L^1` approximation to `Lambda` with error small enough to multiply by the signed selector.  One cannot subtract an upper bound from a lower bound against `mu(m)`.

The exact identity (G243.10) shows where the missing parity information goes: after all one-sign AP cancellation is extracted, it becomes the balanced two-Möbius Type-II sector (G243.12).  This is the parity defect in a precise algebraic form, rather than a generic appeal to “the parity problem.”

---

## 9. Minimal theorem and research direction

The pointwise sufficient input suggested in Route116,
\[
S_q(N)\ll_A \frac{N}{qL^A}
\]
for every relevant `q`, is much stronger than necessary and, at `q=1`, asks for a fixed reflected prime--Möbius correlation already beyond current methods.

G243 replaces it by the selector-weighted Type-II aggregate (G243.13).  A future proof is allowed to exploit cancellation:

- among the Möbius divisor weights inside `c_R(q)`;
- between `q=1` and the correction terms `q>R`;
- across the narrow `R`-smooth coefficient band `R<q<=Q_A`;
- across the two affine Möbius variables after a genuine dispersion step.

A theorem that first takes absolute values in `q` is not equivalent to this minimal interface and throws away the new structure.  Likewise, an `L^2` average only over `q>R` cannot by itself dispose of the isolated `q=1` Type-II slice; any successful aggregate theorem must either include that slice or generate cancellation with it before absolute values.

This is the sharpest current target found in G243.

---

## 10. Classification

- Exact `nu_R=c_R*mu`: **PROVED**.
- Explicit coefficient formula (G243.2): **PROVED**.
- Exact annihilation `c_R(q)=0` for `q>1`, `rad(q)<=R`, hence all `2<=q<=R`: **PROVED**.
- Harmonic selector bounds (G243.16)--(G243.17): **PROVED** by Euler products / ungrouping majorants.
- High-`q` cutoff `q>Q_A=exp(O_A((loglog N)^4))`: **PROVED arbitrary-log negligible** by the smooth reciprocal Rankin tail.
- Exact `Lambda=mu*log` affine expansion (G243.10): **PROVED**.
- Actual Möbius progression modulus `d/(d,q)`: **PROVED exact**.
- Complete aggregate Type-I sector through the square-root BV range: **PROVED arbitrary-log negligible**, literature-dependent only on Murty--Vatwani Proposition 3 / Siebert--Wolke.
- Remaining selector-weighted Type-II formula (G243.12): **PROVED reduction**.
- Lichtman shift average transforms into the selector `q` average: **NO**; the averaging geometries are different.
- Existing Lichtman/FR/Wright AP-dispersion theorem directly proves (G243.13): **NO theorem identified**.
- Beta-sieving the prime variable avoids parity: **NO**; the defect reappears exactly in the two-sign Type-II remainder.
- Minimal new theorem: (G243.13), **OPEN**.
- Goldbach conjecture: **OPEN**.

## Bottom line

G243 does not prove the reflected prime-selector face is `o(N/log N)`, but it makes three unconditional advances over the raw pointwise formulation:

1. the special selector **exactly deletes every coefficient `2<=q<=R`** (and more generally every `q>1` with `rad(q)<=R`);
2. its reciprocal smooth structure makes **all `q>exp(O_A((loglog N)^4))` negligible** to arbitrary logarithmic order;
3. after the exact `Lambda=mu*log` expansion, maximal all-residue Möbius Bombieri--Vinogradov removes the **entire actual-modulus Type-I sector**, leaving only the signed selector-weighted square-root Type-II core (G243.13).

So the missing theorem is no longer “uniform Möbius on shifted primes for every `q`.”  It is a much narrower fixed-target affine two-Möbius aggregate, with an explicit special coefficient system `c_R(q)` supported only on `q=1` and a short `R`-smooth, large-radical band.  That is the correct next interface.  Goldbach remains open.
