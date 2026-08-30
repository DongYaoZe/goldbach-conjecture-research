# G413 TRACE — cross-line permutation / first-crossing selector for the reflected Möbius tree

Date: 2026-08-30
Durable child: `goldbach-g413-260830`
Logical session: `s_40cc77729f1be66a811346cb`

## 0. Protocol, scope, and provenance

Task: test whether the G395/G400/G401 permutation/first-crossing idea can simplify the Route167 **plain-Möbius** low-prime recursion after Route166, without importing the H5 `kappa=mu*mu` theorem attachment by analogy.

Hard scope respected:

- only `outputs/G413` was written in the Goldbach workspace;
- no Lean/lake command;
- no push;
- Goldbach remains open;
- H5 `kappa` and Route106 reflected plain `mu` anatomies kept distinct.

Fresh Goal-mode Local Shell logical session was started and then bound normally:

`goldbach-g413-260830 session=s_40cc77729f1be66a811346cb`.

Read inputs and SHA-256:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G413.md` — `5112386bc37916f2877b0dbccc59c54a9facbf7e1e880c77bcffce82f1c430cb`.
- Route166 — `a80f4758c6315be6c2cbfad2c2ec60d64f3fb0275656c61ff6290330f995e778`.
- Route167 — `820d3dd93e18838c68c57ca942469d0cfe58a5c74e3417c9bf82bf400595dbac`.
- Route168 — `61432c9e2a3699c449a54ff4c12de47c996a3eb0988d512795e2cbb6002bd27c`.
- G395 RESULT — `b51a3733cf3378deb25146d4c83c887c5a719a577f6caeecb18919fe4ebfb719`.
- G400 RESULT — `b28be4998b92fb8d04302a1b46179d9ed70c33ddea3cee9210adc43c138e5758`.
- G401 RESULT — `76e30b888a5add986d902d2d603d47289a0c3f1a62cbc614e40a1e3d12e66a16`.
- G56 RESULT — `38e095702b32b28521e7888e4210fd925027daa5fbf62e839eb2c197e31d37eb`.
- Bettin–Chandee primary TeX cached in G56 — `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.
- Murty–Vatwani cached primary text containing Proposition 3 (Siebert–Wolke Möbius BV) — `3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

Primary interface checks made directly:

1. Bettin–Chandee Theorem `thm:boundTri` explicitly permits arbitrary complex one-variable coefficient sequences and its perturbation remark permits the smooth flat phase used in the Route166/G56 normalization.
2. Murty–Vatwani Proposition 3 is the maximal all-residue statement for the **plain Möbius function** `mu(n)`; it does not by itself license an arbitrary reweighted Möbius sequence.

This distinction is central below.

---

## 1. What the Route167 ordered weights really are

For squarefree `y>1`, Route167 iterates

\[
\mu(y)=-\sum_{q\mid y,\ q\text{ prime}}
\frac{\log q}{\log y}\mu(y/q).
\]

For an ordered branch

\[
q_1,\ldots,q_j,s
\]

with each `q_i<=R` and the first high prime `s>R`, the positive magnitude of the branch weight is

\[
\prod_{i=1}^{j}
\frac{\log q_i}{\log(y/q_1\cdots q_{i-1})}
\cdot
\frac{\log s}{\log(y/q_1\cdots q_j)}.
\tag{T1}
\]

This is exactly the probability of drawing prime factors **without replacement with rates `log p`**. In probability language it is a Plackett–Luce / exponential-race ordering with rate `log p` for the prime `p`.

Therefore Route167's grouped `A_j(c;y)` is not the same as G395's uniform-permutation weight. It is the unordered-prefix probability induced by this `log p` size-biased ordering.

This prevents an invalid direct H5 transplant, but gives a better exact symmetrization tailored to the actual recursion.

---

## 2. Exact collapse of the entire low-prefix tree

Put

\[
\mathcal H_R(y)=\{p\mid y:p>R\},
\qquad
H_R(n):=\prod_{p\mid n,\ p>R}p,
\]

with `H_R(n)=1` when there is no high prime.

Assume `mathcal H_R(y)` is nonempty. In a weighted random ordering with rates `log p`, the relative order restricted to the high primes is again a weighted ordering with the same rates. Hence the probability that a given `s in mathcal H_R(y)` is the **first high prime** equals

\[
\boxed{
\frac{\log s}{\sum_{r\mid y,\ r>R}\log r}.
}
\tag{T2}
\]

All low primes that occurred before `s` have disappeared from this formula.

Writing `y=sL`, squarefreeness gives `mu(y)=-mu(L)` and

\[
\sum_{r\mid y,\ r>R}\log r
=\log s+\log H_R(L).
\]

Thus the complete ordered Route167 high-exit tree, summed over **all possible low-prefix depths**, has the exact deterministic form

\[
\boxed{
\mu(y)1_{\mathcal H_R(y)\ne\varnothing}
=-\sum_{\substack{s\mid y\\s>R\text{ prime}}}
\mu(y/s)
\frac{\log s}{\log(sH_R(y/s))}.
}
\tag{T3}
\]

No `c|L` condition survives.

This is already an exact answer to the task's prefix question: the Route167 prefix CRT is **not combinatorially intrinsic**.

---

## 3. Scalar separation: one prime coefficient × one residual coefficient

Use

\[
\frac{1}{\log(sH)}=\int_0^\infty (sH)^{-u}\,du.
\]

Then (T3) becomes

\[
\boxed{
\mu(y)1_{\mathcal H_R(y)\ne\varnothing}
=-\int_0^\infty
\sum_{\substack{sL=y\\s>R\text{ prime}}}
\underbrace{(\log s)s^{-u}}_{a_u(s)}
\underbrace{\mu(L)H_R(L)^{-u}}_{b_u(L)}
\,du.
}
\tag{T4}
\]

For every fixed `u>=0`, the two arithmetic weights are one-variable sequences.

Norm ledger:

\[
|b_u(L)|\le1,
\qquad
\|b_u\|_2\le \#\{L\text{ in the dyadic block}\}^{1/2}.
\tag{T5}
\]

On a dyadic prime block `s~S`,

\[
\|a_u\|_\infty\le \log(2S)S^{-u}.
\]

The complete continuous family has constant `L^1` mass:

\[
\boxed{
\int_0^\infty \log(2S)S^{-u}\,du
=\frac{\log(2S)}{\log S}
=1+O(1/\log S).
}
\tag{T6}
\]

Thus there is no polynomial, `R^j`, or even logarithmically growing parameter-family restoration.

For smooth dyadic prime weights, Abel/variation is equally harmless: `x -> (log x)x^{-u}` has total dyadic variation `O(log(2S)S^{-u})`, uniformly in `u` after integration.

---

## 4. Uniform-permutation G395 analogue: useful, but analytically weaker here

If the prime factors are ordered uniformly rather than with the Route167 `log p` rates, summing all low prefixes gives the exact identity

\[
\boxed{
\mu(y)1_{\mathcal H_R(y)\ne\varnothing}
=-\int_0^1
\sum_{\substack{sL=y\\s>R\text{ prime}}}
\mu(L)t^{\omega_{>R}(L)}\,dt.
}
\tag{T7}
\]

Equivalently, conditioned on `y`, each high prime is first with probability `1/omega_{>R}(y)`.

This also removes `c|L` and gives one-variable coefficients. However

\[
\sum_n \mu(n)t^{\omega_{>R}(n)}n^{-z}
=\prod_{p\le R}(1-p^{-z})
\prod_{p>R}(1-tp^{-z}),
\]

which is not the same shifted plain-Möbius interface as (T4). Therefore G413 does **not** use the uniform selector for the analytic attachment. It is an exact combinatorial comparison only.

The actual Route167 size-biased ordering is strictly better matched to the plain-Möbius theorem interface.

---

## 5. New weighted Möbius-BV lemma for `b_u`

The apparent remaining problem in (T4) is that Murty–Vatwani Proposition 3 is stated for `mu`, not for

\[
b_u(n)=\mu(n)H_R(n)^{-u}.
\]

But this particular weight has an exact low-prime correction of a shifted Möbius sequence.

Let

\[
a_u(n):=\mu(n)n^{-u}.
\]

Its Dirichlet series is `1/zeta(s+u)`. Direct Euler-factor comparison gives

\[
\sum_{n\ge1}\frac{b_u(n)}{n^s}
=
\prod_{p\le R}(1-p^{-s})
\prod_{p>R}(1-p^{-s-u})
=\zeta(s+u)^{-1}C_{R,u}(s),
\tag{T8}
\]

where

\[
C_{R,u}(s)=
\prod_{p\le R}
\frac{1-p^{-s}}{1-p^{-s-u}}.
\]

Write `c_{R,u}` for its Dirichlet coefficients. Then

\[
\boxed{b_u=a_u*c_{R,u}}
\tag{T9}
\]

as an ordinary Dirichlet convolution, and locally for `p<=R`, `k>=1`,

\[
\boxed{
c_{R,u}(p^k)
=p^{-ku}-p^{-(k-1)u}
=-(1-p^{-u})p^{-(k-1)u},
}
\tag{T10}
\]

while `c_{R,u}(p^k)=0` for `p>R`.

The local harmonic mass is uniform in `u`:

\[
\sum_{k\ge1}
\frac{(k+1)|c_{R,u}(p^k)|}{p^k}
\ll \frac1p.
\]

Hence by the classical reciprocal-prime estimate

\[
\boxed{
\sum_{r\ge1}
\frac{|c_{R,u}(r)|\tau(r)}r
\ll (\log R)^C,
}
\tag{T11}
\]

uniformly for `u>=0`.

### Long correction factors

Let the long reflected variable have a fixed macroscopic dyadic scale

\[
X=N^{\xi+o(1)},\qquad \xi>0.
\]

Split (T9) at `r<=X^{1/2}`.

For `r<=X^{1/2}`, the inner `m`-length is at least `X^{1/2}`. Every effective Route166 principal modulus is at most `R=N^{o(1)}`, so for large `N`

\[
R\ll (X/r)^{1/2}(\log N)^{-B}.
\]

The congruence `rm=a (mod q)` reduces, when compatible, to one residue class modulo

\[
q/(q,r).
\]

For fixed `r`, the map from `q` to the reduced modulus has multiplicity at most `tau(r)`. Therefore Murty–Vatwani Proposition 3 applies to the complete reduced-modulus family.

The extra dyadic weight `m^{-u}` is monotone. Abel summation costs at most its dyadic sup/variation and introduces no factor growing with `u`. Consequently, for every requested `A`, the small-`r` part is

\[
\ll_A
X(\log N)^{-A}
\sum_r\frac{|c_{R,u}(r)|\tau(r)}r,
\]

which is arbitrary-log small after (T11), requesting spare powers in Proposition 3.

For `r>X^{1/2}`, use Rankin with

\[
\eta=1/\log R.
\]

Since `p^eta<=e` for `p<=R`, the Euler product for

\[
\sum |c_{R,u}(r)|\tau(r)r^{-1+\eta}
\]

is only a fixed power of `log R`. Hence

\[
\boxed{
\sum_{r>X^{1/2}}
\frac{|c_{R,u}(r)|\tau(r)}r
\ll
\exp\!\left(-c_\xi\frac{\log N}{\log R}\right)
(\log R)^C.
}
\tag{T12}
\]

This beats every fixed power of `log N`, uniformly in `u`. Even restoring the crude complete low-modulus count `R` on this tail is harmless.

Therefore G413 obtains the following theorem-facing lemma.

### Lemma G413.B — shifted-highpart Möbius BV

On every fixed macroscopic dyadic scale `X=N^{xi+o(1)}`, uniformly for `u>=0`,

\[
\boxed{
\sum_{q\le R}
\max_{a\bmod q}
\max_{Y\le 2X}
\left|
\sum_{\substack{X<n\le Y\\n\equiv a\ (q)}}
\mu(n)H_R(n)^{-u}
\right|
\ll_{A,\xi}
\frac{X}{(\log N)^A}
}
\tag{T13}
\]

for every fixed `A`, after increasing the source BV exponent by a fixed amount. The same holds for the smooth dyadic forms used by Route166.

This is proved from plain-`mu` Proposition 3 plus (T9)–(T12); it is not an assumed generalized BV theorem.

---

## 6. The true all-low branch is already negligible

The full first-high collapse has no finite-depth remainder. Its only combinatorial complement is the genuine all-low set

\[
P^+(y)\le R.
\]

On the fixed macroscopic Route167 support `y~X=N^{xi+o(1)}`, Rankin with `eta=1/log R` gives, even for all squarefree `R`-smooth integers,

\[
\begin{aligned}
\#\{y\le2X:\mu^2(y)=1,\ P^+(y)\le R\}
&\le (2X)^{1-\eta}
\prod_{p\le R}(1+p^{-1+\eta})\\
&\ll
X\exp\!\left(-c_\xi\frac{\log N}{\log R}\right)
(\log R)^C.
\end{aligned}
\tag{T14}
\]

Since `log R=(loglog N)^3`, this is `O_A(X log^{-A}N)` for every fixed `A`.

In the Route166/167 equation, for each fixed `(d,y)` with `d<=R`, the integer `(N-y)/d<N` has at most one prime divisor `p>sqrt N`, and then `b` is determined. Therefore multiplying (T14) by the complete `d<=R` family and inherited polylogarithmic weights still gives

\[
\boxed{
\mathcal C_{\rm true\ all-low}
=O_A(N(\log N)^{-A}).
}
\tag{T15}
\]

This is an independent replacement for the depth-`k` all-low lemma when one uses the global first-high selector.

### Fixed finite depth does not work probabilistically

A useful warning: if there are `ell` low primes and exactly one high prime, a uniform random permutation has no high prime among its first `k` positions with exact probability

\[
\boxed{
\frac{(\ell)_k}{(\ell+1)_k}
=\frac{\ell+1-k}{\ell+1}.
}
\tag{T16}
\]

For every fixed `k`, this tends to one as `ell->infinity`. Therefore **random expectation at fixed depth is not itself a replacement for Route167's analytic depth contraction**. The gain comes from summing the whole first-high tree exactly, not from probabilistically truncating it.

---

## 7. Route166 off-zero / endpoint compatibility

At fixed `u`, the symmetrized high-exit equation is literally

\[
\boxed{dpb+sL=N}
\tag{T17}
\]

with no prefix selector, coefficient `mu(d)a_u(s)b_u(L)`, and the same inherited smooth full-`Q_R` weights.

### Principal

Route166 used aggregate maximal all-residue Möbius-BV before paired Cauchy. Lemma G413.B gives the same arbitrary-log principal estimate for `b_u`, uniformly in the scalar parameter.

### Paired Cauchy and diagonal

After the principal removal, the certified Route166 long-variable Cauchy uses the Möbius coefficient only through its absolute/L2 size. Since `|b_u|<=1`, the diagonal is no larger than Route166's original diagonal. There is no `lcm(c,d_1,d_2)` because `c` has disappeared; the modulus is again the Route166 `[d_1,d_2]` geometry.

### Off-zero BC

The final Bettin–Chandee theorem permits arbitrary complex one-variable coefficients. Thus the bounded residual coefficient does not create a new theorem hypothesis. More importantly, the noncoprime three-modulus prefix CRT from Route167 is absent. The off-zero CRT is exactly the already-certified Route166 one involving only `d_1,d_2,s_1,s_2` and fixed `N`.

### Squarefree repair

For `s>R`, `s not| m`,

\[
\boxed{
b_u(sm)=-s^{-u}b_u(m).}
\tag{T18}
\]

Hence the Route166 `s^2` secondary correction gains an extra factor `s^{-u}` (and the combined prime coefficient gains `s^{-2u}`), never worsening its absolute estimate. The `O(NR/S^2)` two-level remainder is coefficient-blind and unchanged.

### Continuous parameter restoration

Equation (T6) shows the full `u`-family costs `O(1)` on each dyadic prime block. No positive exponent is restored.

### Exact exponent region

Therefore the symmetrization introduces **no new fixed-power inequality**. Subject to hostile duplication of this attachment, the Route166 strict region remains exactly

\[
\boxed{33\alpha+36\nu<17,}
\qquad
\boxed{\alpha+\nu<8/15}
\tag{T19}
\]

for `s=N^nu`, `nu>0`, and the literal subpower endpoint remains the certified pointwise range

\[
\boxed{s>R}
\tag{T20}
\]

on compact `1/2<alpha<17/33` cells.

Relative to one first-level prime peel, summing the complete low recursion can enlarge logarithmic normalizations by at most `log N/log S`; at `S~R` this is still only a fixed ordinary-log loss, absorbed by Route166's arbitrary-log reserve. It changes no exponent in (T19).

---

## 8. The G395 product-threshold selector on plain mu

For comparison, the G395 first-product-crossing identity itself also transfers algebraically to squarefree plain `mu`.

For threshold `Y`, first-crossing divisor `d`, `e=y/d`, `r=omega(d)`, and

\[
C_Y(d)=\#\{p\mid d:d/p\le Y<d\},
\]

one has exactly

\[
\boxed{
\mu(y)=
\sum_{r\ge1}
\sum_{de=y\atop(d,e)=1}
\left[\mu(d)\frac{C_Y(d)}r\right]
\left[\mu(e)\binom{r+\omega(e)}r^{-1}\right].
}
\tag{T21}
\]

Both one-variable coefficients have sup norm at most one.

However this selector does **not** solve the Route167 low/high classification. A product of low primes can cross `Y` before any prime `>R` is seen. The exact checker gives the concrete example

`{2,3,5,101}`, `Y=20`: in `6/24` permutations the first product crossing occurs on a low prime.

Therefore a product threshold either leaves a substantial low-crossing remainder or must be chosen from residual-dependent prime anatomy, which loses the clean fixed theorem interface. The first-**high** symmetrization (T3) is the relevant cross-line mechanism.

---

## 9. Exact finite checks

Created:

- `outputs/G413/checker.py`
- `outputs/G413/checker.txt`

`checker.py` independently verifies:

1. uniform first-high event counts and `1/h` collapse;
2. generic size-biased/Plackett–Luce first-high probability using exact rational rates;
3. the fixed-depth one-high tail formula (T16);
4. the plain-`mu` G395 product-first-crossing partition (T21);
5. the exact convolution (T9) for `u=1`, `R=5`, all `n<=1000`;
6. the explicit low-only product-crossing example.

Recorded output:

```text
uniform first-high permutation identity: PASS
size-biased/Plackett-Luce first-high collapse: PASS
fixed-depth one-high tail formula: PASS
plain-mu product first-crossing identity: PASS
weighted-Mobius low-prime correction convolution (u=1): PASS
low-only product crossing example count: 6/24
ALL G413 EXACT CHECKS PASSED
```

These are algebraic diagnostics, not finite evidence for Goldbach.

---

## 10. Research classification

- Route167 `A_j` = log-size-biased permutation prefixes: **proved exact interpretation**.
- Complete first-high collapse (T3): **proved lemma**.
- Scalar one-variable separation (T4): **proved lemma**.
- Uniform G395-style first-high identity (T7): **proved lemma, not chosen for analytic attachment**.
- Fixed-depth random truncation uniformly small: **NO; exact counterformula (T16)**.
- True all-low branch on macroscopic support: **proved arbitrary-log negligible** by Rankin + giant-prime uniqueness.
- Weighted Möbius BV Lemma G413.B: **proved from Murty–Vatwani Proposition 3 + exact low-prime convolution**.
- Prefix `c|L` / three-modulus CRT necessary: **NO; removed exactly before theorem application**.
- Route166 exponent polygon enlarged: **NO**.
- Same Route166 polygon and literal `s>R` endpoint after symmetrization: **candidate theorem attachment, source-compatible and exponent-neutral; independent hostile duplication still required before parent promotion**.
- Pure Route167 low-prefix obstruction inside already-certified Route166 cells: **candidate breakthrough: eliminated by the prefix-free first-high representation + G413.B, pending hostile duplication of the end-to-end Route166 off-zero attachment**.
- High prime cells outside Route166's existing positive-power polygon: **still open**.
- H5 `kappa` conclusions: **unchanged; no transfer claimed**.
- Goldbach: **OPEN**.
