# G226 RESULT — hostile audit of Route102 `M_R` boundary compression

**Status:** completed adversarial audit.  
**Verdict:** **NO-GO as a present proof-closing route.**  
**Goldbach status:** **OPEN.**

Let

\[
R=\exp((\log\log(3N))^3),\qquad
M_R(m)=\sum_{\substack{d\mid m\\d\le R}}\mu(d).
\]

Route102's exact algebra is useful, but the new coefficient does not currently supply a certified `N/log N` saving on the strict high-high remainder. The strongest hostile finding is that `M_R` has **linear-scale second moment**, so the excellent first-moment cancellation is destroyed by Cauchy or premature absolute values.

## 1. Exact Route102 compression

With

\[
Q_R=(\mu_{>R}*\log),\qquad M_R=(\mu_{\le R}*1),
\]

one has exactly

\[
Q_R=\Lambda-M_R*\Lambda.
\]

For `n>1`, because `M_R(1)=1`,

\[
Q_R(n)=-\sum_{\substack{m\mid n\\m>1}}M_R(m)\Lambda(n/m).
\]

Hence the ordinary strict-high-high packet can be expressed as

\[
H_R^{(0)}(N)
=\sum_{m_1,m_2>1}M_R(m_1)M_R(m_2)
  \sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s),
\]

while the centered packet takes the form

\[
E_R(N)
=-\sum_{m>1}M_R(m)
  \sum_{\substack{mr+y=N\\y>R}}\Lambda(r)\mu(y).
\]

These identities are exact. The audit issue is analytic control, not algebra.

## 2. Support anatomy and the exact giant-prime invariance

The basic identities are:

\[
M_R(1)=1,\qquad M_R(m)=0\quad(1<m\le R).
\]

If `m` is `R`-rough, then only the divisor `1` is visible below `R`, so

\[
M_R(m)=1.
\]

In particular every prime `p>R` satisfies `M_R(p)=1`.

Route102 also has the collar

\[
M_R(ps)=0\qquad(p>R\text{ prime},\ 1<s\le R),
\]

but the true exact statement is stronger and more revealing:

\[
\boxed{M_R(pu)=M_R(u)\qquad(p>R\text{ prime},\ u\ge1).}
\]

Indeed no divisor `d<=R` can contain `p`, so `d|pu` iff `d|u`. More generally, multiplication by any integer all of whose prime factors exceed `R` leaves `M_R` unchanged.

Thus a giant prime is usually **invisible**, not annihilated. It is killed only when the *remaining total-product cofactor* itself lies in a zero set of `M_R`.

## 3. First moment and smooth first moment are extremely small

Interchanging divisor sums gives

\[
\sum_{m\le X}M_R(m)
=X\sum_{d\le R}\frac{\mu(d)}d+O(R).
\]

Set

\[
S_R:=\sum_{d\le R}\frac{\mu(d)}d.
\]

The classical zero-free-region form of the prime number theorem for `1/\zeta(s)` yields

\[
S_R\ll \exp(-c\sqrt{\log R}).
\]

Since `\log R=(\log\log(3N))^3`, for every fixed `A>0`,

\[
S_R\ll_A(\log N)^{-A}.
\]

Therefore, for every fixed macroscopic scale `X=N^\theta`, `\theta>0`,

\[
\boxed{\sum_{m\le X}M_R(m)\ll_A X(\log N)^{-A}.}
\]

Similarly, for a fixed compactly supported `C^1` weight `w`, Euler summation gives

\[
\sum_mM_R(m)w(m/X)
=X\left(\int w\right)S_R+O_w(R),
\]

and hence

\[
\boxed{\sum_mM_R(m)w(m/X)\ll_{A,w}X(\log N)^{-A}}
\]

on macroscopic scales.

This is a genuine and very strong zero-frequency cancellation result. Section 5 shows, however, that it is cancellation among coefficients of large total quadratic mass rather than smallness of `M_R` itself.

## 4. Progressions and rational Fourier phases

The short-divisor definition gives an exact progression formula. For `g=(d,q)`, the congruence `dk\equiv a (mod q)` is soluble iff `g|a`, and then has density `g/q`; thus

\[
\boxed{
\sum_{\substack{m\le X\\m\equiv a\pmod q}}M_R(m)
=\frac Xq\sum_{\substack{d\le R\\(d,q)\mid a}}
\mu(d)\frac{(d,q)}d+O(R).
}
\]

When `(a,q)=1`, this becomes

\[
\boxed{
\sum_{\substack{m\le X\\m\equiv a\pmod q}}M_R(m)
=\frac Xq\sum_{\substack{d\le R\\(d,q)=1}}\frac{\mu(d)}d+O(R).
}
\]

For a reduced rational phase `a/q`,

\[
F_R(X;a/q):=\sum_{m\le X}M_R(m)e(am/q)
\]

satisfies

\[
\boxed{
F_R(X;a/q)
=X\sum_{\substack{d\le R\\q\mid d}}\frac{\mu(d)}d+O(qR).
}
\]

For squarefree `q<=R`, the main term is

\[
X\frac{\mu(q)}q
\sum_{\substack{e\le R/q\\(e,q)=1}}\frac{\mu(e)}e.
\]

For `q>R`, the main term vanishes but the elementary remainder `O(qR)` is useless for polynomial-scale `q`. For arbitrary real `\alpha`, the direct expansion gives only

\[
\left|\sum_{m\le X}M_R(m)e(\alpha m)\right|
\le
\sum_{d\le R}\min\left(\frac Xd,\frac1{2\|\alpha d\|}\right)
\]

without a new cancellation theorem.

So small moduli / zero frequency are friendly, but Route102 does not automatically inherit a polynomial-modulus Bombieri–Vinogradov theorem or Davenport-type minor-arc bound for `M_R`.

## 5. Decisive hostile calculation: the second moment is linear-scale

Expand the square:

\[
\sum_{m\le X}M_R(m)^2
=\sum_{d,e\le R}\mu(d)\mu(e)
\left\lfloor\frac{X}{[d,e]}\right\rfloor
=XK(R)+O(R^2),
\]

where

\[
K(R):=\sum_{d,e\le R}\frac{\mu(d)\mu(e)}{[d,e]}.
\]

Using `(d,e)=\sum_{k\mid d,e}\varphi(k)` and `1/[d,e]=(d,e)/(de)`, one obtains the positive-square decomposition

\[
\boxed{
K(R)=\sum_{k\le R}\varphi(k)
\left(\sum_{\substack{d\le R\\k\mid d}}\frac{\mu(d)}d\right)^2\ge0.
}
\]

For `R/2<k<=R`, only `d=k` occurs, so

\[
K(R)
\ge
\sum_{R/2<k\le R}\frac{\mu(k)^2\varphi(k)}{k^2}.
\]

The multiplicative function

\[
g(k)=\mu(k)^2\frac{\varphi(k)}k
\]

has positive mean value

\[
C_0=\prod_p\left(1-\frac2{p^2}+\frac1{p^3}\right)>0.
\]

Partial summation therefore yields

\[
\sum_{R/2<k\le R}\frac{g(k)}k
=C_0\log2+o(1),
\]

so

\[
\boxed{K(R)\ge c_0>0}
\]

for all sufficiently large `R`. Since `R^2=N^{o(1)}`, for every macroscopic `X=N^\theta`,

\[
\boxed{
\sum_{m\le X}M_R(m)^2\gg X.
}
\]

An elementary upper bound is obtained by discarding Möbius signs:

\[
K(R)
\le\sum_{d,e\le R}\frac1{[d,e]}
=\sum_{k\le R}\frac{\varphi(k)}{k^2}
\left(\sum_{a\le R/k}\frac1a\right)^2
\ll(\log R)^3.
\]

Thus

\[
\boxed{
X\ll \sum_{m\le X}M_R(m)^2
\ll X(\log R)^3+R^2
}
\]

and here `(\log R)^3=(\log\log N)^9`.

### Consequence

The tiny first moment of `M_R` is produced by **signed cancellation**, not by sparse or small coefficients. Its `L^2` norm is at least of natural square-root size. Therefore a proof that first applies Cauchy or moduluswise absolute values to the `M_R` sum throws away precisely the only certified source of cancellation, with no logarithmic norm saving available to restore the loss.

This is the central no-go result of G226.

## 6. The G197 giant-prime complement survives Route102

G197 constructs a positive-density family of bad Maynard moduli

\[
a=pm_0\asymp X^t,
\]

where `p` is a giant prime and `m_0=X^s` with fixed positive `s<2t-1`. Since `R=X^{o(1)}`, both the giant prime and the polynomial cofactor are far above `R`.

In the original coordinate, the additive summand is `x=ab`, hence

\[
x=p(m_0b).
\]

The exact invariance above gives

\[
\boxed{M_R(x)=M_R(m_0b),}
\]

not zero in general. The total-product cofactor `m_0b` is polynomial-scale and `\gg R`, so the Route102 collar `1<s<=R` does not apply.

There are explicit surviving subfamilies: whenever `m_0b` is `R`-rough, `M_R(x)=1`. This subfamily itself has the expected rough-density loss and is **not** asserted to have positive constant density. The correct adversarial conclusion is instead:

> Route102 does not algebraically annihilate the positive-density G197 giant-prime complement. It moves the obstruction from the **modulus cofactor** to the **total-product cofactor**.

That is a change of coordinates, not a proof of cancellation.

## 7. Current theorem interfaces do not close the new kernels

### Möbius Bombieri–Vinogradov

The cached Murty–Vatwani source quotes Siebert–Wolke's proposition in the strong form

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_a\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv a\pmod q}}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

It allows all residue classes, but it controls an **unweighted Möbius progression**. The centered Route102 inner sum

\[
\sum_{mr+y=N}\Lambda(r)\mu(y)
\]

is an affine prime–Möbius correlation in which `\mu(y)` is weighted by primality of `(N-y)/m`; the theorem does not directly estimate it.

### Maynard III

The directly checked Type-II proposition has a factorized modulus `q=q_1q_2`, divisor-bounded sequences, a Siegel–Walfisz input, and in particular the structural condition

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon}
\]

plus its length window. The source explicitly confirms that `\mu` is a valid Siegel–Walfisz sequence.

This supports Route097's factorable corridor. It does not turn arbitrary `M_R` support into a factorable outer modulus, and the Route102 ordinary kernel imposes the additional prime condition `s=(N-m_1r)/m_2`, absent from the theorem. On the embedded prime sector `m=p>R`, `M_R(p)=1` and there is no nontrivial balanced factorization of that outer modulus.

### Runbo Li 2026

The cached v6 Theorem 1.1 requires factorized moduli and includes

\[
Q_1^2Q_2<x^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon},
\]

with divisor-bounded product weights and a fixed nonzero residue. It is powerful structured-modulus prime distribution, but it is not a theorem for the signed two-outer `M_R` kernel with a second quotient constrained prime. Prime `M_R` moduli again offer only a trivial split.

### Yang 2026

Theorem 1.1 uses a **well-factorable** modulus weight. Theorem 1.2 allows an arbitrary divisor-bounded `d\sim x^\theta` coefficient, but requires

\[
0<\theta<\nu-\varepsilon,
\]

while the other modulus factor is still well-factorable; the stated constants depend on a fixed residue `a`.

The post-BC prime-modulus witness already isolated in G191 cannot be placed in either slot without violating the length condition or the required factorable support. Route102's embedded `M_R(p)=1` sector does not remove that obstacle, and its second prime quotient condition is outside Yang's theorem statement.

### Wright 2026 / Fouvry–Radziwiłł

Both primary sources obtain unbalanced-convolution distribution through Linnik dispersion with an **outer modulus average**

\[
\sum_{q\sim Q}|E(\alpha,\beta,M,N,q,a)|.
\]

Wright improves the allowable parameter ranges by exploiting a fixed factor in a Kloosterman denominator; he does not remove the outer modulus average. Fouvry–Radziwiłł likewise define `\Delta` as this absolute outer-`q` average and pass through Cauchy and a dispersion square.

The Route102 centered target is instead a pointwise-in-`N` affine correlation

\[
\sum_m M_R(m)\sum_{mr+y=N}\Lambda(r)\mu(y),
\]

and the ordinary target is a two-outer exact equality with two prime quotient conditions. No directly checked theorem in Wright/FR gives the needed uniform pointwise `o(N/\log N)` estimate while preserving the signed `M_R` coupling.

## 8. Prime-support stress test

For every prime `p>R`,

\[
M_R(p)=1.
\]

Thus the ordinary Route102 kernel contains, inside its coefficient support, the all-positive prime-modulus anatomy

\[
\sum_{p_1,p_2>R}
\sum_{p_1r+p_2s=N}\Lambda(r)\Lambda(s)
\]

in the relevant dyadic boxes.

This is **not** a lower bound for the full signed kernel, because composite `m_i` may cancel it. It is an interface test: any successful proof must exploit cancellation **between different `M_R` support classes before absolute values**. One cannot claim that `M_R` itself is uniformly small or oscillatory on every hard outer modulus.

## 9. What Route102 genuinely gains

One new region is rigorously removed:

- if the **total additive summand** is `x=ps` with `p>R` prime and `1<s<=R`, then `M_R(x)=0`;
- from the recursion, `Q_R(ps)=-\Lambda(s)`, so this vanishes when `s` is not a prime power.

This is a genuine **total-product giant-prime/subpower-cofactor collar**. It is much narrower than the full G197 giant-prime modulus complement, because multiplication by the other coordinate usually makes the total cofactor polynomial-sized.

No further macroscopic strict-high-high region was certified from the current theorem interfaces.

## 10. The useful pre-absolute identity and the missing theorem

The exact identity that preserves the good cancellation is

\[
\boxed{
\sum_mM_R(m)F(m)
=\sum_{d\le R}\mu(d)\sum_kF(dk).
}
\]

A future proof should retain this signed short Möbius sum until after dispersion/Poisson or another cancellation-producing transformation. Replacing it by `\sum|M_R(m)F(m)|` forfeits the proven first-moment cancellation.

A genuinely new theorem sufficient for the ordinary packet would be a pointwise signed two-modulus estimate of the schematic form

\[
\sum_{m_1\sim M_1}\sum_{m_2\sim M_2}
M_R(m_1)M_R(m_2)
\left(
\sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s)
-\text{compatible main term}
\right)
=o(N/\log N),
\]

uniformly for every sufficiently large even `N`, **without taking absolute values in `m_1,m_2` first**.

For the centered packet, the analogous missing theorem is

\[
\sum_{m\sim M}M_R(m)
\sum_{mr+y=N}\Lambda(r)\mu(y)
=o(N/\log N)
\]

after the correct main-term bookkeeping, again uniformly pointwise in `N` and preserving the signed `M_R` structure.

No such statement was found in the checked Maynard III, Siebert–Wolke/Möbius-BV, Runbo Li 2026, Yang 2026, Wright 2026, or Fouvry–Radziwiłł sources.

## 11. Final hostile verdict

Route102 is a valuable **exact coordinate change** and a useful generator of a sharper future theorem target, but it does not presently close the strict high-high remainder.

The decisive facts are:

1. `M_R` has excellent arbitrary-log first-moment cancellation on macroscopic scales.
2. Nevertheless
   \[
   \sum_{m\le X}M_R(m)^2\gg X,
   \]
   so Cauchy/absolute values destroy rather than exploit that cancellation.
3. `M_R=1` on every `R`-rough integer, in particular every prime `p>R`.
4. The G197 positive-density giant-prime complement is not annihilated; its cofactor obstruction is transferred to the total product.
5. Current Möbius-BV / Maynard / Li / Yang / Wright / Fouvry–Radziwiłł theorems do not match the signed pointwise prime–prime or prime–Möbius kernels at the required `N/log N` scale.
6. The only newly certified covered region is the narrow total-product `ps` collar with `p>R`, `1<s<=R` (and the corresponding prime-power residue in `Q_R`).

Therefore the correct disposition is:

\[
\boxed{\textbf{Route102: NO-GO as a current closure; retain as a coordinate/theorem-target route.}}
\]

**Goldbach remains OPEN.**

Detailed derivations, source checks, and source SHA-256 fingerprints are preserved in `outputs/G226/TRACE.md`.
