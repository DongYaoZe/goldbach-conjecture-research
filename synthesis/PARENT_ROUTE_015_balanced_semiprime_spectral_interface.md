# Parent Route 015 — balanced-semiprime spectral interface below the Route011 BV wedge

Date: 2026-08-28

Status: **[superseded/corrected by Route016]**. The Maynard/Lichtman black-box mismatch statements below remain useful, but the proposed `57/112` modulus / `55/112` H conditional interface is withdrawn: it was obtained by substituting balanced-semiprime exponents into Lichtman's anatomy function without enforcing the theorem's `D^{well}` support hypothesis. Route016 records the correction and a direct test of Lichtman's underlying Main Proposition.

Primary sources checked:
- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250. TeX source archived at `literature/maynard_2006.08250_source.tar`.
- Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522. TeX source archived at `literature/lichtman_2309.08522_source.tar`.
- G38 literature audit and repaired Route011.

This note does not run Lean/lake and does not claim Goldbach.

## 1. Moderate-H geometry

Take a Route006 dyadic block

\[
H=N^{1/2-\delta},\qquad \delta>0,
\]

so the complementary high-divisor variable can reach

\[
D=N/H=N^{1/2+\delta}.
\]

The physical block is

\[
P_H=-\sum_{\alpha<d<D}\mu(d)\log d
\sum_{\substack{k\sim H\\dk<N}}
\mu^2(dk)\Lambda(N-dk),
\tag{1}
\]

with `alpha=sqrt(N)/log^L N`.

The natural even-parity negative layer contains squarefree semiprimes

\[
d=pr,\qquad
p,r\asymp N^{1/4+\delta/2}.
\tag{2}
\]

For such `d`, `mu(d)=+1`, while

\[
k\asymp N^{1/2-\delta}.
\]

Thus the central physical box has exponent pattern

\[
\boxed{
(k,p,r)\asymp
\left(N^{1/2-\delta},
N^{1/4+\delta/2},
N^{1/4+\delta/2}
ight).
}
\tag{CORE}
\]

At `delta=0` this is the previously identified `1/2,1/4,1/4` core.

## 2. Maynard III Proposition 5.3: residue geometry matches, size geometry fails

Maynard's exact Proposition 5.3 says, in its notation,

\[
Q_1Q_2=x^{1/2+\delta_M},
\]

and requires

\[
\boxed{Q_1^7Q_2^{12}<x^{4-10\varepsilon}.}
\tag{3}
\]

It permits residues `a mod q1 q2` whose reduction modulo `q1` is a value `b mod q1` independent of `q2`.

For our modulus `d=pr` and residue `N mod pr`, taking `q1=p,q2=r` gives

\[
(N\bmod pr)\bmod p=N\bmod p,
\]

which is indeed independent of `r`. Therefore the special residue-dependence condition is naturally satisfied.

However, write

\[
Q_1=x^a,\quad Q_2=x^b,
\qquad a+b=1/2+\delta_M.
\]

Condition (3) gives

\[
7a+12b<4,
\]

hence

\[
\boxed{a>2/5+(12/5)\delta_M}
\tag{4}
\]

after choosing the larger factor as `Q1`; equivalently one modulus factor must be roughly `>x^{2/5}` and the other roughly `<x^{1/10}`.

For balanced semiprimes

\[
a=b=1/4+\delta_M/2,
\]

and

\[
7a+12b
=\frac{19}{4}+\frac{19}{2}\delta_M>4.
\]

Thus Proposition 5.3 does **not** control the balanced semiprime modulus family, despite the residue dependence being perfectly compatible.

Maynard's Proposition 5.1/Theorem 1.1 likewise require a conveniently sized modulus factor around `x^{1/10}`. Proposition 5.2 requires a three-factor modulus geometry. Therefore no Maynard III black-box theorem found here covers (CORE).

## 3. Lichtman 2023: triply well-factorable black box also does not apply

Lichtman's Corollary 1.5 / Theorem 1.7 reaches level

\[
66/107\approx0.617
\]

for triply well-factorable modulus weights, with a Goldbach-compatible large-residue variant.

Triply well-factorable means that for **every** splitting of the level

\[
Q=Q_1Q_2Q_3
\]

the weight must factor as a convolution of three 1-bounded sequences supported at the corresponding levels.

The atomic/bilinear balanced-semiprime coefficient

\[
\lambda_d\sim (\log d)\mathbf 1_{d=pr,\ p\sim P,r\sim R}
\tag{5}
\]

does not have this universal three-way factorability. In particular, choose three comparable level pieces; a modulus consisting of only two large primes cannot be factored into three nontrivial factors of the requested sizes.

Therefore the `66/107` black box cannot be inserted into Route006 for (5).

## 4. Lichtman's anatomy formula nevertheless exposes a possible custom interface

The more refined part of Lichtman's paper gives an anatomy-dependent factorization for moduli in the support of modified linear-sieve weights.

For residue size

\[
|a|<x^\alpha
\]
and Selberg/Ramanujan exponent `theta`, define

\[
\vartheta_\alpha(t)
=
\min\left(
\frac{1+t}{2},
\frac{1-(3/2-2\theta)t}{1+\theta},
1-\frac{\alpha\theta+3t}{2}
\right).
\tag{6}
\]

For the Goldbach application `alpha=1` and the current Kim--Sarnak value

\[
\theta=7/32.
\]

The balance point is

\[
\mu=\min\left(
\frac{1-\theta}{4-3\theta},
\frac{1-\alpha\theta}{4}
\right)
=\frac{25}{128}.
\tag{7}
\]

Balanced semiprime factors near `x^{1/4}` lie above this balance point, and in the relevant neighborhood the third term of (6) is controlling.

Suppose a modulus has level

\[
\vartheta=1/2+\delta
\]
and is balanced into two prime factors, so

\[
t=\vartheta/2=1/4+\delta/2.
\]

Then

\[
\vartheta_1(t)
=1-\frac{7/32+3t}{2}
=\frac{33}{64}-\frac34\delta.
\tag{8}
\]

The self-consistency requirement

\[
\vartheta\le\vartheta_1(\vartheta/2)
\]
becomes

\[
\frac12+\delta
\le
\frac{33}{64}-\frac34\delta,
\]

so

\[
\boxed{
\delta\le\frac1{112},
\qquad
\vartheta\le\frac{57}{112}\approx0.5089286.
}
\tag{9}
\]

Since `H=N/D`, the dual k-exponent would be

\[
\boxed{
H\ge N^{55/112+\varepsilon}
\approx N^{0.4910714+\varepsilon}.
}
\tag{10}
\]

This is the first concrete exponent below `1/2` suggested by the anatomy inequalities.

## 5. Why (9)-(10) are not yet an unconditional Route011 extension

Lichtman's Proposition 6.1 is a **factorization statement for moduli in the support of a particular well-factorable/sieve-support family**. Proposition 6.6 then transfers it to Iwaniec's modified linear-sieve weights.

Our Route006 coefficient is instead the signed Möbius/log weight (1), whose balanced semiprime component is explicitly bilinear but is not one of those sieve weights.

The underlying spectral/dispersion lemmas accept bounded coefficients after a suitable factorization, which makes an adaptation plausible, but the published black-box statement does not assert it for (5). A new proof would have to:

1. dyadically write the semiprime coefficient as a sum of two products using `log(pr)=log p+log r`;
2. propagate this explicit `p x r` factorization through the dispersion/Cauchy/Kuznetsov argument;
3. verify every diagonal/off-diagonal and large-residue `a=N` term with the same exponent system;
4. reassemble the physical moving interval and the other `Omega(d)` layers with signs preserved.

Until these steps are done, (10) is only a **conditional research interface**, not a theorem.

## 6. Parity warning: controlling only the negative semiprime layer is not enough

In (1), `mu(d)=+1` even-parity layers are negative and `mu(d)=-1` odd-parity layers are positive. The block mean is zeta-zero-free-region small for `H` in the present power range, but the physical positive and negative parity layers can individually be much larger than the final signed block.

G38 finite endpoint probes found negative even-parity mass of order multiple units of `N` while the total signed slice was much smaller. Thus one cannot obtain the Route007-scale lower bound by simply dropping positive layers and applying a coarse upper bound to semiprimes.

Any successful adaptation must either:
- estimate the signed Möbius combination coherently; or
- produce a one-sided comparison strong enough to recover the necessary cancellation between parity layers.

This is exactly the remaining sieve-parity obstruction.

## 7. Current classification

- Maynard III Prop. 5.3 residue dependence for `a=N mod pr`: **matches**.
- Maynard III Prop. 5.3 size inequality for balanced `p,r`: **fails exactly**.
- Maynard III fully-uniform `x^{1/10}`-factor theorems: **do not cover balanced semiprime moduli**.
- Lichtman `66/107` triply-well-factorable black box: **does not apply to the Route006 atomic/bilinear semiprime weight**.
- Lichtman anatomy inequalities for Goldbach residue, if transferable to this explicit weight: suggest the self-consistent limit `57/112` in modulus level / `55/112` in H.
- Such transfer: **open/new proof obligation**.
- Goldbach: unresolved.
