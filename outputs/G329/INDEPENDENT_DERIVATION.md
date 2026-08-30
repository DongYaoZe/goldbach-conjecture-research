# G329 independent derivation — matched-moving-shift H3 reduction

Status: independently derived before reading `outputs/G308/RESULT.md` or `TRACE.md`.
Fixed even `N` remains adversarial throughout. Goldbach remains OPEN.

## Sources read before freezing

- `00_RESEARCH_PROTOCOL.md`, SHA256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `synthesis/PARENT_ROUTE_126_wave1_live_obstruction_map.md`, SHA256 `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`.
- `synthesis/PARENT_ROUTE_131_matched_moving_shift_H3_target.md`, SHA256 `cff7b8152931076f620b19454fcc31bffa45bcc9ab54352070ebfc8fb8c0fef4` (required by task; its summary was read, but G308 RESULT/TRACE were not).
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`, SHA256 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`.
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`, SHA256 `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`.
- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123, local primary PDF `literature/murty_vatwani_chowla.pdf`; Proposition 3 on p.115 cites Corollary 1 of Siebert–Wolke and states the all-residue maximal Möbius Bombieri–Vinogradov estimate. Extracted text is saved under this child only.

## 1. Exact physical share sequence and preservation of selector signs

Route118 gives
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\,s\le R}\mu(s),
\]
and hence, coefficientwise,
\[
\nu_R(y)=\sum_{qm=y}c_R(q)\mu(m).
\]
For fixed even `N`, put
\[
M=N-2,
\qquad
a_y:=\nu_R(y)\Lambda(N-y)\quad(1\le y\le M),
\qquad
\mathcal P_R(N)=\sum_{y=1}^{M}a_y.
\]
(`y=N-1` would have `Lambda(1)=0`, so choosing `M=N-2` removes a zero endpoint exactly.)

Equivalently
\[
a_y=\Lambda(N-y)\sum_{qm=y}c_R(q)\mu(m).
\]
No absolute value or positive quadratic form has been taken. Thus all `c_R` signs are still present at each physical additive share.

## 2. Exact zero-extension Fejer/vdC lemma

Let an arbitrary complex sequence `a_y` be supported on `1<=y<=M`, extended by zero to all integers, and let `1<=H<=M`. Define
\[
S=\sum_{y=1}^{M}a_y,
\qquad
C_h=\sum_{y=1}^{M-h}a_{y+h}\overline{a_y}\quad(0\le h<H).
\]
For `1<=t<=M+H-1` set
\[
B_t=\sum_{j=0}^{H-1}a_{t-j}.
\]
Every `a_y` occurs in exactly `H` of the `B_t`, so
\[
\sum_{t=1}^{M+H-1}B_t=HS.
\]
Cauchy therefore gives the exact endpoint-normalized inequality
\[
H^2|S|^2\le (M+H-1)\sum_{t=1}^{M+H-1}|B_t|^2.
\]
Expanding the energy with the zero extension gives the exact identity
\[
\sum_{t=1}^{M+H-1}|B_t|^2
=H C_0+2\Re\sum_{h=1}^{H-1}(H-h)C_h.
\]
Hence
\[
\boxed{
|S|^2\le {M+H-1\over H}
\left(C_0+2\Re\sum_{h=1}^{H-1}\left(1-{h\over H}\right)C_h\right).
}
\tag{G329.1}
\]
The normalized Fejer weight is exactly
\[
w_H(h)=1-h/H.
\]
There is **no omitted endpoint error**: endpoints are exactly represented by `M-h` in `C_h` and by the Cauchy factor `M+H-1`.

For real `a_y`, all `C_h` are real. The bracket in (G329.1) is nonnegative because it is the Fejer energy divided by `H`.

## 3. The matched-moving-shift object is exact

For the reflected selector sequence,
\[
C_h(N)
=\sum_{y=1}^{N-2-h}
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h),
\qquad 0\le h<H.
\tag{G329.2}
\]
Thus the Route131 displayed object is correct after restoring the necessary endpoint restriction. The diagonal is
\[
C_0(N)=\sum_{y=1}^{N-2}\nu_R(y)^2\Lambda(N-y)^2.
\tag{G329.3}
\]

Expanding both selector coefficients *without taking absolute values* gives
\[
\boxed{
C_h(N)=
\sum_{\substack{q,m,r,n\ge1\\rn-qm=h\\qm\le N-2-h}}
c_R(q)c_R(r)\mu(m)\mu(n)
\Lambda(N-qm)\Lambda(N-rn).
}
\tag{G329.4}
\]
The same `h=rn-qm` moves both systems:
\[
(N-qm)-(N-rn)=h.
\]
So additive differencing creates a genuine internal shift while preserving all cross-`q,r` signed terms. Pushing (G329.4) back through `nu_R=c_R*mu` gives exactly (G329.2). No independent q-family is created by TT*; the new averaging variable is the physical difference `h`.

## 4. Exact diagonal size

Since `|nu_R|<=1`,
\[
C_0(N)\le\sum_{n\le N-1}\Lambda(n)^2.
\]
Using `Lambda(n)^2 <= (log N)Lambda(n)` and the elementary Chebyshev bound `psi(N)=sum_{n<=N}Lambda(n)\ll N`,
\[
\boxed{C_0(N)\ll N\log N.}
\tag{G329.5}
\]
This is sharper by one logarithm than the completely pointwise bound `C_0<=N log^2 N`.

## 5. Weakest h-average theorem sufficient for o(N/log N)

Write `L=log N` and choose `H=o(N)` with
\[
H/L^3\to\infty.
\tag{G329.6}
\]
From (G329.1) and (G329.5), the diagonal contributes
\[
{N+O(H)\over H}C_0(N)\ll {N^2L\over H}=o(N^2/L^2).
\]
Therefore the genuinely weakest natural h-average interface coming directly from this vdC step is the **one-sided signed Fejer estimate**
\[
\boxed{
\sum_{h=1}^{H-1}\left(1-{h\over H}\right)C_h(N)
\le \varepsilon_N {NH\over L^2},
\qquad \varepsilon_N\to0,
}
\tag{G329.7}
\]
uniformly for every sufficiently large fixed even `N`. It implies
\[
\mathcal P_R(N)=o(N/L).
\]
No absolute values in `h` are logically required. Since `C_h` is signed, (G329.7) is strictly weaker than an absolute h-average theorem.

A convenient stronger sufficient condition is
\[
\sum_{1\le h<H}|C_h(N)|=o(NH/L^2).
\tag{G329.8}
\]
For a power-log gain `|P_R(N)|\ll N/L^{1+delta}`, it is enough that
\[
\sum_{1\le h<H}|C_h(N)|\ll {NH\over L^{2+2\delta}}
\tag{G329.9}
\]
and
\[
H\gg L^{3+2\delta}.
\tag{G329.10}
\]
Thus Route131's choice `H=L^K`, `K>=4+2delta`, is safe but not minimal once the standard diagonal estimate (G329.5) is used. The threshold `4+2delta` corresponds to using only the crude `C_0<=N L^2`; the sharper elementary diagonal lowers it by one logarithm.

## 6. Audit of q-dependent Type-I restoration before squaring

Route118's survivor has a q-dependent cutoff
\[
a={d\over(d,q)}>(N/q)^{1/2}(\log(N/q))^{-B}.
\]
The deletion itself is legitimate: writing `d=ga`, `q=gb`, `(a,b)=1`, the equation
\[
dk+qm=N
\]
becomes, if `g|N`,
\[
ak+bm=N/g.
\]
Hence `m` lies in one residue class modulo `a`, with length at most `X_q=N/q`; the logarithmic `k`-weight has total variation `O(log N)`. Murty–Vatwani Proposition 3 (p.115), quoting Siebert–Wolke, averages over every modulus
\[
a\le X_q^{1/2}/(\log X_q)^B,
\]
maximizes over **all residue classes** and over the endpoint `y<=X_q`, so no reduced-residue hypothesis is needed. The gcd split costs divisors of `q`; Route118's reciprocal coefficient ledger absorbs these through its `sum |c_R(q)|tau(q)/q` bound. Thus the already-recorded aggregate Type-I deletion is pointwise
\[
E_A(N)=O_A(NL^{-A})
\]
for each fixed `N` after including the high-q tail.

Consequently, **restoring the deleted Type-I pieces before squaring is legal at the whole signed-aggregate level**. If `T_R(N)` denotes the q-dependent survivor, then
\[
\mathcal P_R(N)=T_R(N)+E_A(N).
\]
Since `|P_R(N)|<=sum_{n<N}Lambda(n)\ll N`, choosing `A` arbitrarily large gives equivalence at the target scale:
\[
T_R(N)=o(N/L)\iff \mathcal P_R(N)=o(N/L).
\]
Even globally at square level,
\[
|T_R(N)^2-\mathcal P_R(N)^2|
\le |E_A(N)|(2|\mathcal P_R(N)|+|E_A(N)|)
=O_A(N^2L^{-A}),
\]
after increasing `A`.

The caveat is essential: this only licenses **one restoration before the vdC/TT* square**. After expanding `C_h`, one may not restore q-dependent Type-I pieces term-by-term using the same first-moment BV statement; cross terms couple two q/d systems and would require a new paired/h-uniform theorem. Restoring first is exactly what recovers the physical coefficient `nu_R(y)` and preserves the selector signs.

## 7. Finite exact check

`vdC_selector_checker.py` verifies, for several small `(R,N,H)`:
1. the exact selector convolution `nu_R=c_R*mu`;
2. equality of the physical `C_h` with its full signed q,r expansion;
3. the exact Fejer energy identity including endpoints;
4. the Cauchy/vdC inequality with factor `M+H-1`.

`CHECK_OUTPUT.txt` records `ALL EXACT CHECKS PASS`.

## Independent classification before unblinding G308

- matched-moving-shift formula: **PROVED exact**, with endpoint correction `1<=y<=N-2-h`;
- c_R signs preserved through the proposed share-first vdC/TT*: **YES, exactly**;
- precise Fejer/vdC normalization: **PROVED**, equation (G329.1);
- weakest sufficient h theorem: **one-sided signed Fejer average** (G329.7), not an absolute h-average;
- absolute theorem in Route131: **sufficient but stronger than necessary**;
- Route131 `K>=4+2delta`: **safe, nonminimal**; `K>=3+2delta` (up to the usual strictness/little-o margin) follows from `sum Lambda^2<<N log N`;
- q-dependent Type-I restoration before squaring: **LEGAL only at the complete signed aggregate level**;
- q-dependent restoration after TT*/inside each `C_h`: **NOT justified by the cited first-moment Möbius-BV input**;
- closure theorem for the matched shift: **OPEN**;
- Goldbach: **OPEN**.
