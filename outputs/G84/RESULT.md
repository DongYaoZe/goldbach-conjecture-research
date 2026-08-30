# G84 RESULT — transpose pairing is exact, but fixed-width odd packets remain critical

**Status:** `proved_lemma` + `refuted` (the proposed reciprocal-pairing architecture does not by itself yield a global `o(N/log^2 N)` theorem). Goldbach remains open.

## Executive verdict

There is a clean global way to preserve the G70/G74 reciprocal cancellation before Cauchy: partition the mutual-high physical region symmetrically in `(log k,log d)` and pair each box with its transpose. The product cutoff and both root endpoints are symmetric, and only `O_L((loglog N)^2)` transpose packets occur.

This gives the exact parity split

\[
C_{\leftrightarrow}(k,d)
=-\mu(d)\log d-\mu(k)\log k.
\]

On squarefree support:

- if `Omega(kd)` is odd,
  \[
  C_{\leftrightarrow}(k,d)=\mu(d)\log(k/d),
  \]
  so the derivative-sized `Theta(log N)` coefficient falls to `O(1)` in one same-dyadic packet and to `O_L(loglog N)` over the full mutual root band;
- if `Omega(kd)` is even,
  \[
  C_{\leftrightarrow}(k,d)=-\mu(d)\log(kd),
  \]
  and `log(kd)=log N+O_L(loglog N)`: no derivative saving occurs.

However, the odd-parity gain reaches only the **critical** `N/log^2 N` scale at fixed multiplicative width. I give a new PNT averaging construction in which a sign-separated same-dyadic canonical `Omega=3` reciprocal subpacket is `\le -cN/log^2N` for infinitely many even `N`. Swapping the factor windows gives a positive main-scale subpacket. Thus reciprocal pairing alone cannot justify an absolute-value or one-sided little-o deletion of the fixed-width odd sector. A further signed cancellation across the diagonal would be genuinely new.

The second exact survivor is the unpaired boundary `k<=alpha`. In the canonical `Omega=3` cell its low-complement physical coefficient is `-log p3`; the G80 PNT construction is correct and independently rechecked here, so this isolated physical remainder is also not uniformly little-o. G81's contrary wording is stale for the **uniform physical** statement, although G81 is right that this does not prove a lower bound for every prescribed target or for the centered low-`k` discrepancy.

There is one positive deletion: the canonical odd reciprocal strip

\[
|\log(k/d)|\le 1/\log\log N
\]

is `o(N/log^2N)` by the same two-linear-form upper-sieve mechanism audited in G57. This identifies the threshold sharply: a shrinking diagonal strip is harmless; a fixed-width sign half is not.

## 1. Exact mutual-high decomposition

Let

\[
\alpha=\frac{\sqrt N}{(\log N)^L},\qquad
K=\frac{N-1}{\alpha}.
\]

On the squarefree physical support, write `N-n=kd`. The Route006 physical high-divisor sum is

\[
P=-\sum_{k<K}\sum_{\substack{d>\alpha\\kd<N}}
\mu(d)\mu^2(kd)(\log d)\Lambda(N-kd).
\tag{1.1}
\]

Split it as

\[
P=P_{\rm mut}+P_{\rm low},
\]

where

\[
R:=\{(k,d):\alpha<k<K,\ \alpha<d<K,\ kd<N\}
\]

is the mutual-high region and `P_low` has `k<=alpha`, `d>alpha`.

The involution `(k,d)<->(d,k)` preserves `R`, the exact hyperbola `kd<N`, and the reflected prime weight. Hence

\[
\boxed{
P_{\rm mut}
=-\frac12\sum_{(k,d)\in R}
\mu^2(kd)
\{\mu(d)\log d+\mu(k)\log k\}
\Lambda(N-kd).
}
\tag{1.2}
\]

There is no nonzero diagonal fixed point because `mu^2(k^2)=0` for `k>1`.

By contrast,

\[
\boxed{
P_{\rm low}
=-\sum_{k\le\alpha}\sum_{\substack{d>\alpha\\kd<N}}
\mu(d)\mu^2(kd)(\log d)\Lambda(N-kd)
}
\tag{1.3}
\]

has no reciprocal partner: its transpose would use the small `k` as a forbidden high divisor. This is the exact boundary defect, not a dyadic artifact.

## 2. Symmetric two-dimensional packetization

Clip the ordinary Route010 power-of-two grid to `(alpha,K)`, obtaining root intervals `I_1,...,I_J`. Since

\[
\frac K\alpha=(1+o(1))(\log N)^{2L},
\]

we have

\[
\boxed{J=\frac{2L}{\log2}\log\log N+O_L(1).}
\tag{2.1}
\]

For `i<=j`, form

\[
\Pi_{ij}=R\cap\big((I_i\times I_j)\cup(I_j\times I_i)\big).
\]

Then:

- every reciprocal pair occurs in exactly one packet;
- the number of packets is
  \[
  J(J+1)/2=O_L((\log\log N)^2);
  \]
- only `O(J)` packets touch the clipped root endpoints;
- only `O(J)` packets are cut by the product hyperbola `kd=N`;
- none of these boundary cuts breaks the transpose identity, because the exact product condition is symmetric.

Thus the desired global pairing is algebraically legitimate. The obstruction is not packet bookkeeping.

## 3. Odd/even parity after pairing

On nonzero support, `k,d` are squarefree and coprime.

If `Omega(kd)` is odd, `mu(k)=-mu(d)` and an unordered reciprocal pair contributes

\[
\boxed{C_{\rm odd}(k,d)=\mu(d)\log(k/d).}
\tag{3.1}
\]

For `(k,d)` in a transpose packet `(i,j)`,

\[
|C_{\rm odd}(k,d)|
\le (|i-j|+1)\log2,
\tag{3.2}
\]

and globally

\[
|C_{\rm odd}(k,d)|
\le \log(K/\alpha)
=2L\log\log N+O_L(1).
\tag{3.3}
\]

If `Omega(kd)` is even, `mu(k)=mu(d)` and

\[
\boxed{C_{\rm even}(k,d)=-\mu(d)\log(kd).}
\tag{3.4}
\]

But `alpha^2<kd<N`, so

\[
\boxed{\log(kd)=\log N+O_L(\log\log N).}
\tag{3.5}
\]

Hence even parity is the first exact survivor of the transpose operation. There is no deterministic theorem allowing one to declare the even part sparse or half-sized. G57's canonical `Omega=4` deletion is a real special case, not a deletion of all even packets.

## 4. Root-block centering is compatible only in aggregate

The centered mean has no divisor condition and therefore no pointwise `(k,d)` transpose.

The correct order is nevertheless available in the root band. Direct inspection of the Huang--Li primary TeX confirms the initial-sum lemma used by G57 assumes

\[
\log N\ll\log R.
\]

For every root block `H>alpha/2`,

\[
H=N^{1/2}(\log N)^{O(1)},
\]

so the whole unfiltered mean of that `k` block is `O_A(N/log^A N)` for every fixed `A`. Therefore one may remove the **entire root-block mean first**, then transpose-pair the physical part.

What is not justified is a separate mean for odd parity, even parity, `k<d`, `k>d`, a Wu `P1/P2` cell, or any other factor-sensitive packet.

The low band is different. In particular the `k=1` centered discrepancy is exactly zero, because its progression is the full interval and `phi(1)=1`. Consequently a large low-`k` physical subpiece is not automatically a large centered Route010 subpiece.

## 5. New sharp no-go: a same-dyadic odd sign half is genuinely main-scale

The statement

> same-dyadic reciprocal pairing removes one logarithm, therefore the canonical odd packet is `o(N/log^2N)`

is false as an absolute or one-sided claim.

Take

\[
X=9\cdot4^r,\qquad H=2^r,
\]

so `sqrt X=3H`.

Choose primes

\[
X^{0.240}\le p_1\le X^{0.245},
\]

and then a prime `p2` with

\[
A=p_1p_2\in[0.45\sqrt X,0.46\sqrt X].
\]

Choose also

\[
p_3\in[0.40\sqrt X,0.41\sqrt X],
\qquad
q\in[X,1.01X],
\]

and put

\[
N=Ap_3+q.
\]

For large `r`:

- `p1<p2<p3` and the point lies in the canonical residual-prime `Omega=3` geometry;
- `p1>N^g` with `g=1/2-3/11.49=0.238903...`;
- `A,p3>alpha(N)`;
- crucially,
  \[
  A\in[1.35H,1.38H],\qquad p_3\in[1.20H,1.23H],
  \]
  so both Route006 reciprocal orientations are in the **same** global dyadic `k` block `[H,2H)`;
- `N\in[1.18X,1.1986X]` is even;
- `q=N-Ap3` is a proper prime and `(A,N)=1`.

Since `mu(A)=+1`, `mu(p3)=-1`, the reciprocal pair contributes

\[
\log(p_3/A)\Lambda(q)
\le -c_0\log X,
\qquad
c_0=\log(0.45/0.41)=0.0930904\ldots.
\tag{5.1}
\]

Every selected tuple has the same negative sign.

By PNT/Mertens,

\[
\#\{(p_1,p_2)\}
\ge(c_A+o(1))\frac{\sqrt X}{\log X},
\]

with, conservatively,

\[
c_A=\frac{0.01}{0.261}\log\frac{0.245}{0.240}
=0.0007900\ldots,
\]

while

\[
\#\{p_3\}
\ge\left(\frac{0.01}{0.51}+o(1)\right)\frac{\sqrt X}{\log X}
\]

and

\[
\sum_{X\le q\le1.01X}\log q\ge(0.009+o(1))X.
\]

Summing (5.1) over all quadruples therefore gives negative mass

\[
\le -c\frac{X^2}{\log^2X}
\]

across the even targets in `[1.18X,1.1986X]`. There are only `(0.0093+o(1))X` such even targets. Hence for infinitely many even `N`,

\[
\boxed{
P_{\rm mut,odd}^{\rm selected}(N)
\le -c'\frac{N}{\log^2N}
}
\tag{5.2}
\]

for an absolute `c'>0`.

The task-local conservative arithmetic gives room exceeding `10^{-6}` in `N/log^2N` units before any additional safety shrinkage.

Swapping the intervals for `A` and `p3` yields the same main-scale construction with positive coefficient. Therefore both sides of the diagonal carry main-scale sign-definite subpackets. A global signed cancellation between them is possible in principle, but it would be a **new cross-diagonal correlation theorem**; it is not supplied by the reciprocal identity itself, Cauchy, family-size reduction, or a positive upper sieve.

This is stronger than merely saying Route026 reaches the endpoint: the endpoint is populated by real arithmetic configurations.

## 6. The low-complement boundary survives exactly

For a canonical squarefree triple

\[
m=p_1p_2p_3,\qquad A=p_1p_2,
\]

with `p1,p2<alpha<A,p3`, the reciprocal mutual-high terms give

\[
-\log A+\log p_3
=\log(p_3/A).
\tag{6.1}
\]

The remaining high divisors have complementary moduli `1,p1,p2`; their exact sum is

\[
\log m-\log(p_2p_3)-\log(p_1p_3)
= -\log p_3.
\tag{6.2}
\]

Thus

\[
\log(p_3/A)-\log p_3=-\log A,
\]

recovering the full fixed-`m` coefficient. Reciprocal pairing transports the derivative; it does not erase it.

The G80 PNT averaging construction for (6.2) is correct. Rechecking its constants gives

- target interval `[1.189X,1.209226X]`;
- weighted quadruple coefficient `1.6\times10^{-7}`;
- `0.010113X+o(X)` even targets;
- average lower coefficient `1.5821\times10^{-5}` in `X` units, conservatively `1.3083\times10^{-5}` after converting to `N` units.

Hence the isolated canonical low physical remainder satisfies

\[
\boxed{
P_{\rm low}^{(\Omega=3)}(N)
\le -c\frac{N}{\log^2N}
}
\tag{6.3}
\]

for infinitely many even `N` and some fixed `c>0`.

Therefore a uniform all-even-`N` statement

\[
P_{\rm low}^{(\Omega=3)}(N)=o(N/\log^2N)
\]

is **refuted**.

This resolves the G80/G81 discrepancy precisely. G81 is wrong only if its sentence is read as denying this uniform physical countersequence. G81 remains correct that (6.3) does not prove a bound for every fixed target, does not show any selected `N` is a Goldbach counterexample, and does not settle the centered low-`k` sector, whose mean cannot be discarded factorwise.

## 7. A genuine positive lemma: shrinking diagonal strip

The reciprocal gain is sufficient on a shrinking diagonal.

Let

\[
\eta=1/\log\log N
\]

and restrict the coprime canonical `Omega=3` mutual sector to

\[
|\log(p_3/A)|\le\eta,
\qquad A=p_1p_2,\qquad p_1\ge N^g.
\]

For `A\asymp H` in the root range, the canonical semiprime count is

\[
\#A\ll H/\log N.
\]

For fixed `A`, the ratio condition confines `p3` to an interval of length `O(eta H)`. The same dimension-two upper sieve as G57 gives

\[
\#\{p_3:\ p_3,\ N-Ap_3\text{ prime}\}
\ll \mathfrak S(A,N)\frac{\eta H}{\log^2N},
\]

with `mathfrak S(A,N)<<mathfrak S(N)` in this canonical coprime sector. Restoring `Lambda(N-Ap3)<=log N` and the reciprocal coefficient `<=eta` gives

\[
\ll \mathfrak S(N)\eta^2\frac{H^2}{\log^2N}
\]

per dyadic root scale. Since the geometric sum of `H^2` is `O(N)` and `mathfrak S(N)<<loglog N`,

\[
\boxed{
P_{\rm mut,odd}^{|\log(k/d)|\le1/\log\log N}
\ll \frac{N}{\log^2N\,\log\log N}
=o(N/\log^2N).
}
\tag{7.1}
\]

This is a genuine nontrivial deletion. It also shows the sharp qualitative boundary of the current method: shrinking multiplicative separation works; fixed-width packets remain at main scale.

## 8. Route010/014 witness compatibility

Route010 states that a sufficiently large Goldbach counterexample forces some original centered dyadic `k` block to obey

\[
\mathcal E_{\triangle,H}
\le-(2e^\gamma\log2-o(1))\frac{N}{\log^2N},
\]

where

\[
2e^\gamma\log2=2.4690906498\ldots.
\]

The transpose-packet reorganization does **not** preserve that witness one block at a time:

1. an off-diagonal packet combines two different `k` blocks, so a bad block can cancel against its transpose partner;
2. only `O_L(loglog N)` `k` blocks are in the mutual root band, whereas Route010 averages over
   \[
   \frac{\log N}{2\log2}+O_L(\log\log N)
   \]
   blocks in total;
3. the bad block may lie in the low-complement region outside all reciprocal packets;
4. root means are removable before pairing, but low means are not, and `k=1` is the simplest warning: its centered discrepancy is identically zero although its physical high-divisor term is not.

The negative construction (5.2) has the correct scale and sign but a deliberately tiny explicit constant, so it does not itself exceed the Route010 constant. Its purpose is sharper: it rules out a uniform little-o deletion of the sign-separated odd packet and demonstrates that an endpoint `N/log^2N` theorem is genuinely necessary.

Route014 may strengthen the required negative budget for many targets, but it does not repair the packet-to-block mismatch.

## 9. What survives after the strongest legal pairing

The G84 attack leaves four distinct theorem targets:

1. **Fixed-width odd mutual sector:** coefficient reduced to a logarithmic ratio, but positive and negative scale halves each support main-scale physical mass. Closing the whole signed packet requires a new cross-diagonal cancellation theorem.
2. **Even mutual sector:** retains a full `Theta(log N)` derivative. The canonical root `Omega=4` cell is already `o(N/log^2N)` by G57, but general even packets are not eliminated.
3. **Low-complement boundary:** no reciprocal partner. The canonical `Omega=3` physical remainder is sign-definite `-log p3` and not uniformly little-o.
4. **Centered low-`k` / Route010 bridge:** physical no-go statements do not by themselves determine the centered one-bad-block witness. The low mean and other physical sectors must be kept together.

Accordingly, the next useful theorem is not “a slightly better large-sieve family constant.” It must preserve signs strongly enough to control a **centered cross-diagonal plus low-boundary packet**, while retaining sufficient one-dimensional `k`-block information to compare with Route010/014.

## 10. Final classification

- exact symmetric transpose packetization: **proved lemma**;
- hyperbola/endpoints destroy mutual pairing: **refuted**;
- unfiltered root mean can be removed first: **source-verified**;
- factor-restricted root means can be removed separately: **refuted**;
- odd parity removes the derivative logarithm: **proved lemma**;
- even parity removes it: **refuted**;
- fixed-width same-dyadic odd sign half is automatically little-o: **refuted by PNT averaging**;
- shrinking canonical odd diagonal strip: **proved `o(N/log^2N)`**;
- isolated canonical low physical remainder is uniformly little-o: **refuted by PNT averaging**;
- transpose-packet bounds automatically contradict the Route010 one-bad-block witness: **refuted**;
- Goldbach conjecture: **open**.

Task-local reproducibility files: `TRACE.md`, `RESULT.md`, `packet_probe.py`, `packet_probe.txt`.
