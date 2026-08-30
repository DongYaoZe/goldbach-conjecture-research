# G291 RESULT — hostile duplicate of Route123: first log-q boundaryization survives, with sharper prime-power support

Date: 2026-08-30  
Durable child: `goldbach-g291-260830`  
Logical session: `s_ceaf70e5dc65757bf6acea36`

## Verdict

**PASS / HOSTILE-CERTIFIED.** I independently rederived Route123 before reading G252's own `RESULT.md` or `TRACE.md`, then unblinded and found no contradiction.

The exact first arithmetic `log q` coefficient is
\[
\boxed{
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q=((c_R\log)*\mu)(y).
}
\tag{G291.1}
\]
Writing `u_R(y)` for the full prime-power part of `y` supported on primes `<=R`, `v_R(y)=y/u_R(y)`, and `S=s_R(y)=rad(u_R(y))`, one has the full prime-power identity
\[
\boxed{
D_R(y)=\mu(v_R(y))\left[
\mu(u_R(y))1_{u_R(y)\le R}\log u_R(y)
+\sum_{\substack{s\mid u_R(y)\\s\le R}}\mu(s)\Lambda(u_R(y)/s)
\right].
}
\tag{G291.2}
\]
Hence
\[
\boxed{S\le R\Longrightarrow D_R(y)=0,}
\tag{G291.3}
\]
and
\[
\boxed{D_R(y)\ne0\Longrightarrow R<S\le R^2.}
\tag{G291.4}
\]

The hostile duplicate also yields a sharper exact classification of all repeated-small-prime-power cases:

- if `v_R(y)` is not squarefree, then `D_R(y)=0`;
- if at least two distinct primes occur to exponent `>=2` in `u_R(y)`, then `D_R(y)=0`;
- if `u_R(y)=S` is squarefree, then
  \[
  \boxed{
  D_R(y)=\mu(v_R(y))\mu(S)
  \left(1_{S\le R}\log S-
  \sum_{\substack{p\mid S\\S/p\le R}}\log p\right);
  }
  \tag{G291.5}
  \]
- if exactly one base prime `p` is repeated, write
  \[
  u_R(y)=p^aW,\qquad a\ge2,\quad W\text{ squarefree},\quad (p,W)=1,
  \]
  so `S=pW`; then
  \[
  \boxed{
  D_R(y)=\mu(v_R(y))\mu(W)\log p
  \left(1_{W\le R}-1_{S\le R}\right).
  }
  \tag{G291.6}
  \]

Thus repeated prime powers do not create a hidden counterexample. They either vanish or are themselves a single cutoff-crossing boundary term.

The exact support is narrower than the coarse collar `(R,R^2]`: in the squarefree-small-part case nonvanishing requires
\[
S>R,\qquad S/P^+(S)\le R,
\tag{G291.7}
\]
and in the unique-repeated-base case it requires
\[
S>R,\qquad S/p\le R
\tag{G291.8}
\]
for that repeated base `p`. In particular
\[
|D_R(y)|\le2\log R.
\tag{G291.9}
\]

The finite Mellin derivative can also be restored legally across the already-negligible Route118 Type-I and high-q pieces. The gcd map `(d,q)` and the Type-II cutoff are never differentiated: the Mellin parameter is inserted only into the finite coefficient `q^{-\eta/L}`. An extra `log q` costs only one spare logarithmic power in the high-q Rankin tail and a poly-`loglog N` factor in the Type-I aggregate, both absorbable by the existing arbitrary-log budgets.

Therefore, if
\[
\mathcal T^{II}(\eta)=
\sum_{q\le Q}c_R(q)q^{-\eta/L}K_q^{II}(N),
\]
with `K_q^{II}` the Route118 post-BV survivor and `Q` chosen with spare tail budget, then for every fixed `A`
\[
\boxed{
\mathcal T^{II\,'}(0)
=-\frac1L\mathcal B_1(N)+O_A(NL^{-A}),
}
\tag{G291.10}
\]
where, after harmless relabelling of `A`,
\[
\boxed{
\mathcal B_1(N)=
\sum_{dk+y=N}\mu(d)\log k\,D_R(y).
}
\tag{G291.11}
\]
No pointwise Taylor expansion of the discontinuous arithmetic kernel is used or justified.

The sharp theorem-facing first-derivative target is therefore
\[
\boxed{
\mathcal B_1(N)=o(N)
}
\tag{G291.12}
\]
for **every** sufficiently large fixed even target `N`, not merely on average over `N`. By (G291.5)–(G291.8), this may equivalently be requested only on the exact pivotal one-toggle boundary described below. This estimate remains OPEN. It would control a legitimate first-order `1/L` deformation term but would not by itself prove the zeroth-order Route118 Type-II aggregate small.

**Goldbach remains OPEN.**

---

## 1. Independent derivation of the full coefficient formula

Route118 has
\[
b_R(s)=\mu(s)1_{s\le R},\qquad
h_R(h)=1_{P^+(h)\le R},\qquad
c_R=b_R*h_R.
\tag{G291.13}
\]
Let `\delta f(n)=f(n)\log n`. Dirichlet convolution obeys the exact derivation rule
\[
\delta(f*g)=(\delta f)*g+f*(\delta g).
\tag{G291.14}
\]

Define
\[
a_R:=h_R*\mu.
\]
Coefficientwise,
\[
\boxed{
a_R(n)=\mu(n)1_{P^-(n)>R}.}
\tag{G291.15}
\]
Indeed, at every prime `p<=R`, convolution of the local sequence `1,1,1,...` with `1,-1,0,...` kills every positive exponent; at primes `p>R`, only the `h_R(1)` term remains, so one gets `\mu(n)`, which is zero when a rough prime is repeated.

Let
\[
\lambda_R(n):=\Lambda(n)1_{P^+(n)\le R}.
\]
For an R-smooth integer `n`,
\[
\log n=\sum_{d\mid n}\Lambda(d),
\]
and every prime-power divisor `d` is again R-smooth. Hence
\[
\boxed{\delta h_R=h_R*\lambda_R.}
\tag{G291.16}
\]
Therefore
\[
\begin{aligned}
D_R
&=(\delta c_R)*\mu\\
&=((\delta b_R)*h_R+b_R*(\delta h_R))*\mu\\
&=(\delta b_R)*a_R+b_R*a_R*\lambda_R\\
&=(\delta b_R+b_R*\lambda_R)*a_R.
\end{aligned}
\tag{G291.17}
\]

Write uniquely
\[
y=uv,
\quad
u:=u_R(y)=\prod_{p\le R}p^{v_p(y)},
\quad
v:=v_R(y)=\prod_{p>R}p^{v_p(y)}.
\]
The first factor in (G291.17) is R-smooth while `a_R` is R-rough. Therefore a nonzero convolution term must place the complete small-prime part `u` into the first factor and the complete rough part `v` into `a_R`. Evaluating the two summands gives exactly (G291.2).

This proof includes all repeated prime powers and needs no squarefreeness assumption on `y`.

---

## 2. Full repeated-prime-power classification

Let `S=rad(u)`.

### 2.1 Rough square factors

If `v` is not squarefree, then `\mu(v)=0` in (G291.2), so
\[
D_R(y)=0.
\]
Thus rough prime powers cannot be a counterexample.

### 2.2 Two or more repeated small bases

A nonzero term in the sum
\[
\sum_{s\mid u,s\le R}\mu(s)\Lambda(u/s)
\]
requires
\[
u/s=p^j
\tag{G291.18}
\]
for one prime `p<=R`. Since `\mu(s)\ne0`, `s` is squarefree. Every prime `r\ne p` dividing `u` must occur in `s` to its full exponent, so its exponent in `u` must be exactly one. Consequently, if two distinct small primes are repeated in `u`, no term (G291.18) exists. The first term in (G291.2) also vanishes because `\mu(u)=0`. Hence `D_R(y)=0`.

### 2.3 Squarefree small part

If `u=S` is squarefree, `u/s` can be a prime power only when `s=S/p` and `u/s=p`. Thus
\[
D_R(y)=\mu(v)\left[
\mu(S)1_{S\le R}\log S
+\sum_{p\mid S,S/p\le R}\mu(S/p)\log p
\right].
\]
Since `\mu(S/p)=-\mu(S)`, this is (G291.5).

If `S\le R`, every `p|S` occurs in the second sum and
\[
\sum_{p\mid S}\log p=\log S,
\]
so the expression vanishes exactly.

If `S>R`, all pivotal prime terms have the same sign. Therefore nonvanishing is equivalent to the existence of at least one `p|S` with `S/p\le R`, which is equivalent to (G291.7).

### 2.4 Exactly one repeated base

Let `u=p^aW`, `a>=2`, with `W` squarefree and `(p,W)=1`. For (G291.18), every prime of `W` must lie in `s`, while the exponent of `p` in squarefree `s` is either zero or one. Hence the only possible divisors are
\[
s=W\quad\text{and}\quad s=pW=S.
\]
They contribute respectively `\mu(W)\log p` and `\mu(S)\log p=-\mu(W)\log p`, subject to the cutoff `s<=R`. The `\mu(u)` term vanishes. This proves (G291.6).

If `S\le R`, both terms occur and cancel. If `S>R`, only the `W` term can survive, and it does so exactly when `W=S/p\le R`.

---

## 3. Support theorem

The preceding classification proves (G291.3) directly in every possible prime-power pattern.

For the upper bound, suppose `D_R(y)\ne0`. In either the squarefree or unique-repeated case there exists a relevant prime `p<=R` with
\[
S/p\le R.
\]
Thus
\[
S\le pR\le R^2.
\]
Together with (G291.3),
\[
D_R(y)\ne0\implies R<S\le R^2.
\]

The exact classification is stronger: the entire collar is not automatically populated. In the squarefree case the pivotal set is
\[
\mathcal P_R(S):=\{p\mid S:S/p\le R\},
\]
and on `S>R`
\[
D_R(y)=-\mu(v)\mu(S)\sum_{p\in\mathcal P_R(S)}\log p.
\tag{G291.19}
\]
In the unique-repeated case only the repeated base can be pivotal.

Finally, in the squarefree case
\[
|D_R(y)|\le\sum_{p\mid S}\log p=\log S\le2\log R,
\]
while the unique-repeated case is bounded by `log R`. This proves (G291.9).

---

## 4. Exact finite hostile checker

`outputs/G291/check_G291_boundary.py` implements `D_R` three ways using exact integer coefficient vectors for the independent formal symbols `log p`:

1. direct divisor definition (G291.1);
2. full prime-power formula (G291.2);
3. the squarefree / unique-repeated / multiple-repeated classification (G291.5)–(G291.6).

It checks `R=2,3,5,7,10,30` and every `1<=y<=5000`, including repeated small prime powers, multiple repeated bases, and nonsquarefree rough parts. It also asserts (G291.3) and (G291.4).

Run result:

```text
PASS: exact identities/support verified for y<= 5000 and R in 2,3,5,7,10,30
```

This is finite evidence only; the proof is the convolution argument above.

---

## 5. Legal finite Mellin derivative and restoration of deleted pieces

Let
\[
K_q^{\rm full}(N)
:=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\tag{G291.20}
\]
Route118 writes the prime-selector face as the signed `c_R(q)` aggregate of these kernels and removes:

1. a high-q tail by the reciprocal R-smooth Rankin estimate;
2. the actual-modulus Type-I region
   \[
   \frac d{(d,q)}\le \frac{X_q^{1/2}}{(\log X_q)^B},\qquad X_q=N/q,
   \tag{G291.21}
   \]
   by maximal all-residue Möbius Bombieri–Vinogradov.

The raw Type-II indicator is discontinuous in q through divisibility, `(d,q)`, `X_q`, and (G291.21). G291 never differentiates that indicator.

Instead choose `Q=Q_A` with spare logarithmic budget and define the **finite** deformation
\[
\mathcal T^{II}(\eta)
=\sum_{q\le Q}c_R(q)q^{-\eta/L}K_q^{II}(N),
\qquad L=\log(3N).
\tag{G291.22}
\]
For fixed finite `N`, differentiation is termwise exact:
\[
-L\mathcal T^{II\,'}(0)
=\sum_{q\le Q}c_R(q)(\log q)K_q^{II}(N).
\tag{G291.23}
\]
The gcd and cutoff are held fixed because they do not depend on `eta`. Thus there are no derivative boundary terms from gcd jumps or the cutoff discontinuity.

### 5.1 High-q restoration

Route118/G245 has the exact counting bound
\[
|S_q(N)|\le \frac{N\log N}{q}
\tag{G291.24}
\]
with no extra endpoint `+O(log N)`. On the nonempty range `q<N`, `\log q\le L`. Therefore the `log q`-weighted tail is bounded by the same reciprocal R-smooth Rankin tail with one extra power of `L`; asking the tail cutoff for one or two spare logarithmic powers restores
\[
\sum_{q>Q}c_R(q)(\log q)K_q^{\rm full}(N)=O_A(NL^{-A}).
\tag{G291.25}
\]
No count of the smooth q-family is introduced.

### 5.2 Type-I restoration and theorem ledger

The external input is M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, printed page 115 (PDF page 5 of the cached file `literature/murty_vatwani_chowla.pdf`). The proposition explicitly states, citing Corollary 1 of Siebert–Wolke [12], that for every fixed `A>0` there exists `B=B(A)` such that
\[
\sum_{a\le x^{1/2}/(\log x)^B}
\max_{r\bmod a}\max_{Y\le x}
\left|\sum_{\substack{m\le Y\\m\equiv r\pmod a}}\mu(m)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{G291.26}
\]
The statement has:

- coefficient sequence exactly `\mu(m)`;
- averaging variable the progression modulus `a`;
- **all** residue classes `r mod a`, with no coprimality/primitive restriction;
- a maximum over physical endpoints `Y<=x`;
- uniform modulus range through `x^{1/2}/(log x)^B`;
- arbitrary fixed logarithmic saving, with `B` allowed to depend on the requested saving.

The source itself attributes this to H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), no. 4, 327–341, Corollary 1.

For Route118, fixing `(q,d)` and writing `g=(d,q)` makes the actual progression modulus
\[
a=d/(d,q).
\]
For each `(q,a)` there are at most `\tau(q)` possible gcd values `g|q`; residues and endpoints are not merged but are separately dominated by the two maxima in (G291.26). Abel summation of the `log k` weight costs `O(L)`. Therefore, requesting saving exponent `C`,
\[
|K_q^I(N)|\ll_C
L\tau(q)\frac{N/q}{(\log(N/q))^C}.
\tag{G291.27}
\]
On `q<=Q_A=exp(O_A((loglog N)^4))`, `log(N/q)\asymp L` and
\[
\log q\le \log Q_A=O_A((\log\log N)^4).
\]
Using the already-certified reciprocal family count
\[
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4,
\tag{G291.28}
\]
we get
\[
\sum_{q\le Q_A}|c_R(q)|(\log q)|K_q^I(N)|
\ll_C
N L^{1-C}(\log Q_A)(\log R)^4.
\tag{G291.29}
\]
Since `log Q_A` and `log R` are fixed powers of `loglog N`, choosing `C` with spare fixed powers gives
\[
\boxed{
\sum_{q\le Q_A}c_R(q)(\log q)K_q^I(N)
=O_A(NL^{-A}).
}
\tag{G291.30}
\]

This is the full exponent/family-count ledger needed for the first derivative: the only new cost relative to Route118 is `log q`, and it is poly-`loglog`, not a q-family cardinality factor.

### 5.3 Reassembly

Restoring (G291.25) and (G291.30) into (G291.23) gives the full finite first moment up to arbitrary-log error. Fixing `(d,k)` and setting `y=N-dk`, the relation `qm=y` makes q run exactly over divisors of y, so
\[
\sum_q c_R(q)(\log q)\mu(y/q)=D_R(y).
\]
Hence (G291.10)–(G291.11) follow.

This is a legal derivative of a finite coefficient deformation. It is **not** a Taylor expansion of `K_q^{II}` as a smooth function of `log q/L`.

---

## 6. Complementary log moment

After unblinding I also checked G252's exact complementary identity. Define
\[
\widetilde D_R(y)
:=\sum_{q\mid y}c_R(q)\mu(y/q)\log(y/q).
\]
Then
\[
\boxed{
D_R(y)+\widetilde D_R(y)=\nu_R(y)\log y,
}
\tag{G291.31}
\]
because `log q+log(y/q)=log y` and `c_R*\mu=\nu_R`.

On selector-excluded fibers, `\nu_R(y)=0`, so q-log and complementary-m-log moments cancel if they occur with equal coefficients. The actual post-BV Type-II cutoff is asymmetric in q and m, so (G291.31) is a useful guardrail but not a proof of smallness.

---

## 7. Sharp theorem-facing B1 target

Because of the exact support classification, (G291.11) may be written with no contribution outside the pivotal boundary.

Let `y=N-dk`, `u=u_R(y)`, `v=v_R(y)`, `S=rad(u)`. Then the only nonzero cases are:

### Squarefree small part

If `u=S` is squarefree, `v` is squarefree, `S>R`, and `S/P^+(S)<=R`, then
\[
D_R(y)=-\mu(v)\mu(S)
\sum_{\substack{p\mid S\\S/p\le R}}\log p.
\tag{G291.32}
\]

### One repeated small base

If `u=p^aW`, `a>=2`, with `W` squarefree, `v` squarefree, `S=pW>R`, and `W<=R`, then
\[
D_R(y)=\mu(v)\mu(W)\log p.
\tag{G291.33}
\]

All other fibers contribute zero.

Thus the sharp first-derivative theorem request is the pointwise fixed-target estimate
\[
\boxed{
\sum_{dk+y=N}\mu(d)\log k\,D_R(y)=o(N),
}
\tag{G291.34}
\]
with `D_R` restricted exactly by (G291.32)–(G291.33). The coarser condition `R<s_R(y)<=R^2` is safe but loses real structure.

This target is still a fixed-N two-sign affine correlation. No current argument here proves (G291.34). In particular, the boundaryization of the first derivative does **not** estimate the zeroth-order Route118 Type-II aggregate and does not prove Goldbach.

---

## 8. Independence and hostile comparison with G252

The exact unblind point is recorded in `TRACE.md`. Before that point, `outputs/G252/RESULT.md` and `TRACE.md` were not read.

After the independent derivation and finite checker were complete, I read:

- `outputs/G252/RESULT.md`, SHA-256 `a6f1f2af90f14b892e21adeeda7cf2adf66180cf2464b7ed697369a13c6651ab`;
- `outputs/G252/TRACE.md`, SHA-256 `e1c1826aa614500c511d59e9fbf74629a7c429f59a1331bc464c9b5d3e953f6d`.

The G252 frozen hash matches the parent Route123 record. No discrepancy was found in:

- the definition `D_R=((c_R log)*mu)`;
- the full prime-power formula;
- `s_R<=R => D_R=0`;
- `D_R!=0 => R<s_R<=R^2`;
- the squarefree pivotal-prime formula;
- legal restoration of a fixed `log q` moment across Type-I/high-q errors;
- the pointwise theorem-facing target `B_1(N)=o(N)`;
- the warning that the raw q-kernel has gcd/divisor/cutoff discontinuities and cannot be Taylor-expanded pointwise.

G291's main strengthening is the complete repeated-prime-power classification (G291.6) and the exact support refinements (G291.7)–(G291.8).

---

## 9. Classification

| item | G291 hostile verdict |
|---|---|
| `D_R=((c_R log)*mu)` | **PROVED, exact** |
| full formula (G291.2), repeated prime powers included | **PROVED, exact** |
| nonsquarefree rough part | **D_R=0** |
| two or more repeated small bases | **D_R=0** |
| unique repeated small base formula | **PROVED, exact cutoff crossing** |
| squarefree pivotal-prime formula | **PROVED, exact** |
| `s_R(y)<=R => D_R(y)=0` | **PROVED** |
| `D_R(y)!=0 => R<s_R(y)<=R^2` | **PROVED** |
| exact support sharper than `(R,R^2]` | **PROVED** |
| fixed finite Mellin differentiation | **LEGAL / PROVED** |
| derivative of gcd or Type-II cutoff needed | **NO; they are held fixed** |
| log-weighted high-q restoration | **PROVED with spare Rankin log budget** |
| log-weighted Type-I restoration | **PROVED from Murty–Vatwani Prop. 3 plus reciprocal `tau(q)` family ledger** |
| pointwise Taylor expansion of raw q-kernel | **NOT LEGAL / NOT USED** |
| finite checker | **PASS**, exact coefficient vectors, `y<=5000` |
| `B_1(N)=o(N)` | **OPEN theorem target** |
| Route118 zeroth-order Type-II aggregate | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

Route123 survives an independent hostile duplicate. The actual first `log q` derivative of the Route118 selector projection is not the large global harmonic moment from a smooth `1/q` model; after legal finite differentiation and restoration it becomes the arithmetic boundary coefficient `D_R(y)`. That coefficient vanishes on every selector-retained fiber and, even with arbitrary repeated small prime powers, can live only on a one-toggle pivotal boundary inside `R<s_R(y)<=R^2`.

The new sharper classification shows exactly how repeated powers behave and rules them out as a hidden failure mode. The remaining first-order task is still the every-fixed-N correlation `B_1(N)=o(N)`. Nothing here closes the underlying fixed-target two-Möbius obstruction.

**Goldbach remains OPEN.**
