# G226 TRACE — hostile analytic audit of Route102 boundary coefficient `M_R`

Date: 2026-08-30
Task: `goldbach-g226-260830`
Session: `s_d163d54ee5c1a93cee681e2a`
Mode: adversarial / independent source check

## 0. Scope and status discipline

I grant Route102's convolution algebra only provisionally and attack the analytic usefulness of

\[
M_R(m):=\sum_{\substack{d\mid m\\ d\le R}}\mu(d),
\qquad
R=\exp((\log\log(3N))^3).
\]

No Lean/lake was used. No push was performed. I wrote only under `outputs/G226/`.
Goldbach is **OPEN** throughout this audit.

The question is not whether the Route102 identities are elegant; they are. The question is whether the new coefficient supplies a certified analytic saving on the strict high-high remainder at the required `N/log N` scale, rather than only changing coordinates.

## 1. Sources read independently

Project sources:

- `00_RESEARCH_PROTOCOL.md` — SHA256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G226.md` — `23cd30af36a235485823ecdb332b562eaa6aff9debcefca578f75e60598b054d`
- Route082 — `2217baad4f125e9146a816c48cda363e046691ebb2468a26f8a2936f4ee235e6`
- Route086 — `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`
- Route097 — `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`
- Route100 — `d2eb9a04454501d315555a54562c05694a5c9f70f838322cf7aa2684ef8f9ed0`
- Route101 — `8671cda13fe9a4e5699e34244f534b19efe2fe6e93f4725df786e4d5ce332bdc`
- Route102 — `febacba13c65c3d4b320cdcae4248048ed2ade12c46ac200e456503be8662154`
- G153 RESULT — `3406d9a798af48c243791806597df4896f5f37b9dc4621980f4269e60c51eead`
- G183 RESULT — `0114ac8996edde23da74c91014ccfd6bb4e21cbdb8da1b393028bbb40373dd36`
- G195 RESULT — `c98be77f78511afa48b5db772abb9db6b938c3f2de578f64e90a4e4fd143a9dd`
- G197 RESULT — `66751b5a18465cd92e6294d7a05f05ba31ab111425a7c022b6229299ae604c02`
- G219 RESULT — `e3013b29fa2e0fe2d7855051db71c64854ded5d812760a9effe3df7f88a9d198`

Primary-source files checked directly:

- Maynard III cached `Uniform.tex` — `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`
- Murty–Vatwani / quoted Siebert–Wolke Möbius-BV PDF — `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`
- Runbo Li 2026 arXiv source tar — `b0fc912e5fa29b6d14a6d17de487e67c703a9cad87888ab39e9464a3d97ae392`
- Zhiyuan Yang 2026 cached TeX — `9bb792063f09f3537455c657e1d8bbdf909d3b1dac479ecd71be6acd09b5c86a`
- Thomas Wright 2026 cached TeX — `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`
- Fouvry–Radziwiłł cached TeX — `6206814742ed079d75742556d0a214f3e8db97419aa813d4c0cb4e6acb052cb7`

## 2. Route102 algebra provisionally accepted

Route102 uses

\[
Q_R=(\mu_{>R}*\log),\qquad M_R=(\mu_{\le R}*1),
\]

and the exact convolution identity

\[
Q_R=\Lambda-M_R*\Lambda.
\]

For `n>1`, since `M_R(1)=1`, equivalently

\[
Q_R(n)=-\sum_{\substack{m\mid n\\m>1}}M_R(m)\Lambda(n/m).
\]

Therefore the ordinary strict-high-high packet can be written exactly as

\[
H_R^{(0)}(N)
=\sum_{m_1,m_2>1}M_R(m_1)M_R(m_2)
  \sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s),
\]

and the centered packet as

\[
E_R(N)
=-\sum_{m>1}M_R(m)
  \sum_{\substack{mr+y=N\\y>R}}\Lambda(r)\mu(y).
\]

The rest of this trace asks whether either formula is analytically easier.

## 3. Exact support facts — including a stronger giant-prime invariance

### 3.1 Values below `R`

`M_R(1)=1`. If `1<m<=R`, then every divisor of `m` is included, so

\[
M_R(m)=\sum_{d\mid m}\mu(d)=0.
\]

This part of Route102 is exact.

### 3.2 `R`-rough integers

If every prime factor of `m` is `>R`, then the only divisor `d|m` with `d<=R` is `d=1`. Hence

\[
M_R(m)=1.
\]

For macroscopic `X` with `R=X^{o(1)}`, the standard fundamental-lemma/Buchstab regime gives order `X/log R` such integers in `[X,2X]` (indeed asymptotic density comparable to `e^{-gamma}/log R`). Thus `M_R` already has a large all-positive support before exploiting any more complicated boundary values.

### 3.3 Vanishing collar `m=ps`

Let `p>R` be prime and `1<s<=R`. Every divisor `d<=R` of `ps` is a divisor of `s`, so

\[
M_R(ps)=\sum_{d\mid s}\mu(d)=0
\]

for `s>1`. This proves the collar requested in G226.

### 3.4 Stronger fact: high prime factors are invisible to `M_R`

The same proof does **not** require `s<=R`.
For every prime `p>R` and every integer `u>=1`, any `d<=R` is not divisible by `p`, hence

\[
d\mid pu \iff d\mid u.
\]

Therefore

\[
\boxed{M_R(pu)=M_R(u)\quad(p>R).}
\]

More generally, if all prime factors of `h` exceed `R`, then

\[
M_R(hu)=M_R(u).
\]

This is a hostile point against interpreting the `ps`, `s<=R` collar too broadly. A giant prime is not usually annihilated; it is simply deleted from the `M_R` computation. Annihilation occurs only when the remaining **total-product cofactor** lies in a zero set of `M_R`.

## 4. First moment — very small, but only because of strong sign cancellation

Interchange the divisor sum:

\[
\sum_{m\le X}M_R(m)
=\sum_{d\le R}\mu(d)\left\lfloor\frac Xd\right\rfloor
=X\sum_{d\le R}\frac{\mu(d)}d+O(R).
\]

Set

\[
S_R:=\sum_{d\le R}\frac{\mu(d)}d.
\]

The classical zero-free-region form of PNT for `1/zeta(s)` gives, for some absolute `c>0`,

\[
S_R\ll \exp(-c\sqrt{\log R})
\]

(a stronger Vinogradov–Korobov shape is unnecessary here). Since

\[
\log R=(\log\log(3N))^3,
\]

we have for every fixed `A`,

\[
S_R\ll_A (\log N)^{-A}.
\]

Thus for every fixed macroscopic `X=N^theta`, `theta>0`,

\[
\boxed{\sum_{m\le X}M_R(m)\ll_A X(\log N)^{-A}.}
\]

The error `R=N^{o(1)}` is negligible against `X(log N)^{-A}`.

This looks excellent at `L^1` first-moment level, but Section 7 shows it is generated by cancellation among coefficients with linear-scale `L^2` mass. It cannot be safely converted to an absolute estimate.

## 5. Smooth weighted first moment

Let `w` be fixed compactly supported `C^1`, and put `I_w=int w(t)dt`. Then

\[
\sum_m M_R(m)w(m/X)
=\sum_{d\le R}\mu(d)\sum_k w(dk/X).
\]

Euler summation (or bounded variation) gives uniformly in `d<=R`

\[
\sum_k w(dk/X)=\frac Xd I_w+O_w(1).
\]

Hence

\[
\boxed{
\sum_m M_R(m)w(m/X)
=XI_wS_R+O_w(R)
\ll_{A,w}X(\log N)^{-A}
}
\]

for macroscopic `X`. Polylogarithmically growing derivative norms can be absorbed by choosing spare logarithmic power.

So `M_R` has excellent zero-frequency cancellation on long smooth intervals.

## 6. Progressions and rational Fourier information

These can be derived exactly from the short divisor definition; no conjecture is needed.

### 6.1 Arithmetic progression formula

For modulus `q` and residue `a`, write `g=(d,q)`. The congruence `dk=a (mod q)` is soluble iff `g|a`, and then has density `g/q` in `k`. Therefore

\[
\boxed{
\sum_{\substack{m\le X\\m\equiv a\pmod q}}M_R(m)
=\frac Xq\sum_{\substack{d\le R\\(d,q)\mid a}}
\mu(d)\frac{(d,q)}d+O(R).
}
\]

For `(a,q)=1` this simplifies to

\[
\boxed{
\sum_{\substack{m\le X\\m\equiv a\pmod q}}M_R(m)
=\frac Xq\sum_{\substack{d\le R\\(d,q)=1}}\frac{\mu(d)}d+O(R).
}
\]

For fixed or sufficiently small `q`, the truncated reciprocal Möbius sum with finitely many Euler factors removed again has arbitrary-log decay. This is **not** a polynomial-modulus Bombieri–Vinogradov theorem for `M_R`: as `q` grows, both the removed Euler factors and the raw `O(R)` error must be tracked, and the formula alone gives no uniform large-modulus saving.

### 6.2 Rational Fourier phase

For `(a,q)=1`,

\[
F_R(X;a/q):=\sum_{m\le X}M_R(m)e(am/q)
=\sum_{d\le R}\mu(d)\sum_{k\le X/d}e(adk/q).
\]

The inner progression has nonzero mean exactly when `q|d`. Thus

\[
\boxed{
F_R(X;a/q)
=X\sum_{\substack{d\le R\\q\mid d}}\frac{\mu(d)}d+O(qR).
}
\]

If `q<=R` is squarefree, the main term is

\[
X\frac{\mu(q)}q
\sum_{\substack{e\le R/q\\(e,q)=1}}\frac{\mu(e)}e.
\]

If `q>R`, the main term is zero and this elementary formula leaves only `O(qR)`, generally useless for polynomial `q`.

For arbitrary real `alpha`, the exact divisor expansion gives only the elementary bound

\[
|F_R(X;\alpha)|
\le \sum_{d\le R}\min\left(\frac Xd,\frac{1}{2\|\alpha d\|}\right),
\]

unless one proves additional cancellation. Route082's Davenport theorem applies to Möbius sums, not automatically to this `M_R` coefficient after the extra `k`-sum.

**Conclusion of Sections 4–6:** zero frequency and genuinely small rational moduli are friendly; the polynomial-frequency / polynomial-modulus information needed by the high-high kernel is not supplied for free by the definition.

## 7. Second moment — the main hostile obstruction

Start from

\[
\sum_{m\le X}M_R(m)^2
=\sum_{d,e\le R}\mu(d)\mu(e)
\left\lfloor\frac{X}{[d,e]}\right\rfloor.
\]

Therefore

\[
\sum_{m\le X}M_R(m)^2
=XK(R)+O(R^2),
\]

where

\[
K(R):=\sum_{d,e\le R}\frac{\mu(d)\mu(e)}{[d,e]}.
\]

Use `(d,e)=sum_{k|d,e}phi(k)` and `1/[d,e]=(d,e)/(de)`:

\[
\boxed{
K(R)=\sum_{k\le R}\varphi(k)
\left(\sum_{\substack{d\le R\\k\mid d}}\frac{\mu(d)}d\right)^2\ge0.
}
\]

For `R/2<k<=R`, only `d=k` appears, hence

\[
K(R)\ge
\sum_{R/2<k\le R}\frac{\mu(k)^2\varphi(k)}{k^2}.
\]

Let

\[
g(k)=\mu(k)^2\frac{\varphi(k)}k.
\]

This multiplicative function has positive mean

\[
C_0=\prod_p\left(1-\frac2{p^2}+\frac1{p^3}\right)>0.
\]

Thus by partial summation

\[
\sum_{R/2<k\le R}\frac{g(k)}k
=C_0\log2+o(1),
\]

and consequently

\[
\boxed{K(R)\ge c_0>0}
\]

for all sufficiently large `R`.

Because `R^2=N^{o(1)}`, for every macroscopic `X=N^theta` we obtain

\[
\boxed{
\sum_{m\le X}M_R(m)^2\gg X.
}
\]

This is stronger than the rough-support lower bound `gg X/log R`.

For an honest elementary upper bound, discard the Möbius signs:

\[
K(R)\le\sum_{d,e\le R}\frac1{[d,e]}
=\sum_{k\le R}\frac{\varphi(k)}{k^2}
\left(\sum_{a\le R/k}\frac1a\right)^2
\ll(\log R)^3.
\]

Hence

\[
\boxed{
X\ll \sum_{m\le X}M_R(m)^2
\ll X(\log R)^3+R^2.
}
\]

With `log R=(loglog N)^3`, this is

\[
\sum_{m\le X}M_R(m)^2\ll X(\log\log N)^9+R^2.
\]

### Consequence for Cauchy / absolute values

The tiny first moment in Section 4 is therefore cancellation, not small coefficient mass. `M_R` has at least natural `sqrt X` `L^2` norm. Any strategy that takes absolute values of the `M_R` sum, or applies Cauchy before a theorem that preserves the signed `M_R` structure, discards exactly the feature that made the first moment tiny. There is no hidden logarithmic gain in `||M_R||_2` to pay for such a loss.

This is the strongest no-go found in G226.

## 8. G197 giant-prime/cofactor complement under Route102

G197 constructs a positive-density family of bad Maynard moduli of the form

\[
a=p m_0\asymp X^t,
\]

where `p` is a giant prime and `m_0=X^s` for fixed positive `s<2t-1`. Since `R=X^{o(1)}`, both `p` and generically `m_0` are much larger than `R`.

In the old coordinates the additive summand is `x=ab`. Therefore

\[
x=p(m_0b).
\]

By the exact high-prime invariance from Section 3.4,

\[
\boxed{M_R(x)=M_R(m_0b),}
\]

not zero in general.

The Route102 vanishing collar would require the **total-product cofactor** `m_0b` to fall in a vanishing set such as `1<m_0b<=R`. But in the G197 geometry `b` is itself polynomial-scale and `m_0b>>R`.

There are explicit surviving subfamilies: if `m_0b` is `R`-rough then `M_R(x)=1`. In particular a prime/semiprime giant-modulus witness together with an `R`-rough complementary factor survives the change of coordinates with positive `M_R` weight.

I do **not** claim this `R`-rough subfamily itself has positive constant density; its natural density carries a `1/log R` factor. The point needed for the audit is sharper and safer: the positive-density G197 family is **not algebraically annihilated** by Route102. The giant prime is merely removed from the coefficient, and a new theorem would have to control the total-product cofactor `m_0b`.

Thus Route102 changes the obstruction from

`modulus cofactor`

to

`total-product cofactor`.

That is a coordinate change, not a certified elimination of the complement.

## 9. Current theorem-interface tests

### 9.1 Classical Möbius Bombieri–Vinogradov

The Murty–Vatwani PDF quotes Siebert–Wolke Proposition 3 in the form

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_a\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv a\pmod q}}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

Crucially, all residue classes are allowed, but this controls an **unweighted Möbius progression**. The centered Route102 inner sum

\[
\sum_{mr+y=N}\Lambda(r)\mu(y)
\]

is an affine prime–Möbius correlation; the Möbius variable is weighted by a primality condition on the quotient `(N-y)/m`. Möbius-BV does not directly estimate it.

### 9.2 Maynard III

Direct source check of Proposition `prpstn:Zhang` confirms a factorized outer modulus `q=q_1q_2`, divisor-bounded sequences, a Siegel–Walfisz input, and the constraints including

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon}
\]

plus the Type-II length window. The source explicitly notes that `mu(n)` is a valid Siegel–Walfisz sequence.

This certifies Route097's factorable corridor, but not `M_R` as a universal outer coefficient. The hostile embedded sector `m=p>R` has

\[
M_R(p)=1.
\]

A prime outer modulus has no nontrivial prescribed two-factor split at the scales that power Maynard's post-BV gain. More importantly, the Route102 prime-prime kernel has a **second prime condition on the quotient** `s=(N-m_1r)/m_2`; it is not Maynard's one-congruence discrepancy.

### 9.3 Runbo Li 2026

The cached v6 source gives Theorem 1.1 with factorized moduli `q_1q_2`, fixed nonzero residue `a`, divisor-bounded product weights, and

\[
Q_1^2Q_2<x^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon}.
\]

This is strong structured-modulus prime distribution, but it still does not estimate the signed two-outer Route102 kernel with the quotient constrained prime. On a prime `M_R` modulus, only the trivial split `(1,p)` is available, which loses the factorization leverage in the high-high ranges. The theorem's residue is also a fixed parameter, whereas the Goldbach target `N` varies.

No certified `N/log N` closure results.

### 9.4 Yang 2026

Direct source check:

- Theorem 1.1 uses a **well-factorable** `q` weight.
- Theorem 1.2 has an arbitrary divisor-bounded `d~x^theta` coefficient but requires `0<theta<nu-epsilon`, while the other modulus factor remains well-factorable.
- The displayed bound is `ll_{epsilon,A,a}`, again with a fixed residue parameter `a`.

For the G191 prime-modulus witness in the post-BC shell, assigning a prime modulus to the arbitrary `d` slot violates `theta<nu-epsilon`; assigning it to the well-factorable slot fails the support/factorization needed for a balanced split. Nothing in Route102 alters this for the embedded `M_R(p)=1` sector.

And again the full prime-prime Route102 kernel contains an extra prime quotient condition absent from Yang's theorem.

### 9.5 Wright 2026 and Fouvry–Radziwiłł

Both primary sources organize the gain as Linnik dispersion with an **outer modulus average**

\[
\sum_{q\sim Q}|E(\alpha,\beta,M,N,q,a)|
\]

for an unbalanced multiplicative convolution, with one sequence satisfying a Siegel–Walfisz condition. Wright improves the allowable unbalanced ranges by exploiting a fixed factor in the Kloosterman denominator; it does not remove the outer modulus average.

Fouvry–Radziwiłł likewise define `Delta` as the sum of absolute discrepancies over `q~Q`; their main general estimate passes through Cauchy and a dispersion square. Wright's proof explicitly retains this structure.

The centered Route102 target is instead a fixed-Goldbach-target affine correlation

\[
\sum_m M_R(m)\sum_{mr+y=N}\Lambda(r)\mu(y),
\]

and the ordinary target is a four-variable exact equality with two prime quotient conditions. There is no direct theorem statement in either source yielding the needed pointwise `N/log N` saving while preserving the signed `M_R` coupling.

The `L^2` result of Section 7 makes an unprincipled Cauchy transplant especially dangerous: the coefficient norm itself supplies no logarithmic saving.

## 10. Embedded prime-support stress test

For every prime `p>R`,

\[
M_R(p)=1.
\]

Therefore the ordinary Route102 kernel literally contains the all-positive sub-anatomy

\[
\sum_{p_1,p_2>R}
\sum_{p_1r+p_2s=N}\Lambda(r)\Lambda(s)
\]

restricted to whatever dyadic boxes are under study (with `p_i` unweighted except by the coefficient `1`).

This observation is **not** a lower bound for the whole signed kernel, because composite `m_i` can cancel it. It is instead an interface stress test: no argument may claim that `M_R` is intrinsically oscillatory or tiny on every hard high-high modulus. The coefficient equals `+1` on a structurally hostile prime-modulus sector.

Thus any successful theorem must exploit cancellation **between different `M_R` support classes before absolute values**, not merely apply a positive/moduluswise distribution estimate.

## 11. What Route102 genuinely gains

There is one certified arithmetic simplification, but it is narrow:

- if a **total additive summand** is `x=ps` with `p>R` and `1<s<=R`, then `M_R(x)=0`;
- via Route102's recursion, `Q_R(ps)=-Lambda(s)`, hence it vanishes when `s` is not a prime power.

So Route102 exactly kills a total-product giant-prime/subpower-cofactor collar (up to the prime-power residue). This is a real structural gain.

However, it does **not** cover the G197 positive-density giant-prime modulus complement, because multiplication by the other coordinate inflates the total cofactor from `m_0` to `m_0b>>R`.

No additional macroscopic high-high region was certified from current theorems.

## 12. Exact pre-absolute identities and the theorem actually needed

The definition itself supplies the useful pre-absolute identity

\[
\boxed{
\sum_m M_R(m)F(m)
=\sum_{d\le R}\mu(d)\sum_k F(dk).
}
\]

This is where the small first moment comes from. Any future attack should preserve this signed `d<=R` sum until after a dispersion/Poisson step; replacing it by `sum |M_R(m)F(m)|` destroys the only certified cancellation.

For the ordinary high-high packet, a genuinely new target would be a **signed two-modulus dispersion theorem**, dyadically of the schematic form

\[
\sum_{m_1\sim M_1}\sum_{m_2\sim M_2}
M_R(m_1)M_R(m_2)
\Bigl(\sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s)-\text{compatible main term}\Bigr)
=o(N/\log N),
\]

uniformly in every even target `N`, without taking absolute values in `m_1,m_2` first.

For the centered packet, the corresponding new target is

\[
\sum_{m\sim M}M_R(m)
\sum_{mr+y=N}\Lambda(r)\mu(y)
=o(N/\log N)
\]

(after the correct global/main-term bookkeeping), again pointwise in `N` and with the `M_R` sign retained.

Neither target is a theorem located in Maynard III, Runbo Li 2026, Yang 2026, Wright 2026, Fouvry–Radziwiłł, or classical Möbius-BV.

## 13. Hostile verdict

**NO-GO for Route102 as a presently closing analytic compression.**

Certified positives:

1. exact algebraic recompression;
2. exact total-product collar annihilation;
3. arbitrary-log first-moment and smooth first-moment cancellation on macroscopic scales;
4. explicit small-modulus progression/rational-Fourier formulas.

Fatal/currently-open negatives:

1. `M_R` has linear-scale second moment: `sum_{m<=X}M_R(m)^2 >> X`;
2. `M_R=1` on all `R`-rough integers and in particular on every prime `p>R`;
3. the G197 giant-prime complement is not annihilated — its obstruction is moved to the total-product cofactor;
4. current BV/Maynard/Li/Yang/Wright/FR interfaces do not estimate the signed prime-prime or centered prime–Möbius Route102 kernels pointwise at the required `N/log N` scale;
5. Cauchy/absolute values erase the only certified `M_R` cancellation and are not paid for by a small `L^2` norm.

Hence Route102 is, at present, a **useful coordinate change and theorem-target generator**, not a proof-closing analytic saving. Goldbach remains **OPEN**.
