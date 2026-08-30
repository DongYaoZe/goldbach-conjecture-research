# Parent Route 118 — exact selector compression of the reflected prime face and its narrow two-sign residual

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED by G243 + independent G245.** G245 found no algebraic or quantitative failure; the only proof-text repair is to use the exact high-q counting bound `|S_q(N)|<=N log N/q`, with no artificial `+O(log N)` endpoint term. Goldbach remains open.

Route116 leaves the single centered nonboundary face
\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N),
\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R},
\quad R=\exp((\log\log(3N))^3).
\]
G243 compresses the selector before taking absolute values.

## 1. Exact coefficient compression
Let
\[
b_R(s)=\mu(s)1_{s\le R},
\qquad h_R(h)=1_{P^+(h)\le R}.
\]
Since `nu_R=b_R*(h_R*mu)`, associativity gives
\[
\boxed{\nu_R=c_R*\mu,\qquad c_R=b_R*h_R.}
\tag{118.1}
\]
Coefficientwise,
\[
\boxed{
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s).
}
\tag{118.2}
\]
Thus
\[
\boxed{
\mathcal P_R(N)=\sum_{q<N}c_R(q)S_q(N),
\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
}
\tag{118.3}
\]

## 2. Exact annihilation of the entire low-q range
If `q>1` and `rad(q)<=R`, every squarefree divisor of `q` lies within the cutoff and
\[
c_R(q)=\sum_{s\mid q}\mu(s)=0.
\]
Therefore
\[
\boxed{c_R(q)=0\quad(2\le q\le R).}
\tag{118.4}
\]
More generally the support is only
\[
q=1
\quad\text{or}\quad
P^+(q)\le R,\ \operatorname{rad}(q)>R.
\tag{118.5}
\]
This shows that estimating each small affine slope separately is structurally wasteful: the selector cancels all `2<=q<=R` exactly before analysis begins.

The reciprocal aggregate bounds are
\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\tag{118.6}
\]

## 3. High-q smooth tail is arbitrary-log negligible
Using the exact bound `|S_q(N)|<=N log N/q`, for every fixed `A` one may take
\[
\boxed{
Q_A=R\exp(C_A\log(2R)\log L)
=\exp(O_A((\log\log N)^4))=N^{o(1)}
}
\tag{118.7}
\]
so that
\[
\boxed{
\sum_{q>Q_A}c_R(q)S_q(N)=O_A(NL^{-A}).
}
\tag{118.8}
\]
Hence only
\[
\boxed{
q=1
\quad\text{or}\quad
R<q\le Q_A,\ P^+(q)\le R,\ \operatorname{rad}(q)>R
}
\tag{118.9}
\]
can matter. The surviving `q` family is therefore subpower and very short on the logarithmic scale.

## 4. Expand Lambda before Cauchy
Using the exact identity
\[
\Lambda(n)=\sum_{dk=n}\mu(d)\log k,
\]
we obtain
\[
\boxed{
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
}
\tag{118.10}
\]
For fixed `q,d`, let
\[
g=(d,q),\qquad a=\frac d{(d,q)}.
\]
If `g\nmid N`, there is no solution; otherwise `m` lies in one possibly nonprimitive residue class modulo `a`. The logarithmic weight has total variation `O(L)`, so the all-residue maximal Möbius-BV theorem applies after Abel summation.

With `X_q=N/q`, the complete actual-modulus Type-I range
\[
\boxed{
\frac d{(d,q)}\le \frac{X_q^{1/2}}{(\log X_q)^B}
}
\tag{118.11}
\]
is arbitrary-log negligible after summing the selector coefficients. The divisor multiplicity in the gcd splitting costs at most `tau(q)` and is absorbed by (118.6).

## 5. Exact surviving theorem target
For suitable `B=B(A)`,
\[
\boxed{
\begin{aligned}
\mathcal P_R(N)
&=\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k\\
&\qquad+O_A(NL^{-A}),
\qquad X_q=N/q,
\end{aligned}
}
\tag{118.12}
\]
where the `q` sum is actually restricted to (118.9).

Thus the correct missing theorem is the selector-weighted aggregate
\[
\boxed{
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k
=o(N/L).
}
\tag{118.13}
\]
This is strictly weaker than asking for `S_q(N)` to be small for every `q`. It preserves cancellation inside `c_R(q)` and across the isolated `q=1` slice and the correction band `q>R`.

## 6. Current literature status
Lichtman's averaged shifted-prime results average additive shifts, whereas varying `q` in
\[
S_q(N)=\sum_{p\equiv N\,(q)}\Lambda(p)\mu((N-p)/q)
\]
changes a dilation, residue class and length simultaneously. Fouvry--Radziwill/Wright AP-dispersion theorems also do not directly control the coupled `mu(d)mu(m)` fixed-target equation in (118.12). Beta-sieving the prime variable reintroduces the parity defect precisely in this two-sign remainder.

Route118 therefore narrows the reflected prime obstruction substantially but does not close it. Goldbach remains open.
