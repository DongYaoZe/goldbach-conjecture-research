# G204 RESULT — one-switch absolute sieve reaches exactly `N/log N`, not smaller

**Classification:** `proved_lemma` for the `N/log N` absolute upper bound; `open` for any extra logarithmic saving. No Goldbach closure.

## Verdict

For the complete balanced-semiprime physical cell
\[
q_1q_2b+p_1p_2d=N,
\qquad
q_i,p_i\asymp N^{t/2}\ \text{prime},
\qquad
b,d\asymp N^{1-t},
\]
with fixed smooth share weights and `log b log d`, and
\[
\frac{17}{33}<t<\frac9{17},
\]
there is a simple unconditional switching argument giving
\[
\boxed{S_{\rm phys}(N,t)\ll \frac{N}{\log N}}
\]
uniformly for every fixed even `N`.

I do **not** find a legal standard Selberg/Brun/beta/DHR argument that improves this to
\[
N/\log^{1+\eta}N
\]
for any fixed `eta>0`. The obstruction is exactly one missing prime-density logarithm. A formal 4-dimensional sieve would give that logarithm only **after** one supplies a new level-of-distribution estimate for the fixed-target product congruence; the sieve machinery itself does not provide it.

So G204 does **not** delete Route098's balanced-semiprime residual by an absolute upper bound.

## 1. Scales

Put
\[
Q=N^{t/2},\qquad A=Q^2=N^t,\qquad B=N^{1-t}.
\]
The physical weights satisfy
\[
\log b\log d\asymp (\log N)^2.
\]
Thus an unweighted `N/log^4 N` cell would become weighted `N/log^2 N`, while an unweighted `N/log^3 N` bound becomes exactly weighted `N/log N`.

## 2. Direct full-semiprime modulus: the endpoint error is power too large

Fix `a=q1q2`, `c=p1p2`, generically `(a,c)=1`. Then `b` occupies one residue class modulo `c`, so
\[
\#b\le B/c+1.
\]
The `B/c` term sums to the expected
\[
\ll N/\log^4 N.
\]
But because `c\asymp A>B`, the `+1` term sums to
\[
\ll A^2/\log^4N
= N^{2t}/\log^4N,
\]
a factor
\[
\boxed{N^{2t-1}}
\]
too large. In this corridor the power gap runs from `N^(1/33)` to `N^(1/17)`.

Hence a direct Brun–Titchmarsh-style sum over the whole semiprime modulus is not enough.

## 3. One-factor switching: rigorous `N/log^3 N` unweighted

Fix the two `q` primes and one labelled `p1` prime. Let `a=q1q2`. Unless `p1|a`, every representation has
\[
ab\equiv N\pmod{p_1}.
\]
Since
\[
B/Q=N^{1-3t/2}\ge N^{7/34},
\]
there are
\[
\ll B/p_1+1
\]
possible `b` values.

For each such `b`,
\[
M=(N-ab)/p_1=p_2d.
\]
The number of target-scale prime divisors `p2\asymp Q` of a fixed `M` is `O(1)`; asymptotically it is at most two, because three such primes would force exponent `3t/2`, larger than `1-t/2` for every `t>1/2`. Once `p2` is selected, `d` is determined.

Therefore
\[
\begin{aligned}
R_{\rm gen}
&\ll
\frac{Q^2}{\log^2N}
\left(
B\sum_{p_1\asymp Q}\frac1{p_1}
+\#\{p_1\asymp Q\}
\right)\\
&\ll
\frac{Q^2B}{\log^3N}
+rac{Q^3}{\log^3N}\\
&\ll
\boxed{\frac{N}{\log^3N}},
\end{aligned}
\]
because `Q^2B=N` and `Q^3=N^(3t/2)\le N^(27/34)`.

If `p1|a`, then the shared large prime must divide `N`. There are only `O_t(1)` such primes, and the corresponding family is
\[
\ll QB/\log N=N^{1-t/2}/\log N,
\]
power-smaller. The same observation handles common large gcd factors between the two semiprime products. Prime-factor ordering changes only a fixed multiplicity.

Multiplying by the two additive logarithms yields the proved physical bound
\[
\boxed{S_{\rm phys}(N,t)\ll N/\log N}.
\]

## 4. Exact fourth-log obstruction

After the first switch write `b=b0+p1 j`. Then
\[
M_j=M_0-aj,
\qquad
J\asymp B/Q=N^{1-3t/2}.
\]
The remaining prime has size `p2\asymp Q=N^(t/2)`, hence
\[
\boxed{Q/J=N^{2t-1}>1}.
\]
For fixed `p2`,
\[
\#\{j\asymp J:p_2|M_j\}\le J/p_2+1.
\]
Summing over `p2\asymp Q` gives
\[
\ll J/\log N+Q/\log N.
\]
The desired `J/log N` is present, but the endpoint error is larger by the fixed power `Q/J=N^(2t-1)`.

Pointwise divisor multiplicity improves the bad `Q/log N` term to `O(J)`, but that improvement **removes exactly the desired final `1/log N`**. Thus the standard absolute information offers a sharp choice:

- keep the fourth prime harmonic sum and lose the power `N^(2t-1)`; or
- use the deterministic `O(1)` large-prime-divisor bound and lose one logarithm.

The latter gives the optimal elementary switching bound above.

Equivalently, after switching one needs a genuinely averaged estimate for
\[
p_2d\equiv M_0\pmod{q_1q_2},
\qquad p_2\asymp Q,\ d\asymp B,
\]
with prime `p2` and all outer prime families restored. This is an incomplete product/inverse-residue distribution theorem, not a formal consequence of Selberg or beta sieve.

## 5. What a genuine 4-dimensional sieve would require

The four prime coordinates do have generic local sieve dimension `4`: for a small prime `ell\nmid N`, the survival proportion is
\[
1-4/\ell+O(\ell^{-2}).
\]
If one could prove a power-level remainder estimate for the exact fixed-target solution sequence, then a 4-dimensional Selberg/DHR sieve would give four prime logs and hence a weighted `\ll N/log^2 N` bound (up to harmless factors such as powers of `log log N` from omitting `ell|N`).

But that power-level statement is precisely the missing analytic input. The second-switch calculation above shows where the naive remainder fails: its endpoint contribution is a power `N^(2t-1)` above the expected local main term.

Therefore the sieve **dimension is not the obstruction**; the missing distribution level is.

## 6. Relation to Routes093/097/098

- Route097's Maynard corridor does not cover this balanced-semiprime modulus anatomy.
- Route098 correctly isolates this cell as a residual.
- Route093 is not used to cancel anything here: G204 bounds the complete positive physical cell directly.
- The new absolute bound is useful bookkeeping (`N/log N`) but is not small enough to delete the cell from a Goldbach-scale argument requiring `o(N/log N)`.

## 7. Exact status

- Formal sieve dimension: **4**.
- Direct full-semiprime AP bound: **fails by the power `N^(2t-1)` in the `+1` endpoint term**.
- One-factor switching: **works uniformly**.
- Unweighted complete-cell upper bound proved here: `O(N/log^3 N)`.
- With `log b log d`: **`O(N/log N)`**.
- Extra `1/log` required for G204 success: **not supplied by current standard absolute sieve**.
- Sufficient new input: an averaged prime-times-dense product-progression estimate recovering `J/log N` when `J=N^(1-3t/2)<Q=N^(t/2)` and the modulus is `q1q2\asymp N^t`.
- Positive theorem `N/log^{1+eta}N` on a nonempty interval: **NOT OBTAINED**.
- Goldbach closure: **NO**.
