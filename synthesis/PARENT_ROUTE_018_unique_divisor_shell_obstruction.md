# Parent Route 018 — unique-divisor-shell obstruction to within-m parity cancellation

Date: 2026-08-28

Status: **[proved_lemma after G49 hostile audit]**. This route reindexes one Route011 dyadic physical block by the product `m=dk`. It proves that the complete divisor Möbius-log identity does not force cancellation inside a fixed dyadic shell. G49 independently rederived the coefficient/sign/endpoints and strengthened the construction to every fixed `0<eta<=1/2`. G49 RESULT SHA-256: `c5bd92dc63d71c842b48d93574ad3dd35007ce807e70d8619384437c21ff2643`.

This does not show that the total dyadic block is negative: cancellation between different `m` remains possible and is precisely the analytic difficulty. It does not prove or disprove Goldbach.

## 1. Exact reindexing by m

Route011 gives, after the already-controlled noncoprime/bookkeeping errors,

\[
P_H=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{H\le k<2H\\dk<N}}
\mu^2(dk)\Lambda(N-dk).
\tag{1}
\]

Put
\[
m=dk.
\]
Then
\[
\boxed{
P_H=\sum_{m<N}\Lambda(N-m)A_H(m),
}
\tag{2}
\]
where
\[
\boxed{
A_H(m):=-\mu^2(m)
\sum_{\substack{d\mid m\\d>\alpha\\H\le m/d<2H}}
\mu(d)\log d.
}
\tag{3}
\]
The upper condition `d<N/H` is automatic in (3): if `m<N` and `m/d=k>=H`, then `d=m/k<N/H`.

For squarefree `m`, changing to the complementary divisor `k=m/d` gives
\[
\boxed{
A_H(m)
=-\mu(m)
\sum_{\substack{k\mid m\\H\le k<2H\\m/k>\alpha}}
\mu(k)(\log m-\log k).
}
\tag{4}
\]

## 2. Why the complete divisor identity is tempting

For every `m>1`,
\[
\sum_{d\mid m}\mu(d)=0,
\]
and
\[
\sum_{d\mid m}\mu(d)\log d=-\Lambda(m).
\tag{5}
\]
Hence for squarefree composite `m`,
\[
\sum_{d\mid m}\mu(d)\log d=0.
\tag{6}
\]
Equivalently, the full version of the sum in (4) is zero.

This is exactly the divisor identity behind prime detection. It might suggest that the dangerous even/odd parity pieces can be paired before estimating primes in arithmetic progressions.

The dyadic restriction destroys that conclusion.

## 3. Unique-shell lemma

Fix
\[
\boxed{0<\eta<\frac12.}
\tag{7}
\]
Choose positive exponents `rho,sigma` satisfying
\[
\rho+\sigma=1-\eta,
\qquad
\rho\ne\eta,
\qquad
\sigma\ne\eta.
\tag{8}
\]
Such a choice always exists. If `eta!=1/3`, the balanced choice
\[
\rho=\sigma=\frac{1-\eta}{2}
\]
works; at the single collision `eta=1/3`, take any fixed unbalanced pair, for example
\[
(\rho,\sigma)=\left(\frac14,\frac5{12}\right).
\]

Let `X` tend to infinity. By the prime number theorem, independently choose odd primes in fixed positive-width intervals
\[
\ell\asymp X^\eta,
\qquad
p\asymp X^\rho,
\qquad
q\asymp X^\sigma,
\qquad
n\asymp X,
\tag{9}
\]
with `p,q,ell,n` distinct. Define
\[
m:=\ell pq,
\qquad
N:=m+n.
\tag{10}
\]
Then `m` and `n` are odd, so `N` is even, and
\[
N\asymp X,
\qquad
m<N,
\qquad
N-m=n\text{ is prime}.
\tag{11}
\]

Let `H` be the dyadic number with
\[
H\le\ell<2H.
\tag{12}
\]
Then
\[
H\asymp X^\eta\asymp N^\eta.
\]
Because `rho` and `sigma` are each different from `eta`, each of `p,q` lies a fixed power away from the `H` scale: for sufficiently large `X`, each is either `<H` or `>2H`. Also
\[
pq\asymp X^{1-\eta}>2H
\tag{13}
\]
because `eta<1/2`. Finally, since `p,q\to\infty`,
\[
\ell p,\ell q,\ell pq>2H.
\tag{14}
\]
Thus among the eight divisors
\[
1,p,q,pq,\ell,\ell p,\ell q,\ell pq
\]
of the squarefree integer `m`, exactly one belongs to the dyadic interval `[H,2H)`:
\[
\boxed{
\{k\mid m:H\le k<2H\}=\{\ell\}.
}
\tag{15}
\]

The complementary divisor is
\[
d=m/\ell=pq.
\]
Since
\[
1-\eta>1/2,
\]
for the Route006 cutoff
\[
\alpha=\frac{\sqrt N}{(\log N)^L}
\]
with any fixed `L`,
\[
\frac{pq}{\alpha}
\asymp N^{1/2-\eta}(\log N)^L\to\infty.
\tag{16}
\]
So `d>alpha`. Also `ell<K~sqrt(N)(log N)^L` because `eta<1/2`.

Finally
\[
(N,\ell)=(n,\ell)=1,
\qquad
(N,pq)=1,
\]
because modulo each of `ell,p,q` one has `N` congruent to `n`, and `n` is a distinct prime. Thus this is not one of Route006/011's discarded noncoprime cases.

Substituting the unique divisor (15) into (3), and using `mu(pq)=+1`, gives
\[
\boxed{
A_H(m)=-\log(pq)<0.
}
\tag{17}
\]
Moreover the reflected prime is exactly `n`, hence its physical contribution is
\[
\boxed{
\Lambda(N-m)A_H(m)
=-(\log n)\log(pq)<0.
}
\tag{18}
\]

Therefore for every fixed `0<eta<1/2` there are infinitely many actual negative summands with **no second divisor decomposition in the same dyadic shell available to pair with them**.

### 3A. The endpoint `eta=1/2`

G49 observed that the same obstruction also survives at the square-root power endpoint, but here exponent separation alone no longer gives `pq>2H`; fixed multiplicative constants are needed.

Choose fixed positive-width prime intervals with
\[
\ell\asymp X^{1/2},\qquad p,q\asymp X^{1/4},\qquad n\asymp X,
\]
and choose the interval constants so that
\[
pq>2\ell.
\]
Ordinary prime existence in fixed-ratio intervals (PNT is more than sufficient) provides infinitely many such choices. Define again `m=ell*p*q` and `N=m+n`, and let `H` be the dyadic number with `H<=ell<2H`. Then `p,q=o(H)`, while `pq>2ell>=2H`; every divisor involving `ell` and another prime exceeds `2H`. Hence the shell is again exactly `{ell}`.

Now `d=pq\asymp X^{1/2}\asymp\sqrt N`, so for Route006
\[
\alpha=\frac{\sqrt N}{(\log N)^L}
\]
with fixed positive `L`, one still has `d/alpha\asymp(\log N)^L\to\infty`. Also `ell<K\asymp\sqrt N(\log N)^L`. The same coprimality and sign calculation therefore gives
\[
A_H(m)=-\log(pq)<0,
\qquad
\Lambda(N-m)A_H(m)<0.
\]

Thus the construction holds for every fixed
\[
\boxed{0<\eta\le\frac12.}
\]
For `eta>1/2`, no Route011 physical term can persist at such a power-scale shell: `k\gg N^eta` and `d>alpha` imply `dk\gg N^{eta+1/2}/(\log N)^L>N` for large `N`.

## 4. What this proves and what it does not

Equation (18) proves that neither of the following can be true as a purely algebraic/combinatorial lemma:

1. `A_H(m)>=0` for every prime-reflected squarefree `m`;
2. every dangerous semiprime complement `d` has an opposite-parity divisor choice in the same dyadic `k`-shell that cancels it.

The complete identity (6) instead cancels only after the **full divisor lattice** is restored. In Route006 this generally spans different dyadic `H`-scales and can also cross the split `d=alpha`; the high-divisor family alone need not contain all partners required by the complete identity. Route007 deliberately localizes a hypothetical counterexample to one remaining negative dyadic block, so this global divisor-lattice cancellation does not estimate the required block.

The lemma does **not** prove that the total `P_H` in these constructed targets is negative. Other values of `m` in the same block may contribute with either sign. A successful proof can still use analytic cancellation across different `m`; Route018 shows that such cancellation is genuinely necessary.

## 5. Finite exact examples

A dependency-free finite search produced actual reflected-prime examples. For instance,
\[
N=100000000,
\qquad
\eta\text{-scale label}=0.4,
\qquad
H=1024,
\]
where `H` is the dyadic block containing `ell` and is within a fixed factor of `N^0.4`. With
\[
\ell=1637,
\quad p=167,
\quad q=227,
\]
gives
\[
m=62057033,
\qquad
N-m=37942967\text{ prime}.
\]
The only divisor of `m` in the genuine dyadic interval `[1024,2048)` is `1637`, and
\[
A_H(m)=-\log(167\cdot227)\approx-10.54294.
\]

Further examples found by the same dependency-free search are:

- `eta`-scale `0.45`, `N=10^8`, dyadic `H=4096`: `(ell,p,q)=(4127,107,131)`, reflected prime `42151841`;
- `eta`-scale `0.38`, `N=10^10`, dyadic `H=4096`: `(ell,p,q)=(6521,821,1091)`, reflected prime `4159068569`;
- below one-third: `eta`-scale `0.25`, `N=10^10`, dyadic `H=256`: `(ell,p,q)=(331,3659,4219)`, reflected prime `4890246749`;
- at the collision `eta=1/3`, using an unbalanced complement: `N=10^12`, dyadic `H=8192`, `(ell,p,q)=(10301,653,70019)`, reflected prime `529013485493`.

These finite examples are diagnostics only; the infinite lemma is the PNT construction in Section 3.

## 6. Revised parity target

Within-m divisor cancellation cannot be the missing mechanism on any fixed-power Route006 shell `0<eta<=1/2`. Any successful estimate for a nonempty moderate block must obtain cancellation between **different products m**, equivalently between distinct reflected prime values `N-m`, or use an even more global signed structure.

This points back to a genuinely fixed-target bilinear/trilinear estimate rather than a divisor-lattice identity.

## 7. Classification

- exact reindexing (2)--(4): **proved algebraically**;
- full divisor Möbius-log cancellation for squarefree composite `m`: **standard exact identity**;
- dyadic shell inherits full cancellation: **refuted**;
- unique-shell construction for every fixed `0<eta<=1/2`: **proved using ordinary prime existence in fixed-ratio intervals/PNT**; exponent separation handles `eta<1/2`, fixed interval constants handle `eta=1/2`, and an unbalanced exponent choice handles `eta=1/3`;
- actual reflected-prime negative summand with no within-m partner: **proved by the construction**;
- termwise/nonnegative dyadic coefficient principle: **refuted**;
- total dyadic block necessarily negative for those targets: **not claimed**;
- Goldbach conjecture: **open**.
