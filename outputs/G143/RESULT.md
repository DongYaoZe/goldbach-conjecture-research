# G143 RESULT — independent hostile least-prime Stieltjes audit

Date: 2026-08-29  
Durable child: `goldbach-g143-260829`  
Logical session: `s_85058f2b3c2c1a275fcb46b0`

## Verdict

**Route073 contains a repairable exactness defect, but its repaired Stieltjes idea is sign-legal. Present Chen/Wu/Runbo nonnegative sieve results do not provide the moving least-prime cumulative control needed to make that idea close the Route010 margin.**

The decisive findings are:

1. Route073's displayed cumulative function
   \[
   A_N(y)=\sum_{p\le y<q}\Lambda(N-pq)
   \]
   is **not actually cumulative/monotone on the full stated support**. If `p<q<=alpha`, its atom enters at `y=p` and exits at `y=q`. Thus `dA_N` contains a negative jump at `q`, and Route073's claimed exact Stieltjes identity misses an explicit all-small correction. This is an exact algebraic flaw, confirmed by a finite atom checker.
2. The flaw is not fatal at the project's scale. Every offending `p<q<=alpha=N^(1/3)` has `pq<=alpha^2=N^(2/3)`, so the total correction is `O(N^(2/3) log^2 N)`, hence `o_A(N/log^A N)` for every fixed `A`. After deleting this short sector, or equivalently fixing `q>alpha` in the definition for **all** `y`, the Stieltjes identity is genuinely exact.
3. On that repaired support the smaller factor is unique, and the complete main semiprime packet is
   \[
   \mathcal T_2(N)=\mathfrak S(N)Q_N-
   \int_1^\alpha \frac{R_N(t)}t\,dt
   +o_A\!\left(\frac N{\log^A N}\right),
   \qquad \alpha=N^{1/3},
   \]
   where `Q_N` is the nonnegative weighted total main-semiprime count and `R_N(t)` is the nonnegative tail among crossing semiprimes with least prime `t<p<=alpha`.
4. Runbo Li's global `1.9728` theorem can legally supply a positive total term on a hypothetical Goldbach counterexample:
   \[
   Q_N\ge(0.9864+o(1))\mathfrak S(N)\frac N{\log N}.
   \]
   But neither Chen's classical global `(1,2)` theorem, Wu's fixed-range weighted inequalities, nor Runbo's finite `S_i` certificate states a uniform theorem for the exact moving cumulative `A_N(y)`/`R_N(y)` over the required continuum of `y`.
5. The legal positive-sieve substitute is much too weak. With classical BV, the high least-prime slice `t=N^u`, `1/6<=u<=1/3`, has the uniform upper envelope
   \[
   R_N(N^u)\le(4+o(1))\mathfrak S(N)\frac N{\log N},
   \]
   so inserting only this slice into the Stieltjes lower certificate permits a debit
   \[
   \boxed{\left(\frac23+o(1)\right)\mathfrak S(N)N.}
   \]
   Even if one **counterfactually** grants Runbo's structured maximum level
   \(
   \theta=19101/32000
   \)
   as an ordinary uniform linear-sieve level, its surviving high slice permits
   \[
   \boxed{
   \frac{25798}{57303}\mathfrak S(N)N
   =0.450203305237\ldots\,\mathfrak S(N)N.
   }
   \]
   Both are a full logarithmic scale above Route010's sharp reserve
   \[
   (e^\gamma-o(1))\frac N{\log N},
   \qquad e^\gamma=1.781072417990\ldots .
   \]
6. Therefore the Stieltjes reformulation is useful as a **legal coordinate system**, but current nonnegative cumulative `P2` technology does not close it. The semiprime packet must still be coupled, with signs intact, to neighboring Buchstab/smooth-core states.

This independently agrees with G135's eventual final verdict. G143 additionally identifies and isolates the exact defect in Route073's original displayed `A_N(y)`. Goldbach remains open.

---

## 1. Rebuilding the semiprime coefficient from Routes064/069

Set

\[
\alpha=N^{1/3}.
\]

After the already-audited squarefree, proper-prime-power and nonprimitive bookkeeping, consider a primitive squarefree semiprime complement

\[
m=pq<N,
\qquad p<q,
\qquad (pq,N)=1.
\]

Route064's full centered unique-small-prime formula is

\[
C_{N,\alpha}(pq)
=-\log p-\mathfrak S(N)\mu(q)+o(1)
=\mathfrak S(N)-\log p+o(1)
\]

when

\[
p\le\alpha<q.
\tag{1.1}
\]

If instead

\[
\alpha<p<q,
\]

the semiprime is alpha-rough. Since `mu(pq)=+1` and its physical high-divisor coefficient vanishes, the full centered coefficient is

\[
C_{N,\alpha}(pq)=+\mathfrak S(N)+o(1).
\tag{1.2}
\]

If both prime factors are at most `alpha`, then

\[
pq\le\alpha^2=N^{2/3}.
\tag{1.3}
\]

This entire all-small sector is power-short and should be removed globally before using the fixed-power bulk coefficient. This point becomes essential in the Stieltjes bookkeeping below.

Thus, after the short sector is removed, every retained semiprime has `q>alpha`, and the complete main semiprime contribution can be organized as

\[
\mathcal T_2(N)
=
\mathfrak S(N)Q_N-M_N(\alpha)
+o_A\!\left(\frac N{\log^A N}\right),
\tag{1.4}
\]

where `Q_N` counts **all** retained semiprimes with the nonnegative weight `Lambda(N-pq)`, while

\[
M_N(\alpha)
:=
\sum_{\substack{p\le\alpha<q\\p<q\\pq<N\\(pq,N)=1}}
(\log p)\Lambda(N-pq).
\tag{1.5}
\]

Equation (1.4) retains the favorable rough-semiprime parent instead of discarding it.

---

## 2. Route073's displayed `A_N(y)` is not a cumulative function

Route073 writes, for `2<=y<=alpha`,

\[
A_N^{\rm old}(y)
:=
\sum_{\substack{p\le y<q\\p,q\text{ prime}\\pq<N\\(pq,N)=1}}
\Lambda(N-pq).
\tag{2.1}
\]

The intent is to treat `A_N^{old}` as a nondecreasing cumulative measure whose positive jumps occur at the selected least prime `p`. That is false on the support literally written in (2.1).

Take an atom with

\[
p<q\le\alpha.
\]

As `y` increases:

- at `y=p`, the condition `p<=y<q` becomes true, so the atom jumps **up** by `w:=Lambda(N-pq)`;
- at `y=q`, the condition `y<q` fails, so the same atom jumps **down** by `w`.

Therefore, as a discrete Stieltjes measure,

\[
dA_N^{\rm old}
=
\sum_{p\le\alpha<q}w_{p,q}\,\delta_p
+
\sum_{p<q\le\alpha}w_{p,q}(\delta_p-\delta_q).
\tag{2.2}
\]

Consequently

\[
\int_{2^-}^{\alpha}\log t\,dA_N^{\rm old}(t)
=
M_N(\alpha)-D_{\rm short}(N),
\tag{2.3}
\]

where

\[
\boxed{
D_{\rm short}(N)
:=
\sum_{\substack{p<q\le\alpha\\pq<N\\(pq,N)=1}}
\Lambda(N-pq)\log\frac qp
\ge0.
}
\tag{2.4}
\]

Thus Route073's equation identifying the left side of (2.3) with `M_N(alpha)` is not exact as written.

Equivalently, because `A_N^{old}(alpha)` contains only the crossing atoms `p<=alpha<q`, the Route073 integration-by-parts expression equals

\[
(\mathfrak S(N)-\log\alpha)A_N^{\rm old}(\alpha)
+
\int_{2^-}^{\alpha}\frac{A_N^{\rm old}(t)}t\,dt
=
\mathcal T_{2,\rm cross}(N)+D_{\rm short}(N),
\tag{2.5}
\]

up to the independently tracked centered-error bookkeeping. The missing correction has the **optimistic sign** in a lower-bound application.

This is an exact refutation of the claim that the displayed Route073 definition gives an exact Stieltjes identity without an additional qualification.

### 2.1 Why the defect is nevertheless negligible

For every atom in (2.4), `pq<=alpha^2=N^(2/3)`. Crude counting and logarithmic weights give

\[
0\le D_{\rm short}(N)
\ll N^{2/3}(\log N)^2
=o_A\!\left(\frac N{\log^A N}\right)
\tag{2.6}
\]

for every fixed `A`.

So Route073 can be repaired in either of two equivalent ways:

1. remove the entire `pq<=alpha^2` semiprime range before defining the cumulative function; or
2. fix the final support condition `q>alpha` for every moving `y`.

G143 uses option 2 below.

---

## 3. Correct cumulative function and exact endpoint signs

Let `G_N` denote the retained primitive squarefree main-semiprime support with

\[
p<q,
\qquad q>\alpha,
\qquad pq<N,
\]

plus whichever common shell restriction is being used in the parent decomposition. Define

\[
\boxed{
A_N(y)
:=
\sum_{\substack{(p,q)\in G_N\\p\le\min(y,\alpha)}}
\Lambda(N-pq).
}
\tag{3.1}
\]

Now the support itself does not change with `y`. Hence `A_N(y)` is nonnegative, right-continuous and nondecreasing, with positive jumps only at the unique least prime `p`.

For `b<=alpha`, atomic Stieltjes integration gives exactly

\[
M_N(b)
=
\int_{(1,b]}\log t\,dA_N(t)
=
\log b\,A_N(b)-\int_1^b\frac{A_N(t)}t\,dt.
\tag{3.2}
\]

There is no lower endpoint term because `A_N(1)=0`. At the upper endpoint, an atom at `p=b` is included by the right-continuous convention and is correctly represented by `log b A_N(b)`.

Define the crossing tail

\[
R_N(t)
:=
A_N(\alpha)-A_N(t)
=
\sum_{\substack{(p,q)\in G_N\\t<p\le\alpha}}
\Lambda(N-pq).
\tag{3.3}
\]

Then atomwise

\[
\boxed{
M_N(\alpha)
=
\int_1^\alpha\frac{R_N(t)}t\,dt.
}
\tag{3.4}
\]

Indeed an atom with least prime `p<=alpha` contributes

\[
\Lambda(N-pq)\int_1^p\frac{dt}{t}
=\Lambda(N-pq)\log p.
\]

Combining (1.4) and (3.4),

\[
\boxed{
\mathcal T_2(N)
=
\mathfrak S(N)Q_N
-
\int_1^\alpha\frac{R_N(t)}t\,dt
+o_A\!\left(\frac N{\log^A N}\right).
}
\tag{3.5}
\]

This is the clean sign-legal Stieltjes coordinate.

### 3.1 Exact negative-part threshold

Put

\[
y_0:=e^{\mathfrak S(N)}.
\]

Since `mathfrak S(N)=O(log log N)`, one has `y_0=N^{o(1)}<alpha` for large `N`. For `p<=y_0`,

\[
\mathfrak S(N)-\log p\ge0,
\]

so this small least-prime range is automatically favorable for a lower bound and may be discarded if desired.

For the genuinely negative crossing range,

\[
\boxed{
\sum_{y_0<p\le\alpha}
\Lambda(N-pq)\bigl(\mathfrak S(N)-\log p\bigr)
=
-\int_{y_0}^{\alpha}\frac{R_N(t)}t\,dt.
}
\tag{3.6}
\]

Thus the hostile problem is exactly a nonnegative cumulative **upper-tail** problem, not a license to multiply a Chen/Wu lower bound by a negative weight.

---

## 4. Least-prime uniqueness and primitive corrections

### 4.1 Least-prime uniqueness

On the crossing sector

\[
p\le\alpha<q,
\]

one has `p<q` strictly. A squarefree semiprime therefore has a unique smaller prime factor. There is no factor-order double counting and no endpoint ambiguity at `p=q`.

Prime squares `p=q` lie outside the crossing sector. They are part of the standard squarefree-replacement error and have at most `O(N^(1/2))` possible complement values, hence are negligible under the available logarithmic weights.

### 4.2 Nonprimitive semiprimes when the outer complement is prime

Let

\[
n=N-pq
\]

be prime. If a prime factor, say `p`, divides both `pq` and `N`, then

\[
p\mid N-pq=n.
\]

Since `n` is prime, this forces

\[
n=p.
\]

The same argument holds for `q`. Hence nonprimitive prime-complement representations are tied to prime divisors of `N` and contribute only `N^{o(1)}`/polylogarithmically many exceptional atoms, much smaller than `N/log^A N`.

### 4.3 Proper prime powers in the outer `Lambda` variable

If `n=r^k`, `k>=2`, then there are only `O(N^(1/2))` possible values of `n`; after the available `Lambda` and least-prime logarithmic factors their total contribution is `O(N^(1/2) polylog N)`. If additionally `(pq,N)>1`, the common prime must also divide `n`, giving an even smaller divisor-of-`N` exceptional family.

### 4.4 All-small semiprimes

The exact Stieltjes defect itself identifies the necessary short exclusion. If `p<q<=alpha`, then `pq<=N^(2/3)`. Its total possible weighted contribution is power-negligible by (2.6).

Thus the repaired cumulative support is consistent with the already-audited Route064 primitive/proper-prime-power bookkeeping.

---

## 5. What the primary Chen/Wu/Runbo machinery actually controls

### 5.1 Chen 1973

Chen's original `1+2` theorem is a global almost-prime statement: every sufficiently large even integer is a prime plus a number with at most two prime factors. The original Chinese article is

`陈景润, 大偶数表为一个素数及一个不超过二个素数的乘积之和, 中国科学 (1973), 111–128`.

An open primary scan was independently located during this audit, with DOI metadata `10.1360/za1973-3-2-111`; the source host timed out when the child attempted to archive it locally. No numerical claim in this result depends on an unverified transcription of that scan.

The point relevant here is structural: the classical Chen conclusion is global `P2` information, not a theorem giving the least-prime cumulative distribution `A_N(y)` uniformly for a moving `y` all the way to `N^(1/3)`.

### 5.2 Wu 2008

Wu defines

\[
A=\{N-p:p<N,\ p\text{ prime}\},
\]

and the nonnegative sieve count

\[
S(A;P(N),z)=|\{a\in A:(a,P(z))=1\}|.
\]

Lemma 2.2 gives a one-sided global certificate

\[
4D_{1,2}(N)
\ge
3\Upsilon_1+\Upsilon_2-\Upsilon_3-\Upsilon_4
+\Upsilon_5+\Upsilon_6-2\Upsilon_7-\cdots-\Upsilon_{11}
+O(N^{1-\kappa_1}),
\tag{5.1}
\]

where the `Upsilon_i` are nonnegative sieve counts with specified fixed prime-factor ranges. The theorem ultimately fixes parameter values and combines these one-sided estimates.

This is not an identity of configurations and not a theorem of the form

\[
A_N(y)\ge L(y)
\quad\text{or}\quad
R_N(y)\le U(y)
\]

with a source-stated constant uniformly for arbitrary moving `y`. In particular the final Wu certificate is blind to the first power-sized negative crossing band below its smallest extracted-factor cutoff (G128's configuration check gives `u<1/11.49` for the later Runbo parameter choice).

### 5.3 Runbo Li 2026

Runbo Li proves

\[
D_{1,2}(N)
\ge
1.9728\,C(N)\frac N{(\log N)^2},
\qquad
\mathfrak S(N)=2C(N).
\tag{5.2}
\]

His weighted-sieve implementation fixes

\[
\kappa_1=1/11.49,
\qquad
\kappa_2=1/6.18,
\]

and estimates a finite family `S_1,...,S_15`. The difficult terms use one-sided Chen switching and linear/Harman sieve bounds. The paper also records a maximum possible structured Goldbach distribution level

\[
\theta_{\max}
=
\frac{19101}{32000}
=0.59690625\ldots .
\tag{5.3}
\]

That level is stated under structured/well-factorable smooth-modulus hypotheses. It is not a black-box ordinary level of distribution for every moving least-prime cumulative sequence.

Most importantly for G143, the final published conclusion remains the global (5.2), not a uniform continuum of lower/upper inequalities for `A_N(y)` or `R_N(y)`.

### 5.4 Ordinary lower beta sieve still has zero main term at `alpha`

The linear lower-sieve function satisfies

\[
f(s)=0\qquad(0<s\le2).
\]

At `z=N^(1/3)` and classical BV level `theta=1/2`,

\[
s=\frac{\theta}{1/3}=\frac32<2.
\]

Even granting Runbo's maximum level (5.3) as if it were ordinary,

\[
s=3\theta_{\max}=1.79071875<2.
\]

Thus there is no positive ordinary lower-sieve main at the endpoint in either case. This prevents extracting a useful positive lower bound for the rough endpoint merely by invoking a standard beta sieve.

---

## 6. The legal global positive term from Runbo

Assume `N` is a hypothetical Goldbach counterexample, as required in the Route010 contradiction architecture.

Then a `P1` complement in Runbo's `D_{1,2}` would be an actual Goldbach representation and is absent. Remove:

- prime-square `P2` complements, `O(N^(1/2))`;
- all-small semiprimes `pq<=N^(2/3)`;
- the primitive/proper-prime-power exceptional pieces from Section 4.

These removals are negligible relative to (5.2).

To recover the exact `Lambda(n)` weight on the outer prime, discard for instance `n<N/log^K N` for large fixed `K`; its cardinality is negligible at the `N/log^2 N` scale, while on the remainder

\[
\log n=\log N+O(\log\log N).
\]

Therefore the retained weighted total satisfies

\[
\boxed{
Q_N
\ge
(1.9728+o(1))C(N)\frac N{\log N}
=

(0.9864+o(1))\mathfrak S(N)\frac N{\log N}.
}
\tag{6.1}
\]

Multiplying (6.1) by the positive scalar `mathfrak S(N)` is sign-legal, giving

\[
\mathfrak S(N)Q_N
\ge
(0.9864+o(1))\mathfrak S(N)^2\frac N{\log N}.
\tag{6.2}
\]

This is the strongest clean constructive contribution furnished by the current global Chen/Runbo theorem to (3.5).

---

## 7. Uniform positive upper-sieve control of only part of the `p` range

Define the larger nonnegative tail

\[
B_N(t):=Q_N-A_N(t).
\tag{7.1}
\]

It includes the crossing tail `R_N(t)` and the favorable rough semiprimes, so

\[
0\le R_N(t)\le B_N(t).
\tag{7.2}
\]

Every semiprime in `B_N(N^u)` is `N^u`-rough. Thus a standard one-dimensional upper sieve for the reflected-prime sequence gives a legal overcount.

For fixed `u>0`, the Goldbach local survival product has the standard normalization

\[
V_N(N^u)
=
\left(\frac{e^{-\gamma}}u+o(1)\right)
\frac{\mathfrak S(N)}{\log N}.
\tag{7.3}
\]

If an ordinary level `theta` is available and

\[
s=\frac\theta u\le3,
\]

the upper linear-sieve function is

\[
F(s)=\frac{2e^\gamma}{s}.
\]

Hence, after restoring the outer `Lambda` weight,

\[
B_N(N^u)
\le
\left(\frac2\theta+o(1)\right)
\mathfrak S(N)\frac N{\log N}.
\tag{7.4}
\]

This is genuine moving-`u` **upper** control on a high least-prime range. It is the useful part of the range requested by G143. What fails is its scale when integrated.

### 7.1 Classical BV slice

Take `theta=1/2`. For

\[
\frac16\le u\le\frac13,
\]

one has `3/2<=s<=3`, so

\[
\boxed{
R_N(N^u)\le B_N(N^u)\le
(4+o(1))\mathfrak S(N)\frac N{\log N}.
}
\tag{7.5}
\]

Inserting only this high slice into the negative term in (3.5) gives the theorem-produced envelope

\[
\begin{aligned}
\int_{N^{1/6}}^{N^{1/3}}
\frac{R_N(t)}t\,dt
&\le
(4+o(1))\mathfrak S(N)\frac N{\log N}
\left(\frac16\log N\right)\\
&=
\boxed{
\left(\frac23+o(1)\right)\mathfrak S(N)N.
}
\end{aligned}
\tag{7.6}
\]

This is an upper envelope, not a claim that the actual moment equals that size. But a lower-bound certificate based only on the current nonnegative inequalities must pay it.

### 7.2 Counterfactual Runbo-level slice

Now deliberately grant more than Runbo's theorem states: pretend

\[
\theta=\frac{19101}{32000}
\]

is an ordinary uniform level for (7.4). Then for

\[
\frac\theta3\le u\le\frac13,
\]

one has `s<=3` and

\[
B_N(N^u)
\le
\left(\frac2\theta+o(1)\right)
\mathfrak S(N)rac N{\log N},
\qquad
\frac2\theta=rac{64000}{19101}.
\]

Integrating this high slice yields exactly

\[
\begin{aligned}
\frac2\theta\left(\frac13-\frac\theta3\right)
\mathfrak S(N)N
&=
\frac{2(1-\theta)}{3\theta}\mathfrak S(N)N\\
&=
\boxed{
\frac{25798}{57303}\mathfrak S(N)N
}\\
&=
0.450203305237\ldots\,\mathfrak S(N)N.
\end{aligned}
\tag{7.7}
\]

Thus even after granting away the source-hypothesis problem, the constant-scale obstruction remains.

---

## 8. Comparison with Route010's `e^gamma` margin

Route010 supplies the sharp counterexample requirement

\[
\mathcal E_\triangle(N;\alpha)
\le
-(e^\gamma-o(1))\frac N{\log N},
\qquad
 e^\gamma=1.781072417990\ldots .
\tag{8.1}
\]

The positive contribution furnished by Runbo is only

\[
0.9864\,\mathfrak S(N)^2\frac N{\log N},
\tag{8.2}
\]

whereas the legal positive-sieve tail envelopes (7.6) and (7.7) are fixed positive multiples of

\[
\mathfrak S(N)N.
\tag{8.3}
\]

Since uniformly

\[
\mathfrak S(N)=O(\log\log N)=o(\log N),
\]

(8.2) is `o(S(N)N)`. Therefore changing the global Chen constant `1.9728` even to the conjectural `2` cannot repair the scale gap.

Relative to Route010, a debit `c S(N)N` is larger than `e^gamma N/log N` by the factor

\[
\asymp \mathfrak S(N)\log N.
\tag{8.4}
\]

On the primorial-type stress sequence where Route010 is sharp,

\[
\mathfrak S(N)\sim e^\gamma\log\log N,
\]

so this ratio grows like

\[
c\log N\log\log N.
\]

The obstruction is therefore not a small numerical miss. It is a full logarithmic-scale failure.

---

## 9. Exact answer to the moving-`y` question

The source audit supports the following classification.

### Available now

1. **Global lower control of total `P2` mass:** Runbo's `1.9728` theorem, legally converted to the weighted total `Q_N` under the counterexample assumption.
2. **Moving high-tail upper control:** classical BV + upper linear sieve gives (7.5) uniformly on fixed compact `u` ranges where the ordinary sieve parameter is valid.
3. **Exact deterministic Stieltjes conversion:** after fixing the support, (3.2)–(3.6) are exact and sign-legal.

### Not available from the inspected sources

1. A source-stated nontrivial lower bound for the exact `A_N(y)` uniformly as `y` moves through the negative power-sized least-prime range.
2. An upper bound for `R_N(y)` whose average size is smaller by the extra factor roughly `S(N)/log N` needed to match the Route010 reserve.
3. A positive ordinary lower beta-sieve main at `z=N^(1/3)`; `f(s)=0` at both BV and the optimistically granted Runbo level.
4. A legal way to multiply Wu/Chen's global one-sided certificate by `S(N)-log p` after the fact.

The safe favorable interval

\[
p\le e^{\mathfrak S(N)}=N^{o(1)}
\]

needs no sieve lower bound because its centered coefficient is already nonnegative. The difficult interval begins immediately above it and extends to `N^(1/3)`. Current positive upper-sieve control is uniform on portions of this interval, but too large when integrated.

---

## 10. Comparison with G135

G143 rebuilt the route before consulting G135's eventual final file. The independent conclusions then matched:

- fix `q>alpha` in the cumulative support;
- retain the positive rough `P2` parent in `Q_N`;
- use the legal identity `T_2=S Q-M` and a nonnegative tail integral;
- Runbo gives the global positive constant `0.9864` in `S` normalization;
- BV high-slice debit is `2/3 S(N)N`;
- even the counterfactual Runbo-level debit is `25798/57303 S(N)N`;
- present nonnegative cumulative technology misses the Route010 scale.

Accordingly, G143 does **not** refute G135's final verdict; it refutes only an optimistic interpretation of the earlier exploratory probes.

G143 adds one independent correction: Route073's original displayed `A_N(y)=sum_{p<=y<q}` is not literally monotone and does not give the advertised exact Stieltjes identity until the `q<=alpha` short sector is removed. G135's final result already uses the repaired fixed-support definition, so this defect does not infect G135's final formula.

Also, G135's early finite `stieltjes_check.py` prefilters `q>alpha` and sets its test integral atomwise; it therefore checks the repaired algebra, not the original Route073 moving-support definition. G143's separate `stieltjes_hostile_check.py` explicitly tests the missing negative `q` jumps.

---

## 11. What theorem would actually be needed

From (3.5), a semiprime-only cumulative theorem fitting a fixed positive Route010 gap would have to imply something like

\[
\int_1^\alpha\frac{R_N(t)}t\,dt
\le
\mathfrak S(N)Q_N
+(e^\gamma-\delta)\frac N{\log N}
\tag{11.1}
\]

for some fixed `delta>0`.

Using only Runbo's global lower bound for the positive term, the sufficient standalone version becomes

\[
\int_1^\alpha\frac{R_N(t)}t\,dt
\le
\left(
0.9864\mathfrak S(N)^2+e^\gamma-\delta
\right)
\frac N{\log N}.
\tag{11.2}
\]

No inspected source proves a bound of this strength. Moreover the standard Hardy–Littlewood/Buchstab calibration predicts a derivative-sized semiprime moment on `S(N)N` scale, so (11.2) is heuristically doubtful as a semiprime-only assertion.

The credible constructive target therefore remains a **signed cross-sector Buchstab inequality** in which the semiprime derivative is canceled together with neighboring smooth-core `P3`/higher states before absolute values are taken. The Stieltjes variables can still be useful coordinates inside such a larger signed linear program.

---

## 12. Reproducibility check

`outputs/G143/stieltjes_hostile_check.py` independently enumerates finite prime atoms and verifies the exact jump defect. Representative output:

```text
N=5000  crossing=118 internal=1 M=958.298246233 D_short=11.057640495 I_bad=947.240605738
N=10000 crossing=212 internal=2 M=1872.925351276 D_short=27.929940828 I_bad=1844.995410448
N=20000 crossing=331 internal=3 M=3209.765338711 D_short=40.083473522 I_bad=3169.681865189
N=50000 crossing=687 internal=1 M=7323.587148721 D_short=19.969330100 I_bad=7303.617818621
```

It checks

\[
I_{\rm old}=M-D_{\rm short}
\]

exactly up to floating-point roundoff, while the fixed `q>alpha` cumulative has `I_fixed=M`. It also reproduces

\[
0.9864=1233/1250,
\quad
\theta=19101/32000,
\quad
2/\theta=64000/19101,
\quad
\frac{2(1-\theta)}{3\theta}=25798/57303.
\]

The finite enumeration is only an algebraic sanity check; the identities above are proved atomwise and do not rely on computation.

---

## Final classification

- Route064/069 crossing semiprime coefficient `S(N)-log p`: **survives independent rebuild**.
- rough semiprime coefficient `+S(N)`: **survives independent rebuild**.
- least-prime uniqueness on `p<=alpha<q`: **proved exact**.
- Route073 displayed `A_N(y)=sum_{p<=y<q}` is nondecreasing: **refuted as literally written**.
- Route073 displayed Stieltjes identity is exact on its literal support: **refuted; correction `D_short` given explicitly**.
- all-small correction `D_short`: **proved power-negligible**.
- fixed-support `q>alpha` cumulative Stieltjes identity: **proved exact**.
- standard primitive/proper-prime-power corrections: **negligible, independently rechecked at the semiprime level**.
- Runbo global `1.9728` -> weighted `Q_N` lower on a counterexample: **legal**.
- current Chen/Wu/Runbo theorem gives the needed moving-`y` cumulative lower law: **not found / not stated in inspected primary sources**.
- classical BV moving high-tail upper bound: **available but loses `(2/3)S(N)N` on `u in [1/6,1/3]` when propagated through Stieltjes**.
- optimistically granting Runbo's maximum level as ordinary: **still loses `25798/57303 S(N)N` on its high slice**.
- current nonnegative cumulative `P2` closure against Route010 `e^gamma N/log N`: **refuted at the theorem-produced certificate scale**.
- G135 final no-closure verdict: **independently confirmed**.
- need for a signed cross-sector Buchstab/smooth-core theorem: **open and still the main target**.
- Goldbach conjecture: **open**.
