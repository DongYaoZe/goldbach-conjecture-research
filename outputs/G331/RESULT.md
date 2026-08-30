# G331 RESULT — constructive vdC/dispersion attack on the matched-moving-shift H3 family

## Verdict

**Positive structural reduction + nonempty arbitrary-log region; no full H3 closure.**

Starting from the Route131 matched correlation

\[
C_h(N)=\sum_y \nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h),
\]

G331 opens the Route109 selector **only after** the genuine additive difference `h` has been created. This gives an exact affine decomposition in which the common selector factor

\[
g=(s,t)
\]

must satisfy

\[
\boxed{g\mid h}.
\]

Hence for the vdC range `1<=h<H<R`, the common small-radical part is automatically `g<H`. More strongly, for every fixed `A>0`, if

\[
G=(\log N)^{A+3},\qquad H=(\log N)^K,\qquad K>A+4,
\]

then the entire subfamily `g>G` satisfies

\[
\boxed{
\sum_{1\le h<H}|C_h^{\,g>G}(N)|
\ll_A \frac{NH}{(\log N)^A}.}
\]

Thus the matched H3 obstruction may be restricted, with arbitrary logarithmic loss, to a **polylogarithmic common selector gcd**.

This does not solve the remaining family. The residual `g=1,a=b=1` cell is

\[
\sum_u \mu(u)\mu(u+\ell)
\mathbf 1_{P^-(u(u+\ell))>R}
\Lambda(N-u)\Lambda(N-u-\ell),
\]

a fixed-`N` matched rough-Chowla / prime-pair correlation. No audited theorem controls the same shift simultaneously in both systems. Goldbach remains **OPEN**.

## 1. Exact post-differencing opening

Route109 gives

\[
\nu_R=b_R*a_R,
\qquad
b_R(s)=\mu(s)\mathbf 1_{s\le R},
\qquad
a_R(u)=\mu(u)\mathbf 1_{P^-(u)>R}.
\]

Opening both selectors in `C_h` only after differencing yields exactly

\[
C_h(N)=
\sum_{s,t\le R}\mu(s)\mu(t)
\sum_{tv-su=h}a_R(u)a_R(v)
\Lambda(N-su)\Lambda(N-tv).
\tag{331.1}
\]

For every nonzero term let

\[
g=(s,t),\qquad s=ga,\qquad t=gb,
\qquad h=g\ell.
\]

Since `s,t` are squarefree, `g,a,b` are squarefree and pairwise coprime. Equation (331.1) gives

\[
\boxed{bv-au=\ell.}
\tag{331.2}
\]

The divisibility `g|h` is therefore exact, not a sieve estimate.

For `0<h<R`, roughness gives the additional exact coprimalities

\[
(ab,\ell)=1,
\qquad (u,v)=1,
\qquad (u,b)=(v,a)=1.
\tag{331.3}
\]

Indeed, a prime dividing both `a` and `ell` would divide the R-rough integer `v` while being at most `R`; similarly for `b`. A common prime of `u,v` would be `>R` but would divide `ell<R`.

Thus

\[
u\equiv-\ell\bar a\pmod b,
\qquad
v=\frac{au+\ell}{b}.
\tag{331.4}
\]

The common Möbius sign cancels:

\[
\mu(ga)\mu(gb)=\mu(a)\mu(b).
\tag{331.5}
\]

## 2. Exact moving-coefficient cell

Define

\[
\begin{aligned}
T_{g,a,b,\ell}(N):={}&
\sum_{\substack{u\ge1\\ b\mid au+\ell\\gau+g\ell<N}}
\mu(u)\mu\!\left(\frac{au+\ell}{b}\right)
\mathbf 1_{P^-(u(au+\ell)/b)>R}\\
&\times
\Lambda(N-gau)\Lambda(N-gau-g\ell).
\end{aligned}
\tag{331.6}
\]

Then

\[
\boxed{
C_h(N)=
\sum_{g\mid h}
\sum_{\substack{ga,gb\le R\\
 g,a,b\ {m squarefree,pairwise\ coprime}\\
 (ab,h/g)=1}}
\mu(a)\mu(b)
T_{g,a,b,h/g}(N).}
\tag{331.7}
\]

Writing `u=u_0+bw` turns the nontrivial arithmetic factors into four affine forms in one variable `w`:

\[
 u_0+bw,\qquad v_0+aw,\qquad
 N-ga(u_0+bw),\qquad
 N-ga(u_0+bw)-g\ell.
\]

The same `ell` moves the second Möbius form and the second prime form. This is the precise moving-coefficient geometry that survives all legal reductions.

## 3. Matched common-radical truncation lemma

Let `L=log N`, `1<=G<H<R`, and let `C_h^{g>G}` denote the exact subfamily of (331.7) with common factor `g>G`. Only after this signed subfamily has been isolated do we take absolute values.

For fixed `g,a,b,ell`, (331.4) places `u` in one residue class modulo `b` and in an interval of length `O(N/(ga))`. Hence the number of possible `u` is

\[
\ll \frac{N}{gab}+1.
\]

Since `ga,gb<=R`, one has `gab<=R^2/g`, and `R^2=N^{o(1)}`. Thus the `+1` is absorbed by the first term for sufficiently large `N`. Using `|Lambda|<=L` and `ell<H/g`, we get

\[
\begin{aligned}
\sum_{h<H}|C_h^{g>G}(N)|
&\ll NH L^2
\sum_{G<g<H}\frac1{g^2}
\left(\sum_{a\le R/g}\frac1a\right)
\left(\sum_{b\le R/g}\frac1b\right)\\
&\ll \frac{NH L^2(\log R)^2}{G}.
\end{aligned}
\tag{331.8}
\]

Since

\[
(\log R)^2=(\log\log(3N))^6\le L
\]

for large `N`, choosing `G=L^{A+3}` proves

\[
\boxed{
\sum_{h<H}|C_h^{g>G}(N)|\ll_A NH/L^A.}
\tag{331.9}
\]

For fixed `K>A+4`, `H=L^K<R` for sufficiently large `N`, so the region is nonempty.

### Reusable lemma
For every fixed `A>0`, the Route131 matched-`h` average may be restricted at cost `O_A(NH/L^A)` to

\[
\boxed{(s,t)=g\le L^{A+3}},
\]

when `H=L^K`, `K>A+4`.

This is the positive G331 contribution.

## 4. Which average can neutralize fixed N?

The only genuine new average is the additive-share difference

\[
h,
\qquad\text{equivalently}\qquad \ell=h/g.
\]

The selector factors `s,t,a,b` are decomposition variables and do not replace a target average. In (331.6), fixed `N` appears only as the fixed intercept of the prime forms

\[
N-gau,\qquad N-gau-g\ell.
\]

Therefore the theorem that would close the remaining family must be **uniform in the adversarial fixed intercept `N` while averaging over `ell` (or `h`)**. No averaging over `N` is used.

## 5. Why the obvious theorem attachments still fail

### Beta/linear sieve
A positive sieve majorant can control roughness or prime occurrence, but it cannot be inserted into the signed sum while retaining

\[
\mu(a)\mu(b)\mu(u)\mu(v).
\]

Taking absolute values before the theorem step destroys the selector signs and returns the Route126 positive-energy/parity obstruction. Roughness itself supplies only powers of `1/log R`, i.e. powers of `1/loglog N`, not the required `L^{-2-2\delta}`.

### Prime-pair dispersion
Matomäki–Radziwiłł–Tao, arXiv:1707.01315v3, Theorem 1.3(i), printed p.8, gives arbitrary-log error savings for the **unweighted** correlation

\[
\sum_{X<n\le2X}\Lambda(n)\Lambda(n+h)
\]

for almost all `h` in ranges `H>=X^{8/33+epsilon}`. It does not allow multiplication by the moving coefficient

\[
\nu_R(N-n)\nu_R(N-n-h).
\]

Part (iv) of the same theorem averages the Goldbach target `N` itself, which is the wrong quantifier for this fixed-`N` task.

### Averaged Möbius on shifted primes
Lichtman, arXiv:2009.08969v2:

- Theorem 1.1, printed p.1, averages one Möbius shift on primes;
- Theorem 1.3, printed p.2, handles Möbius shifts against a **fixed prime tuple**;
- Theorem 6.2, printed p.21, allows a fixed function `G(n)` independent of the averaged shifts.

Our `ell` simultaneously moves the Möbius pair and the prime pair, so the required prime weight is not fixed as `ell` varies. Choosing `K` large can satisfy Lichtman's lower bound on `H` while still keeping `H<R`; the obstacle is therefore not the `H` range but the matched moving coefficient and fixed-`N` reflection.

Matomäki–Radziwiłł–Tao, arXiv:1503.05121v3, Theorem 1.1, printed p.2, controls pure averaged Liouville/Möbius correlations but has no simultaneous matched prime-pair weight.

### Type I/II openings
Opening either `Lambda` after (331.7) creates standard divisor variables, but the other prime remains multiplied by the moving two-Möbius coefficient. Ordinary Cauchy makes existing prime-distribution theorems available only by replacing the signed family with the positive energy already ruled out in Route126/G308. Opening both `Lambda` factors creates a near-diagonal four-Möbius product equation rather than a new independent average.

## 6. First exact theorem target

Fix `A,delta>0`; take `K>A+4`, `H=L^K`, and `G=L^{A+3}`. By (331.9), it is enough to handle `g<=G`.

A clean sufficient moving-coefficient theorem is:

### MC(g)
Uniformly for every sufficiently large fixed even `N` and every squarefree `g<=G`,

\[
\boxed{
\sum_{1\le\ell<H/g}
\left|
\sum_{\substack{ga,gb\le R\\
 g,a,b\ {m squarefree,pairwise\ coprime}\\
 (ab,\ell)=1}}
\mu(a)\mu(b)T_{g,a,b,\ell}(N)
\right|
\ll_{\delta}
\frac{NH}{g^2L^{2+2\delta}}.}
\tag{331.MC}
\]

Summing (331.MC) over `g` and adding (331.9) proves the Route131 sufficient bound.

This target intentionally does **not** localize `a,b`, slope, `k`, or any artificial `q` cell: both selector signs survive to the theorem step. Its sole averaging parameter is `ell`, and it is uniform in fixed `N`.

The case `g=1` contains the exact `a=b=1` rough matched atom, so the target does not hide the core obstruction.

## 7. Exact checker

`outputs/G331/checker.py` was run successfully. For `R=5,7,11,13` it checked 1864 nonzero matched opening tuples and verified:

- `nu_R=b_R*a_R` coefficientwise and uniqueness of the nonzero Route109 opening;
- `tv-su=h` and `g=(s,t)|h`;
- pairwise coprimality of `g,a,b`;
- `(ab,ell)=1`, `(u,v)=1`, `(u,b)=(v,a)=1` for `0<h<R`;
- `v=(au+ell)/b`;
- exact cancellation of the common `g` Möbius sign.

## 8. Source/provenance ledger

Local sources used:

- protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G331 task SHA-256: `f7dabeb458c655e23979aa1ecc2e9d024c845fb036fdd37c2e10e00ae32612b0`;
- Route126 SHA-256: `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`;
- Route131 SHA-256: `7674fa5c816f684f1073cb49f8804236d576fcb183c936233426185beac893bb`;
- Route109 SHA-256: `0e4fcaddd895ed0d49b4c2df9ff66e07e4de72f95a8354e16d7e677543149fe5`;
- cited G308 RESULT SHA-256: `b3fad947e28281a82f1f2f8b8860e9d67b00ad945fd191c244dbdf34ee46056a`;
- cited G308 TRACE SHA-256: `da4d910e5f71bcc94ddb86bf2325a58fa3df9f274c8283416d492879df18ef62`.

External primary versions inspected:

- J. D. Lichtman, arXiv:2009.08969v2, Theorems 1.1 (p.1), 1.3 (p.2), 6.2 (p.21);
- K. Matomäki, M. Radziwiłł, T. Tao, arXiv:1707.01315v3, Theorem 1.3 (p.8);
- K. Matomäki, M. Radziwiłł, T. Tao, arXiv:1503.05121v3, Theorem 1.1 (p.2).

No external theorem is used to prove the positive truncation lemma; it is elementary from the exact matched decomposition.

## Final classification

- matched post-difference Route109 opening: **EXACT**;
- `g=(s,t)|h`: **PROVED**;
- residual coprimality collapse for `h<R`: **PROVED + finite checked**;
- arbitrary-log removal of `g>(log N)^{A+3}`: **PROVED**;
- full matched H3 average: **OPEN**;
- MC(g) theorem target: **OPEN**;
- Goldbach conjecture: **OPEN**.
