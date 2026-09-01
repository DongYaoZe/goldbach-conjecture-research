# G849 PROVISIONAL — independent classical upper-sieve derivation before G805 comparison

Date: 2026-09-01
Durable child: `goldbach-g849-260901`
Logical session: `s_1f435e6790c83b931d1aeac4`

## Independence gate and chronology

This provisional derivation was completed before opening `outputs/G805/RESULT.md` or any G805 proof file.

One accidental contamination occurred during initial repository search: a broad keyword search, while explicitly excluding `outputs/G805`, returned headline lines from the parent synthesis `PARENT_ROUTE_397_candidate_BV_1plus1p880577.md`, including the already task-advertised target coefficient and the physical definition of `B_a`. No proof details, range derivation, local-factor calculation, or G805 source ledger were read from that synthesis. After noticing this, no G805/Route397 derivative was read before freezing this provisional.

The actual derivation below was reconstructed from the physical bad condition and classical one-dimensional upper-sieve/Bombieri--Vinogradov inputs.

## 1. Physical bad-semiprime geometry

Fix a sufficiently large adversarial even integer `N`. For fixed `1<a<2`, put

\[
t:=a-1\in(0,1).
\]

The physical bad count is

\[
B_a(N)=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^t\}.
\tag{P1}
\]

For a fixed smaller prime `r`, the bad condition implies

\[
r\le q<r^{1/t},\qquad q\le \frac Nr,
\]

hence

\[
q\le Q_r:=\min\{r^{1/t},N/r\}.
\tag{P2}
\]

Dropping the lower restriction `q>=r` only enlarges the count and is legal for an upper bound. The crossover is

\[
R_0=N^{t/(1+t)}=N^{(a-1)/a},
\tag{P3}
\]

because `r^(1/t)=N/r` there. Thus

\[
Q_r=
\begin{cases}
r^{1/t},&r\le R_0,\\
N/r,&R_0<r\le N^{1/2}.
\end{cases}
\tag{P4}
\]

The equality case `r=q` contributes only prime-square complements and is `O(N^{1/2}/log N)`, negligible on the `N/log^2 N` scale.

## 2. Fixed-r prime-preserving Selberg/Rosser--Iwaniec upper sieve

For fixed prime `r` and `Y<=N/r`, retain `q` prime and sieve only the companion linear form

\[
p=N-rq.
\]

Define

\[
T_r(Y):=\#\{q\le Y:q\text{ prime},\ N-rq\text{ prime}\}.
\tag{P5}
\]

For squarefree `d` coprime to `Nr`, the divisibility condition `d|N-rq` is exactly one reduced residue class

\[
q\equiv N\bar r\pmod d.
\]

Therefore the prime base sequence has dimension-one local density

\[
\frac{\omega(d)}d=\frac1{\phi(d)}
\]

on squarefree `d` supported away from `Nr`; in particular for an odd prime `\ell\nmid Nr`,

\[
\frac{\omega(\ell)}\ell=\frac1{\ell-1}.
\tag{P6}
\]

The corresponding sieve product is

\[
V_r(z)
=\prod_{\substack{3\le\ell<z\\ \ell\nmid Nr}}
\left(1-\frac1{\ell-1}\right).
\tag{P7}
\]

In the maintained power ranges, removing the single prime `r` and the prime divisors of fixed `N` gives the standard Goldbach singular factor. Uniformly after harmless small-prime endpoint exclusions,

\[
V_r(z)
=(2e^{-\gamma}+o(1))\frac{C(N)}{\log z},
\tag{P8}
\]

where

\[
C(N)=
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\prod_{\substack{\ell\mid N\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\tag{P9}
\]

This is the Runbo Li/Wu normalization, for which the Goldbach prime-pair main term is `2 C(N)N/log^2 N`.

Apply the classical upper linear sieve in its Rosser--Iwaniec/Selberg formulation at level

\[
D=Y^{1/2}(\log Y)^{-B},\qquad z=D^{1/2}.
\tag{P10}
\]

Then

\[
s=\frac{\log D}{\log z}=2,
\]

and the standard upper-sieve function satisfies

\[
F(2)=e^\gamma.
\tag{P11}
\]

The base prime mass is

\[
X_r(Y)=\operatorname{li}(Y)+O(1)\sim \frac Y{\log Y}.
\]

Bombieri--Vinogradov, in the maximal-residue formulation, controls the summed sieve remainder because `N\bar r (mod d)` is merely one reduced residue class and the theorem is uniform in that class. Consequently, for fixed power-range `Y` and uniformly in the physical fixed-r family,

\[
T_r(Y)
\le X_r(Y)V_r(z)F(2)
+O_A\left(\frac{Y}{(\log Y)^A}\right).
\tag{P12}
\]

Since

\[
\log z=(1/4+o(1))\log Y,
\]

(P8)--(P12) give the classical prime-pair upper constant

\[
\boxed{
T_r(Y)
\le (8+o(1))C(N)\frac{Y}{(\log Y)^2}
+O_A\left(\frac{Y}{(\log Y)^A}\right).
}
\tag{P13}
\]

The factor `8` is transparent in this normalization:

\[
\frac{Y}{\log Y}
\cdot
\frac{2e^{-\gamma}C(N)}{\log z}
\cdot e^\gamma
\sim
8C(N)\frac{Y}{\log^2Y}.
\]

No target averaging is used; `N` remains fixed throughout.

## 3. Exceptional rows do not alter the coefficient

If `r|N` and `p=N-rq` is prime, then `r|p`, so necessarily `p=r`, hence `N=r(q+1)`. Thus the entire `r|N` branch has at most `O(omega(N))` representations and is negligible.

The upper sieve counts rows with `p` free of primes below `z`; a prime `p<z` can fail this survivor identification. But for each such prime `p`, the integer `N-p` determines at most one ordered semiprime factorization `rq` with `r<=q`. Since the largest relevant `z` is `N^{1/(4a)+o(1)}`, this contributes

\[
N^{1/(4a)+o(1)}=o(N/\log^2N).
\]

Prime-square complements `r=q`, endpoint dyadic fragments, and finitely many excluded local primes are likewise negligible.

## 4. Low-r sector is below the main scale

For `r<=R_0`, use `Y=Q_r=r^{1/t}` in (P13). Since

\[
\log(r^{1/t})=t^{-1}\log r,
\]

prime partial summation gives

\[
\sum_{r\le R_0\atop r\text{ prime}}
\frac{r^{1/t}}{\log^2(r^{1/t})}
\ll
\int_2^{R_0}\frac{x^{1/t}}{\log^3x}\,dx.
\tag{P14}
\]

Because

\[
R_0^{1+1/t}=N,
\]

(P14) is `O(N/log^3N)`. Therefore

\[
\boxed{
B_a^{\rm low}(N)=o\left(C(N)\frac N{\log^2N}\right).
}
\tag{P15}
\]

The complete leading coefficient comes from the high-r hyperbolic sector.

## 5. High-r sector and exact Stieltjes coefficient

For

\[
R_0<r\le N^{1/2},
\]

we have `Y=N/r`. Thus (P13) yields

\[
B_a^{\rm high}(N)
\le
(8+o(1))C(N)
\sum_{R_0<r\le N^{1/2}\atop r\text{ prime}}
\frac{N/r}{\log^2(N/r)}.
\tag{P16}
\]

Set `r=N^rho`. Prime number theorem partial summation gives

\[
\sum_{R_0<r\le N^{1/2}\atop r\text{ prime}}
\frac{N/r}{\log^2(N/r)}
\sim
\frac N{\log^2N}
\int_{t/(1+t)}^{1/2}
\frac{d\rho}{\rho(1-\rho)^2}.
\tag{P17}
\]

Now

\[
\frac1{\rho(1-\rho)^2}
=\frac1\rho+\frac1{1-\rho}+\frac1{(1-\rho)^2},
\]

so an antiderivative is

\[
\log\rho-\log(1-\rho)+\frac1{1-\rho}.
\tag{P18}
\]

At `rho=1/2`, (P18) equals `2`. At

\[
\rho_0=\frac{t}{1+t},
\]

it equals

\[
\log t+(1+t)=\log(a-1)+a.
\]

Therefore

\[
\boxed{
\int_{(a-1)/a}^{1/2}
\frac{d\rho}{\rho(1-\rho)^2}
=2-a-\log(a-1).
}
\tag{P19}
\]

Combining (P15)--(P19),

\[
\boxed{
B_a(N)
\le
\left(8(2-a-\log(a-1))+o(1)\right)
C(N)\frac N{\log^2N}.
}
\tag{P20}
\]

This is the provisional G849 coefficient, derived before G805 comparison.

## 6. Uniform remainder ledger

The fixed-r BV remainder in (P12) can be summed before any final promotion. In the high sector,

\[
\sum_{R_0<r\le\sqrt N\atop r\text{ prime}}\frac Nr=O(N),
\]

and in the low sector

\[
\sum_{r\le R_0\atop r\text{ prime}}r^{1/t}=O(N/\log N).
\]

Choosing the internal BV/sieve logarithmic accuracy larger than the fixed outer ledger makes the total discrepancy `o(N/log^2N)`. There is no factor `pi(sqrt N)` multiplying a pointwise error of size `N`; the error is proportional to the actual row length `Y=Q_r`.

## 7. Primary source interface used before comparison

The classical sieve interface was read directly in Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem*, Acta Arith. 114 (2004), especially Lemma 2.2. It prints the Rosser--Iwaniec upper/lower linear-sieve theorem, including `F(u)=2e^gamma/u` on `0<u<=2`, and later applies it with a Bombieri--Vinogradov remainder and the Goldbach product `V(z)~2e^{-gamma}C_N/log z`. Wu's introduction also records the historical Bombieri--Davenport constant `8` from linear sieve plus Bombieri--Vinogradov.

For the maximal-residue BV quantifier, the primary published source Yoichi Motohashi, *An Induction Principle for the Generalization of Bombieri's Prime Number Theorem*, Proc. Japan Acad. 52 (1976), 273--275, was read directly; its condition (C) has the sum over `q<=x^(1/2)log^{-B}x` with maxima over endpoints and reduced residue classes.

No unrefereed Bado/G805 theorem is used positively in (P20).

## Provisional verdict before comparison

\[
\boxed{\textbf{INDEPENDENT CLASSICAL UPPER-SIEVE DERIVATION: coefficient }8(2-a-\log(a-1)).}
\]

The derivation preserves fixed `N`, keeps `q` prime as the base sequence, uses only one-sided positivity appropriate to an upper count, and does not reuse any sign after positivity. The low-r sector is lower order; the leading coefficient is exactly the high-r Stieltjes integral (P19).

This provisional is now frozen before reading G805 itself.
