# G46 TRACE — hostile audit of Route013 one-hole extremizer

Date: 2026-08-28
LWS child: `goldbach-g46-260828`
Durable logical session: `s_c45bda4c1fc48f1e87520c68`
Active run used for this audit: `r_fcf7940390b2745cd47f216a`

## 0. Scope and protocol

Write scope was restricted to `outputs/G46`. I did not edit any shared synthesis, task, audit, literature, or formalization file. The shared protocol also asks for `audit/ACTIVITY.jsonl`, but the child-specific hard write scope forbids that shared write; therefore all child trace is preserved here instead.

No local Lean/lake compilation was run. No push was performed.

The child was bound with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g46-260828 --session-id s_c45bda4c1fc48f1e87520c68
```

and the LWS Goal plan was started successfully after one initial schema/safety-filter retry.

Read inputs:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G46.md`, SHA-256 `03a350ca109f84751ea5deee7c6c3ba485036b21a06025af0bc5dab36d20cbb0`.
- `synthesis/PARENT_ROUTE_013_one_hole_extremizer.md`, SHA-256 `db15c3df5d64eadccadec74393f4be08e50a7cb890a7905d953b42fec0c27651`.
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`, SHA-256 `fd1e9952719cc89fb19bc0ee4a96eabdd0a4d03c1be894fa53aa74e762d8c980`.
- `synthesis/PARENT_ROUTE_012_margin_support_coupling.md`, SHA-256 `cdca7894f5a466c55983941c8a03d1f71b4c5dd832baf688e89152ad0509460d`.
- repaired `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`, SHA-256 `56c910cee7b10da3cf75c4914817d32ed3beb73878b788d5b01aa1aef37e260c`.
- later, `outputs/G45/RESULT.md`, SHA-256 `2f7e5c1fa0c2703a7010b457f224ff99b4f420f0859e0665b39c8825a1f3ed42`, to incorporate the already-completed hostile correction to Route012's dyadic phase wording.

## 1. Re-derive the constrained support problem

For a finite set `D` of odd primes define

\[
a_p=\frac{p-1}{p-2},\qquad
b_p=1-\frac1{p(p-1)},\qquad
A_0=\prod_{p>2}b_p,
\]

and

\[
F(D)=2C_2\prod_{p\in D}a_p
\left(1-\frac{A_0}{\prod_{p\in D}b_p}\right).
\]

The missing-prime product is exactly

\[
A(D):=\frac{A_0}{\prod_{p\in D}b_p}
=\prod_{\substack{p>2\\p\notin D}}b_p.
\]

Fix an odd prime `q`. The least missing odd prime is `q` exactly when

\[
p<q\implies p\in D,\qquad q\notin D.
\]

The converse is literal: any finite support with those properties is realized by the even integer `2 prod_{p in D} p`. Prime powers do not alter `F`.

Thus

\[
M(q):=\inf_{D:\ p<q\Rightarrow p\in D,\ q\notin D}F(D)
\]

is the correct unconstrained-by-size support optimization problem.

No defect found here.

## 2. Re-derive the one-prime threshold

Let `p` be missing from a base support `D_0`, and put `A=A(D_0)`. Then

\[
\frac{F(D_0\cup\{p\})}{F(D_0)}
=a_p\frac{1-A/b_p}{1-A}.
\]

Because all factors are positive, addition is beneficial exactly when

\[
a_p(1-A/b_p)<1-A.
\]

Rearranging gives

\[
A>\frac{b_p(a_p-1)}{a_p-b_p}
=\frac{p^2-p-1}{p^2-2}
=:T_p.
\]

This independently reproduces Route010's threshold and direction.

For real `t>2`,

\[
T(t)=\frac{t^2-t-1}{t^2-2},
\]

and direct differentiation gives

\[
T'(t)=\frac{t^2-2t+2}{(t^2-2)^2}>0.
\]

Hence `T_p<T_r` whenever `p<r`.

## 3. Hostile audit of deletion-or-exchange

Take a constrained finite support `D` and an inversion

\[
q<p<r,\qquad p\notin D,\quad r\in D.
\]

Let `D_0=D\setminus\{r\}` and `A=A(D_0)`. Both `p` and `r` are missing from the common base `D_0`.

### Case A: deletion does not increase F

If

\[
F(D_0)\le F(D),
\]

delete `r`. The fixed-q constraint is preserved because only a prime `r>q` is removed.

### Case B: deletion increases F

If

\[
F(D_0)>F(D),
\]
then adding `r` to `D_0` was strictly beneficial. The exact threshold therefore gives

\[
A>T_r>T_p.
\]

The already-audited Route010 downward-exchange lemma, applied to the common base, gives

\[
F(D_0\cup\{p\})<F(D_0\cup\{r\})=F(D).
\]

Again the fixed-q constraint is preserved, since `q<p<r`.

### Equality case

The only delicate equality in Case A is

\[
F(D_0)=F(D),
\]
which is exactly the neutral-addition situation `A=T_r`. Deletion is then allowed and lowers support cardinality. In fact exchange would also be strict because `T_r>T_p`, but it is unnecessary.

Thus equality cannot create a cycle or invalidate the reduction.

### Termination measure

The parent note says “iterating finitely” but did not spell out a termination measure. One can use the lexicographic pair

\[
\left(|D\cap(q,\infty)|,\ \sum_{r\in D,\ r>q}\operatorname{rank}(r)\right).
\]

A deletion strictly lowers the first coordinate. An exchange `r -> p<r` preserves cardinality and strictly lowers the second coordinate. Both coordinates are nonnegative integers. Therefore the process terminates.

At termination there is no inversion above `q`: if any included `r>q` had a missing prime `p` with `q<p<r`, that would be an inversion. Hence the primes above `q` that remain form an initial segment. The terminal support is exactly

\[
D_{q,y}=\{p<q\}\cup\{q<p\le y\},
\]

with `y=q` allowed when no prime above `q` remains.

Conclusion: the support reduction survives. The constraint cannot be invalidated by repeated deletions because no operation touches a prime `<q` or inserts `q`.

## 4. Infimum versus minimum

For fixed `q`, along one-hole prefixes,

\[
F(D_{q,y})
=\frac{\mathfrak S_{\rm pref}(y)}{a_q}\left(1-b_qB_y^+\right),
\]

where

\[
B_y^+=\prod_{p>y}b_p,
\qquad
\mathfrak S_{\rm pref}(y)=2C_2\prod_{3\le p\le y}a_p.
\]

As `y->infinity`, `B_y^+->1`, so

\[
1-b_qB_y^+\to1-b_q=\frac1{q(q-1)}>0.
\]

Also Mertens gives

\[
\mathfrak S_{\rm pref}(y)\sim e^\gamma\log y.
\]

Therefore

\[
F(D_{q,y})\sim\frac{e^\gamma}{a_q q(q-1)}\log y\to\infty
\]

for fixed `q`. Since the sequence of prime cutoffs is discrete and diverges to infinity, it has a finite global minimum. Combined with the reduction, this proves

\[
M(q)=\min_yF(D_{q,y}).
\]

No monotonicity is needed for existence.

## 5. Exact prefix formula

For `D_{q,y}`, all odd primes `<=y` except `q` are present, so the missing primes are `q` and all primes `>y`. Hence

\[
A(D_{q,y})=b_qB_y^+.
\]

The singular factor is the full prefix with the forced `a_q` removed:

\[
\mathfrak S(D_{q,y})=\frac{\mathfrak S_{\rm pref}(y)}{a_q}.
\]

Thus

\[
F(D_{q,y})=
\frac{\mathfrak S_{\rm pref}(y)}{a_q}
\left(1-b_qB_y^+\right).
\]

This formula is exact.

If `p>q` is the next prime after the current cutoff, then immediately before adjoining `p`, the missing set is `q` together with all primes `>=p`. Writing

\[
B_p=\prod_{r\ge p}b_r,
\]

the current missing-prime product is exactly

\[
A=b_qB_p.
\]

Therefore the exact marginal criterion is

\[
\boxed{\text{adjoin }p\text{ lowers }F\iff b_qB_p>T_p.}
\]

No off-by-one error was found between `B_p` and `B_y^+`.

## 6. Uniform location of the marginal transition

Put

\[
\delta_q:=1-b_q=\frac1{q(q-1)}.
\]

For

\[
\tau_p:=1-B_p,
\]
PNT plus partial summation gives

\[
\tau_p\sim\sum_{r\ge p\atop r\text{ prime}}\frac1{r(r-1)}
\sim\frac1{p\log p}.
\]

The asymptotic is automatically uniform over all `p>=q` once `q` is large, because it is a one-variable limit as `p->infinity`. Also

\[
1-b_qB_p=\delta_q+\tau_p-\delta_q\tau_p.
\]

Finally

\[
1-T_p=\frac{p-1}{p^2-2},
\qquad
p(1-T_p)=1+O(1/p).
\]

### Below `(1-epsilon) q^2`

Fix `epsilon>0`. If

\[
q<p\le(1-\epsilon)q^2,
\]
then

\[
p\delta_q\le(1-\epsilon)\frac q{q-1}=1-\epsilon+o(1),
\]

while uniformly

\[
p\tau_p=O(1/\log p)=o(1).
\]

Therefore

\[
p(1-b_qB_p)\le1-\epsilon+o(1)<p(1-T_p)
\]

for all sufficiently large `q`, uniformly throughout the range. Hence

\[
b_qB_p>T_p.
\]

### Above `(1+epsilon) q^2`

This side is even cleaner. For `p>2`,

\[
1-T_p<1/p.
\]

If

\[
p\ge(1+\epsilon)q^2,
\]
then

\[
\delta_q=\frac1{q(q-1)}>\frac1{q^2}>\frac1p>1-T_p.
\]

Thus

\[
1-b_qB_p\ge\delta_q>1-T_p,
\]
so

\[
b_qB_p<T_p.
\]

The harmful-above-window statement does not actually need PNT once the `(1+epsilon)q^2` separation is imposed.

Conclusion: the `p~q^2` threshold is correct as an asymptotic fixed-epsilon statement.

## 7. Gap in the written cutoff argument and repair without transition monotonicity

The parent note jumps from the two uniform marginal statements to

\[
y_q=(1+o(1))q^2
\]
without explicitly handling the possibility that the minimizing cutoff sits just below the lower window and the next prime jumps into the transition window. This is a minor omitted bridge, not a counterexample.

A fixed-proportion argument repairs it and does not need shrinking prime-gap estimates.

Fix `epsilon>0`.

### Upper bound

If a minimizing cutoff `y_q>(1+epsilon)q^2`, then its last included prime `r=y_q` satisfies the harmful-addition criterion. Removing `r` therefore strictly lowers `F`, contradiction. Thus for large `q`,

\[
y_q\le(1+\epsilon)q^2.
\]

### Lower bound

Apply the beneficial statement with `epsilon/2`. Suppose

\[
y_q<(1-\epsilon)q^2.
\]

By PNT there is, for all sufficiently large `q`, at least one prime in the fixed-proportion interval

\[
((1-\epsilon)q^2,(1-\epsilon/2)q^2].
\]

Starting from the minimizing prefix, adjoin successive missing primes until reaching any such prime. Every prime adjoined is at most `(1-epsilon/2)q^2`, so every addition is beneficial by the uniform marginal theorem. The total value strictly decreases, contradiction.

Hence

\[
y_q\ge(1-\epsilon)q^2.
\]

Since `epsilon` is arbitrary,

\[
\boxed{y_q=(1+o(1))q^2.}
\]

This proof uses no monotonicity of `b_qB_p-T_p` inside the transition window.

## 8. Leading constant `2 e^gamma`

There is an exact useful cancellation:

\[
\mathfrak S_{\rm pref}(y)
=\left(\prod_{p\le y}\frac p{p-1}\right)
\left(\prod_{p>y}\left(1-\frac1{(p-1)^2}\right)\right).
\]

Hence Mertens and absolute convergence of the second tail give

\[
\mathfrak S_{\rm pref}(y)=e^\gamma\log y\,(1+o(1)).
\]

At a minimizing cutoff `y_q=(1+o(1))q^2`,

\[
\log y_q=2\log q+o(1),
\qquad
\frac1{a_q}=1+o(1).
\]

Also

\[
1-B_{y_q}^+\sim\frac1{y_q\log y_q}
=O\left(\frac1{q^2\log q}\right),
\]
while

\[
1-b_q=\frac1{q(q-1)}\sim\frac1{q^2}.
\]

Therefore

\[
1-b_qB_{y_q}^+\sim\frac1{q^2},
\]

and

\[
\boxed{M(q)\sim2e^\gamma\frac{\log q}{q^2}.}
\]

No factor-of-two error was found.

## 9. Sharper second-order term

The task asked for a sharper term only if rigorous. There is one that does not require a second-order determination of the cutoff.

Use a standard strong form of Mertens' prime-product theorem, obtainable from the classical zero-free-region PNT and available explicitly in Dusart's estimates, to get

\[
\prod_{p\le x}\left(1-\frac1p\right)^{-1}
=e^\gamma\log x+o(1).
\]

For example, Dusart's explicit product estimates are much stronger than needed (relative error of order `1/log^3 x` in the quoted theorem range). Since

\[
\prod_{p>y}\left(1-\frac1{(p-1)^2}\right)=1+O\left(\frac1{y\log y}\right),
\]
we obtain

\[
\frac{\mathfrak S_{\rm pref}(y_q)}{a_q}
=2e^\gamma\log q+o(1).
\]

For the margin, PNT tail asymptotics and `y_q/q^2->1` give

\[
q^2(1-B_{y_q}^+)
=\frac1{2\log q}+o\left(\frac1{\log q}\right).
\]

Also

\[
q^2(1-b_q)=1+O(1/q),
\]

and the cross term is negligible. Hence

\[
q^2(1-b_qB_{y_q}^+)
=1+\frac1{2\log q}+o\left(\frac1{\log q}\right).
\]

Multiplying yields the stronger expansion

\[
\boxed{
q^2M(q)=2e^\gamma\log q+e^\gamma+o(1)
}
\]

or equivalently

\[
\boxed{
M(q)=\frac{2e^\gamma\log q+e^\gamma+o(1)}{q^2}.
}
\]

The `+e^gamma` term comes from the missing-prime tail above the optimal cutoff. It does not require locating `y_q` to relative precision `1/log q`.

I did not promote a sharper formula for `y_q` itself. Formally the marginal crossover suggests

\[
p=q^2\left(1-\frac1{2\log q}+o(1/\log q)\right),
\]

but turning that into an equally sharp global cutoff theorem requires an additional short-interval prime-existence input and extra bookkeeping. It is unnecessary for the second-order expansion of `M(q)`.

## 10. Compatibility with Route010

There is no contradiction with the global primorial extremizer.

For a global primorial-like worst support under `N<=X`, the least missing prime satisfies roughly

\[
q\asymp\log X.
\]

Then the one-hole constrained lower bound has size

\[
M(q)\asymp\frac{\log\log X}{(\log X)^2},
\]
which is much smaller than Route010's global floor

\[
\frac{e^\gamma}{\log X}.
\]

So the global branch wins in that regime.

Conversely, a canonical integer realizing the constrained near-minimizer `D_{q,y_q}` has

\[
\log N\sim y_q\sim q^2.
\]

Route010 then gives only a global floor of order `e^gamma/q^2`, while the forced q-hole costs the larger

\[
2e^\gamma\log q/q^2.
\]

The two optimization problems have different constraints and are compatible.

## 11. Compatibility with Route012/G45 and the `4 e^gamma log 2` block constant

G45's completed hostile audit found that Route012's exact dyadic geometry should use the actual number

\[
J_q=
\max\left(0,
\left\lceil\log_2H_0\right\rceil
-\left\lfloor\log_2(q/2)\right\rfloor-1
\right)
\]

of low dyadic blocks satisfying `H<H0` and `2H>q`. Merely having `q<2H0` does not guarantee a power-of-two block exists because of dyadic phase. If `J_q=0`, however, the Route010 negative counterexample baseline and repaired Route011 high-block smallness are already incompatible, so a hypothetical sufficiently large counterexample forces `J_q>=1`.

With that wording correction, the one-hole improvement inserts

\[
F(N)\ge(2e^\gamma-o(1))\frac{\log q}{q^2}
\]

into the same pigeonhole argument.

If

\[
q=q(N)\to\infty,\qquad \log q=o(\log N),
\]
then

\[
H_0=\sqrt N(\log N)^R
\]
with fixed `R`, so

\[
J_q\le\frac{\log(2H_0/q)}{\log2}+O(1)
=\left(\frac1{2\log2}+o(1)\right)\log N.
\]

When the one-hole branch dominates, a counterexample therefore forces some remaining block with

\[
\boxed{
\mathcal E_{\triangle,H}(N)
\le-\left(4e^\gamma\log2-o(1)\right)
\frac{N\log q}{q^2\log N}.
}
\]

Thus the `4 e^gamma log 2` constant is correct under the same Route010/011/012 counterexample-decomposition inputs, with G45's actual-positive-`J_q` wording. Dyadic phase changes only `O(1)` blocks and cannot alter the leading constant in the stated `log q=o(log N)` regime.

For fixed `q`, the exact positive `M(q)` and `J_q~log N/(2log2)` give a block `<=-c_qN/log N`.

## 12. Finite falsification searches

A reproducible script is saved as `outputs/G46/audit_checks.py`.

### 12.1 Truncated Euler products

Exploratory products through `5,000,000` primes gave

- truncated `A0 = 0.7479116363726876`;
- truncated `C2 = 0.6601618239094587`.

The saved script uses cutoff `1,000,000`; these products are only numerical evidence and converge from nearby values. Exact transition primes are sensitive to the omitted tail, so no finite crossing value is used in a proof.

### 12.2 Exhaustive supports

For all supports formed from odd primes `<=43`, subject to fixed least-missing prime `q` in `{3,5,7,11,13}`, exhaustive search found the minimum at a one-hole prefix in every case.

Representative minimizing supports in the finite universe:

- `q=3`: empty odd support;
- `q=5`: `{3,7,11}`;
- `q=7`: `{3,5,11,13,17,19,23,29,31}`;
- `q=11`: `{3,5,7,13,17,19,23,29,31,37,41,43}`;
- `q=13`: `{3,5,7,11,17,19,23,29,31,37,41,43}`.

These are finite-universe checks only.

### 12.3 Repeated deletion/exchange

Five hundred seeded random constrained supports using primes `<=53` were descended by the literal two-case algorithm. There were

- `993` deletions;
- `1038` exchanges;
- maximum `10` operations in a tested descent;
- zero nonincrease failures;
- zero fixed-q constraint failures;
- every terminal support was a one-hole prefix.

### 12.4 Threshold window

With epsilon `0.1`, the finite scan deliberately checked whether the asymptotic qualifier is needed.

- `q=47` and `q=97` have harmful additions still below `0.9 q^2` (first examples near `1913` and `8387` respectively).
- `q=199,307,499` showed no such low-window failure in the scan.
- no beneficial additions were found above `1.1 q^2` for any of those tested q.

This is consistent with “for fixed epsilon, all sufficiently large q”; it would refute any claim that the `0.9q^2` bound already holds uniformly for all modest q.

### 12.5 Marginal sign changes

For every prime `q<=199`, scanning next primes through `1.3q^2` with a truncated tail found

- exactly one beneficial-to-harmful sign change for 44 q-values;
- no multiple sign change;
- `q=3` had no sign change in the scanned range.

This is evidence only; the proof above does not assume monotonicity.

### 12.6 Cutoff and constant trend

A larger exploratory product cutoff (`10,000,000`) gave approximate minimizing ratios

\[
y_q/q^2\approx
0.8633,0.8903,0.9078,0.9163,0.9243
\]

for `q=47,97,199,307,499`, respectively, moving toward `1` from below. Truncating the infinite `b_p` tail makes the computed margin slightly too small and can move the exact crossing by several primes; this is why these values are not treated as certified finite minima.

The same scans were qualitatively consistent with the refined expansion `q^2M(q)-2e^gamma log q -> e^gamma`, but convergence is slow and tail truncation is visible, so the second-order result is justified analytically, not numerically.

## 13. Failed/harness exploration preserved

Two non-mathematical failures occurred and were not silently discarded.

1. An initial random-descent script printed a supposed `VIOL` for `q=3` ending at the empty above-q support. The mathematical descent had only decreased `F`; the failure came from a checker bug that incorrectly compared an empty final prefix against the entire infinite candidate list. The empty above-q support is the valid cutoff `y=q`. The corrected checker explicitly treats it as a one-hole prefix.
2. A subsequent oversized stress script timed out after about 67 seconds because it repeatedly recomputed full support products inside nested inversion loops. It produced no mathematical counterexample. The implementation was replaced by the saved bounded script, which completed and passed.

The saved final run printed

```text
all G46 finite falsification checks passed
```

## 14. Literature check used only for the second-order error strength

A web literature check located Pierre Dusart's author publication page and the paper

Pierre Dusart, “Explicit estimates of some functions over primes,” *The Ramanujan Journal* 45 (2018), 227–251, DOI `10.1007/s11139-016-9839-4`.

Later literature explicitly cites Dusart Theorem 5.9 for a Mertens-product relative error of order `1/log^3 x` above an explicit threshold, which is far stronger than the `o(1/log x)` relative error needed here. The second-order derivation can alternatively be based on the classical zero-free-region PNT error.

No novelty claim is made for this analytic input.

## 15. Trace disposition

No support inversion counterexample, cutoff-scale counterexample, factor-of-two error, or dyadic leading-constant error was found.

The only substantive editorial correction is to make the lower-cutoff contradiction explicit with a fixed-proportion prime interval, and to inherit G45's actual-`J_q` dyadic-phase wording. A new rigorously supported second-order expansion for `M(q)` is recorded in `RESULT.md`.
