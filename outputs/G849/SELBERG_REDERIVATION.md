# G849 SELBERG REDERIVATION — genuine Lambda^2 route after the comparison gate

Date: 2026-09-01

This note was written after the independent `PROVISIONAL.md` had already been frozen. The provisional unexpectedly turned out to be essentially the same Rosser--Iwaniec/linear-sieve route as G805. The purpose of this second note is to satisfy the task's stronger request for an analytically different classical upper-sieve reproduction.

The route below uses a Selberg `Lambda^2` quadratic majorant on the **prime-q base sequence**, not the linear-sieve functions `F(s),f(s)`. Bombieri--Vinogradov enters only after the Selberg quadratic form is expanded, to control the modulus remainder carrying the explicit `3^{omega(d)}` weight.

## S1. Fixed-r prime base and the Selberg square

Fix the adversarial even `N`, a prime `r` with `r not| N`, and a row length `Y`. Put

\[
\mathcal A_r(Y)=\{N-rq:q\le Y,\ q\text{ prime}\}.
\]

Let

\[
P=P_{N,r}(z):=\prod_{\substack{2<\ell<z\\\ell\nmid Nr}}\ell.
\]

Choose real Selberg weights `Lambda_d` with

\[
\Lambda_1=1,\qquad \Lambda_d=0\quad(d>z),\qquad d\mid P.
\]

If `p=N-rq` is prime and `p>=z`, then no prime factor of `P` divides `p`, hence

\[
1\le\left(\sum_{d\mid p}\Lambda_d\right)^2.
\]

Therefore, after restoring the globally negligible `p<z` representations separately,

\[
T_r(Y)
\le
\pi(z)+
\sum_{q\le Y\atop q\text{ prime}}
\left(\sum_{d\mid N-rq\atop d\mid P}\Lambda_d\right)^2.
\tag{S1}
\]

This is a positive one-count majorant; no lower-sieve sign or Mobius sign is later reused.

## S2. Expansion and exact prime progression

Expanding the square gives

\[
\sum_{d,e\mid P}\Lambda_d\Lambda_e
\pi\!\left(Y;[d,e],N\overline r\right).
\tag{S2}
\]

Since every `[d,e]` is coprime to `Nr`, `N\bar r` is a reduced class. Write

\[
\pi(Y;m,N\bar r)
=
\frac{\operatorname{li}Y}{\phi(m)}+E_r(Y;m).
\tag{S3}
\]

The main quadratic form is

\[
Q(\Lambda)
:=
\sum_{d,e\mid P}\frac{\Lambda_d\Lambda_e}{\phi([d,e])}.
\tag{S4}
\]

For squarefree `n`, define

\[
\phi_2(n):=\prod_{\ell\mid n}(\ell-2).
\]

Then

\[
\phi(n)=\sum_{\delta\mid n}\phi_2(\delta).
\tag{S5}
\]

Put

\[
y_\delta:=\sum_{\delta\mid d\mid P}\frac{\Lambda_d}{\phi(d)}.
\tag{S6}
\]

Using `phi((d,e))phi([d,e])=phi(d)phi(e)` and (S5), one obtains the exact Selberg diagonalization

\[
\boxed{
Q(\Lambda)=\sum_{\delta\mid P}\phi_2(\delta)y_\delta^2.
}
\tag{S7}
\]

Moreover Mobius inversion gives

\[
\Lambda_d
=\phi(d)\sum_{d\mid\delta\mid P}\mu(\delta/d)y_\delta,
\tag{S8}
\]

and `Lambda_1=1` is exactly

\[
\sum_{\delta\mid P}\mu(\delta)y_\delta=1.
\tag{S9}
\]

## S3. Optimal Selberg choice

Define

\[
L_{N,r}(z)
:=
\sum_{\delta\le z\atop(\delta,2Nr)=1}
\frac{\mu(\delta)^2}{\phi_2(\delta)}.
\tag{S10}
\]

Take

\[
y_\delta=
\frac{\mu(\delta)}{L_{N,r}(z)\phi_2(\delta)}
\quad
(\delta\le z,(\delta,2Nr)=1),
\]

and zero otherwise. Then (S9) holds, and completing the square in (S7) gives the exact minimum

\[
\boxed{Q(\Lambda)=\frac1{L_{N,r}(z)}.}
\tag{S11}
\]

The inverse formula (S8) also gives the standard bound

\[
|\Lambda_d|\le1.
\tag{S12}
\]

For a squarefree modulus `m`, the number of ordered pairs `(d,e)` with `[d,e]=m` is `3^{omega(m)}`; hence

\[
\sum_{[d,e]=m}|\Lambda_d\Lambda_e|
\le 3^{\omega(m)}.
\tag{S13}
\]

Thus the entire non-main part of (S2) is bounded by

\[
\boxed{
\mathcal R_r(Y,z)
\le
\sum_{m\le z^2}3^{\omega(m)}
\max_{(b,m)=1}
\left|\pi(Y;m,b)-\frac{\operatorname{li}Y}{\phi(m)}\right|.
}
\tag{S14}
\]

This is the key analytic distinction from G805's `F(2)` calculation: the constant now comes from the reciprocal optimal quadratic norm `1/L`, and the cost of the square is visible in `3^{omega(m)}`.

## S4. Bombieri--Vinogradov controls the weighted Selberg remainder

Choose

\[
z=Y^{1/4}(\log Y)^{-B_0}.
\tag{S15}
\]

Then

\[
z^2\le Y^{1/2}(\log Y)^{-2B_0},
\]

inside the classical Bombieri--Vinogradov range after `B_0` is fixed sufficiently large.

Let

\[
E(Y;m):=\max_{(b,m)=1}
\left|\pi(Y;m,b)-\frac{\operatorname{li}Y}{\phi(m)}\right|.
\]

Cauchy gives

\[
\sum_{m\le z^2}3^{\omega(m)}E(Y;m)
\le
\left(\sum_{m\le z^2}E(Y;m)\right)^{1/2}
\left(\sum_{m\le z^2}9^{\omega(m)}E(Y;m)\right)^{1/2}.
\tag{S16}
\]

The first factor has arbitrary logarithmic saving by Bombieri--Vinogradov. For the second factor, the trivial bound `E(Y;m)<<Y/phi(m)` is enough, while

\[
\sum_{m\le z^2}\frac{9^{\omega(m)}}{\phi(m)}
\le
\prod_{\ell\le z^2}\left(1+\frac9{\ell-1}\right)
\ll(\log Y)^9.
\tag{S17}
\]

Thus by asking for a sufficiently strong internal BV logarithmic exponent,

\[
\boxed{
\mathcal R_r(Y,z)=O_A\left(Y(\log Y)^{-A}\right).
}
\tag{S18}
\]

The reduced residue may depend on both the fixed target `N` and the outer prime `r`; the maximal-residue form of BV is exactly what is needed, and no target averaging occurs.

## S5. Selberg denominator and the local singular constant

The sum (S10) is the standard Selberg denominator for one sifted linear form over a prime base. The same elementary Euler-product/Mertens computation used in the classical twin-prime Selberg argument gives, uniformly in the present high-r power range,

\[
L_{N,r}(z)
\ge
\left(1+o(1)\right)
\frac{\log z}{2C(N)}.
\tag{S19}
\]

Here

\[
C(N)=
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\prod_{\ell\mid N,\ell>2}\frac{\ell-1}{\ell-2}.
\tag{S20}
\]

A useful way to see the factor `2C(N)` is to write the Dirichlet series of the summand in (S10). For a generic odd prime the local Selberg factor is `1+1/(ell-2)`, and after extracting `zeta(s+1)` the Euler factor is the reciprocal of `1-1/(ell-1)^2`. The missing prime `2` supplies the factor `1/2`; omitting primes dividing `N` supplies exactly `(ell-2)/(ell-1)`, the reciprocal Goldbach correction. Prime divisors of `N` larger than `z` can only make the lower bound in (S19) safer when it is expressed with the full `C(N)`. If the outer prime `r<z`, omitting that single local sieve prime multiplies the denominator constant by `(r-2)/(r-1)`; if `r>=z` there is no change. After the standard split `r>=N^eta` with fixed `eta>0`, this factor is `1+o(1)` uniformly. Thus no restriction such as `a>3/2` is needed for the final fixed-`a` coefficient.

This denominator calculation can also be obtained directly by the elementary identity

\[
\sum_{\delta\le z,\ 2\nmid\delta}
\frac{\mu(\delta)^2}{\phi_2(\delta)}
\ge \frac{\log z}{c}+O(1)
\]

with `c=2 prod_{ell>2}(1-1/(ell-1)^2)` in the classical twin-prime case; deleting the Goldbach target primes modifies `c` to `2C(N)`.

## S6. The same fixed-r constant 8 without `F(2)`

Insert (S11), (S18), and (S19) into (S1)--(S3). Since

\[
\operatorname{li}Y\sim\frac Y{\log Y},
\qquad
\log z=(1/4+o(1))\log Y,
\]

we obtain

\[
\begin{aligned}
T_r(Y)
&\le
\frac{\operatorname{li}Y}{L_{N,r}(z)}
+O_A\left(Y(\log Y)^{-A}\right)+o(Y/\log^2Y)\\
&\le
\boxed{
(8+o(1))C(N)\frac{Y}{(\log Y)^2}.
}
\tag{S21}
\end{aligned}
\]

The factor `8` now has a genuinely different provenance from G805:

\[
\frac{Y}{\log Y}
\times
\frac{2C(N)}{(1/4)\log Y}
=
8C(N)\frac{Y}{\log^2Y}.
\]

No Rosser--Iwaniec functions `F,f`, no `F(2)=e^gamma`, and no linear-sieve fundamental lemma are used in this derivation.

## S7. Restore the physical bad region

The geometric part is independent of the sieve formalism. Put `t=a-1` and

\[
R_0=N^{t/(1+t)}=N^{(a-1)/a}.
\]

Every bad triple satisfies

\[
q\le Q_r=\min(r^{1/t},N/r).
\]

The low branch `r<=R_0` is lower-order after one harmless power split. Choose any fixed `0<eta<(a-1)/(2a)`. For `r<=N^eta`, discard the primality of `p`; then

\[
\sum_{r\le N^\eta\atop r\text{ prime}}\pi(r^{1/t})
\le N^{\eta(1+1/t)+o(1)}=o(N/\log^2N).
\]

For `N^eta<r<=R_0`, all row scales are fixed powers of `N`, so the Selberg bound (S21) applies with `Y=r^{1/t}`. PNT/partial summation then gives

\[
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{r^{1/t}}{\log^2(r^{1/t})}
=O(N/\log^3N).
\tag{S22}
\]

Hence the entire low branch is `o(C(N)N/log^2N)`.

On the main branch `R_0<r<=sqrt N`, put `Y=N/r` in (S21). Then

\[
B_a(N)
\le
(8+o(1))C(N)N
\sum_{R_0<r\le\sqrt N\atop r\text{ prime}}
\frac1{r\log^2(N/r)}
+o(C(N)N/\log^2N).
\tag{S23}
\]

With `r=N^rho`, prime partial summation gives

\[
\frac N{\log^2N}
\int_{(a-1)/a}^{1/2}
\frac{d\rho}{\rho(1-\rho)^2}.
\]

Since

\[
\int\frac{d\rho}{\rho(1-\rho)^2}
=
\log\rho-\log(1-\rho)+\frac1{1-\rho},
\]

this integral equals

\[
2-a-\log(a-1).
\tag{S24}
\]

Therefore the genuine Selberg-square route independently reproduces

\[
\boxed{
B_a(N)
\le
\left(8(2-a-\log(a-1))+o(1)\right)
C(N)\frac N{\log^2N}.
}
\tag{S25}
\]

The branches `r|N`, `p<z`, `r=q`, and fixed endpoints are the same positive exceptional populations as in the provisional derivation and remain `o(N/log^2N)` without any sign issue.

## S8. Source audit and method distinction

Primary published source read directly: Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem*, Acta Arith. 114 (2004), 215--273. Its introduction explicitly distinguishes Selberg's `lambda^2` upper-bound sieve from the Bombieri--Davenport linear-sieve/BV constant-8 method, and prints the `C_N` normalization. This historical distinction is why the post-comparison Selberg reconstruction above is not merely a renaming of G805's linear-sieve computation.

Primary published BV source read directly: Yoichi Motohashi, *An Induction Principle for the Generalization of Bombieri's Prime Number Theorem*, Proc. Japan Acad. 52 (1976), 273--275, DOI `10.3792/pja/1195518296`; its equidistribution condition has the modulus sum with maxima over endpoints and reduced residue classes.

For an independent line-by-line check of the Selberg algebra, R. C. Vaughan's author text *Multiplicative Number Theory II*, Exercises 20.3.6--20.3.8, was inspected after the derivation. Those exercises carry out exactly the `Lambda^2` diagonalization, prove `|Lambda_d|<=1`, the `3^{omega(q)}` lcm bound, and use BV to derive the classical factor-4-over-Hardy--Littlewood twin-prime upper bound. This book check is comparison/support, not an unproved input replacing (S7)--(S18).

## Verdict of the second route

\[
\boxed{\textbf{PASS: Selberg Lambda^2 + BV independently reproduces the G805 coefficient 8.}}
\]

The agreement is now analytically meaningful: G805 obtains `8` through the one-dimensional linear-sieve function at level `1/2`; G849 obtains the same `8` from the reciprocal optimal Selberg quadratic norm with `z=Y^{1/4}` and a separately controlled `3^{omega}` BV remainder. The geometric integral is identical because it belongs to the physical bad-region parametrization, not to the sieve technology.
