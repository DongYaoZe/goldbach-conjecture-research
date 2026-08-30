# G219 RESULT — hostile source/contour audit of Route100

Date: 2026-08-30

## Verdict

**PASS WITH REPAIRS.** The two delicate Route100 inputs requested by G219 survive independent hostile audit. The low-boundary union carries exactly one ordinary Goldbach main
\[
\mathfrak S(N)N
\]
up to `O_A(N/log^A N)`. This is not a proof of Goldbach.

Let
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad R=\exp(\ell^3).
\]

## 1. Möbius Bombieri–Vinogradov source: PASS

The actual cached primary source is `literature/murty_vatwani_chowla.pdf` (Murty–Vatwani, *A remark on a conjecture of Chowla*, 2018), SHA-256

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Proposition 3 states that for every fixed `A>0` there is `B=B(A)>0` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv a\pmod q}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\]
Thus the source has exactly what Route100 needs: maximum over **all** residue classes, `max_{y<=x}`, level `sqrt(x)/log^B x`, and **no** coprimality condition `(a,q)=1`. I independently followed the citation to the original Siebert–Wolke 1971 scan; printed p.328 identifies Möbius as satisfying their theorem and gives Corollary 1.

Source-hygiene correction: `outputs/G112/sources/murty_vatwani_twin_parity.txt` is a different 2017 paper and cannot support this proposition. Route100 itself points to the correct 2018 PDF.

Since `R=exp(ell^3)<<N^(1/2)L^-B` for every fixed `B`, the entire modulus range `a<=R` is legal for sufficiently large `N`.

For fixed `a`, write `m=N-ab` and
\[
B_a(y)=\sum_{\substack{m\le y\\m\equiv N\pmod a}}\mu(m),\qquad
w_a(m)=\log\frac{N-m}{a}.
\]
Because `w_a(N-a)=0` and `w_a'(t)=-1/(N-t)`, Abel summation gives
\[
\left|\sum_{b<N/a}\log b\,\mu(N-ab)\right|
\le \log\frac Na\max_{y\le N}|B_a(y)|.
\]
There is **no hidden factor `a` or `R`**. Summing over `a<=R` uses the averaged theorem once; spare logarithms absorb the weight and the standard singular-series growth. Hence Route100's centered Möbius low-`a` term is `O_A(NL^-A)`.

## 2. Mixed low-low Euler product: PASS on the actual contours

Define
\[
F_N(s,t)=\sum_{\substack{a,c\ge1\\(a,c)\mid N}}
\frac{\mu(a)\mu(c)}{[a,c]a^s c^t}.
\]
Squarefree local enumeration gives
\[
F_{N,p}=1-p^{-1-s}-p^{-1-t}\quad(p\nmid N),
\]
\[
F_{N,p}=1-p^{-1-s}-p^{-1-t}+p^{-1-s-t}\quad(p\mid N).
\]
Thus
\[
F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t),
\qquad H_N(0,0)=\mathfrak S(N).
\]
For target primes, normalized local errors are `O(p^{-1+delta_s+delta_t})`. The product and fixed derivatives are poly-`ell` provided
\[
(\delta_s+\delta_t)\ell=O(1).
\]
At the actual zero-free shifts, with `T=exp(c sqrt(log R))` and `delta_j~1/sqrt(log R)`, this quantity is `O(ell^-1/2)`. Therefore the growing-target Euler factors are safe.

**Repair:** a uniform fixed negative strip should not be claimed. Only the actual shrinking contours are needed and justified.

## 3. `K10,K01,K00`: PASS after explicit sharp-Perron repair

Use
\[
K_{10}=\sum_{a,c\le R}\frac{\mu(a)\mu(c)1_{(a,c)|N}}{[a,c]}\log\frac Ra,
\]
with `K01` symmetric, and `K00` with no logarithm. Their Perron kernels are respectively
\[
\frac1{s^2t},\qquad\frac1{st^2},\qquad\frac1{st}.
\]
Put `Z(z)=1/zeta(1+z)=z+O(z^2)`. For `K10`, shifting `s` crosses one residue
\[
Z(t)H_N(0,t)R^t/t,
\]
but `Z(t)/t` is analytic at zero, so the `t` shift has no residue. `K01` is symmetric. For `K00`, both `Z(s)/s` and `Z(t)/t` are analytic, so there is no residue at all.

The omitted delicate point is truncating the sharp `1/t` Perron integral. Standard finite Perron gives an error weighted by
\[
\min\left(1,\frac1{T|\log(R/c)|}\right).
\]
The lcm coefficient supplies
\[
\sum_{a<R}\frac{(a,c)}{ac}\log\frac Ra
\ll \frac{(\log R)^2\tau(c)}c.
\]
Outside `c~R` this yields `polylog(R)/T`. In the boundary window of width `R/T`, the classical divisor summatory estimate gives the same scale because `R/T>>R^(1/2)`; dyadic boundary annuli cost only another `O(log T)`. Thus the sharp truncation is
\[
O((\log R)^C/T+R^{-1/2}(\log R)^C),
\]
not `R/T`. Sequential use handles `K00`; the `1/s^2` variable is easier.

If `R` is exactly an integer, the Perron half-weight correction is at worst
\[
R^{-1+o(1)}(\log R)^C,
\]
using `tau(R)`, and is still arbitrary-log small. This is slightly safer than Route100's literal `R^-1 polylog` wording.

Consequently
\[
\boxed{K_{10}(R),K_{01}(R),K_{00}(R)=O_A(L^{-A})}
\]
for every fixed `A`, while the double-log kernel has the unique residue
\[
\boxed{K_{11}(R)=\mathfrak S(N)+O_A(L^{-A})}.
\]

## 4. Lattice-to-integral error: PASS

For fixed `a,c<=R`, put `g=(a,c)`. When `g|N`, `d` lies in one progression modulo `a/g`, density `g/a`. The physical weight
\[
f(d)=\log\frac{N-cd}{a}\log d
\]
vanishes at both continuous logarithmic endpoints and is unimodal because the numerator controlling `f'`,
\[
h(d)=(N-cd)\log\frac{N-cd}{a}-cd\log d,
\]
has
\[
h'(d)=-c\left(\log\frac{N-cd}{a}+\log d+2\right)<0.
\]
Therefore `sup|f|+Var(f)<<L^2`. The counting function of a single residue class differs from density by `O(1)`, so Stieltjes summation gives `O(L^2)` per `(a,c)`, hence
\[
\boxed{E_{\rm lattice}=O(R^2L^2)}.
\]
This is truly negligible since for every fixed `A,C`,
\[
R^2L^C=o(NL^{-A}).
\]
After `y=cd`, the density is exactly
\[
\frac ga\,dd=\frac{dy}{[a,c]}.
\]

On `R<=y<=N-R`, write `A_X=log(X/R)`, `A_Y=log(Y/R)` and obtain
\[
J_R=K_{11}+A_XK_{01}+A_YK_{10}+A_XA_YK_{00}
=\mathfrak S(N)+O_A(L^{-A})
\]
with spare logarithms. Outside the central interval the physical kernel must retain positive-support constraints; the endpoint collars have length `O(R)` and absolute size `O(L^5)`, so they cost `O(RL^5)`. The centered `d=1` low-low atom is `O(mathfrak S(N)R^2L)`. Both are arbitrary-log negligible.

Thus
\[
\boxed{\mathcal L_{ac}(R)=\mathfrak S(N)N+O_A(NL^{-A}).}
\]

## 5. Source-level Route100 verdict

Within G219's requested dependency scope:

- Möbius-BV source statement and non-coprime residues: **PASS**;
- Abel weighted conversion: **PASS**, no hidden `a`/`R`;
- target Euler factors: **PASS on shrinking contours**;
- mixed residues: **PASS**;
- sharp `1/t` truncation: **PASS after the explicit finite-Perron repair**;
- integer endpoints: **PASS**, harmless `R^{o(1)}` factor;
- lattice error `R^2 polylog`: **PASS with enormous slack**;
- low-low overlap: **exactly one `mathfrak S(N)N` main**.

Together with Route100's separately cited standard low-`c`/prime-progression input,
\[
\mathcal L_a=\mathfrak S(N)N+O_A(NL^{-A}),\quad
\mathcal L_c=\mathfrak S(N)N+O_A(NL^{-A}),\quad
\mathcal L_{ac}=\mathfrak S(N)N+O_A(NL^{-A}),
\]
so exact inclusion-exclusion yields
\[
\boxed{\mathcal U_R(N)=\mathfrak S(N)N+O_A(N/\log^A N).}
\]
The low-boundary union therefore carries **exactly one** ordinary Goldbach main. Goldbach itself remains open.
