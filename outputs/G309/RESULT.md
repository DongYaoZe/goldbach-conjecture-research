# G309 RESULT — the global signed slope family compresses exactly to the fixed-target prime–Möbius face

Date: 2026-08-30
Durable child: `goldbach-g309-260830`
Logical session: `s_be1ab907d5827851cbbf5bd5`

## Verdict

**Negative certificate, with one exact reusable compression lemma.**

The requested cross-`b` cancellation can be exposed **before any Cauchy inequality and without localizing `b`**. However, it does not create a new long averaging family. It is exactly the divisor identity

\[
\boxed{\mu*\log=\Lambda.}
\]

Let

\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3),
\qquad
Q=N^{1/2}L^{-B},
\]

where `B` is chosen with enough spare logarithms for the maximal Möbius Bombieri–Vinogradov theorem used in Route111. For the whole post-collar signed slope aggregate

\[
\mathcal R_Q(N)
:=
\sum_{b\ge2}(\log b)
\sum_{\substack{a>Q\\ab<N-R}}
\mu(a)\mu(N-ab),
\]

one has, for every fixed `A>0` after choosing `B=B(A)` sufficiently large,

\[
\boxed{
\mathcal R_Q(N)
=
\sum_{1\le y<N}\mu(y)\Lambda(N-y)
+O_A(NL^{-A})+O(RL).
}
\tag{G309.1}
\]

Since `RL=o(N/L)`, the nonlocalized H1 slope aggregate is, at the theorem scale, the `q=1` H2 reflected prime–Möbius face. Thus the full slope summation does reveal cancellation, but the exact result of that cancellation is **prime compression**, not a new oscillatory slope average.

Fourier and Mellin transforms confirm this same obstruction. Current MRTTZ/MTW polynomial-uniformity theorems do not fit the surviving fixed-target convolution because their polynomial forms share a common additive shift `n` with coefficient `1`, whereas the G309 geometry contains `N-bn`, whose coefficient of the putative common shift varies with the parameter `b`.

Goldbach remains **OPEN**.

---

## Averaging source

The only averaging source created by keeping all slopes together is the exact divisor family at a fixed product

\[
x=ab.
\]

Define

\[
F_Q(x)=\sum_{\substack{a\mid x\\a>Q}}\mu(a)\log(x/a),
\qquad
G_Q(x)=\sum_{\substack{a\mid x\\a\le Q}}\mu(a)\log(x/a).
\]

Changing variables from `(a,b)` to the product `x=ab` gives

\[
\mathcal R_Q(N)
=
\sum_{\substack{x+y=N\\y>R}}F_Q(x)\mu(y).
\tag{G309.2}
\]

Now the whole signed divisor family satisfies

\[
F_Q(x)+G_Q(x)
=\sum_{a\mid x}\mu(a)\log(x/a)
=\Lambda(x).
\tag{G309.3}
\]

Hence

\[
F_Q(x)=\Lambda(x)-G_Q(x).
\]

This is the exact source and exact output of the cross-slope cancellation. The cancellation is **within all divisor representations of one product `x`**, not an independent oscillation across a macroscopic set of slopes after the product has been fixed.

The low-`a` term is

\[
\sum_{\substack{x+y=N\\y>R}}G_Q(x)\mu(y)
=
\sum_{a\le Q}\mu(a)
\sum_{\substack{b\ge1\\ab<N-R}}(\log b)\mu(N-ab).
\tag{G309.4}
\]

For each fixed `a`, Abel summation costs `O(L)` times a maximal Möbius progression sum in the residue class `N mod a`. Murty–Vatwani Proposition 3 averages these maximal progression errors over **all** moduli `a<=Q` and all residue classes. With one spare logarithm it gives

\[
\boxed{
\sum_{\substack{x+y=N\\y>R}}G_Q(x)\mu(y)
=O_A(NL^{-A}).
}
\tag{G309.5}
\]

No dyadic `b` family count is lost because the complete slope family was reassembled exactly before the analytic estimate.

---

## Fixed-N audit

The even integer `N` remains fixed throughout.

1. In the exact identities (G309.2)--(G309.4), `N` is merely the fixed additive target. No target averaging is introduced.
2. The only external theorem used in proving (G309.5), Murty–Vatwani Proposition 3, maximizes over every residue class modulo each modulus and over every endpoint. Therefore the residue class `N mod a` may depend adversarially on the fixed target.
3. Extending the prime–Möbius convolution from `y>R` to all `1<=y<N` costs at most
   \[
   R\log N=o(N/\log N),
   \]
   so no endpoint is hidden.
4. There is no gcd layer or Poisson zero mode in the compression lemma itself: (G309.2) is a coefficientwise finite regrouping of all divisor pairs.

The surviving term

\[
\sum_{y<N}\mu(y)\Lambda(N-y)
\tag{G309.6}
\]

is exactly the fixed-target reflected prime–Möbius correlation represented by the `q=1` atom in Route118/121. Thus G309 does not evade the every-target quantifier by averaging slopes.

---

## Quantitative ledger

### 1. Exact low-a collar cost

For fixed `a`, after `n=N-ab`, the weight

\[
w_a(n)=\log\frac{N-n}{a}
\]

has endpoint size plus total variation `O(L)`. Therefore

\[
\left|
\sum_{ab<N-R}(\log b)\mu(N-ab)
\right|
\ll
L\max_{t\le N}
\left|
\sum_{\substack{n\le t\\n\equiv N\pmod a}}\mu(n)
\right|.
\]

Summing `a<=Q` and invoking Murty–Vatwani with a spare logarithm gives (G309.5). There is no extra `sqrt N`, number-of-slopes, dyadic-box or divisor-family factor.

### 2. Endpoint

The omitted `y<=R` prime–Möbius terms satisfy

\[
\left|
\sum_{y\le R}\mu(y)\Lambda(N-y)
\right|
\le RL.
\]

Because `R=N^{o(1)}`, this is `o(N/L)`.

### 3. Fourier norm loss

With finite transforms

\[
\widehat f(\alpha)=\sum_{n<N}f(n)e(n\alpha),
\]

(G309.1) becomes, up to negligible collar/endpoints,

\[
\int_0^1
\widehat\Lambda(\alpha)\widehat\mu(\alpha)e(-N\alpha)
\,d\alpha.
\tag{G309.7}
\]

Elementary Parseval/Cauchy gives

\[
\|\widehat\Lambda\|_2
\le \sqrt N\,L,
\qquad
\|\widehat\mu\|_2\le\sqrt N,
\]

and therefore only

\[
\boxed{O(NL),}
\]

whereas the target is `o(N/L)`. This loses at least `L^2`.

Even a uniform Möbius exponential-sum estimate of arbitrary fixed logarithmic strength does not fix the power mismatch if used coefficient-blindly: combining

\[
\sup_\alpha|\widehat\mu(\alpha)|\ll_C NL^{-C}
\]

with `||Lambda_hat||_1<=sqrt N L` gives at best

\[
N^{3/2}L^{1-C},
\]

whose ratio to `N/L` tends to infinity for every fixed `C`.

Thus ordinary one-dimensional Fourier norm technology is quantitatively insufficient after the exact compression.

### 4. Mellin profile

For `Re s>1`, the full slope/divisor coefficient has Dirichlet series

\[
\left(\sum_a\frac{\mu(a)}{a^s}\right)
\left(\sum_b\frac{\log b}{b^s}\right)
=
-\frac{\zeta'(s)}{\zeta(s)}.
\tag{G309.8}
\]

This is the Dirichlet series of `Lambda`. Near `s=1` it has the prime pole, not a selector-style zero. For the high-`a` part one has exactly

\[
\left(\sum_{a>Q}\frac{\mu(a)}{a^s}\right)(-\zeta'(s))
=
-\frac{\zeta'(s)}{\zeta(s)}
-
\left(\sum_{a\le Q}\frac{\mu(a)}{a^s}\right)(-\zeta'(s)),
\]

which is simply the Mellin form of `F_Q=Lambda-G_Q`.

Hence Mellin exposes the same compression but no small harmonic moment.

---

## Fourier / Mellin / reciprocity verdict

### Fourier

**Cross-`b` cancellation is exposed, but the transform sees exactly the fixed-target prime–Möbius convolution (G309.7).** There is no remaining slope variable to which a large sieve or signed slope theorem can apply.

### Mellin

**The full slope family diagonalizes to `-zeta'/zeta`, i.e. to the prime weight.** Its singularity at `s=1` is a pole, not a cancellation zero. Mellin therefore explains why the global slope family does not behave like the Route120 selector coefficient.

### Additive reciprocity

If one first reassembles all `ab=x`, reciprocity never appears because the slope family has already become `Lambda(x)`. If one instead gcd-splits, localizes scales and performs Poisson/reciprocity before full reassembly, one enters the existing Route124/125 architectures. Those can produce genuine new reciprocal-frequency families in certain localized regions, but they are not estimates for the one global nonlocalized slope aggregate demanded by G309.

Ordinary dispersion in `b` is intentionally not used: squaring creates a positive `(b_1,b_2)` second moment and falls under Route126's positive-quadraticization/b=2 guardrail.

---

## Primary-source ledger

### External theorem used

**M. Ram Murty and Akshaa Vatwani, _A remark on a conjecture of Chowla_, J. Ramanujan Math. Soc. 33(2) (2018), 111–123. Proposition 3, p.115.** The primary PDF page was rendered and visually checked.

The proposition states that for every `A>0` there is `B>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv a\pmod q}}\mu(n)
\right|
\ll_A \frac{x}{(\log x)^A}.
\]

Audit:

- coefficient: Möbius exactly;
- residues: **all** residue classes, primitive and nonprimitive alike;
- averaging: modulus `q`;
- endpoint: maximal over `y<=x`;
- fixed target: legal because the theorem maximizes over the residue class, so `a=N mod q` is permitted for each prescribed `N`;
- range: square root divided by a sufficiently large logarithmic power.

This is the only external theorem used to prove (G309.1).

### MRTTZ near-miss

**K. Matomäki, M. Radziwiłł, T. Tao, J. Teräväinen, T. Ziegler, _Higher uniformity of bounded multiplicative functions in short intervals on average_, Theorem 1.10 p.10 and Theorem 1.12 p.11 of the primary arXiv:2007.15644v3 PDF.**

Theorem 1.10 controls averages of

\[
\lambda(n+P_1(\mathbf m))\cdots\lambda(n+P_k(\mathbf m))
\]

with a macroscopic common additive shift `n` and an outer polynomial-parameter average. Theorem 1.12 allows one Liouville factor together with von Mangoldt factors, still in the same common-shift architecture.

There is no residue-class primitivity issue. The mismatch is geometric and quantifier-level: `N-ba` cannot be represented as `n+P(b)` after taking `n=a`, because its coefficient on `n` is `-b`; taking `n=N` freezes away the theorem's indispensable common-shift average.

### MTW quantitative near-miss

**L. Matthiesen, J. Teräväinen, M. Wang, _Quantitative asymptotics for polynomial patterns in the primes_, arXiv:2405.12190v2. Theorems 1.1/1.2 on primary PDF pp.2–3; Proposition 3.1 on p.6.**

Proposition 3.1 is the closest interface. It allows an arbitrary bounded weight `theta(m)` and controls

\[
N^{-d-1}\sum_{n,m}
\theta(m)f_0(n)\prod_j f_j(n+P_j(m))
\]

by a Gowers norm. Thus the normalized `log b` weight itself is legal in principle. But every polynomial value still has the common-shift form `n+P_j(m)` with parameter-independent coefficient `1` on `n`. The target `N-bn` is outside this form. The proposition also averages over the common shift; it is not an every-fixed-fiber theorem.

Therefore neither the qualitative nor quantitative current common-shift polynomial theorem matches (G309.6).

---

## Reusable statement

### Nonlocalized slope compression lemma

Let `N` be a sufficiently large fixed even integer, set

\[
R=\exp((\log\log(3N))^3),
\]

and let

\[
Q=N^{1/2}(\log N)^{-B}
\]

with `B` chosen sufficiently large in terms of a desired fixed `A`. Then

\[
\sum_{b\ge2}(\log b)
\sum_{\substack{a>Q\\ab<N-R}}
\mu(a)\mu(N-ab)
=
\sum_{y<N}\mu(y)\Lambda(N-y)
+O_A(N(\log N)^{-A})+O(R\log N).
\]

**Proof interface.** Reassemble by `x=ab`; use `mu*log=Lambda`; the complementary `a<=Q` part is a single maximal all-residue Möbius-BV modulus sum after Abel summation; restore `y<=R` by the trivial `R log N` endpoint bound.

**Interpretation.** Any global signed-slope strategy that uses only the complete divisor cancellation in `b` and remains prior to Cauchy does not create a third theorem-facing family: it converts H1 directly to H2.

This is not a theorem that H3 is impossible. A genuinely new H3 route must exploit additional structure before or after this compression that is not equivalent to ordinary slope localization, positive dispersion, or the fixed common-shift polynomial interfaces audited above.

---

## Goldbach

**OPEN.** G309 identifies an exact no-new-family compression and a current theorem mismatch; it does not estimate the surviving fixed-target prime–Möbius correlation at `o(N/log N)`.
