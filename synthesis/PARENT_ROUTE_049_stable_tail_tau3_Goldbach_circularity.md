# Parent Route 049 — stable tail = ternary-Titchmarsh combination minus Goldbach; exact circularity map

Date: 2026-08-29

Status: **[exact algebraic reduction + literature calibration; strategy correction]**.

## 1. Exact closed form for `Q = Lambda * H^3`

Let `H=1-delta_1`.  Since
\[
H^{*3}=\tau_3-3\tau_2+3\mathbf 1-\delta_1,
\]
and for every `j>=1`
\[
\Lambda*\tau_j(n)=\frac{\log n}{j}\tau_j(n),
\tag{1}
\]
(the Dirichlet-series identity is `(-zeta'/zeta)zeta^j=-zeta'zeta^{j-1}=-(zeta^j)'/j`), while `Lambda*1=log`, we have the exact pointwise formula
\[
\boxed{
Q(n):=(\Lambda*H^{*3})(n)
=\frac{\log n}{3}\tau_3(n)
-\frac{3\log n}{2}\tau_2(n)
+3\log n-\Lambda(n).
}
\tag{2}
\]
Equivalently the stable pure tail is
\[
- Q(n)=\Lambda(n)+\log n\left(\frac32\tau_2(n)-\frac13\tau_3(n)-3\right),
\]
matching the corrected Route042/045 identities.

## 2. The reflected prime-Q correlation explicitly contains Goldbach

Put
\[
P_Q(N):=\sum_{p<N}(\log p)Q(N-p).
\]
Define
\[
T_j(N):=\sum_{p<N}(\log p)\log(N-p)\tau_j(N-p),
\]
with `T_1` interpreted as the same sum with `tau_1=1`.  Then (2) gives
\[
\boxed{
P_Q(N)=\frac13T_3(N)-\frac32T_2(N)+3T_1(N)-G_{pp}(N),
}
\tag{3}
\]
where
\[
G_{pp}(N):=\sum_{p<N}(\log p)\Lambda(N-p).
\]
The full weighted Goldbach convolution is
\[
\widetilde r(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n).
\]
The difference between `G_pp` and `tilde r` comes only from proper prime powers in the first variable.  Trivially
\[
\boxed{
G_{pp}(N)=\widetilde r(N)+O(N^{1/2}(\log N)^2).
}
\tag{4}
\]
Therefore
\[
\boxed{
P_Q(N)
=\frac13T_3(N)-\frac32T_2(N)+3T_1(N)-\widetilde r(N)
+O(N^{1/2}\log^2N).
}
\tag{5}
\]

## 3. Insert into Route048

Route048 gives, with `M_{<=alpha}[Q;N]` the exact Motohashi/gcd-stratified low-divisor main,
\[
S_{2,\rm st}(N)
=-P_Q(N)-\mathcal M_{\le\alpha}[Q;N]
+O_A(N/\log^A N).
\tag{6}
\]
Using (5),
\[
\boxed{
S_{2,\rm st}(N)
=\widetilde r(N)
-\frac13T_3(N)+\frac32T_2(N)-3T_1(N)
-\mathcal M_{\le\alpha}[Q;N]
+O_A(N/\log^A N).
}
\tag{7}
\]
(after absorbing the proper-prime-power error).

Thus a full asymptotic theorem for the stable-tail centered difference is **not** an obviously easier independent replacement for Goldbach: it literally contains the Goldbach convolution with coefficient `+1` after the stable-tail compression.

This is expected algebraically.  Summing the stable tail with the lower pure effective-factor layers reconstructs `Lambda`; Route045's compression simplified the factorization but did not make the prime detector disappear.

## 4. What the compression genuinely gains

Equation (7) is nevertheless useful because it lowers the visible generic divisor complexity:

- an F4-only treatment exposes a `tau_4` endpoint;
- the completed stable tail exposes only `tau_3`, `tau_2`, elementary log, and the original `Lambda` term.

The genuinely new shifted-divisor component is therefore ternary, not quaternary:
\[
T_3(N)=\sum_{p<N}(\log p)\log(N-p)\tau_3(N-p).
\]
The classical Titchmarsh divisor theorem controls the binary divisor analogue `tau_2`; the ternary analogue over individual shifted primes remains far beyond the standard Bombieri--Vinogradov argument.  A 2026-08-29 web/literature check did not locate a published fixed-target asymptotic for `sum_{p<=x} tau_3(p-h)` comparable to the classical `tau_2` theorem.  Contemporary Titchmarsh references continue to state the classical divisor problem and uniform `tau_2`/automorphic variants; ternary divisor AP results instead concern different modulus-averaged/smooth/prime-modulus problems.

This literature calibration is not used as a proof statement; the exact algebra (2)-(7) is independent of it.

## 5. Strategy consequence

The stable-tail compression is best viewed as a **diagnostic** and as a source of specialized factorization interfaces (e.g. Maynard Triple when the Lambda slot is short), not as the final proof coordinate.

In particular:

1. Estimating the full stable tail in isolation risks circularly estimating `tilde r` itself through (7).
2. Route045/G63 short-Lambda deletions remain genuinely useful because they estimate restricted cells before the full recombination becomes circular.
3. Route038's partial positive-m cross-j cancellation is strategically different: it kills low-complexity composite sectors **without** restoring an explicit full `Lambda` term.  Its first residual `Omega=4` endpoint is therefore a more promising non-circular target.
4. G54's ordered Wu cancellation likewise acts before global absolute values and kills the canonical `Omega=3` branch without reconstructing the full prime detector.  The missing task is a centered pre-Cauchy transport of that cancellation.

## 6. New theorem target after this correction

A stable-tail theorem is still a valid sufficient input, but should be stated transparently as a centered **prime–ternary-divisor / Goldbach coupled identity**, not advertised as a simpler divisor-distribution theorem.

A potentially weaker and less circular target is instead the Route038/G60 survivor: after exact cancellation of positive-m sectors with residual `Omega<=3`, prove a strict little-o (or a sufficiently small one-sided constant) for the residual `Omega=4` all-gap signed aggregate, retaining the two Möbius-slot signs and the Route006 reflected `mu(N-n)` weight before triangle inequalities.

No Goldbach conclusion follows from Route049 alone.
