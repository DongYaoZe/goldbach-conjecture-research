# Parent Route 027 — family-size diagonal barrier for the missing third logarithm

Date: 2026-08-29

Status: **proved architecture barrier**.

Route026 shows that even an ideal true-order character large sieve for balanced semiprime conductors would save only two logarithms, which Route006's `log d` coefficient reduces to one.  This route records why a *generic quadratic large sieve* cannot simply be sharpened by one more logarithm.

## 1. Balanced semiprime character family

Let

\[
\mathcal S(Q)=\{q=pr\asymp Q:\ p,r\asymp Q^{1/2},\ p\ne r\text{ prime}\}.
\]

Then

\[
|\mathcal S(Q)|\asymp \frac{Q}{(\log Q)^2}.
\]

For squarefree `q=pr`, the number of primitive Dirichlet characters is

\[
\phi^*(q)=(p-2)(r-2)\asymp Q.
\]

Consequently

\[
\sum_{q\in\mathcal S(Q)}\frac q{\phi(q)}\phi^*(q)
\asymp
\boxed{\frac{Q^2}{(\log Q)^2}}.
\tag{1}
\]

## 2. Single-point test

Consider any proposed uniform quadratic large-sieve inequality for a coefficient class that contains a single-point sequence supported at an integer `n0` coprime to every modulus in the box:

\[
\sum_{q\in\mathcal S(Q)}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\le \mathcal C(Q,L)\sum_n|a_n|^2.
\tag{2}
\]

Choose `a_{n0}=1` and all other coefficients zero. Then `|chi(n0)|=1` for every primitive character in the family, so the left side of (2) is exactly the quantity in (1). Hence necessarily

\[
\boxed{
\mathcal C(Q,L)\gg \frac{Q^2}{(\log Q)^2}.
}
\tag{3}
\]

This remains true for any generic “rough-supported” coefficient class provided one can choose such a one-point `n0` in the allowed support (for example a prime/rough integer in the relevant dyadic interval).  Thus coefficient roughness cannot universally improve the quadratic constant below the total character-family size.

## 3. Consequence for Route026

The `Q^2/log^2 Q` constant hypothesized in Route026 is already true order in the strongest possible generic sense.  There is no generic quadratic refinement to `Q^2/log^3 Q`.

After the `1/phi(q)` normalization and Cauchy across the `2+3` convolution split, the best family-size scaling is therefore

\[
\frac{x}{(\log x)^2}
\]

for the unweighted semiprime discrepancy, and Route006's dyadic `log d` factor makes this

\[
\frac{x}{\log x}.
\]

So the last logarithm needed in the universal primorial-like regime cannot come from a stronger **uniform quadratic large-sieve constant**.

## 4. What can still beat the barrier

The single-point lower bound does not apply to an estimate specialized to the actual localized `tau_2/tau_3` coefficients, nor to a signed bilinear/quintilinear form before Cauchy.  Hence the viable possibilities are now narrower:

1. exploit cancellation special to the `tau_2/tau_3` convolution rather than a theorem for arbitrary rough coefficients;
2. keep the semiprime `log d` sign/derivative inside a multilinear estimate instead of taking absolute values before Cauchy;
3. use cross-`j` / cross-parity cancellation before producing the quadratic character norm;
4. combine the `x/log x` scale with Route012--014 support margins in regimes where that scale is already sufficient.

## 5. Classification

- total primitive-character family size `~Q^2/log^2 Q`: **elementary proved scaling**;
- any generic quadratic LS constant for a class containing admissible point masses is at least family size: **proved by the single-point test**;
- generic rough support can yield an extra logarithm beyond family size: **refuted**;
- special `tau_2/tau_3` coefficients can never yield extra cancellation: **not claimed**;
- pre-Cauchy signed multilinear estimates can never recover the missing log: **not claimed**;
- Goldbach conjecture: **open**.
