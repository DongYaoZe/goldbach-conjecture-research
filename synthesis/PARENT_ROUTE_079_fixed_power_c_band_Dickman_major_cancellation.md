# Parent Route 079 — prime-divisor peel across `c` bands: Dickman major cancellation without coefficient shortening

Date: 2026-08-29

Status: **promoted from G146, with the G144/G145 correction that the prime-only fixed box is locally easy. Fixed-power recombination produces only a fixed Dickman factor in the major main and no pointwise/Parseval shortening. No Goldbach closure.**

## 1. Same-frequency peel terms never cancel

For squarefree rough quotient `r`, the exact prime-divisor peel is
\[
\mu(r)
=-\frac1{\log r}\sum_{cd=r}\mu(c)\Lambda(d).
\]
If `d|r` is prime and `c=r/d`, then
\[
-\mu(c)\frac{\log d}{\log r}
=\mu(r)\frac{\log d}{\log r}.
\]
Thus every prime-divisor representation of the **same physical frequency** has the original `mu(r)` sign.

For a set `U` of allowed `c` values, the grouped coefficient is exactly
\[
\boxed{
\mu(r)W_U(r),
\qquad
W_U(r)=
\sum_{\substack{d\mid r\\d\ {m prime}\\r/d\in U}}
\frac{\log d}{\log r},
\qquad 0\le W_U(r)\le1.
}
\tag{1.1}
\]
If `U` grows, `W_U(r)` grows monotonically. Therefore adjoining `c` bands before Cauchy cannot create cancellation in the exact coefficient or in the same-frequency Parseval diagonal. At full prime-divisor range, `W_U(r)=1` and the original `mu(r)` packet is reconstructed.

This is the first invariant a future pre-Cauchy argument must respect.

## 2. Across different rough integers, the major main has a harmonic Möbius coefficient

Fix a least-prime scale
\[
p\asymp P=N^\rho
\]
and recombine `c` and `d` hyperbolically so that `pcd` stays in one macroscopic physical shell. At major-main level, the `d`-length and the factor `1/log(cd)` turn the signed `c` dependence into
\[
\boxed{
H_p(X)
:=
\sum_{\substack{c\le X\\P^-(c)>p}}
\frac{\mu(c)}c.
}
\tag{2.1}
\]
The additional least-prime shell contributes the usual harmonic factor `sum_{p~P}1/p~1/log P`, while the small-denominator rational factor is the same Goldbach singular-series kernel across the `c`-parity layers. G131's SW property for the rough Möbius coefficient justifies that common major local factor.

Thus there **is** real parity cancellation across distinct physical frequencies in the major mean, even though there is none in (1.1).

## 3. Fixed-depth limit is Dickman

For fixed `u>=0`, put
\[
H_p(u):=
\sum_{\substack{c\le p^u\\P^-(c)>p}}
\frac{\mu(c)}c.
\]
G146 proves from finite inclusion-exclusion plus PNT/Mertens that, as `p->infinity`,
\[
\boxed{
H_p(u)=\rho_D(u)+o_u(1),
}
\tag{3.1}
\]
where `rho_D` is the Dickman--de Bruijn function,
\[
\rho_D(u)=1\ (0\le u\le1),
\qquad
u\rho_D'(u)=-\rho_D(u-1)\ (u>1).
\]
Since `rho_D(u)>0` at every finite `u` and is strictly decreasing for `u>1`, every finite rough shell satisfies
\[
\sum_{p^a<c\le p^b,\ P^-(c)>p}
\frac{\mu(c)}c
=ho_D(b)-\rho_D(a)+o(1)<0.
\tag{3.2}
\]
Composite `c` layers partially cancel the prime-only layer but the net incremental shell never reverses sign.

If `c=1` is excluded,
\[
\sum_{1<c\le p^u,\ P^-(c)>p}
\frac{\mu(c)}c
=ho_D(u)-1+o(1),
\tag{3.3}
\]
so the positive-`c` tail tends to `-1`, not to zero. The unique opposite normalization is the boundary `c=1`.

## 4. Fixed-power geometry gives only a fixed Dickman factor

The constraints
\[
p\asymp P=N^\rho,
\qquad pcd\ll N,
\qquad d>p
\]
imply
\[
c\ll N/p^2=P^{1/\rho-2}.
\]
Hence the maximum rough-depth parameter is
\[
\boxed{u_{\max}=1/\rho-2.}
\tag{4.1}
\]
For the formerly highlighted scale `rho=1/10`,
\[
u_{\max}=8.
\]
Numerically
\[
\rho_D(8)\approx3.2317\times10^{-8}.
\]
This is tiny but **fixed** as `N->infinity`; it is not an unbounded saving.

Moreover the endpoint `u=8` is exactly where all prime-divisor peel terms for a macroscopic `r~P^9` have been restored, so the pointwise coefficient has already returned to the original `mu(r)` packet. For any fixed `u<8`, only a fixed Dickman factor is gained in the major mean.

Therefore:
\[
\boxed{
\text{no fixed-power `c` range gives genuine asymptotic Möbius cancellation before full parity reconstruction.}
}
\tag{4.2}
\]

## 5. Relation to the G132/G144/G145 prime-only box

At fixed `d~N^(3/4)` and `p~N^(1/10)`, the geometry forces `c~P^(3/2)<P^2`; there is no adjacent composite-`c` box at the same `d` scale. G144 and G145 independently show that this prime-only fixed box is nevertheless locally harmless by a two-linear-form upper sieve.

Thus Route079 does **not** revive that box as a local obstruction. Its content concerns the wider hyperbolic family, where `d` moves down and composite `c` layers enter.

## 6. Why the small Dickman main is not yet a centered-packet theorem

The cancellation in (3.1) is a major-average statement for the peeled Möbius core. It does not imply that the full Route064 centered coefficient has the same Dickman factor.

In the clean unique-small-prime sector
\[
m=pr,
\qquad p\le\alpha<P^-(r),
\]
the full centered coefficient is
\[
C_{N,\alpha}(pr)
=-\log p-\mathfrak S(N)\mu(r)+o(1).
\]
At `c=1`, `r=d` is prime and the full state is
\[
C_{N,\alpha}(pd)=\mathfrak S(N)-\log p+o(1).
\]
Hence the boundary `c=1` is not a free counterterm: restoring it restores its physical `-log p` piece and all whole-centering bookkeeping.

Similarly, a small major coefficient does not imply a minor-arc or fixed-`N` correlation bound. Same-frequency coefficients remain `mu(r)W_U(r)`.

## 7. New subpower question

True Dickman `o(1)` requires
\[
u_{\max}(N)	o\infty.
\]
This cannot happen for fixed-power `P`; it becomes possible only when the selected least prime is subpower,
\[
P=N^{o(1)}.
\]
The promoted cutoff
\[
\alpha_0=\exp((\log\log N)^3)
\]
therefore creates a qualitatively different major-main regime: the available rough depth tends to infinity.

G149 is assigned the quantitative question whether, in that actual hyperbolic range, the zero-free region upgrades the heuristic/Dickman decay to a uniform arbitrary-log bound for `H_p(X)`, after all finite Euler factors are tracked. If so, the peeled parity **major main** could cease to be a principal obstruction at subpower scale, even though the fixed-`N` minor/pre-Cauchy correlation would remain open.

## 8. Classification

- same-frequency prime-divisor signs: **proved identical to original `mu(r)` sign**;
- partial `c`-range coefficient shortening: **refuted exactly**;
- hyperbolic major `c` coefficient `mu(c)/c`: **derived / audited by G146**;
- fixed-depth rough harmonic limit = Dickman: **proved from finite inclusion-exclusion + PNT/Mertens**;
- adjacent finite rough shells change net sign: **no**;
- fixed-power `u_max`: **`1/rho-2`**;
- `rho=1/10` endpoint: **`u_max=8`, fixed Dickman factor only**;
- full fixed-power endpoint is a genuinely new partial coefficient: **no; pointwise it reconstructs the original peel**;
- true asymptotic major cancellation can occur at fixed-power least-prime scale: **no**;
- subpower least-prime scale may permit true major cancellation: **open, G149**;
- Goldbach conjecture: **open**.
