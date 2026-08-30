# G291 TRACE — Route123 hostile duplicate

Durable child: `goldbach-g291-260830`  
Logical session: `s_ceaf70e5dc65757bf6acea36`  
Task: independently rederive Route123/G252, then hostile-audit it.

## Independence fence

Before the unblind point below I read:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G291.md`;
- parent synthesis Routes116–126, including the parent summary of Route123;
- `outputs/G243/RESULT.md` and `outputs/G245/RESULT.md` for the already-certified Route118 compression/Type-I deletion;
- the local primary Murty–Vatwani PDF, Proposition 3 on printed page 115 (PDF page 5), which quotes Siebert–Wolke Corollary 1.

I did **not** read `outputs/G252/RESULT.md` or `outputs/G252/TRACE.md` before completing the derivation below.

## Independent derivation before unblinding

Definitions:
\[
b_R(s)=\mu(s)1_{s\le R},\qquad h_R(h)=1_{P^+(h)\le R},\qquad c_R=b_R*h_R.
\]
Thus
\[
D_R(y):=\sum_{q\mid y}c_R(q)\mu(y/q)\log q=((c_R\log)*\mu)(y).
\]
Write
\[
y=u_R(y)v_R(y),\qquad u_R(y)=\prod_{p\le R}p^{v_p(y)},\qquad v_R(y)=\prod_{p>R}p^{v_p(y)},
\]
and `S=s_R(y)=rad(u_R(y))`.

Using `(fg)\log=(f\log)*g+f*(g\log)` at the level of Dirichlet convolution,
\[
c_R\log=(b_R\log)*h_R+b_R*(h_R\log).
\]
Also `h_R*\mu` is exactly `\mu(v)` on squarefree `R`-rough integers and zero otherwise, while
\[
(h_R\log)*\mu=((h_R*\mu)*\Lambda_R),\qquad \Lambda_R(n)=\Lambda(n)1_{P^+(n)\le R}.
\]
The small-prime factor is unique, hence
\[
D_R(y)=\mu(v_R(y))\left[
\mu(u_R(y))1_{u_R(y)\le R}\log u_R(y)
+\sum_{s\mid u_R(y),\ s\le R}\mu(s)\Lambda(u_R(y)/s)
\right].
\]
This includes repeated prime powers exactly.

### Exact prime-power classification derived independently

Let `u=u_R(y)`, `v=v_R(y)`, `S=rad(u)`.

1. If `v` is not squarefree, then `D_R(y)=0`.
2. If at least two distinct primes divide `u` to exponent at least two, then `D_R(y)=0`.
3. If `u=S` is squarefree, then
\[
D_R(y)=\mu(v)\mu(S)\left(1_{S\le R}\log S-\sum_{p\mid S,\ S/p\le R}\log p\right).
\]
For `S\le R`, all prime terms occur and cancel the first term exactly. For `S>R`, the value is a same-sign sum over pivotal primes `p` with `S/p\le R`.
4. If exactly one prime `p` is repeated, write `u=p^aW` with `a\ge2`, `W` squarefree and `(p,W)=1`, so `S=pW`. Then
\[
D_R(y)=\mu(v)\mu(W)\log p\left(1_{W\le R}-1_{S\le R}\right).
\]
Thus repeated powers produce only a cutoff crossing; there is no hidden extra term.

Consequences:
\[
S\le R\implies D_R(y)=0.
\]
If `D_R(y)\ne0`, then some relevant quotient `S/p\le R` with `p\le R`, hence
\[
R<S\le R^2.
\]
The exact support is sharper than the band: in the squarefree case one needs `S/P^+(S)\le R`; in the unique-repeated-prime case one needs `S/p\le R` for that repeated base `p`.

The classification also gives the pointwise bound
\[
|D_R(y)|\le 2\log R
\]
on its support.

## Finite hostile check before unblinding

I ran an independent brute-force checker for `R=2,3,5,7,10,30` and every `y<=5000`. It compared:
- the divisor definition of `D_R`;
- the prime-power formula above;
- the exact squarefree/unique-repeated/multiple-repeated classification.

It found no mismatch and no violation of either support implication. Stress cases included repeated powers at one and two small primes and nonsquarefree rough factors. A reproducible exact (integer log-prime coefficient) checker is saved as `outputs/G291/check_G291_boundary.py`.

## Mellin derivative restoration before unblinding

For the finite Route118 arithmetic aggregate, insert a Mellin parameter only in the coefficient `q^z`; do **not** Taylor-expand the discontinuous Type-II indicator. Differentiation at `z=0` is finite and gives a factor `log q` with the gcd and Type-II cutoff held fixed.

- High-`q` tail: the certified exact bound `|S_q(N)|<=N\log N/q` remains arbitrary-log negligible after multiplying by `log q<=\log N`; simply request one extra logarithmic power in the Rankin-tail budget.
- Type-I range: after the Route118 cutoff `q<=Q_A`, one has `log q<=log Q_A=O_A((loglog N)^4)`. Murty–Vatwani Proposition 3 (printed p.115, Proposition 3; all residue classes, maximal endpoint, modulus `<=x^{1/2}/(log x)^B`) gives the same Type-I estimate with this additional poly-`loglog` factor absorbed by spare powers of `log N`. The gcd multiplicity remains `tau(q)`; no derivative of `(d,q)` or of the cutoff occurs because neither depends on the Mellin parameter.

Therefore the `log q`-weighted high-`q` and Type-I pieces may be restored at `O_A(N(log N)^{-A})`, and reassembling `y=qm` gives exactly
\[
\mathcal B_1(N)=\sum_{dk+y=N}\mu(d)\log k\,D_R(y).
\]
If the legitimate smoothing/Mellin comparison carries a first-order factor `1/log N`, the theorem-facing requirement is `\mathcal B_1(N)=o(N)` for every fixed even target `N`, not an averaged-in-`N` statement.

## UNBLIND POINT

**Independent derivation complete here.** Only after the preceding algebra, exact finite check, support proof, and Mellin-error restoration were completed did I read `outputs/G252/RESULT.md` / `TRACE.md` for hostile comparison.

## Post-unblind hostile comparison

I then read G252's frozen artifacts:
- `outputs/G252/RESULT.md`, SHA-256 `a6f1f2af90f14b892e21adeeda7cf2adf66180cf2464b7ed697369a13c6651ab`;
- `outputs/G252/TRACE.md`, SHA-256 `e1c1826aa614500c511d59e9fbf74629a7c429f59a1331bc464c9b5d3e953f6d`.

No contradiction was found. G252 independently has the same convolution formula, the same implications `s_R<=R => D_R=0` and `D_R!=0 => R<s_R<=R^2`, and the same legal finite-Mellin restoration mechanism. Its exact deformation uses `q^{-eta/L}`, so the derivative is `-(1/L) B_1(N)`; this is the sign-normalized version I will use in RESULT.

G291 adds a sharper hostile classification not explicit in G252 RESULT: if the small-prime part has at least two repeated prime bases then `D_R=0` identically; if exactly one base `p` is repeated, the only possible contribution is `mu(v)mu(S/p)log p (1_{S/p<=R}-1_{S<=R})`. In the squarefree case the exact support condition is `S>R` and `S/P^+(S)<=R`, with weight over all pivotal primes. Hence the coarse band `(R,R^2]` is valid but not sufficient for nonvanishing.

I also checked G252's complementary identity after unblinding:
\[
D_R(y)+\widetilde D_R(y)=\nu_R(y)\log y,
\qquad
\widetilde D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log(y/q),
\]
which is immediate from `log q+log(y/q)=log y` and `c_R*mu=nu_R`. It creates no closure because the post-BV Type-II cutoff is not q/m symmetric.

The saved exact checker was rerun after writing and returned:
`PASS: exact identities/support verified for y<= 5000 and R in 2,3,5,7,10,30`.

## Final freeze / validation

`RESULT.md` was content-audited, then frozen with no further edits. Final SHA-256:
`75d43c2e7434257bc0823bc709746d13a6ae50e02c3b3b0b127a354939a9e322`.

Final validation:
- exact checker: PASS;
- secret scan under `outputs/G291`: no findings;
- G291-owned files: `RESULT.md`, `TRACE.md`, `check_G291_boundary.py` only;
- Git path check reports only `?? outputs/G291/` for this child path;
- no Lean/lake command run;
- no push run;
- no write made outside `outputs/G291` by this child.
