# G45 TRACE — hostile audit of Route012 margin-support coupling

Date: 2026-08-28
LWS child: `goldbach-g45-260828`
Durable session: `s_61cab911c8507f613039015e`

Scope: adversarially audit `synthesis/PARENT_ROUTE_012_margin_support_coupling.md`, assuming the already-audited Route010 counterexample baseline and the repaired coprimality-aware Route011 high-`k` lemma. Only `outputs/G45` is written. No Lean/lake command and no push.

## 0. Inputs read

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G45.md`
- `synthesis/PARENT_ROUTE_012_margin_support_coupling.md`
- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md` (repaired parent version)
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `outputs/G43/RESULT.md`
- `outputs/G44/RESULT.md`

The shared worktree already contained many unrelated modified/untracked files from parallel children. `outputs/G45` did not exist at start. I treated all shared state as immutable.

## 1. Re-derive `F(N) >= L(q)` and attack the `p=2` convention

Let

\[
q=q(N)=\min\{p>2:p\text{ prime},\ p\nmid N\}.
\]

Put, for odd primes,

\[
a_p=\frac{p-1}{p-2},\qquad
b_p=1-\frac1{p(p-1)},\qquad
c_p=1-\frac1{(p-1)^2}.
\]

Then

\[
\mathfrak S(N)=2C_2\prod_{p\mid N,p>2}a_p,
\qquad C_2=\prod_{p>2}c_p,
\]
and

\[
\mathcal A(N)=\prod_{p\nmid N,p>2}b_p.
\]

Because every odd prime `p<q` divides `N`,

\[
\mathfrak S(N)\ge S_0(q):=2C_2\prod_{3\le p<q}a_p.
\]

Because `q` is one of the missing primes, `b_q` occurs in `A(N)`, while every other factor is in `(0,1)`. Hence

\[
\mathcal A(N)\le b_q,
\qquad
1-\mathcal A(N)\ge1-b_q=\frac1{q(q-1)}.
\]
Therefore

\[
F(N)=\mathfrak S(N)(1-\mathcal A(N))\ge
\frac{S_0(q)}{q(q-1)}=L(q).
\]

### `p=2` attack

The local identity is only for odd primes:

\[
c_pa_p=\frac p{p-1}.
\]

Thus

\[
2C_2\prod_{3\le p<q}a_p
=2\prod_{3\le p<q}\frac p{p-1}\prod_{p\ge q}c_p.
\]

The leading `2` is exactly the `p=2` Mertens factor, so

\[
2C_2\prod_{3\le p<q}a_p
=\left(\prod_{p<q}\frac p{p-1}\right)
\left(\prod_{p\ge q}c_p\right).
\]

No undefined `c_2` is being used. This was the main product-convention trap; it survives.

Mertens gives the first product `~e^gamma log q`; absolute convergence gives the tail product `->1`. Since `q(q-1)~q^2`,

\[
L(q)\sim e^\gamma\frac{\log q}{q^2}.
\]

Finite checks in `audit_checks.py` numerically verify the exact identity and show `L(q)q^2/log q -> e^gamma` for primes up to `10007`.

## 2. A genuine exact strengthening of `L(q)`

Route012 obtains `L(q)` by separately minimizing the singular-series factor and the missing-prime margin. Those minima cannot be attained simultaneously by a finite support. This yields a small but rigorous q-only improvement.

Define

\[
B_{>q}:=\prod_{p>q}b_p,
\qquad
B_q:=b_qB_{>q}=\prod_{p\ge q}b_p.
\]

Let

\[
E=\{p>q:p\mid N\},\quad
X=\prod_{p\in E}a_p,\quad
Y=\prod_{p\in E}b_p^{-1}.
\]

Then exactly

\[
\mathfrak S(N)=S_0(q)X,
\qquad
\mathcal A(N)=B_qY.
\]

For each odd prime `p`,

\[
a_pb_p=\frac{p^2-p-1}{p(p-2)}>1,
\]
so `X>=Y`. Also `E` is finite, while infinitely many primes exceed `q`, hence

\[
1\le Y<\frac1{B_{>q}}.
\]

Moreover `B_q>1/2`: indeed

\[
B_q\ge B_3=\prod_{p\ge3}\left(1-\frac1{p(p-1)}\right)
\ge1-\sum_{p\ge3}\frac1{p(p-1)}>\frac12,
\]
where the last strict inequality follows by domination by all integers `n>=3`, whose telescoping sum is exactly `1/2`, with composites omitted in the prime sum.

Thus for `g(y)=y(1-B_qy)`,

\[
g'(y)=1-2B_qy<0\qquad(y\ge1).
\]
Hence

\[
\begin{aligned}
F(N)/S_0(q)
&=X(1-B_qY)\\
&\ge Y(1-B_qY)\\
&>\lim_{y\uparrow1/B_{>q}}y(1-B_qy)\\
&=\frac{1-b_q}{B_{>q}}.
\end{aligned}
\]

Therefore the stronger exact inequality is

\[
\boxed{
F(N)>\frac{L(q)}{B_{>q}}>L(q).
}
\]

Since `B_{>q}->1`, this does not change the main asymptotic `e^gamma log q/q^2`.

### Failed attempt at a much stronger q-only factor

A primorial-with-one-hole numerical scan (all primes `<q` present, `q` absent, all primes `q<p<=y` present) suggests the best such supports occur near `y~q^2` and have `F/L` around `2` for growing q. Examples from the reproducible script:

- `q=31`: best scanned `y=797`, `F/L≈2.1177`;
- `q=101`: best scanned `y=9127`, `F/L≈2.1459`.

This suggests that the true infimum conditioned on least missing prime `q` may be asymptotically about `2L(q)`, but I did **not** prove the required global support rearrangement. I therefore do not promote this heuristic.

## 3. Exact support exclusion, including even and composite k

Assume `(k,N)=1` and `k>1`.

Because `N` is even, `k` cannot be even: otherwise `2|(k,N)`. Thus `k` is odd. Let `r` be any prime divisor of `k`. Then `r>2`. If `r<q`, the definition of `q` implies `r|N`, contradicting `(k,N)=1`. Therefore every prime divisor of `k` is at least `q`, i.e.

\[
P^-(k)\ge q,
\qquad
k\ge q.
\]

This covers composite `k` automatically. No hidden even-`k` exception exists.

Finite exhaustive checks for even `N<500` and `k<500` found no violation.

## 4. Primorial divisibility and PNT consequence

Since `N` is even and every odd prime below `q` divides `N`, the distinct-prime product satisfies exactly

\[
\prod_{p<q}p=2\prod_{3\le p<q}p\mid N.
\]

Hence

\[
\vartheta(q^-)=\sum_{p<q}\log p\le\log N.
\]

If `q->infinity`, PNT gives `theta(q^-)=q+o(q)`, whence

\[
q\le(1+o(1))\log N.
\]

If `q` stays bounded while `N->infinity`, the same displayed conclusion is trivial. Thus the Route012 statement is valid along arbitrary large-`N` sequences. The `+O(1)` in the parent note is unnecessary; with the convention `theta(q^-)=sum_{p<q}log p`, the divisibility gives the inequality exactly.

Finite checks for every even `N<5000` verified the exact divisibility.

## 5. Uniform combination of Route010 and repaired Route011 errors

Accepted audited inputs:

1. Counterexample baseline (Route010/G43):
\[
\mathcal E_\triangle(N;\alpha)
\le -(F(N)-o(1/\log N))N.
\]
Uniformly,
\[
F(N)\ge(e^\gamma-o(1))/\log N.
\]
Therefore
\[
\mathcal E_\triangle(N;\alpha)\le-(1-o(1))F(N)N.
\]
The relative `o(1)` is uniform in the support parameter `q` because the denominator has the global `1/log N` floor.

2. Repaired Route011/G44: for every fixed requested `A` there is fixed `R(A)` and, after choosing fixed Route006 `L>R(A)`, every block with
\[
H\ge H_0:=\sqrt N(\log N)^{R(A)}
\]
satisfies
\[
\mathcal E_{\triangle,H}=O_A(N/\log^A N).
\]

The number of dyadic blocks between `H0` and `K~sqrt(N)(log N)^L` is actually `O(log log N)` for fixed `L,R`, and certainly `O(log N)`. Thus for a fixed sufficiently large `A` (e.g. `A>=4` is ample),

\[
\sum_{H\ge H_0}\mathcal E_{\triangle,H}
=o(N/\log N)=o(F(N)N)
\]
uniformly in `q`.

The `k=1` discrepancy is exactly zero. Hence the whole negative counterexample mass, up to `o(FN)`, must come from low blocks intersecting the support `k>=q`.

No circular dependence appears: choose `A`, then `R(A)`, then fixed `L>R(A)` before letting `N->infinity`.

## 6. Exact dyadic geometry and endpoint attack

Use dyadic lower endpoints `H=2^j`, `j>=1`, with blocks `[H,2H)`. A low block is not Route011-controlled when `H<H0`. By the support result it is identically empty if `2H<=q`, because the right endpoint is open. Therefore the potentially relevant low blocks are exactly those satisfying

\[
q/2<H<H_0.
\]

The exact count is

\[
\boxed{
J_{\rm act}(q,H_0)
=\max\left(0,
\left\lceil\log_2H_0\right\rceil
-\left\lfloor\log_2(q/2)\right\rfloor-1
\right).
}
\]

Consequently

\[
J_{\rm act}\le \log_2(2H_0/q)+O(1).
\]

This validates the factor `2` in Route012.

### Endpoint correction to the prose

`q<2H0` does **not by itself** guarantee a nonempty relevant dyadic block, because there may be no power of two in the open interval `(q/2,H0)`. Example: `H0=100`, `q=199`; then `q<2H0` but no dyadic `H<100` has `2H>199`.

This is not a counterexample to the route. It only means the clean statement must define `J_q` as the actual count above. If `J_q=0`, then all low blocks are empty and all high blocks are `o(FN)`, contradicting the counterexample baseline. Therefore any actual counterexample automatically has `J_q>=1`.

The parent regime `q>=2H0` is a sufficient but not necessary contradiction regime. The exact dyadic-phase contradiction threshold can occur earlier.

The endpoint grid in `audit_checks.py` verifies the exact floor/ceiling formula and the strict `2H>q` condition.

## 7. Re-derive the support-coupled witness

Let `R` be the set of actual relevant low dyadic blocks. From Sections 5–6,

\[
\sum_{H\in R}\mathcal E_{\triangle,H}
\le-(1-o(1))F(N)N.
\]

If `R` were empty, this is impossible. Thus for a hypothetical sufficiently large counterexample `J_q=|R|>=1`. Averaging gives some `H in R` with

\[
\boxed{
\mathcal E_{\triangle,H}
\le-(1-o(1))\frac{F(N)N}{J_q}.
}
\]

If one uses any deterministic upper bound `J_q^+>=J_q`, the weaker but still valid conclusion is `E_H<=-(1-o(1))FN/J_q^+`.

Combining Route010 with Route012's local branch yields

\[
F(N)\ge\max\left\{(e^\gamma-o(1))/\log N,\,L(q)\right\},
\]
and one may replace `L(q)` by the slightly stronger `L(q)/B_{>q}` from Section 2.

## 8. Regime checks and constants

### Fixed q

For fixed `q`, `L(q)>0` and

\[
J_q=\frac{\log N}{2\log2}+O(\log\log N),
\]
so some block satisfies

\[
\mathcal E_{\triangle,H}\le-c_q\frac N{\log N}
\]
for some `c_q>0`. In fact the leading constant obtainable from `L(q)` is `2L(q)log2` up to `1+o(1)`.

### Moderately growing q

If

\[
q^2/\log q=o(\log N),
\]
then `L(q)>>1/log N` and automatically `log q=o(log N)`. Hence

\[
J_q\sim\frac{\frac12\log N-\log q}{\log2}
\sim\frac{\log N}{2\log2},
\]
and

\[
|\mathcal E_{\triangle,H}|\gg
\frac{N\log q}{q^2\log N}.
\]

### Primorial-like q

If `q~log N`, the local `L(q)` branch is only about `loglog N/log^2 N`, smaller than the global Route010 floor `e^gamma/log N`. Also `log q=o(log N)`, so

\[
J_q\sim\frac{\log N}{2\log2}.
\]
Thus the Route010 branch yields

\[
\mathcal E_{\triangle,H}
\le-(2e^\gamma\log2-o(1))\frac N{\log^2N}.
\]

The constant survives. Dyadic phase changes only `O(1)` blocks and cannot perturb the leading constant.

## 9. Search for divisor-support counterexamples

`audit_checks.py` performs:

- the exact `p=2` Euler-product identity check;
- 255 finite odd-prime supports from the first eight odd primes against `F>=L(q)` and the strengthened bound (numerical corroboration only for the infinite constants);
- exhaustive support exclusion for even `N<500`, `k<500`;
- exact primorial divisibility for even `N<5000`;
- dyadic endpoint/count checks on a grid including `2H=q`-type boundaries;
- primorial-with-one-hole scans probing joint sharpness.

No mathematical counterexample was found.

### Recorded failed computational attempt

An earlier exploratory one-hole scan recomputed all support products from scratch up to two million and timed out after about one minute. It produced no result and was replaced by an incremental product scan.

The first run of the saved `audit_checks.py` also failed with `StopIteration` when all eight test primes were selected, because the finite list then contained no missing prime. This was a harness endpoint error, fixed by skipping that all-selected mask. The corrected run ends with `all G45 finite audit checks passed`.

## 10. Provisional disposition before final write-up

- `F(N)>=L(q)`: survives, exact.
- `L(q)~e^gamma log q/q^2`: survives; `p=2` convention correct.
- support exclusion including even/composite `k`: survives.
- primorial divisibility and `q<=(1+o(1))log N`: survives.
- Route010 + repaired Route011 error aggregation: survives uniformly.
- dyadic factor `2` and logarithmic count: survives.
- prose implication `q<2H0` => at least one relevant block: false if read literally; correct by defining exact `J_q`, with `J_q=0` giving an even stronger contradiction.
- support-coupled pigeonhole witness: survives for `J_q>=1`; a counterexample forces that condition automatically.
- fixed-q and primorial-like scales/constants: survive.
- exact baseline can be strengthened to `F(N)>L(q)/B_{>q}`; improvement is lower-order as `q->infinity`.
- no actual divisor-support counterexample found.
