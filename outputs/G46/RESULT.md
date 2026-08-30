# G46 RESULT — hostile audit of Route013 one-hole extremizer

Date: 2026-08-28
LWS child: `goldbach-g46-260828`
Durable session: `s_c45bda4c1fc48f1e87520c68`

## Verdict

**ROUTE013 SURVIVES HOSTILE AUDIT WITH TWO WORDING/PROOF-BRIDGE REPAIRS AND ONE SHARPER ASYMPTOTIC.**

I found no counterexample to the one-hole support reduction, exact prefix formula, marginal threshold, `p~q^2` transition, leading constant `2e^gamma`, compatibility with Route010, or the `4e^gamma log 2` support-coupled dyadic constant.

Two points should be stated more carefully in the parent synthesis:

1. The deduction `y_q=(1+o(1))q^2` needs one explicit bridge on its lower side: if a minimizer were below `(1-epsilon)q^2`, use PNT to choose a prime in the fixed-proportion interval `((1-epsilon)q^2,(1-epsilon/2)q^2]` and adjoin successive primes, all of which are beneficial. This avoids assuming any monotonicity inside the transition window.
2. Route013 should inherit G45's correction to Route012's dyadic wording: use the actual positive block count `J_q`. The inequality `q<2H0` alone does not guarantee that a power-of-two block exists because of dyadic phase; if the actual `J_q=0`, a counterexample is already impossible after high-block removal. This does not change the leading `4e^gamma log2` constant in the regime where Route013 uses it.

A sharper asymptotic follows from the same argument plus a standard strong Mertens-product error:

\[
\boxed{
M(q)=\frac{2e^\gamma\log q+e^\gamma+o(1)}{q^2}.
}
\]

The original main term is therefore correct.

This remains a structural necessary-condition theorem for a hypothetical Goldbach counterexample. It is not a proof of Goldbach.

## 1. Constrained support problem is correct

For a finite odd-prime support `D`, define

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

The missing-prime Euler product is

\[
A(D)=\prod_{\substack{p>2\\p\notin D}}b_p.
\]

Fix an odd prime `q`. The condition that `q` is the least missing odd prime is exactly

\[
p<q\Longrightarrow p\in D,
\qquad q\notin D.
\]

Conversely every finite support satisfying these conditions is realized by an even integer, for instance

\[
2\prod_{p\in D}p.
\]

Prime powers do not affect `F`. Thus

\[
M(q):=
\inf_{D:\ p<q\Rightarrow p\in D,\ q\notin D}F(D)
\]

is the correct constrained support problem.

**Classification: proved_lemma.**

## 2. Exact one-prime threshold

If `p` is missing from a base support and the current missing-prime product is `A`, then

\[
\frac{F(D\cup\{p\})}{F(D)}
=a_p\frac{1-A/b_p}{1-A}.
\]

Therefore adjoining `p` lowers `F` exactly when

\[
A>T_p,
\qquad
\boxed{
T_p=\frac{p^2-p-1}{p^2-2}.
}
\]

Moreover

\[
T'(t)=\frac{t^2-2t+2}{(t^2-2)^2}>0
\qquad(t>2),
\]

so `T_p<T_r` for `p<r`.

This independently confirms the threshold direction used by Route013.

**Classification: proved_lemma; agrees with audited Route010.**

## 3. Deletion-or-exchange reduction survives

Suppose

\[
q<p<r,\qquad p\notin D,\quad r\in D,
\]

and put `D_0=D\setminus\{r\}`.

If

\[
F(D_0)\le F(D),
\]
then deleting `r` removes the inversion without increasing `F`.

If instead

\[
F(D_0)>F(D),
\]
then adding `r` to `D_0` was beneficial, hence with `A=A(D_0)`

\[
A>T_r>T_p.
\]

The audited Route010 downward-exchange lemma then gives

\[
F(D_0\cup\{p\})<F(D_0\cup\{r\})=F(D).
\]

### Equality is harmless

If

\[
F(D_0)=F(D),
\]
then `A=T_r`: deletion is neutral and strictly lowers the number of included primes above `q`. No equality cycle is possible.

### Repeated operations preserve the constraint

Every operation touches only primes `>q`; no prime below `q` is removed and `q` is never inserted.

A formal termination measure is the lexicographic pair

\[
\left(
|D\cap(q,\infty)|,
\sum_{r\in D,r>q}\operatorname{rank}(r)
\right).
\]

Deletion lowers the first coordinate; exchange `r -> p<r` preserves the first and lowers the second. Hence the process terminates.

At termination there can be no missing prime above `q` below an included prime. Therefore the terminal support is exactly

\[
\boxed{
D_{q,y}=\{p<q\}\cup\{q<p\le y\}
}
\]

for a prime cutoff `y`, with `y=q` denoting no primes above `q`.

Thus arbitrary constrained support reduces to a one-hole prefix without increasing `F`.

**Classification: proved_lemma from the audited Route010 exchange lemma; survives hostile audit.**

## 4. The constrained infimum is attained

For a one-hole prefix let

\[
B_y^+=\prod_{p>y}b_p,
\qquad
\mathfrak S_{\rm pref}(y)=2C_2\prod_{3\le p\le y}a_p.
\]

Then, as proved exactly below,

\[
F(D_{q,y})=
\frac{\mathfrak S_{\rm pref}(y)}{a_q}(1-b_qB_y^+).
\]

For fixed `q`,

\[
1-b_qB_y^+\to1-b_q=\frac1{q(q-1)}>0,
\]

while

\[
\mathfrak S_{\rm pref}(y)\sim e^\gamma\log y.
\]

Hence

\[
F(D_{q,y})\to\infty.
\]

The discrete prefix sequence therefore has a finite global minimum. Consequently

\[
\boxed{
M(q)=\min_yF(D_{q,y}).
}
\]

**Classification: proved_lemma.**

## 5. Exact prefix and marginal formulas

For `D_{q,y}`, the missing primes are `q` and every prime `>y`. Hence

\[
\boxed{
A(D_{q,y})=b_qB_y^+.
}
\]

The singular factor is the full prime prefix with the forced `q` factor removed:

\[
\boxed{
\mathfrak S(D_{q,y})=
\frac{\mathfrak S_{\rm pref}(y)}{a_q}.
}
\]

Therefore

\[
\boxed{
F(D_{q,y})=
\frac{\mathfrak S_{\rm pref}(y)}{a_q}
(1-b_qB_y^+).
}
\]

If `p>q` is the next prime to be adjoined, the missing primes immediately before the addition are `q` and all primes `>=p`. Thus, with

\[
B_p=\prod_{r\ge p}b_r,
\]

the current missing product is exactly

\[
A=b_qB_p.
\]

The one-prime criterion gives

\[
\boxed{
\text{adjoining }p\text{ lowers }F
\iff b_qB_p>T_p.
}
\]

No `>`/`>=` or tail-indexing error was found.

**Classification: proved_lemma.**

## 6. Uniform `p~q^2` threshold

Let

\[
\delta_q=1-b_q=\frac1{q(q-1)},
\qquad
\tau_p=1-B_p.
\]

PNT plus partial summation gives

\[
\tau_p\sim\frac1{p\log p},
\]

and this is uniform over `p>=q` once `q` is sufficiently large. Also

\[
1-b_qB_p=\delta_q+\tau_p-\delta_q\tau_p,
\]

while

\[
1-T_p=\frac{p-1}{p^2-2},
\qquad
p(1-T_p)=1+O(1/p).
\]

Fix `epsilon>0`.

### Beneficial below `(1-epsilon)q^2`

If

\[
q<p\le(1-\epsilon)q^2,
\]
then

\[
p\delta_q\le1-\epsilon+o(1),
\qquad
p\tau_p=o(1),
\]

uniformly. Thus

\[
p(1-b_qB_p)<p(1-T_p)
\]

for all sufficiently large `q`. Hence

\[
\boxed{b_qB_p>T_p.}
\]

### Harmful above `(1+epsilon)q^2`

For every `p>2`,

\[
1-T_p<1/p.
\]

If

\[
p\ge(1+\epsilon)q^2,
\]
then

\[
1-b_qB_p\ge\delta_q>1/q^2>1/p>1-T_p.
\]

Therefore

\[
\boxed{b_qB_p<T_p.}
\]

This upper-window direction is actually exact once the displayed separation holds; PNT is needed only for the lower-window control.

Finite checks confirm that the “sufficiently large q” qualifier is essential: at epsilon `0.1`, `q=47` and `q=97` still have harmful additions below `0.9q^2`, while the same scan found none for `q=199,307,499`.

**Classification: proved_lemma; main threshold survives.**

## 7. Minimizing cutoff satisfies `y_q=(1+o(1))q^2`

The parent conclusion is correct, but the lower-side argument should make one extra step explicit.

Fix `epsilon>0`.

### Upper side

If a minimizing cutoff satisfied

\[
y_q>(1+\epsilon)q^2,
\]
then removing its last included prime would reverse a harmful addition and strictly lower `F`. Contradiction. Hence

\[
y_q\le(1+\epsilon)q^2
\]

for large `q`.

### Lower side without transition monotonicity

Use the beneficial theorem with `epsilon/2`. If

\[
y_q<(1-\epsilon)q^2,
\]
PNT supplies a prime in the fixed-proportion interval

\[
((1-\epsilon)q^2,(1-\epsilon/2)q^2]
\]

for sufficiently large `q`.

Starting at the alleged minimizer, successively adjoin all next primes up through such a prime. Every one lies below `(1-epsilon/2)q^2`, so every addition strictly lowers `F`. Contradiction.

Therefore

\[
y_q\ge(1-\epsilon)q^2.
\]

Since `epsilon` is arbitrary,

\[
\boxed{y_q=(1+o(1))q^2.}
\]

No monotonicity of `b_qB_p-T_p` in the narrow transition window is required.

**Classification: proved_lemma after a minor proof-bridge repair.**

## 8. Leading constant `2e^gamma` is correct

The exact local cancellation gives

\[
\mathfrak S_{\rm pref}(y)
=
\left(\prod_{p\le y}\frac p{p-1}\right)
\left(\prod_{p>y}
\left(1-\frac1{(p-1)^2}\right)\right).
\]

Therefore

\[
\mathfrak S_{\rm pref}(y)\sim e^\gamma\log y.
\]

At a minimizing cutoff

\[
y_q=(1+o(1))q^2,
\]
so

\[
\mathfrak S_{\rm pref}(y_q)\sim2e^\gamma\log q,
\qquad
1/a_q=1+o(1).
\]

Furthermore

\[
1-B_{y_q}^+\sim\frac1{y_q\log y_q}
=O\left(\frac1{q^2\log q}\right),
\]

whereas

\[
1-b_q\sim1/q^2.
\]

Hence

\[
1-b_qB_{y_q}^+\sim1/q^2.
\]

Substitution yields

\[
\boxed{
M(q)\sim2e^\gamma\frac{\log q}{q^2}.
}
\]

The factor `2` comes from `log y_q~2 log q`, not from an extra singular-series normalization.

**Classification: proved_lemma; survives hostile audit.**

## 9. Sharper second-order expansion

A stronger expansion is available without locating the cutoff more precisely than `y_q/q^2->1`.

Use a standard strong Mertens product estimate, for example the explicit estimates associated with Dusart's Theorem 5.9, to obtain

\[
\prod_{p\le x}\left(1-\frac1p\right)^{-1}
=e^\gamma\log x+o(1).
\]

The convergent `C_2` tail changes this by `o(1)`, and division by `a_q` also changes it by `o(1)`. Since

\[
\log y_q=2\log q+o(1),
\]

we get

\[
\frac{\mathfrak S_{\rm pref}(y_q)}{a_q}
=2e^\gamma\log q+o(1).
\]

For the margin,

\[
q^2(1-b_q)=1+O(1/q),
\]

and PNT tail asymptotics give

\[
q^2(1-B_{y_q}^+)
=rac1{2\log q}+o\left(\frac1{\log q}\right).
\]

The product cross term is smaller. Therefore

\[
q^2(1-b_qB_{y_q}^+)
=1+\frac1{2\log q}
+o\left(\frac1{\log q}\right).
\]

Multiplying,

\[
\boxed{
q^2M(q)=2e^\gamma\log q+e^\gamma+o(1).
}
\]

Equivalently,

\[
\boxed{
M(q)=\frac{2e^\gamma\log q+e^\gamma+o(1)}{q^2}.
}
\]

The second term comes from the Euler-product tail of additional missing primes above `y_q`.

This argument needs a strong enough Mertens-product remainder to make the singular-factor error additive `o(1)`. Such an unconditional estimate is standard; an explicit reference is Pierre Dusart, “Explicit estimates of some functions over primes,” *Ramanujan Journal* 45 (2018), 227–251, DOI `10.1007/s11139-016-9839-4`.

**Classification: proved_lemma using a standard literature-strength Mertens error.**

## 10. Compatibility with Route010 global extremizer

The constrained and global extrema live in different regimes.

For the global Route010 primorial-like worst case under `N<=X`, the least missing prime has size

\[
q\asymp\log X.
\]

Then Route013's local bound is only

\[
M(q)\asymp\frac{\log\log X}{(\log X)^2},
\]

whereas Route010 supplies

\[
F(N)\ge(e^\gamma-o(1))/\log X.
\]

Thus the global branch dominates and Route013 does not contradict Route010's sharp extremizer.

Conversely the canonical integer with one-hole near-minimizing support through `y_q~q^2` has

\[
\log N\sim q^2.
\]

The global floor is then only of order `e^gamma/q^2`, while the forced hole at `q` produces the larger `2e^gamma log q/q^2` scale.

**Classification: compatible; no contradiction found.**

## 11. Route012 dyadic consequence and constant `4e^gamma log2`

G45's completed hostile audit of Route012 established the exact low-block count

\[
J_q=
\max\left(0,
\left\lceil\log_2H_0\right\rceil
-\left\lfloor\log_2(q/2)\right\rfloor-1
\right),
\]

where a low dyadic block must satisfy

\[
H<H_0,\qquad2H>q.
\]

Because powers of two have phase, `q<2H0` does not by itself guarantee `J_q>0`. But if a sufficiently large Goldbach counterexample existed and `J_q=0`, all low blocks would be support-empty and all high blocks would be Route011-small, contradicting the negative Route010 baseline. Therefore any counterexample to which the pigeonhole argument applies forces `J_q>=1`.

Route013 should use this actual-positive-`J_q` formulation.

Now suppose

\[
q=q(N)\to\infty,
\qquad
\log q=o(\log N),
\]

and the one-hole branch dominates. With

\[
H_0=\sqrt N(\log N)^R
\]

for fixed `R`,

\[
J_q\le
\frac{\log(2H_0/q)}{\log2}+O(1)
=\left(\frac1{2\log2}+o(1)\right)\log N.
\]

The counterexample negative mass is at least

\[
(2e^\gamma-o(1))\frac{N\log q}{q^2}.
\]

Pigeonhole therefore forces one remaining block with

\[
\boxed{
\mathcal E_{\triangle,H}(N)
\le-\left(4e^\gamma\log2-o(1)\right)
\frac{N\log q}{q^2\log N}.
}
\]

So the support-coupled leading constant

\[
\boxed{4e^\gamma\log2}
\]

is correct. The G45 phase correction changes only endpoint wording/`O(1)` block count and cannot alter this leading asymptotic.

For fixed `q`, exact `M(q)>0` gives a block of scale

\[
-c_qN/\log N.
\]

**Classification: survives, conditional on the audited Route010/Route011 counterexample decomposition and with G45's actual-`J_q` wording.**

## 12. Finite/adversarial computations

A reproducible child-owned script is saved at

`outputs/G46/audit_checks.py`.

Its final run reports

```text
all G46 finite falsification checks passed
```

The checks include:

- exhaustive support search using all subsets of primes `<=43` for fixed `q=3,5,7,11,13`; every finite-universe minimizer was a one-hole prefix;
- 500 seeded random constrained supports over primes `<=53`, followed by the literal deletion/exchange descent;
- 993 deletions and 1038 exchanges with no `F` increase, no fixed-q constraint violation, and every final support a one-hole prefix;
- fixed-epsilon threshold checks for `q=47,97,199,307,499`;
- a scan of every prime `q<=199` for multiple marginal sign changes, finding none in the scanned range;
- exploratory cutoff ratios increasing toward `q^2` from below.

These computations truncate infinite Euler products and are explicitly classified as finite evidence, not proof.

Two harness failures are preserved in `TRACE.md`: an initial false `VIOL` caused by mishandling the valid empty-above-q prefix, and a later oversized stress scan that timed out. Both were corrected/replaced; neither produced a mathematical counterexample.

## 13. Final classification

- constrained support formulation: **proved_lemma; survives**.
- deletion-or-exchange reduction: **proved_lemma from audited Route010 exchange; survives**.
- equality cases: **harmless; no cycle**.
- repeated deletions preserving least-missing `q`: **proved**.
- termination at a one-hole prefix: **proved**.
- existence of a minimizing prefix: **proved**.
- exact prefix formula: **proved**.
- exact marginal criterion `b_qB_p>T_p`: **proved**.
- additions beneficial below `(1-epsilon)q^2` for fixed epsilon and sufficiently large q: **proved**.
- additions harmful above `(1+epsilon)q^2`: **proved, with an even simpler exact comparison**.
- `y_q=(1+o(1))q^2`: **proved after adding the fixed-proportion PNT bridge; no transition monotonicity needed**.
- `M(q)~2e^gamma log q/q^2`: **proved; survives**.
- sharper `M(q)=(2e^gamma log q+e^gamma+o(1))/q^2`: **new proved lemma using standard strong Mertens error**.
- compatibility with Route010: **survives**.
- `4e^gamma log2` support-coupled dyadic constant: **survives with G45's actual-positive-`J_q` wording**.
- any claim that the fixed-epsilon window already holds for all modest q: **refuted by finite examples; the parent correctly states an asymptotic sufficiently-large-q result**.
- Goldbach conjecture itself: **open; no resolution claimed**.

No local Lean/lake compilation was used. No push was performed.
