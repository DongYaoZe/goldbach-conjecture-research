# Parent Route 076 — isolated semiprime shells have genuine negative mains; the missing theorem must cancel mains across sectors

Date: 2026-08-29

Status: **promoted from independent G137/G138 audits. The minimal `n+pq=N` survivor is not an error term that can uniformly be made small; shell-only closure is structurally false. No Goldbach closure.**

## 1. Minimal fixed-target semiprime observable

At the endpoint cutoff
\[
\alpha=N^{1/3},
\]
consider a primitive main-scale semiprime complement
\[
m=pq,
\qquad p\asymp N^u,
\qquad q\asymp N^{1-u},
\qquad 0<u<1/3,
\]
with reflected prime `n=N-pq`.

The exact bulk Route006 coefficient is
\[
\boxed{
C_N(pq)=\mathfrak S(N)-\log p+o(1)
=-(u+o(1))\log N<0.
}
\tag{1.1}
\]
Hence every fixed power shell in `p` is eventually one-signed negative. There is no Mobius sign left inside this minimal `P2` sector to exploit.

The exact theorem-facing dyadic count is
\[
A_N(P;W)=
\sum_{\substack{p\sim P\\p\in\mathbb P}}
\sum_{\substack{n<N\\n\equiv N\pmod p}}
\Lambda(n)
\mathbf 1_{\mathbb P}\!\left(\frac{N-n}{p}\right)
W\!\left(\frac{N-n}{N}\right).
\tag{1.2}
\]
G137 shows that the first missing interface is the quotient-prime selector in (1.2), not the AP level: for `p<=N^(1/3)`, classical BV already handles the first prime progression, and ABL handles uniform Titchmarsh divisor moments, but neither retains `p` while simultaneously requiring `(N-n)/p` prime.

## 2. The `1/10` and `1/6` scales do not remove the quotient-prime problem

The Wu/Runbo main-scale semiprime certificate weights are exactly
\[
0,1,2,3,4
\]
on the consecutive smaller-prime exponent ranges
\[
(0,1/11.49),
\quad[1/11.49,1/6.18),
\quad[1/6.18,g),
\quad[g,1/3),
\quad[1/3,1/2],
\]
where
\[
g=\frac12-\frac3{11.49}.
\]
Thus:

- `u<1/11.49`: the Chen certificate is literally blind;
- `u~1/10`: the coincidence with Maynard's `x^(1/10)` modulus-factor scale does not supply a quotient-prime theorem;
- `u=1/6`: the clean `p~N^(1/6),q~N^(5/6)` survivor remains, with Wu/Runbo weight 2.

More AP distribution cannot by itself address the first missing selector.

## 3. Exact local factor does not average away in `p`

For fixed `p\nmid N`, the two linear forms in the variable `q` are
\[
q,
\qquad N-pq.
\]
G138 computes their exact local singular factor as
\[
\boxed{
\mathfrak S_p(N)
=\mathfrak S(N)\frac{p-1}{p-2}.
}
\tag{3.1}
\]
The correction is positive and tends to one as `p` grows. Thus averaging over the selected small prime does not wash out the Goldbach singular factor.

Conditionally on the corresponding uniform prime-pair asymptotic, one fixed multiplicative `p`-shell would have a derivative-dominated main of shape
\[
T_P(N)
\sim -c_{u,W}\mathfrak S(N)\frac N{\log N},
\qquad c_{u,W}>0.
\tag{3.2}
\]
This conditional formula is calibration only. The decisive obstruction below is unconditional.

## 4. Unconditional target-average obstruction

G138 proves a theorem-design obstruction for a fixed box around
\[
p\asymp N^{1/6},
\qquad q\asymp N^{5/6}.
\]
For every sufficiently large scale `X`, there exists an even target `N\asymp X` for which the isolated signed box satisfies
\[
\boxed{
T_{\rm box}(N)\le -c\frac N{\log N}
}
\tag{4.1}
\]
for an absolute `c>0`.

More strongly, restrict the target average to even `N` divisible by
\[
W_X=\prod_{\ell\le\log\log X}\ell.
\]
Using only PNT and classical Siegel--Walfisz for this polylogarithmic modulus, G138 obtains some such target with
\[
\boxed{
T_{\rm box}(N)
\le
-c\frac{W_X}{\varphi(W_X)}
\frac N{\log N}.
}
\tag{4.2}
\]
Since `W_X/phi(W_X)` is unbounded, the isolated box cannot satisfy a uniform estimate
\[
T_{\rm box}(N)=o(N/\log N),
\]
and cannot even satisfy a uniform fixed-constant lower bound
\[
T_{\rm box}(N)\ge-CN/\log N
\]
for all even `N`.

The targets supplied by this averaging argument are **not** asserted to be Goldbach counterexamples. Therefore (4.1)--(4.2) do not contradict Route010. They prove something different and strategically decisive: any proposed missing theorem that attempts to make this negative shell small in isolation is false.

## 5. Perfect distribution of the shell would not solve Goldbach

A stronger dispersion/circle theorem for (1.2) could in principle evaluate the prime-quotient shell with an explicit singular main and small error. But the main itself has the wrong sign through (1.1). Thus such a theorem would reveal the negative contribution more accurately; it would not produce the needed lower bound.

This sharpens the meaning of the Route070/G132 obstruction:

> the missing input is not merely a stronger error estimate for a semiprime or prime-product shell. It must prove **cross-sector main-term cancellation** before the relevant signs are destroyed by absolute values or Cauchy.

## 6. Correct new theorem shape

A viable coarse packet must include the negative semiprime sector together with positive Route006 sectors having derivative-scale coefficients. Schematically write
\[
\mathcal T_{\mathcal C}(N)
=
T_{\rm semi}(N)
+T_{+}(N)
+T_{\rm other}(N),
\]
where `T_+` contains, at minimum, appropriate derivative-positive smooth-core crossing states rather than only the `+S(N)` rough `P2` parent.

The useful theorem shape is
\[
\boxed{
\mathcal T_{\mathcal C}(N)
=M_{\mathcal C}(N)+o(N/\log N),
}
\tag{6.1}
\]
with the following requirements:

1. `M_C(N)` is explicitly computed **before** the first large Cauchy/positivity step;
2. the main terms from negative and positive states are shown to cancel to the required `N/log N` budget;
3. the residual error has the needed little-o or fixed positive margin;
4. the grouping is compatible with the whole Route064 centering and does not introduce a factor-restricted mean.

Equivalently, one may prove a direct one-sided bound for the whole coarse signed packet, but not by proving each negative shell separately small.

## 7. Relation to Routes072 and 075

Route072 proves that whole physical cutoff changes already exhibit enormous cross-sector cancellation: the complete physical annulus is arbitrary-log small even though selected factor sectors can be order `N`.

Route075 proves that current nonnegative sieve inequalities lack the signed rows needed to couple the blind semiprime and parity coordinates to positive states.

G138 now shows why such coupling is not merely desirable for efficiency: for the minimal semiprime shell, a uniform shell-only smallness theorem is mathematically false. The cross-sector architecture is therefore forced by the arithmetic, not just by limitations of present proof technology.

Goldbach remains open.
