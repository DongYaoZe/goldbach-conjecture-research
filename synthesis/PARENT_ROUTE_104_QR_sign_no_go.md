# Parent Route 104 — compressed coefficient Q_R has both signs: sign-based high-high closure no-go

Date: 2026-08-30
Status: **exact elementary no-go.**

Route102 compresses the strict high-divisor Möbius/log coefficient to
\[
Q_R(n)=\sum_{\substack{a\mid n\\a>R}}\mu(a)\log(n/a)
      =-\sum_{\substack{m\mid n\\m>1}}M_R(m)\Lambda(n/m).
\]
G220 shows that one explicit opposite-parity pair has a positive residual after factor-moving. It is therefore tempting to hope that `Q_R` itself has one sign. Route104 rules this out exactly, including on arbitrarily large/macroscopic integers.

## 1. Negative family

Let `p,q>R` be distinct primes. The high squarefree divisors of `pq` are `p,q,pq`, while the `pq` term has complementary logarithm `log 1=0`. Hence
\[
Q_R(pq)
=-\log q-\log p
=\boxed{-\log(pq)<0}.
\tag{104.1}
\]
Equivalently, `pq` is `R`-rough and Route102 gives `M_R(p)=M_R(q)=1`.

Thus negative values occur at arbitrarily large scale.

## 2. Positive family

Choose a prime
\[
R/2<p\le R.
\]
For asymptotic `R` such a prime exists by standard prime distribution (Bertrand already suffices after harmless endpoint adjustment). Consider `4p`.

Its only divisor greater than `R` carrying nonzero Möbius weight is `2p`: `p<=R`, `2p>R`, and divisors containing `4` have Möbius value zero. Therefore
\[
\boxed{Q_R(4p)=\mu(2p)\log 2=\log2>0.}
\tag{104.2}
\]
Moreover
\[
M_R(4p)=\mu(1)+\mu(2)+\mu(p)=1-1-1=-1,
\tag{104.3}
\]
because `2p>R`.

Now take any prime `q>R`, `q\ne p`. Route102's exact recursion with `m=4p` gives
\[
Q_R(qm)=Q_R(m)-\Lambda(m)-\log q\,M_R(m).
\]
Since `Lambda(4p)=0`, (104.2)--(104.3) yield
\[
\boxed{Q_R(4pq)=\log2+\log q=\log(2q)>0.}
\tag{104.4}
\]
Taking `q` arbitrarily large makes this a macroscopic positive family, not a cutoff-scale anomaly.

## 3. Consequence

Hence
\[
\boxed{Q_R\text{ takes both signs on arbitrarily large integers}.}
\tag{104.5}
\]
Therefore the exact ordinary high-high convolution
\[
\mathcal H_R^{(0)}(N)=\sum_{x+y=N}Q_R(x)Q_R(y)
\]
is not pointwise nonnegative term-by-term. G220's positive paired residual is a genuine local cancellation phenomenon but cannot be promoted to a global sign theorem for `Q_R`.

The centered Route086 coefficient
\[
Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}
\]
has still less reason to possess a fixed sign.

## 4. Strategic classification

- G220 factor-2 pair residual positive: **true**.
- `Q_R(n)<=0` for all/macroscopic `n`: **false**.
- `Q_R(n)>=0` for all/macroscopic `n`: **false**.
- strict high-high packet becomes a pointwise nonnegative square-type sum after Route102: **false**.
- viable Route102 mechanism must use signed cancellation / dispersion, not a global sign argument.
- Goldbach conjecture: **OPEN**.

Finite diagnostic: `audit/route102_QR_sign_probe.py`; the proof above is exact and independent of the finite search.
