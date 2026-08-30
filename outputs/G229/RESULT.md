# G229 RESULT — hostile independent audit of Route106 two-toggle cubical telescoping

Date: 2026-08-30  
Durable child: `goldbach-g229-260830`

## Verdict

**PASS WITH IMPORTANT SCOPE GUARDRAILS.** Route106's exact two-toggle algebra is correct for arbitrary real `R>=1`, including strict cutoff endpoints, non-squarefree total products, repeated prime powers, and all canonical prime choices stated there.

Starting only from

\[
Q_R(y)=\sum_{\substack{c\mid y\\c>R}}\mu(c)\log(y/c),
\qquad D=\operatorname{rad}(y),
\]

I independently rederived the one-toggle residual, the second-toggle cancellation, formula (106.7), the prime-power exception, the canonical and symmetric versions, the `kappa_R` multiplicity lemma, the least-prime trichotomy, the giant-prime/low-radical collar, and the centered Buchstab stopping.

No counterexample was found. A wholly independent exact/formal checker passed 138,724 ordered-pair toggle tests, 40,211 symmetric-formula tests, 94,352 crossing incidences, and the requested endpoint/collar/centered cases.

The strongest qualification is strategic rather than algebraic:

> Route106 genuinely removes the G197 **internal original modulus family as an independent coefficient after full total-product recombination**, but it does **not** remove the underlying analytic nonfactorability obstruction. It compresses that obstruction to a terminal cutoff boundary whose macroscopic members are uniquely giant-prime times subpower and remain outside the present Maynard factor window.

So Route106 is more than a one-for-one relabeling, but it is not analytic closure. Goldbach remains **OPEN**.

## 1. One-toggle identity: residual `log p` tail is unavoidable

Fix a prime `p|D`. Pair squarefree divisors as `m <-> pm`, with `m|D/p`.

- If `pm<=R`, neither term contributes.
- If `m<=R<pm`, only `pm` contributes.
- If `m>R`, both are high and their combined contribution is
  \[
  \mu(m)\log p.
  \]

Therefore exactly

\[
\boxed{
Q_R(y)=
-\sum_{\substack{m\mid D/p\\m\le R<pm}}
\mu(m)\log\frac{y}{pm}
+(\log p)\sum_{\substack{m\mid D/p\\m>R}}\mu(m).
}
\tag{G229.1}
\]

Thus a single factor-moving involution does **not** telescope to zero. Route106 is correct that the first discrete derivative of the logarithm is the constant `log p`.

## 2. Second toggle: exact formula (106.7)

Assume `omega(y)>=2` and fix `q|D/p`, `q!=p`. Pair the residual tail as `n <-> qn` on the `p`-free face. Internal high pairs cancel because the residual weight is now constant:

\[
\boxed{
\sum_{\substack{m\mid D/p\\m>R}}\mu(m)
=-\sum_{\substack{n\mid D/(pq)\\n\le R<qn}}\mu(n).
}
\tag{G229.2}
\]

Hence

\[
\boxed{
\begin{aligned}
Q_R(y)
={}&-\sum_{\substack{m\mid D/p\\m\le R<pm}}
\mu(m)\log\frac{y}{pm}\\
&-(\log p)
\sum_{\substack{n\mid D/(pq)\\n\le R<qn}}
\mu(n).
\end{aligned}}
\tag{G229.3}
\]

This is Route106 (106.7). The proof uses only the exact partition `<=R` versus `>R`; `R` need not be an integer.

## 3. `omega=0/1` and prime powers

For `y=1`, `Q_R(1)=0`.

If `omega(y)=1`, write `y=p^e`. Then

\[
\boxed{
Q_R(p^e)=
\begin{cases}
0,&p\le R,\\
-(e-1)\log p,&p>R.
\end{cases}}
\tag{G229.4}
\]

Repeated prime powers do not create extra Möbius cells: only `1` and `p` have nonzero Möbius weight. They matter through the complementary logarithm. This is the exact exceptional collar omitted by a two-distinct-prime toggle argument.

## 4. Canonical least/largest choices and legality of fixing `(p,q)`

Formula (G229.3) holds for **every fixed ordered pair** of distinct prime divisors of the fixed total product `y`.

Therefore both choices are legal without partition weights:

- least prime / second-least distinct prime;
- largest prime / second-largest distinct prime.

The important legality condition is that `(p,q)` is chosen from `D=rad(y)` **after `y` is fixed and before the divisor-cell sums are run**. It does not depend on the current cell `m,n,c`.

A dynamic rule such as “remove `P^+(c)` from each current `c`” is a different combinatorial object and requires multiplicity compensation. Route106's fixed-pair derivation does not make that mistake.

## 5. Symmetric all-crossings formula: every coefficient certified

For `k=omega(D)>=2`, define

\[
\kappa_R(c)=\#\{r\mid c:r\text{ prime},\ c/r\le R\}.
\]

Averaging (G229.3) over all `k(k-1)` ordered pairs gives exactly

\[
\boxed{
Q_R(y)=\frac1k
\sum_{\substack{c\mid D\\c>R\\\kappa_R(c)>0}}
\mu(c)\kappa_R(c)
\left(
\log\frac yc+\frac1{k-1}\log\frac Dc
\right).
}
\tag{G229.5}
\]

The coefficients arise as follows:

- first-stage crossings contribute `mu(c) kappa_R(c)/k * log(y/c)`;
- in the second-stage average, the first toggle prime ranges over `p|D/c`, whose logarithms sum to `log(D/c)`, producing the factor `1/[k(k-1)]`.

For squarefree `y=D`, this reduces to Route106 (106.11).

### Essential non-squarefree warning

The correction `log(D/c)` in (G229.5) is mandatory when `y` is not squarefree. For example,

\[
y=12,\quad D=6,\quad R=1
\]

has

\[
Q_1(12)=-\log12.
\]

Formula (G229.5) gives the correct answer, while illegally applying the squarefree simplification gives

\[
-\log6-\log4\ne-\log12.
\]

So Route106's scope distinction between (106.10) and (106.11) is mathematically essential.

## 6. Crossing multiplicity and macroscopic uniqueness

If two distinct primes `r_1,r_2|c` are both removable across the cutoff, then

\[
r_i\ge c/R.
\]

Since `r_1r_2|c`,

\[
c\ge r_1r_2\ge c^2/R^2,
\]

hence

\[
\boxed{\kappa_R(c)\ge2\Longrightarrow c\le R^2.}
\tag{G229.6}
\]

Therefore every boundary divisor `c>R^2` has exactly one crossing prime. That prime must be the largest prime factor: if a larger prime also divided `c`, removing it would give an even smaller quotient and hence a second crossing.

Thus

\[
\boxed{
c>R^2,\ \kappa_R(c)>0
\Longrightarrow
c=P^+(c)m,\quad m\le R,\quad\kappa_R(c)=1.
}
\tag{G229.7}
\]

With the project choice `R=N^{o(1)}`, every fixed-power crossing is therefore a giant prime times a subpower cofactor.

## 7. Least-prime trichotomy

Let `p_1<p_2` be the two least distinct prime factors.

### Fully `R`-rough composite: `p_1>R`

For `omega(y)>=2`, the only low squarefree divisor is `1`, so

\[
\boxed{Q_R(y)=-\log y.}
\tag{G229.8}
\]

This includes nonsquarefree total products and shows that boundaryization is not sparsification.

### Exactly one distinct small prime: `p_1<=R<p_2`

The only low squarefree divisors are `1,p_1`, giving

\[
\boxed{Q_R(y)=-\log p_1.}
\tag{G229.9}
\]

### At least two distinct small primes: `p_2<=R`

Using `(p,q)=(p_1,p_2)` in (G229.3), every displayed first- or second-stage crossing is at most `R^2`. This branch is therefore represented entirely by subpower boundary moduli when `R=N^{o(1)}`.

This is a support statement, not an estimate of the fixed-`N` convolution.

## 8. Giant-prime / low-radical collar

If

\[
y=p^e s,\qquad p>R,\qquad(p,s)=1,\qquad\operatorname{rad}(s)\le R,
\]

then exactly

\[
\boxed{
Q_R(p^e s)=
\begin{cases}
-(e-1)\log p,&s=1,\\
-\Lambda(s),&s>1.
\end{cases}}
\tag{G229.10}
\]

This survives repeated prime powers. Consequently:

- low-radical `s` with at least two distinct primes is annihilated exactly;
- a small prime-power `s=q^j` leaves `-log q`;
- the pure large-prime-power case is the separate first line.

## 9. Centered `d=1` stopping: residual `mu(h)` is unavoidable locally

For Route086,

\[
Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.
\]

The logarithmic part is fully handled by the two-toggle identity. For the centered atom, squarefree `y>R` has a unique least-prime stopping boundary

\[
c_*=p_1\cdots p_j>R,
\qquad c_*/p_j\le R,
\qquad h=y/c_*.
\]

Then

\[
\boxed{
\mu(y)=(-1)^j\mu(h),
\qquad P^-(h)>p_j.
}
\tag{G229.11}
\]

The stopping is unique, so there is no double counting. But `mu(h)` cannot be replaced by a deterministic function of the crossing boundary alone.

Explicit witness at `R=10`:

\[
154=2\cdot7\cdot11,
\qquad
2002=2\cdot7\cdot11\cdot13.
\]

Both have the same stopping data

\[
j=2,\qquad c_*=14,\qquad p_j=7,
\]

but residual cofactors `11` and `143` have opposite Möbius signs. Hence the centered atom has opposite signs with identical stopping boundary data.

Therefore residual `mu(h)` is **unavoidable in this exact one-side Buchstab stopping representation**. This does not rule out later cancellation in the full additive correlation.

## 10. Independent checker

A new checker was written from scratch:

`outputs/G229/independent_formal_check.py`

It does not import `audit/route106_two_toggle_check.py`. It represents logarithms as exact prime-exponent vectors and the symmetric average with exact rational coefficients.

It tested:

- all `2<=y<=650`, including nonsquarefree totals;
- cutoffs `R=1,1.5,...,40`, including equality and noninteger cases;
- every ordered pair `(p,q)` of distinct prime divisors;
- both canonical least/largest orientations;
- the full symmetric formula;
- `omega=0/1`, repeated powers, crossing multiplicity, trichotomy, collar, and centered stopping.

Preserved output:

```text
G229 independent formal checker: PASS
ordered pair checks: 138724
symmetric formula checks: 40211
least-prime trichotomy checks: 40211
giant-prime/low-radical collar checks: 29043
crossing multiplicity incidences: 94352
centered stopping checks: 30220
residual parity witness: R=10, c*=14, h=11 versus h=143
```

The parent checker also independently still passes its 38,445-pair suite.

## 11. Does Route106 really remove the G197 internal modulus obstruction?

### Precise answer: **yes algebraically in the internal-cell sense; no analytically in the factorability sense.**

G197's obstruction is a positive-density family of isolated original Möbius moduli

\[
a=pm_0\asymp X^t,
\qquad m_0=X^{s+o(1)},\quad 0<s<2t-1,
\]

with no divisor in Maynard's legal factor window. If one estimates those `a`-cells before signed recombination, the family cannot be discarded by sparsity.

After passing to the fixed total product `x=ab` and summing **all** divisor representations of that same `x`, the original `a` is only one term inside `Q_R(x)`. Formula (G229.3) rewrites the complete `Q_R(x)` using cutoff crossings only. Therefore the old positive-density polynomial-cofactor `a`-family no longer survives as an independently summed coefficient.

That is a genuine structural compression, not an illegal cellwise relabeling.

However, the recombined coefficient is not small or zero. G226's identity

\[
M_R(pu)=M_R(u)\qquad(p>R)
\]

is fully compatible with Route106: in the Route102 coordinate the giant prime can be invisible rather than annihilated, while Route106 gives a different exact boundary representation of the same surviving `Q_R(x)`.

The terminal macroscopic boundary has

\[
c=P^+(c)m,\qquad m\le R=N^{o(1)}.
\]

Such moduli still have no divisor in Maynard's fixed-power factor window. In particular, Route106 does **not** make the G197 difficulty disappear analytically.

The correct classification is:

- old G197 internal modulus family as an independent coefficient after full recombination: **REMOVED / COMPRESSED**;
- old mass annihilated: **NO**;
- analytic nonfactorability obstruction removed: **NO**;
- purely one-for-one relabeling: **NO**;
- obstruction redistributed to a genuinely different cutoff boundary, whose macroscopic part is still giant-prime/nonfactorable: **YES**.

This reconciles Route106 with G226 without weakening either exact statement.

## 12. Final classification

- One-toggle identity and `log p` Möbius tail: **EXACT / PROVED**.
- Second-toggle cancellation and Route106 (106.7): **EXACT / PROVED for every real `R>=1`**.
- `omega=0` endpoint: **EXACT / `Q_R(1)=0`**.
- Prime-power exception: **EXACT / PROVED**.
- Repeated prime powers and nonsquarefree totals: **SAFE**, provided `D=rad(y)` is used only for the divisor cube and `y` remains in the logarithm.
- Canonical least/second-least and largest/second-largest fixed choices: **EXACT / NO DOUBLE COUNTING**.
- Cell-dependent dynamic prime choice without multiplicity correction: **NOT THE FIXED-TOGGLE PROOF**.
- Symmetric `kappa_R(c)` formula (106.10), including all coefficients: **EXACT / PROVED**.
- Squarefree simplification (106.11): **VALID ONLY FOR `y=D`**; misuse on nonsquarefree `y` is false.
- `kappa_R(c)>=2 => c<=R^2`: **EXACT / PROVED**.
- `c>R^2` boundary has unique crossing prime `P^+(c)`: **EXACT / PROVED**.
- Least-prime trichotomy: **EXACT / PROVED**.
- Giant-prime/low-radical collar: **EXACT / PROVED**, including repeated powers.
- Centered least-prime Buchstab stopping: **EXACT / UNIQUE**.
- Residual centered `mu(h)` eliminated by the stopping: **FALSE**; it is locally unavoidable.
- Route106 removes G197 internal `a`-cells after total-product recombination: **YES, in the exact algebraic sense**.
- Route106 removes the surviving analytic nonfactorability problem: **NO**.
- Any `N/log N` estimate for the final double boundary or centered boundary convolution: **OPEN**.
- Goldbach conjecture: **OPEN**.

Full provenance and derivations are in `outputs/G229/TRACE.md`.
