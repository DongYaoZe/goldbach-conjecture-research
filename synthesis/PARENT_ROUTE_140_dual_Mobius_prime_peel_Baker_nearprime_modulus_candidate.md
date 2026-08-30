# PARENT_ROUTE_140 — dual Möbius prime peel + Baker for near-prime `a` in the Route125 H5 exterior

Status: **PARENT CANDIDATE; requires independent hostile certification.** Goldbach remains OPEN.

Route138 attacks factorable `a` before Poisson. This route attacks the complementary prime/near-prime `a` anatomy by using the opposite Poisson orientation together with the exact squarefree identity
\[
\boxed{
\mu(a)=-\frac1{\log a}\sum_{sp=a}\mu(s)\Lambda(p)
}
\tag{140.1}
\]
(valid on the squarefree support of `mu`).

Start from the hostile-certified Route125 lifted box
\[
\sum_{ab+mf=N}\mu(a)\kappa(m)\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\]
After the standard gcd split, Poisson in `b` uses the reduced `m` variable as modulus and produces the reciprocal phase in the reduced `a` variable. Opening (140.1) then gives, for fixed cofactor `s`, a genuine **prime inverse variable** `p`; all factors `s` are absorbed into the phase numerator. Baker 2012 Theorem 2 sums the full varying modulus family. The modulus coefficient `kappa(m)` is divisor-bounded (`|kappa(m)|<=tau(m)=N^{o(1)}`), so in a fixed-margin power estimate its weight costs only `N^{o(1)}`. This weighted-modulus step must be hostile-audited rather than assumed at a logarithmic endpoint.

## Primitive power ledger
Write
\[
A=N^\alpha,\quad M=N^\beta,\quad s=N^\sigma,
\quad p\asymp A/s=N^{\alpha-\sigma}.
\]
Route125's Poisson prefactor and frequency length cancel. Baker with modulus scale `Q=M` and prime scale `P=A/s` then gives, after restoring the full `s` family,
\[
\boxed{
E'_1=\frac{11}{10}\beta+\frac45\alpha+\frac15\sigma,}
\]
\[
\boxed{
E'_2=\beta+\frac{11}{12}\alpha+\frac1{12}\sigma.}
\tag{140.2}
\]
The theorem range requires
\[
M^{1/2}\lesssim A/s\lesssim M.
\]
Gcd descent reduces both main side lengths and is expected to improve the fixed-power exponent; nonprimitive phase numerators and the exact weighted-modulus extension remain audit items.

At `alpha=1/2`, the prime layer `s=1` is power-saving for
\[
\boxed{\beta<13/24},
\]
with the second Baker term binding. More generally the near-prime cofactor is admissible whenever
\[
\boxed{
\sigma<\min\left(3-\frac{11}{2}\beta,\ \frac{13}{2}-12\beta\right)
}
\tag{140.3}
\]
by fixed margin (and the Baker length condition also holds).

## Interaction with Route138
At `alpha=1/2`, Route138's Maynard factorable-modulus condition is equivalent to the existence of a divisor/cofactor exponent
\[
\boxed{\beta-1/2<\sigma<1/10.}
\tag{140.4}
\]
The Baker near-prime threshold (140.3) is at least `beta-1/2` exactly while
\[
\boxed{\beta\le7/13.}
\]
Thus, if Routes138 and 140 are both certified, they overlap on the giant-prime/cofactor anatomy up to `beta<7/13`: very small cofactors are handled by dual Baker and the next cofactor window by pre-Poisson Maynard.

This still does **not** cover all moduli `a`. A robust first residual is a rough composite squarefree modulus with no divisor below `N^{1/10}` in the needed window, e.g. the balanced semiprime anatomy
\[
a=p_1p_2,\qquad p_1,p_2\asymp N^{1/4}.
\]
Here neither Route138's small divisor nor Route140's sufficiently giant prime is available in the current theorem ledger. This rough-composite residual is a new precise H5 anatomy target.

Route140 is an off-zero/discrepancy component only until the complete exterior anatomy is covered; sectorwise principal/zero deletion remains illegal. Goldbach remains OPEN.
