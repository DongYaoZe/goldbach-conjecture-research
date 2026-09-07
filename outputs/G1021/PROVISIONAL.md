# G1021 STRICT-BLIND PROVISIONAL

Date: 2026-09-02
Target: one fixed adversarial sufficiently large even N; no target averaging.

## Provisional verdict

The requested point

\[
a_0=1.75105467531
\]

is provisionally **LEGAL** from the whitelisted Route426/G851--G856/G894--G896/G959/G960 chain plus a new third-exposed-prime lower-Buchstab correction derived directly from Lichtman's primary three-largest-prime anatomy.

No G962, Route427, Route433, or derivative of those objects was read before this file was written.

## New disjoint rational box

Use physical exponents

\[
\ell=x^s,\qquad p=x^v,\qquad w=x^r
\]

on

\[
\mathcal B_3=[112/1000,113/1000]\times[110/1000,111/1000]\times[83/1000,84/1000].
\]

Hence throughout the box

\[
0<r<v<s<25/128,
\qquad v+r\le195/1000<25/128.
\]

This box is disjoint from G960's retained two-prime core because there the second-prime coordinate obeys

\[
v\le25/128-s\le 25/128-112/1000<0.084,
\]

whereas here \(v\ge0.110\).

## Source anatomy

With spectral exponent \(\theta=7/32\), residue exponent \(\alpha=1\), and

\[
\mu=25/128,
\]

Lichtman's primary Proposition `prop:piecewiseeta` gives, for ordered largest prime exponents \(t_1=s,t_2=v,t_3=r\), the case-(iii) branch

\[
\psi(\vartheta(v+r),2s+v+r).
\]

Since \(v+r<\mu\),

\[
\vartheta(v+r)=\frac{1+v+r}{2}.
\]

Fix \(\varepsilon=10^{-10}\) and use the same conservative source shrink as G960,

\[
\Theta_3=\frac{1+v+r}{2}-20\varepsilon.
\]

At the worst box corner,

\[
\Theta_3-(2s+v+r)>0.17549,
\]

so case (iii), equivalently \(p_2p_3\) in the critical interval and \(p_1^2\le D/(p_2p_3)\), holds with a fixed power margin. Also \(\Theta_3<5/8\), \(s<\mu\), and the residual lower-sieve level \(\Theta_3-s-v-r\) exceeds \(0.28849\).

## Exact sign and new scalar action

The physical nested Buchstab signs are

\[
-,+,-.
\]

The third layer is therefore lower-bounded before being globally subtracted. The old level on this disjoint second-prime region is

\[
\Theta_0=\vartheta(s)-20\varepsilon=\frac{1+s}{2}-20\varepsilon.
\]

Let \(\phi(u)=f(u)/(2e^\gamma)=\log(u-1)/u\) for \(2\le u\le4\). Define

\[
u_0=\frac{\Theta_0-s-v-r}{r},
\qquad
u_3=\frac{\Theta_3-s-v-r}{r}.
\]

On the entire box,

\[
2.95833<\nu_0<3.02410,
\qquad
3.44642<\nu_3<3.51205,
\]

and \(\phi\) is increasing there. Thus the new third-layer coefficient saving is bounded below by

\[
E_3\ge
4\,W_\varepsilon(s_-)\,
\frac{|\mathcal B_3|}{s_+v_+r_+^2}
\left(\phi(\nu_{3,\min})-\phi(\nu_{0,\max})\right),
\]

where

\[
W_\varepsilon(s)=\log\frac{1+s-40\varepsilon}{1-s+40\varepsilon}.
\]

Direct high-precision diagnostic evaluation gives

\[
E_3>2.68531\times10^{-7}.
\]

The measure \(ds\,dv\,dr/(s v r^2)\) and the lower-sieve \(f\)-term are exactly the three-exposed-prime Buchstab term appearing in Lichtman's primary sieve formulas.

## Target scalar gate

At

\[
a_0=1.75105467531,
\]

whitelisted frozen G896 gives

\[
K_{417}(a_0)-1.9728<1.027827363775\times10^{-5}.
\]

Whitelisted G960's source-shrunk two-Buchstab core gives

\[
E_2>1.0247342540627\times10^{-5}.
\]

Thus before the new third layer the remaining deficit is less than

\[
3.09311\times10^{-8}.
\]

The provisional third-layer box exceeds this by a factor greater than eight, so

\[
K_{\rm new}(a_0)<1.9728
\]

with a fixed positive coefficient reserve, subject to the final outward-arithmetic and interface audit.

## Freeze / one-count note

For a short running-\(r\) packet \(Y<r\le Y(1+\eta_B)\), freeze the lower-sieve cutoff at the lower endpoint using

\[
S(A_{\ell p r},r)=S(A_{\ell p r},Y)-\sum_{Y\le q<r}S(A_{\ell p r q},q).
\]

The error has the adverse sign and is retained. Summed over the fixed box it is

\[
O(\eta_B x+\eta_B x^{s+v+2r+o(1)}),
\]

and here \(s+v+2r\le0.392<1\), hence arbitrary-log small. After freezing, all residual sieve primes are below \(Y<r<v<s\), so \((\ell,p,r)\) are uniquely the three largest modulus primes and physical/source one-count is preserved.

This is provisional only. It is intentionally frozen before any forbidden duplicate/comparison read.

Binary Goldbach remains OPEN.
