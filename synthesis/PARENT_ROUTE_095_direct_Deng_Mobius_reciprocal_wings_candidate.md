# Parent Route 095 — direct Deng Möbius-reciprocal wings for the symmetric coordinate

Date: 2026-08-30
Status: proved raw direct-reciprocal lemma after G184 coprimality repair; G178/G184 independently confirm that it adds no strict post-BV high-high shell. G185 is redundant audit only. No Goldbach closure.

## 1. Starting box
For a legal smooth d>1 Route086 box after Route088 gcd extraction,
\[
g=(a,c),\quad a=ga_0,\ c=gc_0,\quad N=gN_0,
\]
nonzero Poisson modes have phase
\[
e\!\left(N_0h\frac{\overline{c_0}}{a_0}\right),
\]
with lengths a0~A/g, c0~C/g, H_g~AC/(gN), and fixed-share prefactor ~gD/A. Route092 permits polylog additive-share losses.

## 2. Deng 1999 input
Deng proves uniformly for positive q,R with (R,q)=1 and q<=X/log^(3/4)X,
\[
\sum_{n\le X,(n,q)=1}\mu(n)e(R\bar n/q)
\ll X\tau(q)\{q^{-1/2}\log^{5/2}X+q^{1/5}X^{-1/5}\log^{13/5}X\}.
\]
Differences of prefixes and partial summation give the same N-power bounds for dyadic smooth intervals, provided q<=C/log^K N with fixed slack.

## 3. Nonprimitive numerator
For fixed g,h let
\[
r=(N_0h,a_0),\qquad a_0=rq.
\]
On squarefree Möbius support (r,q)=1 and the phase reduces exactly to primitive modulus q. The stronger condition (c0,a0)=1 is imposed by inclusion-exclusion over e|r. After c0=en the Deng length is X~C/(ge) and q~A/(gr); the worst e=r length condition reduces to A<=C/log^(3/4)N. The divisor sums over e,r cost only N^{o(1)}.

## 4. Restored exponent bound
Assume A is the smaller Möbius divisor length (A<C with fixed power/polylog slack). Restoring the a0-family, h-family, Poisson prefactor and summing g gives
\[
E_{D,1}\ll C A^{1/2}N^{o(1)},
\qquad
E_{D,2}\ll A^{6/5}C^{4/5}N^{o(1)}.
\]
Writing A=N^alpha, C=N^gamma, Deng certifies a power saving whenever
\[
\boxed{\gamma+\alpha/2<1,\qquad 6\alpha/5+4\gamma/5<1,\qquad \alpha<\gamma,}
\]
with the symmetric reflected wedge when gamma<alpha.

On the root line alpha+gamma=1, every fixed alpha<1/2 satisfies both inequalities, and every fixed alpha>1/2 is covered by symmetry. The center alpha=gamma=1/2 is supplied by certified Route088/BC. Thus the candidate union covers the entire fixed-power root line.

The Deng wedges also enter strict high-high. Their maximum alpha+gamma approaches 9/8 near (1/4,7/8) and its reflection. They do not fill the central post-root gap: BC and Deng stop overlapping after a small positive high-high displacement.

## 5. Obligations before promotion
G178/G179 must independently verify: exact prefix theorem/range; phase reduction when (N0 h,a0)>1; inclusion-exclusion with mu(en); smooth interval partial summation; short-H/g layers; h-dependent divisor aggregation; target uniformity; Route093 shell-zero bookkeeping; and the exact exponent restoration. In particular no prime-modulus-only Korolev theorem may be substituted for Deng's arbitrary-modulus theorem.

Goldbach remains open.

## G178 integration note
G178 independently rederived the normalized Deng region and found that any raw Deng enlargement beyond BC necessarily has min(alpha,gamma)<1/2. Therefore the Deng wing lies on the already-covered low-divisor/BV side and does not enlarge the strict post-BV high-high residual alpha,gamma>1/2. The root-line statement is mathematically compatible with Deng+BC, but strategically redundant because every off-center root point already has one divisor below sqrt(N). Route095 should not be advertised as a new frontier expansion.


## G184 mandatory repair
G184 found that the naive finite e|r inclusion-exclusion leaves an extra (n,e)=1 condition and is not by itself a legal direct application of Deng. The repaired argument uses the exact r-smooth convolution
\[
\mu(n)1_{(n,r)=1}=\sum_{d|n,\,\operatorname{rad}(d)|r}\mu(n/d),
\]
splits d at X/(q log^B N), applies Deng on the good range and Rankin/trivial bounds on the tail. The extra restored exponent is
\[
E_{tail}(\eta)=2\alpha+\eta(\gamma-\alpha)
\]
(or reflected), which remains <1 throughout compact subsets of the open Deng wedge after choosing fixed sufficiently small eta. Hence the open polygon survives exactly, but still forces min(alpha,gamma)<1/2 and is strategically on the already-certified low-divisor side.
