# Route313 — candidate H4 target-sieved Möbius BV repair

Status: **HIGH-CONFIDENCE POSITIVE CANDIDATE from G644; parent primary-source sanity passed. Awaiting independent G654/G655 before hostile promotion.** Whole H4 and Goldbach remain OPEN.

For a fixed adversarial polynomial-size target `1<=|c|<=x^K`, define

\[
f_c(n)=\mu(n)1_{(n,c)=1}.
\]

G644 attaches Granville--Shao Theorem 2.1 to prove a target-uniform root-minus-fixed-logarithms Bombieri--Vinogradov theorem with endpoint maxima:

\[
\boxed{
\sum_{\substack{q\le x^{1/2}(\log x)^{-B}\\(q,c)=1}}
\max_{(r,q)=1}\max_{z\le x}
\left|
\sum_{\substack{n\le z\\n\equiv r\ (q)\\(n,c)=1}}\mu(n)
\right|
\ll_{A,K}\frac{x}{(\log x)^A}.
}
\]

The proof keeps arbitrary-log uniformity without paying `tau(c)` or generic `N^{o(1)}`. The key exact convolution is

\[
\boxed{f_c=\mu*h_c},
\]

where `h_c` is supported on integers all of whose prime factors divide `c`; its reciprocal mass is fixed-polylogarithmic and its large-`d` tail is super-logarithmically small. Bare Möbius maximal BV supplies the cancellation in the convolution, while Granville--Shao supplies the uniform multiplicative-function transfer. Classical prime BV handles `f_c 1_P=-1_P+1_{p|c}`.

Parent-side inspection of the cached Granville--Shao primary text confirms that Section 2 explicitly introduces Theorem 2.1 to handle functions whose definition depends on the current `x`, with

\[
Q=x^{1/2}(\log x)^{-B}
\]

and hypotheses of exactly prime-supported BV plus Siegel--Walfisz type.

Applied to Route287's descended H4 state, with `x~Y/(de)` and progression modulus `E_0/d`, this would unconditionally delete every state satisfying

\[
\boxed{
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B},
}
\]

equivalently

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
}
\]

This repairs exactly the source gap isolated by G619. Because it is a new positive theorem attachment changing the H4 frontier, it remains candidate until an independent hostile/source replay closes the gate.
## Independent architecture comparison from G655

G655 does not duplicate the full Granville--Shao attachment, but it independently verifies the exact convolution `f_c=mu*h_c` and shows why the simpler finite-prime-removal / termwise bare-Mobius-BV strategy is insufficient: very large target primes are elementary and every fixed-polylog Euler truncation transfers to bare Mobius BV, but the collective `p~log x` Euler tail has only iterated-log absolute decay. Thus naive inclusion-exclusion cannot replace the full uniform multiplicative-function theorem. This is compatible with, and increases the value of independently auditing, G644 rather than providing a substitute proof.
