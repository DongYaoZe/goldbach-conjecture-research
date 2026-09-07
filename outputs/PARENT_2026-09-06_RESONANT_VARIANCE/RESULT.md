# U14 — Resonant layer as a small-modulus fibre variance

日期：2026-09-06。状态：**proved structural reduction and scale audit; closure remains open**。

## 1. Exact fibre decomposition

Fix \(r\asymp R\), \(\pi\asymp G\) with \(\pi\equiv s\pmod r\), and a residual index \(h\). Write

\[
 n=a+ru,\qquad (a,r)=1,
\]

and absorb the \(r\)-phase and the unit masks into

\[
 b_a(u)=\Lambda(a+ru)\,e_r(B_{r,s,h}\bar a).
\]

For a pair with \(n_1-n_2=k\pi\), the resonant condition \(r\mid k\) is equivalent to \(u_1\equiv u_2\pmod\pi\) inside one fixed fibre \(a\). Hence the resonant off-diagonal part of the nonprincipal character energy is exactly

\[
 \mathcal R_{r,s,h}(\pi)
 = (\pi-1)\sum_{(a,r)=1}
 \sum_{\substack{u\ne v\\u\equiv v\ (\pi)}}
 b_a(u)\overline{b_a(v)}.
 \tag{U14.1}
\]

The full centered energy also contains the diagonal, the \(r\nmid k\) fibres, and the single rank-one principal subtraction

\[
 -\left|\sum_{(a,r)=1}\sum_u b_a(u)\right|^2.
 \tag{U14.2}
\]

Thus principal subtraction is global in the \(a\)-fibres. It does not algebraically delete (U14.1) fibre by fibre. Any proof using it must establish cancellation between (U14.1), the cross-fibre terms, and (U14.2), rather than merely count resonant shifts.

## 2. Exact crude scale

Put \(L=P/r\). For one \(\pi\), the number of ordered pairs \(u,v\in[1,L]\) with \(u\ne v\) and \(u\equiv v\pmod\pi\) is \(O(L^2/\pi)\). Using \(|b_a(u)|\le \Lambda(a+ru)\) and the dyadic von Mangoldt mass bound gives

\[
 |\mathcal R_{r,s,h}(\pi)|
 \ll (\pi-1)\,r\,\frac{L^2}{\pi}\,N^{o(1)}
 \ll \frac{P^2}{r}\,N^{o(1)}.
\]

There are \(O(G/r)\) primes \(\pi\equiv s\pmod r\), so after summing \(\pi\)

\[
 B_{r,s,h}^{\rm res}
 :=\sum_{\pi\equiv s(r)}|\mathcal R_{r,s,h}(\pi)|
 \ll \frac{P^2G}{r^2}N^{o(1)}.
 \tag{U14.3}
\]

The physical atom envelope is

\[
 A_{r,s}^{2}:=\sum_{\pi\equiv s(r)}\sum_h|a_{r\pi,h}|^2
 \ll H\frac Gr N^{o(1)}.
 \tag{U14.4}
\]

Inserting (U14.3) into the exact \(H^{-1}\)-normalized Cauchy step gives, for one \((r,s)\),

\[
 |T_{r,s}^{\rm res}|
 \ll H^{-1}(A_r^2\cdot H B_{r,s}^{\rm res})^{1/2}
 \ll \frac{PG}{r^{3/2}}N^{o(1)}.
 \tag{U14.5}
\]

Summing \(s\pmod r\) and \(r\asymp R\) yields

\[
 \sum_{r\asymp R}\sum_{s\ (r)}|T_{r,s}^{\rm res}|
 \ll PG\sqrt R\,N^{o(1)}
 =PGH\,N^{o(1)}
 =N^{1+o(1)}.
 \tag{U14.6}
\]

Therefore the resonant layer is exactly neutral at the \(N\)-line under absolute values. A power saving requires cancellation from the centered covariance; shift counting alone cannot provide it.

## 3. Precise successor theorem

A sufficient new input is a fixed-target, fibrewise principal-subtracted estimate for the signed quantity

\[
 (\pi-1)\sum_{(a,r)=1}
 \sum_{\substack{u\ne v\\u\equiv v(\pi)}}
 b_a(u)\overline{b_a(v)}
 \quad\text{together with the cross-fibre terms and (U14.2)},
\]

uniformly after summation over \(\pi\equiv s\pmod r\), \(h\), \(s\), and \(r\), with total bound \(\ll NH^{-\delta}\) for some fixed \(\delta>0\). This is a parity-sensitive shifted-prime covariance statement. Ordinary Weil bounds, multiplicative large sieve, and BDH after Cauchy do not imply it: they discard the signed relation between (U14.1) and (U14.2) and return the neutral \(N\)-scale recorded in U12/U13.

No theorem proving this successor is currently available in the declared inputs. Binary Goldbach remains open.
