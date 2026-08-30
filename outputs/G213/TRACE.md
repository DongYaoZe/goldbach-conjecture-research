# G213 TRACE — hostile audit of the prime–semiprime critical layer

Date: 2026-08-30  
Durable child: `goldbach-g213-260830`  
Logical session: `s_ab0cca7c1484462df07e4bba`  
Goal-mode run: `r_b9e7f4a9468211f2b3212427`

## Scope and write discipline

User constraint: write only under `outputs/G213`; preserve `TRACE.md` and `RESULT.md`; no Lean/lake; no push.

No project file outside `outputs/G213` was modified. The only non-project mutation was the explicitly requested LWS durable-session bind in the LWS registry.

## 1. Durable session setup

Started a **new** Local Shell logical session in Goal mode:

- session id: `s_ab0cca7c1484462df07e4bba`
- run id: `r_b9e7f4a9468211f2b3212427`

Bound it to the durable child from the LWS repo with exactly:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g213-260830 --session-id s_ab0cca7c1484462df07e4bba
```

The command returned successfully:

`goldbach-g213-260830 session=s_ab0cca7c1484462df07e4bba`

Created a Goal plan with steps `bind -> read -> research -> write -> complete`.

## 2. Protocol and task read

Read independently:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G213.md`

Task target extracted:

- test all claims that prime–semiprime Route086 cells are negligible or Maynard-covered;
- build balanced and unbalanced semiprime factors;
- test the Maynard divisor window;
- test the reflected prime orientation;
- quantify physical upper bound and centered discrepancy;
- decide whether an `N/log N`-scale survivor persists through `17/33<t<9/17`.

Protocol constraints observed: theorem matching must include all coefficient/family restoration and zero/main bookkeeping; no fake Goldbach closure.

## 3. Project route reconstruction

Read Route086 directly and extracted the exact physical identity

\[
T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\qquad G_N(1)=\mathfrak S(N),\quad G_N(d)=\log d\;(d>1).
\]

For a prime–semiprime cell `a=p`, `c=qr`, `d>1`, the raw sign is

\[
\mu(p)\mu(qr)=-1.
\]

Read Routes097/098/099 directly. Route097 supplied the intended Maynard factorable-modulus interface; Route098 recorded the balanced-semiprime obstruction; Route099 proposed prime–semiprime as the first adverse one-sided physical layer but is explicitly still an architecture candidate.

Read task packets G195/G196/G197/G211/G212/G214/G215/G216 to understand adjacent audits, but did not use their conclusions as substitutes for source checking.

## 4. Maynard primary-source audit

Primary archive:

`literature/maynard_2006.08250_source.tar`

SHA-256:

`c7ad67993081a9901ae8c7a6c2d6641afab3b3e645bb1dbf2cdfcb73f0550af0`

Inspected `Uniform.tex` directly from the archive without extraction.

### 4.1 Siegel–Walfisz slot

Maynard defines the SW condition and explicitly says it is satisfied by:

- `1`;
- `mu(n)`;
- the indicator of the primes.

This matters because the favorable reflected orientation uses the semiprime `c=qr` as modulus and the Route086 prime `p` as the SW sequence factor.

### 4.2 Proposition `prpstn:Zhang`

Read exact source statement:

\[
Q_1Q_2=x^{1/2+\delta},\quad NM\asymp x,
\]

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\qquad x^{2\delta+\epsilon}Q_1<N<x^{1-\epsilon}/Q_1,
\]

with an `L^1` sum over `q_1~Q_1`, `q_2~Q_2` of absolute centered discrepancies and compatible reduced residue suprema.

### 4.3 Independent elimination on the symmetric cell

Put total modulus exponent `t=1/2+delta`, prime sequence length exponent `t`, and `q_1=x^rho`, `q_2=x^(t-rho)`.

The epsilon-free conditions reduce to

\[
12t-5\rho<4,
\qquad \rho<1-t.
\]

Writing the small complementary divisor exponent `s=t-rho` gives

\[
\boxed{2t-1<s<(4-7t)/5}.
\]

With source epsilon losses, a safe window is

\[
\boxed{2t-1+\epsilon<s<(4-7t)/5-2\epsilon}.
\]

The width is `(9-17t)/5`, hence the corridor endpoint `t<9/17`.

Exact rational checks were run for:

- `t=17/33`: `L=1/33`, `U=13/165`;
- `t=21/40`: `L=1/20`, `U=13/200`;
- `t=9/17`: `L=U=1/17`.

The midpoint factor exponent is

\[
s_M=(3t-1)/10.
\]

This gives a genuine covered semiprime factor box for each fixed interior `t` after taking epsilon smaller than the window margin.

## 5. Prime-orientation Maynard failure

Tested both factorizations of a prime modulus `p~x^t`.

1. `q_1=p`, `q_2=1`: the lower sequence-length condition becomes `3t-1<t`, i.e. `t<1/2`.
2. `q_1=1`, `q_2=p`: the modulus inequality becomes `12t<4`, i.e. `t<1/3`.

Therefore the prime side is quantitatively outside Maynard for the whole first corridor.

## 6. Explicit semiprime anatomy checks

For every `t` in the corridor:

### Balanced

`q,r~x^(t/2)`.

Computed

\[
t/2-U(t)=(19t-8)/10>0,
\]

so both proper prime divisors are above the Maynard window.

### Moderately unbalanced

One factor exponent `1/10`.

Since

\[
U(t)\le U(17/33)=13/165<1/10,
\]

both prime divisors miss the window on the high side.

### Very unbalanced

One factor exponent `1/100`.

Since

\[
L(t)\ge L(17/33)=1/33>1/100,
\]

the small prime is below the window and the complementary prime is above it.

These give both balanced and unbalanced robust non-Maynard cells.

## 7. Bettin–Chandee primary-source audit

Primary source:

`literature/bettin_chandee_1502.00769_source`

This file is a gzip-compressed single TeX source; it was decompressed in memory only.

SHA-256:

`2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`

Read Theorem `thm:boundTri` directly:

\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
(1+|\vartheta|A/(MN))^{1/2}
\big[(AMN)^{7/20+\epsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\epsilon}(AN+AM)^{1/8}\big].
\]

Also read Corollary `c1`.

Using the independently read Route088 Poisson normalization, checked the symmetric exponents

\[
E_1(t)=3/20+33t/20,
\qquad E_2(t)=15t/8.
\]

Rational checks:

- `t=17/33`: `E1=1`, `E2=85/88`;
- `t=21/40`: `E1=813/800`, `E2=63/64`;
- `t=9/17`: `E1=87/85`, `E2=135/136`.

Prime/semiprime support improves coefficient norms only by logarithms, so it cannot beat `E1>1` for fixed `t>17/33`.

Conclusion: BC does not give `o(x/log x)` centered control on the robust balanced first-corridor cell.

## 8. Physical pointwise scale

For fixed target `N` and fixed `(q,r,d)`, write

\[
M=N-qrd=pb.
\]

Because `p>>x^t` with `t>1/2`, `M=O(x)` cannot have two distinct admissible prime divisors in the `p` box for large `x`. Hence at most one `(p,b)` occurs for each `(q,r,d)`.

The factor counts are

\[
\#q\ll x^\sigma/\log x,
\quad \#r\ll x^{t-\sigma}/\log x,
\quad \#d\ll x^{1-t}.
\]

Thus the unweighted tuple count is `O(x/log^2x)`, and `log b log d=O(log^2x)` gives

\[
\boxed{\mathcal P(N)\ll x}.
\]

This is the best pointwise raw bound established in this child from the audited toolkit.

## 9. Target-averaging lower-scale lemma

For each fixed corridor `t`, selected compact balanced prime boxes

\[
p~x^t,\quad q,r~x^{t/2}
\]

and dense boxes

\[
b,d~x^{1-t}.
\]

The `q,r` relative intervals can be disjoint while retaining exponent `t/2`. Chose fixed share constants so `pb` and `qrd` are positive macroscopic portions of `x`. Restricted `b,d` to even integers, ensuring the generated targets are even. Excluding `q|b` or `r|b` loses `o(1)` density and ensures primitive residues.

PNT gives tuple count

\[
\asymp x^2/\log^3x.
\]

Every tuple has weight

\[
\log b\log d\asymp\log^2x,
\]

so total weighted mass over all generated targets is

\[
\gg x^2/\log x.
\]

All targets lie in one interval of length `O(x)`. Therefore some even `N~x` has

\[
\boxed{\mathcal P(N)\gg x/\log x}.
\]

This proves that a uniform raw `o(N/log N)` theorem for the balanced prime–semiprime cell is impossible.

It does **not** prove a centered-discrepancy lower bound.

## 10. Principal-term scale

In the semiprime-modulus orientation, on a fixed primitive factor box:

\[
\sum_{q,r}\frac1{\phi(qr)}\asymp1/\log^2x,
\]

\[
\#p\asymp x^t/\log x,
\qquad \#b\asymp x^{1-t},
\]

and the physical logs contribute `asymp log^2x`.

Therefore the progression principal term is

\[
\boxed{\asymp x/\log x}.
\]

This was recorded explicitly to prevent the false implication

`Maynard centered discrepancy small => raw prime-semiprime cell small`.

## 11. Wright primary-source audit

Primary archive:

`literature/wright_2604.25177_source`

SHA-256:

`dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`

Read `b-c_with_fixed_R_4.tex` directly.

The improved Kloosterman theorem is explicitly `B(M,N,A;R)` with a fixed denominator factor `R`.

The full progression corollary requires, in its first range,

\[
N_{short}\le Q^{-33/28}X^{17/28-\epsilon}.
\]

For the present cell `Q=X^t`, `N_short=X^{1-t}`, this would require

\[
1-t\le17/28-33t/28,
\]

which is impossible. Its other two ranges require short-factor exponents at most about `0.078` or `0.160`, much shorter than `1-t~0.47-0.485`.

Conclusion: no Wright full-progression coverage of the balanced cell; using the fixed-`R` theorem after exposing a semiprime factor still requires restoring the varying factor family.

## 12. Yang 2026 primary-source audit

Primary archive:

`outputs/G191/sources/yang_2608.13299.tar`

SHA-256:

`89ca9cf5a72933b1f5d48fd42eae39284fdd86fdf0c9992af592c64923fb83c6`

Read `recent2.tex` directly.

Yang defines `lambda_q` to be well-factorable of level `Q` iff for **every** split `Q=Q_1Q_2` it is a convolution of 1-bounded sequences supported on the corresponding two factor ranges.

For `nu in [3/8,1/2]`, Theorem 1.1 has level exponent

\[
L(\nu)=1/4+\nu.
\]

Theorem 1.2 permits an arbitrary divisor-bounded modulus factor `d~x^theta` only under

\[
0<\theta<\nu-\epsilon,
\]

with remaining well-factorable level `L(nu)-theta` in this `nu` regime.

For the balanced prime–semiprime cell, set `nu=1-t`.

### Whole semiprime in well-factorable slot

Level exponent is `lambda=5/4-t`. Use the required split `(lambda/3,2lambda/3)`. For every `t>1/2`,

\[
t/2>lambda/3,
\qquad t>2lambda/3.
\]

No factorization of `c=qr` fits that split. Thus a legal well-factorable sequence vanishes on this support.

### One balanced prime in arbitrary d slot

Set `theta=t/2`; remaining level exponent is

\[
lambda'=5/4-3t/2.
\]

The remaining prime exponent `t/2` exceeds `lambda'/2` exactly when `t>1/2`, so the balanced level split again forces the legal well-factorable weight to vanish.

### Whole semiprime in arbitrary d slot

Would require `theta=t<nu=1-t`, impossible.

Therefore the balanced survivor is a Yang support no-match independently of the additional growing-residue issue.

One initial source-print attempt hit a Windows console encoding error on a copyright character; the source was then reread with ASCII-safe escaping. No file was written or altered by that failed print.

## 13. Peer cross-checks after independent reconstruction

After the source-level work above, read peer results for adversarial comparison:

- G188;
- G191;
- G196;
- G197.

They are consistent with the derived Maynard window and with the existence of balanced-semiprime obstructions. G213 adds the explicit prime–semiprime physical `O(x)` upper bound, the all-target `Omega(x/log x)` lower-scale witness, the `x/log x` principal-term calculation, and a balanced Yang support obstruction tailored to this cell.

No `outputs/G212` directory existed at the time of this child, so no G212 result was imported.

## 14. Final classification

Certified:

- exact reflected Maynard divisor window;
- real Maynard-centered coverage when a semiprime factor lies in the trimmed window;
- exact failure of both Maynard prime-modulus assignments;
- balanced, moderate-unbalanced and very-unbalanced nonfactorable semiprime cells;
- raw pointwise `O(N)` bound;
- for every fixed corridor `t`, existence at each large scale of some even target with raw balanced-cell mass `Omega(N/log N)`;
- centered principal term `asymp N/log N` on compact boxes;
- BC no power saving past `17/33` on the robust cell;
- Wright full-progression no-match and fixed-factor limitation;
- Yang well-factorability no-match for the balanced cell.

Not certified / deliberately not claimed:

- a pointwise `Omega(N/log N)` lower bound for every target;
- an `Omega(N/log N)` lower bound for the **centered discrepancy**;
- legality of deleting/keeping the raw cell after Route099 main allocation (G216 issue);
- Goldbach closure.

No Lean/lake command was used. No push was performed.
