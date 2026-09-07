# G1045 PROVISIONAL — strict-blind M2 ultra-high-omega deletion

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g1045-260901`
Logical session: `s_fcbf4c058ac704acd2949425`

## Blind verdict

Before reading G997, Route429/433, or any broad synthesis, the high-divisor-omega tail can be deleted to any **prescribed** logarithmic order after the full G868 restoration, with the necessary quantifier made explicit.

Let

\[
L=\log N,\qquad P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad P^2=QH,
\qquad \frac47<\beta<\frac7{12}.
\]

For the G867/G868 large coherent divisor shell, write `r=de`, where `d` is the coherent divisor modulus and `e=r/d`.  For a fixed `a>1`, set

\[
K=a\log\log N,
\qquad I(a)=a\log a-a+1.
\]

Then, uniformly in the lift scale `R\asymp Q/s`,

\[
\sum_{r\asymp R}\ \sum_{\substack{d\mid r\\ \omega(d)\ge K}}
\frac{\sqrt d}{\phi(r/d)}
\ll_a R^{3/2}L^{-I(a)}.
\tag{P1}
\]

Consequently the clean large-shell physical packet satisfies

\[
\mathcal B_{\omega\ge K}^{\rm clean}
\ll_a \frac{Q^2}{\log P}L^{-I(a)}.
\tag{P2}
\]

Restoring the macroscopic Route125 factor `\asymp L` costs no power because `L/\log P\asymp1`; restoring the remaining frozen tensor/Mellin/end-point/cell budget `L^{C_0}` gives

\[
\boxed{
\mathcal B_{\omega\ge a\log\log N}
\ll_a Q^2 L^{-I(a)+C_0}.
}
\tag{P3}
\]

Here `C_0` is a fixed restoration exponent certified only qualitatively by G868's `L^{O(1)}` interface.

Therefore, for every desired `A>0`, choose a fixed `a=a(A,C_0)>1` satisfying

\[
I(a)>A+C_0+2.
\tag{P4}
\]

Then

\[
\boxed{
\mathcal B_{\omega(d)\ge a\log\log N}
\ll_A Q^2L^{-A}.
}
\tag{P5}
\]

This is the correct “arbitrary-log negligible” statement.  A single finite fixed `a` gives only the fixed logarithmic exponent `I(a)-C_0`; it does **not** imply `O_A(L^{-A})` simultaneously for every `A`.

## Elementary moment proof

For fixed `z>1`,

\[
z^{\omega(n)}
=\sum_{k\mid \operatorname{rad}(n)}(z-1)^{\omega(k)}.
\]

Hence

\[
\sum_{n\le X}z^{\omega(n)}
\le X\prod_{p\le X}\left(1+\frac{z-1}{p}\right)
\ll_z X(\log X)^{z-1}.
\tag{P6}
\]

The last step uses the explicit reciprocal-prime upper bound in Rosser--Schoenfeld, *Illinois J. Math.* 6 (1962), Theorem 5 / Corollary (3.20):
`sum_{p<=x} 1/p < log log x + B + 1/log^2 x` for `x>1`.
The primary Project Euclid journal record was checked; no withdrawal/correction notice was present.  The theorem text was checked from a scan of the published paper.

Markov gives, for `K=a log log N` and `X<=N`,

\[
\#\{n\le X:\omega(n)\ge K\}
\ll_z X L^{z-1-a\log z}.
\tag{P7}
\]

Optimizing at `z=a` gives the rate `I(a)=a log a-a+1`.

For `r=de` and `R\asymp Q/s`, discard coprimality/squarefree restrictions only for an upper bound.  Then

\[
\begin{aligned}
&\sum_{r\asymp R}\sum_{d\mid r,\ \omega(d)\ge K}
\frac{\sqrt d}{\phi(r/d)}\\
&\qquad\le
\sum_{e\le 2R}\frac1{\phi(e)}
\sum_{d\le 2R/e,\ \omega(d)\ge K}\sqrt d\\
&\qquad\ll_a
L^{-I(a)}R^{3/2}
\sum_{e\ge1}\frac1{e^{3/2}\phi(e)}
\ll_a R^{3/2}L^{-I(a)},
\end{aligned}
\]

which is (P1).  The lift series is the same absolutely convergent series isolated in G868.

## Central survivor after the deletion

G867/G868 already delete `d<=8HP` by a fixed power.  After additionally deleting the ultra-high-omega tail at any prescribed logarithmic order, the only critical pre-Poisson coherent packet is

\[
\boxed{
 d>8HP,\qquad \omega(d)<a\log\log N,
}
\tag{P8}
\]

inside the unrestricted squarefree conductor family.

Via the exact G826 bridge, this coherent divisor is the true post-Poisson incidence modulus

\[
\boxed{d=D=xy,}
\tag{P9}
\]

not the active divisor `x`.  Therefore the central post-Poisson survivor is the corrected hard collar restricted by

\[
\boxed{
D>8HP,\quad \omega(D)<a\log\log N,\quad
\Gamma x>J L^{-B},\quad
 tcwy=\frac q{\Gamma x}\ll HL^B,
\quad D=xy,\ x>1.
}
\tag{P10}
\]

Because the physical incidence modulus is squarefree,

\[
\tau(D)=2^{\omega(D)}<L^{a\log 2},
\tag{P11}
\]

so each surviving coherent shell fans into only a fixed-polylogarithmic number of active faces.  This is a genuine complexity reduction, but it is not a negative logarithm: paying `L^{a log 2}` by positivity would worsen the remaining log ledger.  The central obstruction is therefore a **large, moderate-omega composite hard collar**, still requiring new cancellation/sparsity before positivity.

## Blind classification

- small coherent divisors `d<=8HP`: arbitrary-log negligible by the frozen G867/G868 fixed-power gap;
- ultra-high omega `omega(d)>=a loglog N`: `Q^2 L^{-A}` for every prescribed `A`, after choosing `a=a(A)` large enough;
- one fixed finite `a` gives only a fixed log exponent, not all `A`;
- central survivor: large `D=d`, moderate omega, corrected hard collar, polylogarithmic active-divisor fanout;
- no new Goldbach proof; M2 remains open.
