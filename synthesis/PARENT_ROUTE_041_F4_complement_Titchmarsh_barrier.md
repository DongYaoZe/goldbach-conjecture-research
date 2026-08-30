# Parent Route 041 — stable F4 high-divisor complement and higher Titchmarsh barrier

Date: 2026-08-29

Status: **[exact algebraic reduction; Titchmarsh barrier identified; low-divisor F4 side still under analysis]**.

## 1. Stable pure four-effective-factor term

Route040 gives the pure Heath--Brown effective-factor expansion
\[
\Lambda(n)=F_1(n)-F_2(n)+F_3(n)-F_4(n)+\cdots
\]
inside the pure `m_i=1` sector, with exact coefficient `-1` on `F_4` for every fixed HB order `K>=4`, where
\[
F_4(n)=\sum_{b_1b_2b_3b_4=n\atop b_i>1}\log b_1\ge0.
\]

Insert only this `-F_4` component into the exact Route006 high-divisor part
\[
S_2=\sum_{n<N}\Lambda(n)\mu^2(m)
\sum_{d\mid m,\ d>\alpha}\mu(d)\log(1/d),\qquad m=N-n.
\]
Since `log(1/d)=-log d`, the F4 contribution is exactly
\[
T_4(N;\alpha)
=\sum_{n<N}F_4(n)\mu^2(m)C_\alpha(m),
\qquad
C_\alpha(m):=\sum_{d\mid m,\ d>\alpha}\mu(d)\log d.
\tag{1}
\]
This identity is before any AP centering or triangle inequality.

## 2. Complement the high divisors

The exact divisor identity
\[
\sum_{d\mid m}\mu(d)\log d=-\Lambda(m)
\]
gives
\[
\boxed{C_\alpha(m)=-\Lambda(m)-\sum_{d\mid m,\ d\le\alpha}\mu(d)\log d.}
\tag{2}
\]
Therefore
\[
\boxed{
T_4
=-\sum_{m<N}\mu^2(m)\Lambda(m)F_4(N-m)
-\sum_{d\le\alpha}\mu(d)\log d
 \sum_{m<N\atop d\mid m}\mu^2(m)F_4(N-m).
}
\tag{3}
\]
Because `mu^2(m)Lambda(m)` is supported on primes, the first term is exactly
\[
\boxed{-\sum_{p<N}(\log p)F_4(N-p).}
\tag{4}
\]
(up to the trivial issue `m=1`, where Lambda=0).

Thus the stable F4 endpoint splits into a prime-shifted fourfold-divisor correlation plus a low-divisor `d<=alpha` F4 progression sum.

There is also an exact closed form for `F_4`.  By inclusion-exclusion over the conditions `b_2,b_3,b_4>1`, followed by symmetry of the distinguished logarithm,
\[
\boxed{
F_4(n)=\log n\left(\frac14\tau_4(n)-\tau_3(n)+\frac32\tau_2(n)-1\right),\qquad n>1.
}
\tag{F4-tau}
\]
Indeed the unrestricted ordered fourfold log-sum is `(log n) tau_4(n)/4`; forcing one of `b_2,b_3,b_4` to equal `1` gives `(log n)tau_3(n)/3`, and there are three choices; forcing two equal to `1` gives `(log n)tau_2(n)/2` with three choices; forcing all three gives `log n`.  Hence the coefficients are `1/4,-1,3/2,-1`.

Consequently the low-divisor half of (3) is a fixed linear combination of `tau_2,tau_3,tau_4` progression sums with one smooth logarithmic weight.  The only genuinely new divisor-function input there is the `tau_4` component.

## 3. Why (4) is a genuine higher Titchmarsh problem

Ignoring the harmless restriction `b_i>1`, `F_4` is a logarithmic derivative / localized ordered version of the fourfold divisor convolution `tau_4=1*1*1*1`. Hence (4) is a generalized Titchmarsh divisor problem of the shape
\[
\sum_{p<N}(\log p)\,\tau_4(N-p)
\]
with a shift of the same order as the main parameter, plus localization weights.

Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method* (arXiv:1504.05549), states in the introduction that for
\[
\sum_{p\le x}\tau_k(p-1),
\]
the case `k>=3` appears far beyond current methods; the paper then treats `k=2`. Assing--Blomer--Li's uniform Titchmarsh theorem gives strong uniformity in the shift for the two-divisor / related GL2-type problems, but does not furnish a tau_4-on-shifted-primes theorem.

Consequently (4) is not an already solved corollary of the known uniform Titchmarsh machinery. It is at least as structurally difficult as a recognized higher Titchmarsh barrier, and the Goldbach-size moving shift makes it no easier.

## 4. Sign sanity and the root-adjacent cutoff

For squarefree composite `m`, the full divisor derivative is zero and (2) reduces to the negative low-divisor derivative. The sign of `C_alpha(m)` is not globally fixed once `Omega(m)>=4`.

A finite exponent-grid probe is preserved in
- `outputs/PARENT/route041_f4_divisor_sign_probe.py` (first strict-half diagnostic; endpoint convention wrong for root-adjacent equal-half products),
- `outputs/PARENT/route041_f4_divisor_sign_probe_rootadj_fast.py/.txt` (correct zero-order convention: exponent sum exactly 1/2 is high because `alpha=sqrt(N)/log^L N`).

The corrected probe confirms balanced four-quarter complement factorizations have positive `C_alpha`, as in G54's exact same-m calculation. It also finds genuine fixed-power negative regions for four or more complement prime factors. This sign geometry concerns the factorization of `m=N-n`, not the four HB factors inside `F_4(n)`; conflating those two factorizations would be an error.

## 5. Current target

Equation (3) suggests a clean two-part audit:

1. determine whether the low-divisor F4 progression term in (3), with `d<=alpha=sqrt(N)/log^L`, follows from existing divisor-function AP estimates / Maynard binary-divisor machinery after regrouping F4 as `(1*1)*(1*log)`;
2. if yes, the stable pure-F4 obstruction is reduced to the higher Titchmarsh correlation (4), giving a very standard statement of the remaining analytic barrier;
3. if no, isolate the exact low-divisor F4 theorem gap separately.

This route does **not** prove Goldbach and does not claim a favorable global sign for `C_alpha`.

