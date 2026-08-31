# G700 BLIND PROVISIONAL — prescribed composite-conductor M2 component

Date: 2026-08-31
Status: **BLIND PROVISIONAL POSITIVE COMPONENT DELETION / NO UNRESTRICTED M2 COVERAGE**

This file was frozen before reading `outputs/G695`, Route350, Route352, or derivatives.

## 1. Starting point

Use the hostile-certified M2 conductor decomposition only. With
\[
Q=N^{1/2},\qquad H=Q^{2\beta-1},\qquad U=P_1P_2=QH=Q^{2\beta},
\qquad 4/7<\beta<7/12,
\]
the primitive-numerator conductor packet is
\[
\mathfrak G=
\sum_{rs\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}
H_{\chi^*}^{(s)}C_{\chi^*}^{(s)}.
\tag{1}
\]
Here `C` is the labeled two-prime product polynomial of length `U`; the physical Poisson normalization is exactly `H^{-1}`. The lift coefficient is `chi*(s)/phi(s)`, not `mu(s)`.

Route206 permits the critical lift family to be restricted, for any requested logarithmic accuracy, to `s<=L^B`, `L=log N`, with the tail arbitrary-log negligible. The blind construction below covers the prescribed conductor-factor component for every such small lift.

## 2. Deterministic composite-conductor cell

For each `s<=L^B`, put `R=Q/s`. Choose
\[
V=R^{3/5},\qquad D=R^{2/5}.
\]
Fix `J>=1`. Define the conductor cell by
\[
\boxed{r=\ell d,\qquad d=t_1\cdots t_J,}
\tag{2}
\]
where

- `ell` is prime in a fixed dyadic window of size `V`;
- every `t_j` is prime in a prescribed fixed-positive-power window of size `D^{1/J}` (with a deterministic ordering/one-count convention);
- all factors are distinct and the product is restricted to `r~R`.

Since `ell` has Q-exponent `3/5` whereas every complementary prime has exponent `2/(5J)`, the designated large conductor prime is intrinsic and unique for large `N`.

Elementary prime upper bounds give
\[
\#\{d\}\ll_J \frac{D}{L^J},
\qquad \frac d{\phi(d)}\ll_J1,
\qquad \tau(d)=2^J.
\tag{3}
\]
This is a component restriction, not a covering of arbitrary composite conductors.

## 3. Exact complementary CRT primitive characters

For `(d,ell)=1`, every primitive character modulo `r=d ell` is uniquely
\[
\chi^*=\psi\xi,
\qquad \psi\bmod d\text{ primitive},
\qquad \xi\bmod\ell\text{ primitive}.
\tag{4}
\]
Because `ell` is prime, `xi` runs through the nonprincipal characters modulo `ell`.

CRT gives the exact Gauss factorization
\[
\boxed{
\tau_{d\ell}(\psi\xi)
=\psi(\ell)\xi(d)\tau_d(\psi)\tau_\ell(\xi).
}
\tag{5}
\]
Thus all complementary primitive characters and their root-number phases are retained. No complementary character is replaced by a principal character. After a later positive triangle/Cauchy, no cancellation from `mu(d)`, `psi`, `xi`, or the Gauss phases is reused.

## 4. Why the designated prime lies in the true-order large-sieve range

The largest polynomial is `C`, of length `U=Q^{2 beta}`. Since
\[
V^2=R^{6/5}=Q^{6/5}L^{-O(1)}
\]
and
\[
2\beta\le7/6<6/5,
\]
we have the uniform fixed-power margin
\[
\boxed{V^2/U\ge Q^{1/30}L^{-O(1)}.}
\tag{6}
\]
Also `H<V` by a much larger margin.

Primary source: H. Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), Theorem 2. For prime moduli of size `V`, a sequence of length `X<=V^2(log V)^-8`, with the theorem's `P=1`, satisfies the additive true-order bound
\[
\sum_{\ell\sim V}^{\ell\ prime}\sum_{a\bmod\ell}^{*}
\left|\sum_{n\le X}a_ne_\ell(an)\right|^2
\ll
\frac{V^2}{\log(V/\sqrt X)}(\log\log V)^{5/2}
\sum|a_n|^2.
\tag{7}
\]
The character version for nonprincipal `xi mod ell` follows by multiplicative Fourier transform in `a`; the Gauss magnitude is `sqrt ell`, so there is no extra power of `ell`.

For `X=U`, (6) implies
\[
\log(V/\sqrt U)\asymp L.
\]
Therefore
\[
\sum_{\ell,\xi\ne1}|C_{\psi\xi}|^2
\ll
\frac{V^2}{L}(\log\log N)^{5/2}\|c\|_2^2.
\tag{8}
\]
The labeled semiprime coefficient has bounded representation multiplicity and
\[
\boxed{\|c\|_2^2\ll U/L^2.}
\tag{9}
\]
Hence
\[
\sum_{\ell,\xi\ne1}|C_{\psi\xi}|^2
\ll V^2U L^{-3}(\log\log N)^{5/2}.
\tag{10}
\]

For the short `h` polynomial, `H<ell`; exact character orthogonality followed by the prime-modulus count gives
\[
\boxed{
\sum_{\ell,\xi\ne1}|H_{\psi\xi}|^2
\ll V^2H/L.
}
\tag{11}
\]

Thus the designated-prime large sieve contributes one genuine `L^{-1}` after the two square roots, while the two-prime support of `C` contributes another `L^{-1}`. These are distinct savings and are not double-counted.

## 5. Fixed complementary character bound

For fixed `(d,psi)`, use
\[
\frac{|\tau_d(\psi)|}{\phi(d)}\ll_J d^{-1/2},
\qquad
\frac{|\tau_\ell(\xi)|}{\phi(\ell)}\ll V^{-1/2}.
\]
Cauchy in `(ell,xi)` together with (10)--(11) gives
\[
\begin{aligned}
|\mathfrak G_{d,\psi,s}|
&\ll
\frac1{\phi(s)}d^{-1/2}V^{-1/2}
\left(\frac{V^2H}{L}\right)^{1/2}
\left(\frac{V^2U}{L^3}(\log\log N)^{5/2}\right)^{1/2}\\
&\ll
\frac1{\phi(s)}
\frac{V^2H\sqrt{Q/R}}{L^2}(\log\log N)^{5/4}.
\end{aligned}
\tag{12}
\]
Equivalently, before summing complementary primitive characters, this is the expected critical power with two genuine logarithmic savings.

Now sum all primitive `psi mod d` by triangle. There are at most `phi(d)<=d` of them; this deliberately erases their signs/phases. Summing `d` by (3) yields
\[
\boxed{
\mathfrak G_{J}(s)
\ll_J
Q^2H\,s^{-5/2}
L^{-(J+2)}(\log\log N)^{O_J(1)}.
}
\tag{13}
\]
The power `s^{-5/2}` is harmless and summable. Thus
\[
\boxed{
\sum_{s\le L^B}\mathfrak G_J(s)
\ll_J
Q^2H L^{-(J+2)}(\log\log N)^{O_J(1)}.
}
\tag{14}
\]
Route206 handles the tail `s>L^B` to arbitrary logarithmic accuracy.

## 6. Full normalization / restoration ledger

At the theorem-facing joint-moment level the explicit logarithmic ledger is:

- prescribed complementary conductor support: `-J`;
- true-order prime-modulus large sieve in designated `ell`: `-1`;
- physical two-prime `L2` coefficient mass: `-1`;
- physical Poisson normalization `H^{-1}`: exact power normalization, no log;
- Route125 logarithmic lift: `+1`;
- small-lift sum: only iterated-log/absolute summable cost;
- CRT character multiplicity: already restored explicitly above;
- no Möbius/root-number cancellation is claimed after positivity.

Let `B_aux` denote the same fixed finite exponent required by the chosen Route125 smooth/tensor/dyadic/gcd/frequency restoration **excluding** the explicit `+1` lift. Current promoted sources certify finiteness but do not numerically freeze this exponent. Then the physical prescribed-conductor component satisfies
\[
\boxed{
\mathcal B_J
\ll_J
N\,L^{B_{aux}-J-1}(\log\log N)^{O_J(1)}
+O_A(NL^{-A})\ \text{(lift tail)}.
}
\tag{15}
\]
Consequently every fixed
\[
\boxed{J>B_{aux}}
\tag{16}
\]
gives `o(N/L)` on this component. No numerical smallest `J` is claimed without a numerical freeze of `B_aux`.

Even before using the semiprime density, the designated-prime true-order large sieve is a real logarithmic improvement over the ordinary all-modulus large sieve. It is not merely the cardinality of the selected conductor family disguised as an analytic gain.

## 7. Scope / open remainder

This proves only a deterministic prescribed-factor component. It does **not** cover:

- primitive conductors with no prime factor of size `R^{3/5}`;
- conductors whose complementary factor does not split into the prescribed `J` prime windows;
- arbitrary squarefree near-primitive conductors;
- the whole M2 block.

No averaging of the fixed Goldbach target `N` is used. Goldbach remains OPEN.

## 8. Blind source ledger

Read before freezing this provisional:

- protocol SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G700 task SHA-256 `e925887f345addc460b4fba3a848106d69f513822052cdd4c1d806ed62d284ca`;
- Route194 SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`;
- Route206 SHA-256 `3c015cc956e009b8cb7852cc600ff182b1cf0b99812c08384e75121709f40fc1`;
- G446 RESULT SHA-256 `1dcd32763acb578102130560f25877883c01e732d75287d6f0878b678edb0ad9`;
- G448 RESULT SHA-256 `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`;
- Iwaniec 2022 primary PDF SHA-256 `86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

`checker.py` independently verifies the exact exponent margin and small CRT quadratic-character Gauss factorizations. Diagnostic finite checks are not proof.
