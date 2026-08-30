# Parent route 009 — correct configuration semantics of the Wu/Li Chen certificate

Date: 2026-08-28

Status: **[proved_semiprime_weight_lemma + heuristic_no-go]**. This note corrects an earlier invalid pointwise reading of the final Li terms by reconstructing the P2 weights from Wu 2008 Lemma 2.2 with the standard residual-cofactor meaning of `A_d`. It does not prove Goldbach.

Primary source: Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764, especially Lemma 2.2 and equations (2.3)–(2.6). Runbo Li 2026 uses the same combinatorial certificate with `kappa_1=1/11.49`, `kappa_2=1/6.18`, then partitions the Upsilon terms for modern analytic estimates.

## 1. Correct residual-cofactor semantics

Let

\[
a:=\kappa_1=1/11.49,\qquad
b:=\kappa_2=1/6.18,\qquad
g:=1/2-3a.
\]

For a complement `m=N-p`, standard sieve notation `A_d` means: extract a known divisor `d|m`, and sieve the **residual cofactor** `m/d`. The extracted primes are not tested again against the later sieve threshold.

This is essential. Interpreting `S(A_d;P,z)` as re-sieving the original `m` would make Wu/Li's explicit three- and four-extracted-factor terms vanish spuriously and is false. Parent and G39 independently retracted that reading.

## 2. Exact semiprime contribution to Wu Lemma 2.2

Assume

\[
m=rs,\qquad r<s\text{ distinct primes},\qquad (rs,N)=1.
\]

Put

\[
u=\frac{\log r}{\log N},\qquad v=\frac{\log s}{\log N}.
\]

Then `u<v` and `u+v<1`. For a single such complement, the unsplit Wu certificate

\[
W=3\Upsilon_1+\Upsilon_2-\Upsilon_3-\Upsilon_4
+\Upsilon_5+\Upsilon_6-2\Upsilon_7-\Upsilon_8-\Upsilon_9
-\Upsilon_{10}-\Upsilon_{11}
\]

has a point coefficient that is obtained by the following exact indicators.

- `U1`: `1_{u>=a}`.
- `U2`: `1_{u>=b}`.
- `U3`: number of extracted factors among `r,s` lying in `[N^a,N^(1/3))`, provided the other residual prime is `>=N^a`. In the only region where `U1` is nonzero (`u>=a`), this is simply the number of `u,v` in `[a,1/3)`.
- `U4`: analogously, number of `u,v` in `[a,g)` when `u>=a`.
- `U5`: `1_{a<=u<v<b}`.
- `U6`: `1_{a<=u<b<=v<g}`.
- `U7`: `1_{g<=u<v,\ u+2v<1}`.
- `U8`: `1_{a<=u<1/3<=v,\ u+2v<1}`.
- `U9`: `1_{b<=u<g<=v,\ u+2v<1}`.
- `U10=U11=0` for a genuine semiprime, because four extracted prime factors cannot divide `rs`.

Therefore the exact semiprime point weight is

\[
\boxed{
w(u,v)=3U_1+U_2-U_3-U_4+U_5+U_6-2U_7-U_8-U_9.
}
\tag{W2}
\]

A direct partition of the admissible `(u,v)` triangle shows

\[
\boxed{w(u,v)\in\{0,1,2,3,4\}.}
\tag{range}
\]

This boundedness is consistent with the combinatorial inequality `4D_{1,2}>=W+error`.

## 3. Exact parity-blind large-large cell

If

\[
r,s\ge N^{1/3},
\]

then `u,v>=1/3`. Thus:

- `U1=U2=1`;
- `U3=U4=U5=U6=0`;
- `U7=0`, because `u+2v>=1`;
- `U8=U9=0` by their first-factor ranges;
- `U10=U11=0`.

Hence

\[
\boxed{w_N(rs)=4\qquad(r,s\ge N^{1/3}).}
\tag{LL4}
\]

A prime complement of the main Goldbach scale (`m>N^{1/3}`) also receives coefficient 4. Thus on the large-large P2 cell the Wu/Li certificate is **exactly parity blind**: a prime and a two-large-prime complement both saturate the coefficient 4.

This restores a specific parent observation that was temporarily withdrawn after the residual-cofactor semantics error; the corrected derivation is the one above.

## 4. Main-scale semiprime weight profile

The `N/log^2 N` semiprime mass comes from `rs=N^{1+o(1)}`. On exponent scale this means `v=1-u+o(1)`. Then every switching condition `u+2v<1` is impossible for fixed `u<1/2`, and `v>1/2+o(1)`, so only the small factor can enter `U3,U4`.

Away from boundary layers, the main-scale coefficient is therefore

\[
\boxed{
w(u)=
\begin{cases}
0,&0<u<a,\\
1,&a\le u<b,\\
2,&b\le u<g,\\
3,&g\le u<1/3,\\
4,&1/3\le u\le1/2.
\end{cases}}
\tag{profile}
\]

This is an exact combinatorial profile in the power-sized cells; endpoint/equality and prime-square cases are lower-dimensional/negligible for asymptotic constant calculations.

## 5. Standard prime-pair heuristic says semiprimes alone are not numerically squeezed out

This section is **heuristic/conditional calibration**, not a theorem. Under the usual Hardy–Littlewood heuristic for primes `p=N-rs`, the main-scale semiprime density relative to

\[
M_N=C(N)N/(\log N)^2
\]

has kernel approximately

\[
\frac{2\,du}{u(1-u)}.
\]

Applying `(profile)`, the expected semiprime contribution to the **right-hand certificate** is

\[
C_{\rm semi}=2\left(
\int_a^b\frac{du}{u(1-u)}
+2\int_b^g\frac{du}{u(1-u)}
+3\int_g^{1/3}\frac{du}{u(1-u)}
+4\int_{1/3}^{1/2}\frac{du}{u(1-u)}
\right).
\]

For Li's parameters,

\[
\boxed{C_{\rm semi}\approx 11.6941513855.}
\tag{semi-heur}
\]

By contrast Li's proved total lower certificate is

\[
4D_{1,2}(N)\ge 7.8912\,M_N.
\]

The large-large cell alone contributes heuristically

\[
8\int_{1/3}^{1/2}\frac{du}{u(1-u)}=8\log2\approx5.54518.
\]

Thus the numerical closeness `1.9728` to the Hardy–Littlewood prime constant `2` is not evidence that the semiprime branch is nearly exhausted. Under standard prime-distribution heuristics, the **weighted semiprime certificate mass itself exceeds the entire 7.8912 lower bound**. Consequently a strategy of proving an upper bound below `7.8912M_N` for *all semiprime certificate weight* is not merely beyond current tools; it is expected to be false.

## 6. What a viable parity upgrade must do

A successful Li/Wu upgrade must therefore do something more structural than subtracting all semiprimes from the record lower bound. At least one of the following is required:

1. introduce a genuinely parity-sensitive signed observable (Möbius/Liouville) on the large-large P2 cell;
2. modify the certificate so prime complements retain positive weight while the `w=4` semiprime cell is suppressed, which ordinary truncated divisibility data cannot do without new bilinear input;
3. exploit a signed coupling between the positive P2 cells and the negative `Omega>=3` Buchstab/switching cells that is not visible after termwise absolute upper/lower estimates.

The weakest natural new lemma remains a one-sided Möbius/Liouville estimate on the actual Chen certificate, not a better numerical evaluation of the same parity-blind weights.

## 7. Status

- Correct residual-cofactor interpretation: `[proved_lemma / standard sieve notation]`.
- Exact semiprime weight formula `(W2)`, range `{0,1,2,3,4}`, and large-large weight 4: `[proved_lemma]`.
- Main-scale profile: `[proved_lemma away from boundary layers]`.
- Constant `11.694...`: `[heuristic / conditional calibration]`; not used as an unconditional theorem.
- Goldbach: still `[open]`.
