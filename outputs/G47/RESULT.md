# G47 RESULT — hostile audit of Route014 budgeted one-hole extremizer

Date: 2026-08-28
LWS child: `goldbach-g47-260828`
Durable session: `s_50b94ec789b845e916935205`

## Verdict

**ROUTE014 SURVIVES AS A CORRECT LEADING-ORDER BUDGETED EXTREMAL LEMMA, BUT IT NEEDS THREE REPAIRS.**

I found no counterexample to the budget-preserving support reduction, the reduction of the global budgeted minimum to feasible one-hole prefixes, the exact Chebyshev-theta budget endpoint, the asymptotic cutoff

\[
y_*=(1+o(1))\min\{q^2,Y\},
\]

the uniform two-source expansion of the missing-prime margin, or the transfer of the resulting lower bound to an actual integer `N`.

However:

1. **Transition proof bridge missing.** The sentence “if `Y/q^2->1`, both scales are already `(1+o(1))q^2`, which is enough” does not by itself prove the minimizer has that scale. One must explicitly use Route013's uniform beneficial-addition theorem plus a fixed-proportion PNT prime-existence bridge, exactly as G46 had to do for the unbudgeted Route013 minimizer.
2. **A displayed-prose scale claim is false.** At `q^2~log N`, Route014 equation (16) gives
   \[
   e^\gamma\frac{\log\log N+1}{\log N},
   \]
   not approximately `2e^gamma/log N`.
3. **The stated asymptotic precision is too coarse to certify every advertised lower-order “strict improvement.”** From
   \[
   (e^\gamma+o(1))\left(\frac{\log y}{q^2}+\frac1y\right)
   \]
   alone, the `+e^gamma/y` gain can be swallowed by the multiplicative `o(1)` when it is lower order. This is repairable using a strong Mertens-product remainder, yielding the sharper additive expansion
   \[
   \boxed{
   M(q,\log(N/2))
   =e^\gamma\frac{\log y}{q^2}
   +\frac{e^\gamma}{y}
   +o(1/y),
   \qquad y=\min\{q^2,\log N\}.
   }
   \]

Thus the main Route014 lower bound is sound, but the parent synthesis should correct the transition prose and either weaken the “strict refinement” wording or state the sharper additive error term.

This remains a structural necessary-condition theorem for hypothetical Goldbach counterexamples. It does not resolve Goldbach.

---

## 1. Setup and feasibility

For a finite odd-prime support `D`, write

\[
F(D)=2C_2\prod_{p\in D}a_p
\left(1-\frac{A_0}{\prod_{p\in D}b_p}\right),
\]

with

\[
a_p=\frac{p-1}{p-2},
\qquad
b_p=1-\frac1{p(p-1)},
\qquad
A_0=\prod_{p>2}b_p.
\]

Fix an odd prime `q`. The least-missing-q condition is

\[
p<q\Longrightarrow p\in D,
\qquad q\notin D.
\tag{1}
\]

Impose the support-log budget

\[
\sum_{p\in D}\log p\le X.
\tag{2}
\]

For arbitrary `(q,X)` the admissible class is nonempty only if the forced support below q fits:

\[
\boxed{
X\ge\vartheta(q^-)-\log2.
}
\tag{3}
\]

Route014 does not state this side condition explicitly. It is automatic in the actual-integer application because if `q=q(N)` then

\[
2\prod_{3\le p<q}p\mid N.
\]

Since a fixed budget permits only finitely many primes at all, the admissible support family is finite whenever nonempty. Thus the `inf` defining `M(q,X)` is in fact a minimum.

**Classification: minor setup omission only.**

---

## 2. Deletion/exchange preserves q and never increases the budget

Suppose

\[
q<p<r,
\qquad p\notin D,
\qquad r\in D,
\]

and put `D_0=D\setminus\{r\}`.

### Case 1: deletion is non-worsening

If

\[
F(D_0)\le F(D),
\]

then deleting `r` removes one inversion, preserves every prime below q, leaves q missing, and changes the budget by

\[
-\log r<0.
\]

### Case 2: deletion worsens F

If

\[
F(D_0)>F(D),
\]

then adjoining `r` to `D_0` was beneficial. With `A=A(D_0)`, Route010's exact one-prime criterion gives

\[
A>T_r.
\]

Since `T_p<T_r`, also `A>T_p`, and the audited Route010 downward-exchange theorem gives

\[
F(D_0\cup\{p\})<F(D_0\cup\{r\})=F(D).
\]

The budget changes by

\[
\log p-\log r<0.
\]

Every operation touches only primes above q, so the fixed least-missing-q condition is preserved exactly.

Starting from a finite support, the lexicographic measure

\[
\left(
|D\cap(q,\infty)|,
\sum_{r\in D,r>q}\operatorname{rank}(r)
\right)
\]

decreases at every step. Hence the process terminates at a one-hole prefix

\[
\boxed{
D_{q,y}=\{3\le p<q\}\cup\{q<p\le y\}.
}
\tag{4}
\]

**Classification: proved from the audited Route010 exchange theorem; survives.**

---

## 3. Unused budget does not invalidate the global-minimum reduction

This was one of the main adversarial targets.

Let `S_feas` be all supports satisfying (1)–(2), and let `P_feas` be the feasible one-hole prefixes. Because

\[
P_{\rm feas}\subset S_{\rm feas},
\]

we have

\[
\min_{S_{\rm feas}}F\le\min_{P_{\rm feas}}F.
\]

Conversely, the descent above maps every `D in S_feas` to some prefix `P(D) in P_feas` with

\[
F(P(D))\le F(D)
\]

and no larger budget. Hence

\[
\min_{P_{\rm feas}}F\le F(P(D))\le F(D)
\]

for every feasible `D`, giving

\[
\boxed{
M(q,X)=\min_{P_{\rm feas}}F.
}
\tag{5}
\]

The terminal prefix need not use all available budget. That is harmless because the minimum is taken over **all** feasible prefixes, not only the longest feasible prefix.

Thus deletion leaving unused budget is not a loophole.

**Classification: proved; survives.**

---

## 4. Exact theta-budget endpoint

For `y>=q`, the one-hole prefix contains every odd prime up to y except q. Therefore

\[
\sum_{p\in D_{q,y}}\log p
=\vartheta(y)-\log2-\log q.
\]

The exact feasibility condition is

\[
\boxed{
\vartheta(y)-\log2-\log q\le X.
}
\tag{6}
\]

For an actual even integer `N`, set

\[
X=\log(N/2)=\log N-\log2.
\]

Then (6) becomes exactly

\[
\boxed{
\vartheta(y)-\log q\le\log N.
}
\tag{7}
\]

There is no missing factor of 2 and no missing `log q`.

If `Y` is the largest feasible prime cutoff, then

\[
\vartheta(Y)\le\log N+\log q
<\vartheta(Y^+),
\]

where `Y^+` is the next prime cutoff.

Because the forced primorial below q divides N,

\[
\vartheta(q^-)\le\log N,
\]

and PNT gives

\[
q\le(1+o(1))\log N.
\]

Hence

\[
\log q=o(\log N).
\]

Applying PNT to the maximal feasible cutoff yields

\[
\boxed{
Y=(1+o(1))\log N.
}
\tag{8}
\]

**Classification: exact endpoint and asymptotic survive.**

---

## 5. Budgeted cutoff `y_*~min(q^2,Y)` survives, but the transition proof needs repair

Route013/G46 established the uniform marginal sign statements: for each fixed `epsilon>0` and all sufficiently large q,

\[
p\le(1-\epsilon)q^2
\Longrightarrow
\text{adjoining p lowers F},
\tag{9}
\]

while

\[
p\ge(1+\epsilon)q^2
\Longrightarrow
\text{adjoining p raises F}.
\tag{10}
\]

Let `y_*` minimize F among feasible prefixes with cap Y.

### Cap well below q²

If

\[
Y\le(1-\epsilon)q^2,
\]

all feasible additions are beneficial, so

\[
y_*=Y.
\]

### Cap well above q²

If

\[
Y\ge(1+\epsilon)q^2,
\]

the unconstrained Route013 minimizer is feasible, so the budgeted minimum equals the unconstrained one and

\[
y_*=(1+o(1))q^2.
\]

### Transition `Y/q^2->1`

The parent sentence saying “both scales are already `(1+o(1))q^2`, which is enough” skips one logical step. The minimizer itself still needs a lower bound.

Fix `epsilon>0`. If along a subsequence

\[
y_*<(1-\epsilon)\min(q^2,Y),
\]

then either the cap is uniformly below q², in which case every addition to Y is beneficial and the minimizer must equal Y, or `Y/q^2->1`. In the latter case the alleged minimizer lies below `(1-c\epsilon)q^2` for some fixed c>0. PNT supplies a prime in a fixed-proportion interval above it but below both Y and the beneficial threshold. Adjoining successive next primes to that point strictly lowers F, contradiction.

The upper bound follows by removing the last included prime if a minimizer lies above `(1+epsilon)q^2`.

Therefore

\[
\boxed{
y_*=(1+o(1))\min\{q^2,Y\}.
}
\tag{11}
\]

This is exactly the same proof-bridge issue G46 found in Route013.

For actual N, (8) gives

\[
\boxed{
y_*=(1+o(1))y,
\qquad
y:=\min\{q^2,\log N\}.
}
\tag{12}
\]

**Classification: claim survives after a minor proof-bridge repair.**

---

## 6. Uniformity of the two-source missing-prime margin

Put

\[
\delta_q:=1-b_q=\frac1{q(q-1)},
\qquad
\tau_y:=1-B_y^+.
\]

Exactly,

\[
1-b_qB_y^+
=\delta_q+\tau_y-\delta_q\tau_y.
\tag{13}
\]

As `q,y->infinity`,

\[
\delta_q=\frac{1+O(1/q)}{q^2},
\]

and PNT plus partial summation gives

\[
\tau_y=\frac{1+o(1)}{y\log y}.
\]

Since both `delta_q` and `tau_y` tend to zero,

\[
\delta_q\tau_y=o(\delta_q)
\qquad\text{and}\qquad
\delta_q\tau_y=o(\tau_y).
\]

Hence, along arbitrary growing sequences,

\[
\boxed{
1-b_qB_y^+
=\frac{1+o(1)}{q^2}
+\frac{1+o(1)}{y\log y}.
}
\tag{14}
\]

No assumption that the two main terms have comparable size is needed.

Indeed:

- when `y~q`, the prime-tail term dominates the q-hole term by roughly `q/log q`;
- when `y~q^2`, the q-hole term dominates the tail by roughly `2 log q`.

The exact cross term is lower order in both regimes and through their crossover.

**Classification: survives uniformly.**

---

## 7. Leading two-parameter minimum

For a one-hole prefix,

\[
F(D_{q,y})
=\frac{\mathfrak S_{\rm pref}(y)}{a_q}
\left(1-b_qB_y^+\right).
\tag{15}
\]

Standard Mertens/PNT asymptotics give

\[
\mathfrak S_{\rm pref}(y)
=(e^\gamma+o(1))\log y,
\qquad
a_q=1+o(1).
\tag{16}
\]

Combining (14)–(16),

\[
\boxed{
M(q,X)
=(e^\gamma+o(1))
\left(
\frac{\log y_*}{q^2}+rac1{y_*}
\right).
}
\tag{17}
\]

For an actual integer with `q->infinity`, (12) yields

\[
\boxed{
F(N)\ge
(e^\gamma-o(1))
\left(
\frac{\log y}{q^2}+rac1y
\right),
\qquad y=\min\{q^2,\log N\}.
}
\tag{18}
\]

This is a genuine lower bound for the actual integer because its support is one admissible point in the relaxed support-budget problem:

\[
F(N)\ge M(q,\log(N/2)).
\]

Prime powers and extra powers of 2 only consume integer size without changing F; relaxing them enlarges the feasible support class and can only lower M.

**Classification: leading Route014 budget margin survives.**

---

## 8. Stronger additive expansion repairs the precision problem

Equation (17) is sufficient for the leading two-parameter scale, but it is too coarse to isolate the smaller positive term when one summand is lower order.

Use the exact local cancellation

\[
\mathfrak S_{\rm pref}(t)
=\left(\prod_{p\le t}(1-1/p)^{-1}\right)
\left(\prod_{p>t}\left(1-\frac1{(p-1)^2}\right)\right).
\]

A standard strong Mertens-product error, for example Dusart's Theorem 5.9, gives

\[
\prod_{p\le t}(1-1/p)^{-1}
=e^\gamma\log t+o(1).
\tag{19}
\]

The convergent second product changes this by `o(1)`. Since `t=y_*<=(1+o(1))q^2`, division by `a_q` changes the singular factor by

\[
O(\log q/q)=o(1).
\]

Thus

\[
\frac{\mathfrak S_{\rm pref}(t)}{a_q}
=e^\gamma\log t+o(1).
\tag{20}
\]

Also

\[
\delta_q=\frac1{q^2}+O(q^{-3}),
\qquad
\tau_t=\frac{1+o(1)}{t\log t}.
\]

Multiplying (20) by the exact margin (13) gives

\[
\boxed{
M(q,X)
=e^\gamma\frac{\log t}{q^2}
+\frac{e^\gamma}{t}
+o(1/t).
}
\tag{21}
\]

Because `t/y->1`, replacing t by y changes the right side only by `o(1/y)`. Therefore

\[
\boxed{
M(q,\log(N/2))
=e^\gamma\frac{\log y}{q^2}
+\frac{e^\gamma}{y}
+o(1/y),
\qquad y=\min\{q^2,\log N\}.
}
\tag{22}
\]

This is the clean repaired form if the parent wants to claim an additive lower-order improvement.

### Literature provenance

Pierre Dusart, *Explicit estimates of some functions over primes*, Ramanujan Journal 45 (2018), 227–251, DOI `10.1007/s11139-016-9839-4`, Theorem 5.9, gives an explicit Mertens-product error strong enough for (19). An independent 2024 Ramanujan Journal lemma quoting that theorem gives a reciprocal-product relative error `O(1/log^3 x)`, hence additive error `O(1/log^2 x)=o(1)`.

**Classification: stronger repaired lemma; literature-dependent only through the strong Mertens remainder.**

---

## 9. Correct regime formulas

Let

\[
L:=\log N.
\]

### Regime A: `q^2<=L`

Then `y=q^2`, so (22) gives

\[
\boxed{
F(N)\ge
\frac{2e^\gamma\log q+e^\gamma+o(1)}{q^2}.
}
\tag{23}
\]

This matches the sharper second-order Route013 expansion found by G46 when the budget does not bind.

### Regime B: `q^2>=L`

Then `y=L`, giving

\[
\boxed{
F(N)\ge
\frac{e^\gamma}{L}
+e^\gamma\frac{\log L}{q^2}
+o(1/L).
}
\tag{24}
\]

Equivalently,

\[
F(N)\ge
\frac{e^\gamma}{\log N}
+e^\gamma\frac{\log\log N}{q^2}
+o(1/\log N).
\]

### Transition `q^2~L`

Substituting `q^2~L` into (24) yields

\[
\boxed{
F(N)
\ge
 e^\gamma\frac{\log L+1}{L}
+o(1/L)
=
 e^\gamma\frac{\log\log N+1}{\log N}
+o(1/\log N).
}
\tag{25}
\]

Therefore Route014's sentence

> “At `q^2~log N`, (16) gives approximately `2e^gamma/log N`”

is **refuted**.

The correct leading transition scale is

\[
\boxed{
e^\gamma\frac{\log\log N}{\log N},}
\]

with an additive `e^gamma/log N` tail term.

This error is in the prose interpretation, not in equation (16).

---

## 10. What “strict refinement” is actually justified

Write, in Regime B,

\[
r:=\frac{q^2}{L}\ge1.
\]

Ignoring lower-order errors, Route014's expression normalized by `e^gamma/L` is

\[
B_{014}=1+\frac{\log L}{r}.
\tag{26}
\]

The parent Route010 leading bound is

\[
B_{010}=1,
\]

and the parent Route013 leading bound is

\[
B_{013}^{\rm lead}
=\frac{\log L+\log r}{r}.
\]

At the level of nominal main expressions,

\[
B_{014}-B_{013}^{\rm lead}
=1-\frac{\log r}{r}>0,
\]

so the sum is algebraically larger than both older leading expressions.

But if only the coarse form `(e^gamma+o(1)) times bracket` is available, a lower-order positive gap can be swallowed by the unspecified error. Thus “strictly refines” is too strong unless the error is sharpened as in (22), or unless one restricts to regimes where the improvement is leading-order.

There is a second nuance from G46. The unbudgeted Route013 minimum itself has the sharper expansion

\[
M(q)
=\frac{2e^\gamma\log q+e^\gamma+o(1)}{q^2}.
\tag{27}
\]

Compare (24) with (27). Normalized by `e^gamma/L`, the sharpened unbudgeted Route013 expression is

\[
B_{013}^{\rm sharp}
=\frac{\log L+\log r+1}{r}.
\]

Then

\[
\boxed{
B_{014}-B_{013}^{\rm sharp}
=\frac{r-1-\log r}{r}\ge0,
}
\tag{28}
\]

with equality at `r=1` and strict positivity for fixed `r>1`.

So at the exact transition `q^2~L` the additive tail is not a genuinely new budget phenomenon relative to G46's sharpened Route013 result; it is already present in the unbudgeted one-hole minimum. The genuine budget gain appears once the cap binds below the unconstrained optimum.

**Classification: comparative wording needs qualification.**

---

## 11. Counterexample witness transfer

Route012 gives the exact remaining dyadic-block count `J_q`, with the already-audited phase correction. If `J_q=0`, a sufficiently large counterexample is already impossible after the Route011 high-block removal. If `J_q>=1`, pigeonhole gives a remaining block with size controlled by the positive margin.

Because (18) is a lower bound for the actual integer F(N), one obtains

\[
\boxed{
\mathcal E_{\triangle,H}(N)
\le
-(e^\gamma-o(1))
\frac{N}{J_q}
\left[
\frac{\log y}{q^2}+\frac1y
\right],
\qquad y=\min\{q^2,\log N\},
}
\tag{29}
\]

for the same sufficiently-large-counterexample regime and `q->infinity` assumptions used by Route014.

The squarefree/decomposition error is `o(N/log N)`. Since the bracket in (29) is always at least `1/log N` (because `y<=log N`), this error can be absorbed.

Thus the witness formula survives conditionally on the already-audited Routes011/012 machinery.

The corrected transition magnitude should be interpreted using (25), not `2e^gamma/log N`.

**Classification: survives with corrected transition interpretation and the existing `J_q` phase convention.**

---

## 12. Finite falsification tests

A reproducible script is saved at

`outputs/G47/audit_checks.py`.

It uses a prime sieve to 2,000,000 and truncated Euler products only for finite adversarial tests. These are evidence, not proof of any infinite asymptotic.

Final run ended with

```text
all G47 finite falsification checks passed
```

The checks include:

- exhaustive finite-universe support-budget searches for `q=3,5,7,11,13`, 16 product caps each, comparing all feasible supports against all feasible one-hole prefixes;
- 1000 seeded random constrained supports with literal deletion/exchange descent, totaling 3639 operations, with no increase in F, no budget increase, no q-constraint violation, and prefix termination every time;
- transition scans for `q=47,97,199,307,499,701` and caps from about `0.55q^2` to `1.60q^2`;
- tail-dominant (`y~q`) and hole-dominant (`y~q^2`) tests of the exact identity
  \[
  1-b_qB_y^+=\delta_q+\tau_y-\delta_q\tau_y;
  \]
- normalized comparisons of the Route014 main expression against Routes010/013 throughout Regime B.

Selected unconstrained/cap-above-threshold cutoff ratios were

\[
0.863\ (q=47),\quad
0.909\ (q=199),\quad
0.930\ (q=499),\quad
0.942\ (q=701),
\]

consistent with slow convergence toward `q^2` and a relative next-order displacement on the scale `1/log q`.

For modest q, caps as high as `0.95q^2` can already lie above the finite optimizer, confirming that all fixed-epsilon threshold statements must retain their “sufficiently large q” qualifier.

No mathematical counterexample was found.

---

## 13. Final classification by audit target

1. **Deletion/exchange preserves fixed least-missing q:** proved; survives.
2. **Deletion/exchange never increases support budget:** proved; survives.
3. **Unused budget invalidates prefix reduction:** refuted as an attack; unused budget is harmless.
4. **Budgeted global minimum occurs among feasible prefixes:** proved; survives.
5. **Arbitrary `(q,X)` feasibility omission:** minor parent setup omission; actual-N case unaffected.
6. **Exact theta endpoint:** proved; survives.
7. **Factor 2 / `log q` endpoint mistake:** none found.
8. **`Y~log N` for actual growing q,N:** proved from PNT and forced primorial divisibility; survives.
9. **`y_*~min(q^2,Y)`:** proved after adding the missing transition PNT bridge.
10. **Transition `Y/q^2->1` needs no argument beyond scale comparison:** refuted; an explicit beneficial-addition bridge is required.
11. **Uniform two-source expansion with highly unequal summands:** proved; survives.
12. **Leading budget margin for actual integer N:** proved; survives.
13. **Route014 transition prose `~2e^gamma/log N`:** refuted.
14. **Correct transition scale:**
    \[
    e^\gamma(\log\log N+1)/\log N+o(1/\log N).
    \]
15. **Coarse asymptotic alone certifies lower-order strict refinement:** not justified.
16. **Sharper additive expansion:** proved using a standard strong Mertens-product remainder.
17. **Budget gain relative to G46's sharpened Route013 at `r=q^2/log N`:** second-order difference proportional to `r-1-log r`; equality at `r=1`, positive for fixed `r>1`.
18. **Counterexample witness (conditional on Routes011/012):** survives with corrected transition interpretation.
19. **Goldbach conjecture:** open; no resolution claimed.

No local Lean/lake compilation was used. No push was performed.
