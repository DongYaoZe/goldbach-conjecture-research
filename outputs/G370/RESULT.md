# G370 RESULT — hostile hardness certificate for the all-small balanced multilinear core

Date: 2026-08-30  
Durable child: `goldbach-g370-260830`  
Logical session: `s_b5eee8e3f89c90190c4717cd`

## Verdict

**[proved structural no-go + corrected scope + exact weaker theorem target]**

G356's positive structural lemma survives hostile checking: in the primitive Route139 all-small sector, every sufficiently large squarefree core `u~M>A` with

\[
P^+(u)<A^{1/2}
\]

admits a deterministic balanced factorization

\[
\boxed{u=de,\qquad u^{1/3}\le d,e\le u^{2/3},\qquad(d,e)=1,}
\]

and

\[
\boxed{\kappa(u)=\kappa(d)\kappa(e),\qquad \kappa=\mu*\mu.}
\]

But the factorization does **not** by itself produce a usable ordinary separated theorem. The exact selector choosing `(d,e)` is coupled to the complete prime anatomy of `u=de`, and even under the optimistic fantasy that this selector separates at zero cost, coefficient-blind finite Fourier orthogonality gives only

\[
\boxed{A^{3/2}M^{1/2}N^{o(1)}}.
\]

With `A=N^alpha`, `M=N^beta`, this requires

\[
\boxed{3\alpha+\beta<2.}
\]

At the H5 root `alpha=1/2`, it requires `beta<1/2` and hence misses the whole post-Route135 exterior `beta>10/19`. At the two benchmark points,

\[
\beta=10/19\Rightarrow N^{77/76+o(1)},
\qquad
\beta=13/24\Rightarrow N^{49/48+o(1)}.
\]

The hostile audit adds a more precise no-free-lunch statement than G356:

1. If one **keeps the exact canonical balanced selector**, then the convolution endpoints `d=1` and `e=1` are absent. Therefore it is false to claim that *every* `d/e`-localized theorem automatically implies the old hard atom.
2. If one relaxes the selector back to the ordinary complete factorization `kappa=mu*mu`, or asks for uniformity over a multiplier class whose linear span contains `1_{d=1}` or `1_{e=1}`, then the endpoint returns **exactly**. In physical Route125 variables the `d=1` cell is a fixed-target two-Mobius log-lift correlation.
3. After the complete unrestricted `m/f` divisor packet is recombined, that endpoint coefficient is exactly
   \[
   -\Lambda(y)/\log y,
   \]
   so a globally localization-stable version contains a prime-Mobius / Goldbach-strength face. Inside the restricted all-small sector one gets a truncated divisor coefficient instead, so this global conclusion must not be attributed to the exact canonical all-small packet.

Hence the balanced all-small core is **not killed**, but neither is it proved equivalent to Goldbach once its canonical selector is retained. The weakest honest escape is a theorem for the **one exact selector-coupled signed multilinear reciprocal aggregate**, with no ordinary selector-removal/localization-uniformity promise.

Goldbach remains **OPEN**.

---

## 1. Exact all-small recombination: the prime peel itself gives no small factor

On squarefree `u>1`,

\[
\kappa(u)=(-2)^{\omega(u)}
\]

and

\[
\boxed{
\kappa(u)
=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{G370.1}
\]

Indeed `kappa(u/p)=(-2)^(omega(u)-1)` and `sum_{p|u}log p=log u`.

Put

\[
Q=A/g.
\]

If the Route139 peeled-prime cell is all-small,

\[
P^+(u)<Q^{1/2},
\]

then every prime divisor of `u` occurs in the all-small sum in (G370.1). Therefore the entire all-small peel recombines exactly to

\[
\boxed{
-\frac{2}{\log u}
\sum_{p\mid u,\ p<Q^{1/2}}
\kappa(u/p)\log p
=\kappa(u).
}
\tag{G370.2}
\]

Thus there is no residual factor such as `log p/log u` after the full all-small prime family is restored. Treating it as a negligible “small peeled-prime tail” is algebraically wrong.

The separate endpoint `u=1` is not covered by (G370.1) and is not claimed solved here.

---

## 2. Primary-source theorem boundary: Baker stops exactly at the all-small threshold

Primary source independently audited:

**Roger C. Baker, “Kloosterman sums with prime variable,” Acta Arith. 156.4 (2012), 351--372.**

Cached publisher PDF:
`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`  
SHA-256:
`2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.

Baker defines

\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p).
\]

### Theorem 2, printed p.352

For

\[
\boxed{Q^{1/2}\le x\le2Q,}
\]

he proves

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon.
}
\tag{G370.3}
\]

The averaging variable is the complete modulus family `q~Q`; the numerator is maximized over primitive residues. The coefficient variable is a genuine prime `p`. There is no averaging over the fixed Goldbach target `N`.

The short-interval form in the proof, equation (3.1), printed p.362, uses primes in `(x,(1+beta)x]` but is still under the same ambient assumption `Q^(1/2)<=x<=2Q`. Partial summation/smoothing therefore does not move the lower theorem boundary.

Consequently no strict all-small peeled prime `p<Q^(1/2)` is legal for Baker Theorem 2. A composite canonical product `d` or `e` is not a prime variable and cannot be substituted for `p` without a new theorem.

---

## 3. Balanced factorability is exact

### Lemma G370.A

Let `u>1` be squarefree and satisfy

\[
P^+(u)<u^{1/2}.
\]

Then there is a deterministic divisor `d|u`, `e=u/d`, such that

\[
\boxed{u^{1/3}\le d,e\le u^{2/3},\qquad(d,e)=1.}
\tag{G370.4}
\]

Moreover

\[
\boxed{\kappa(u)=\kappa(d)\kappa(e).}
\tag{G370.5}
\]

### Proof

If `u` has a prime divisor in `[u^(1/3),u^(1/2))`, choose the least one and set it equal to `d`. Then `e=u/d` lies in `(u^(1/2),u^(2/3)]`.

Otherwise every prime factor is below `u^(1/3)`. Multiply them in increasing order until the running product first reaches `u^(1/3)`. The previous product and the final prime are both below `u^(1/3)`, so the new product is below `u^(2/3)`; its complement is at least `u^(1/3)`. Squarefreeness gives `(d,e)=1`, and multiplicativity of `kappa` on coprime factors gives (G370.5). QED.

In the primitive H5 layer `g=h=v=1`, `u~M` and `Q=A`. On every fixed-margin cell with `beta>alpha`,

\[
P^+(u)<A^{1/2}<u^{1/2},
\]

so Lemma G370.A applies.

This is a genuine structural gain: the all-small core is necessarily multifactorable.

---

## 4. The canonical selector is genuinely coupled

Fix the deterministic rule in Lemma G370.A and define

\[
\Xi_{A,M}(d,e)
\]

to be the indicator that:

- `u=de` lies in the selected smooth/dyadic `M` cell;
- `u` is squarefree;
- `P^+(u)<A^(1/2)`;
- `(d,e)=1`;
- `(d,e)` is exactly the unique selected split of `u`.

Then the original all-small coefficient is represented exactly as

\[
\boxed{
\kappa(d)\kappa(e)\Xi_{A,M}(d,e).
}
\tag{G370.6}
\]

The point of `Xi` is not cosmetic. It depends on the prime factorization of the product `de` and on thresholds determined by that product. It is not generally a product of one-variable weights.

A finite exact witness is supplied by `check_g370.py`. In the toy H5-like cell

\[
A=5000,\qquad 7000\le u\le30000,
\qquad P^+(u)<\sqrt A,
\]

the selector contains

\[
(d,e)=(23,305)\quad(u=7015),
\]

and

\[
(d,e)=(67,105)\quad(u=7035),
\]

while the two cross entries are absent. A rank-one product selector nonzero on both diagonal entries would have to be nonzero on both crosses. Thus even at finite level the exact selector cannot be replaced by one separated factor.

This is a finite algebraic witness, not a claimed asymptotic tensor-rank lower bound. A future theorem may handle `Xi` directly.

---

## 5. Even a fantasy separated two-factor Fourier estimate misses H5

Consider a primitive phase cell with

\[
(a,de)=1,
\qquad
D,E<a,
\qquad DE\asymp M.
\]

Assume more than is actually available: discard the selector coupling at zero cost and allow arbitrary separated divisor-bounded coefficients `alpha_d,beta_e`.

For fixed primitive numerator `K`, inversion permutes reduced residues and finite Fourier orthogonality gives

\[
\left|
\sum_{d\sim D}\alpha_d
\sum_{e\sim E}\beta_e
 e_a(K\bar d\bar e)
\right|
\le
 a^{1/2}\|\alpha\|_2\|\beta\|_2.
\tag{G370.7}
\]

Hence, even optimistically,

\[
\ll (aM)^{1/2}N^{o(1)}.
\]

In the primitive Route125/139 normalization the Poisson prefactor is

\[
\asymp\frac{N}{AM},
\]

while the material frequency length is

\[
H\asymp\frac{AM}{N}.
\]

Their product is power-scale one. Restoring the complete `a~A` family gives

\[
\boxed{A^{3/2}M^{1/2}N^{o(1)}.}
\tag{G370.8}
\]

Thus a power saving over `N` requires

\[
\boxed{3\alpha+\beta<2.}
\tag{G370.9}
\]

At `alpha=1/2`, (G370.9) is `beta<1/2`, whereas the live H5 exterior already begins at

\[
\beta>10/19>1/2.
\]

The exact benchmark exponents are

\[
\frac32\cdot\frac12+rac12\cdot\frac{10}{19}
=\frac{77}{76}>1,
\]

and

\[
\frac32\cdot\frac12+rac12\cdot\frac{13}{24}
=\frac{49}{48}>1.
\]

Therefore plain coefficient-blind two-factor reciprocal orthogonality cannot monetize the balanced factorization anywhere at the first H5 wall.

This is a **method-specific no-go**, not a lower bound for the actual signed arithmetic sum.

---

## 6. Exact endpoint atom if the canonical selector is relaxed

The Route125 physical log-lift is

\[
\mathcal S
=-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W.
\tag{G370.10}
\]

Open the complete convolution

\[
\kappa(m)=\sum_{de=m}\mu(d)\mu(e).
\]

Then exactly

\[
\boxed{
\mathcal S
=-\sum_{ab+def=N}
\mu(a)\mu(d)\mu(e)
\frac{\log b\,\log f}{\log(def)}
W(a,b,de,f).
}
\tag{G370.11}
\]

The endpoint `d=1` is

\[
\boxed{
\mathcal E_{d=1}(N)
=-\sum_{ab+ef=N}
\mu(a)\mu(e)
\frac{\log b\,\log f}{\log(ef)}
W(a,b,e,f).
}
\tag{G370.12}
\]

This is a fixed-target two-Mobius log-lift correlation. No target/shift average has appeared. The `e=1` atom is symmetric.

This is the first exact obstruction to “remove the selector, localize `d,e`, and apply an ordinary separated theorem.” The endpoint is part of the same factorization family.

### Full-fiber prime endpoint

There is also an exact global identity. For every `y>1`,

\[
\boxed{
\sum_{ef=y}\mu(e)\log f=\Lambda(y).
}
\tag{G370.13}
\]

Consequently, after the complete unrestricted `m/f` decomposition is recombined, the `d=1` contribution to the log-lift coefficient at the fiber `y` is

\[
\boxed{-\Lambda(y)/\log y.}
\tag{G370.14}
\]

Thus a theorem robust enough to remove the canonical selector, cover the full divisor packet, and isolate its endpoint contains a prime-Mobius / Goldbach-strength face.

**Necessary scope correction.** In the G370 all-small subpacket, `e=m` is itself restricted by `P^+(e)<A^(1/2)`. The endpoint fiber is then the truncated divisor sum

\[
-\frac1{\log y}
\sum_{ef=y\atop P^+(e)<A^{1/2}}
\mu(e)\log f,
\tag{G370.15}
\]

not the full (G370.14). Therefore G370 does **not** claim that the exact canonical all-small packet already contains the complete prime atom. The full Goldbach-strength endpoint appears only after the theorem class is enlarged sufficiently to restore the complete divisor anatomy.

---

## 7. Linear-span no-free-lunch criterion

The correct localization statement is linear-algebraic.

Let `T_N(omega)` denote the exact fixed-target multilinear packet obtained after multiplying the full `(d,e)` factorization coefficient in (G370.11) by a multiplier `omega(d,e)`, with every other variable, sign, gcd condition and endpoint preserved.

Suppose a proposed theorem gives

\[
|T_N(w)|\le E_N
\qquad(w\in\mathcal W)
\tag{G370.16}
\]

uniformly for every fixed admissible `N`, and suppose the endpoint selector satisfies

\[
1_{d=1}=\sum_i c_iw_i,
\qquad w_i\in\mathcal W,
\qquad
\sum_i|c_i|\le (\log N)^C.
\tag{G370.17}
\]

Then linearity gives

\[
\boxed{
|\mathcal E_{d=1}(N)|
\le (\log N)^C E_N.
}
\tag{G370.18}
\]

Thus any theorem whose multiplier class linearly spans the endpoint has inherited the fixed-target endpoint problem. A standard dyadic partition covering the **full** `d>=1` factorization range contains the exact endpoint block `[1,2)`, so (G370.18) applies immediately.

This is analogous to Route121's `q=1` multiplier-span criterion.

### What it does not say

On the exact canonical support from Lemma G370.A,

\[
\boxed{d,e\ge u^{1/3}\asymp M^{1/3}.}
\tag{G370.19}
\]

Hence `1_{d=1}` and `1_{e=1}` vanish identically there. A theorem that localizes into balanced `(D,E)` boxes **while retaining `Xi_{A,M}` in every box** does not imply (G370.12) by this argument.

Therefore the statement

> “every ordinary `d/e`-local theorem is automatically Goldbach-strength”

is too strong and is rejected.

The dangerous enlargement is selector removal / full-factorization uniformity, not dyadic bookkeeping by itself.

---

## 8. Minimal theorem that remains logically weaker

The balanced factorization leaves a genuine possible escape: control only the one exact signed selector packet.

Work first on the primitive all-small H5 layer, with

\[
A=N^\alpha,
\qquad
M=N^\beta,
\qquad
\beta>\alpha,
\qquad
H:=AM/N.
\]

Let `Xi_{A,M}` be the exact canonical selector in Section 4. Let `W_{a,j}(d,e)` be the **inherited** Route125 smooth Poisson amplitude after the legal finite smooth/Mellin separation, including the logarithmic normalization and material-frequency cutoff. No arbitrary product multiplier is inserted.

Define

\[
\boxed{
\begin{aligned}
\mathfrak C_{\Xi}(N;A,M)
:=\frac1H
&\sum_{0<|j|\ll H(\log N)^{C_0}}
\sum_{a\asymp A}\mu(a)\\
&\times\sum_{\substack{d,e\\(a,de)=1}}
\kappa(d)\kappa(e)\Xi_{A,M}(d,e)
W_{a,j}(d,e)
 e_a(Nj\overline{de}).
\end{aligned}
}
\tag{G370.20}
\]

The selector enforces

\[
DE\asymp M,
\qquad
M^{1/3+o(1)}\lesssim D,E\lesssim M^{2/3+o(1)},
\qquad
P^+(de)<A^{1/2}.
\tag{G370.21}
\]

A genuinely new theorem sufficient for this cell is simply

\[
\boxed{
\mathfrak C_{\Xi}(N;A,M)=o(N/\log N)
}
\tag{G370.22}
\]

uniformly for every fixed even adversarial `N`, for a nonempty post-Route135 exponent region, with all omitted gcd/nonprimitive/squarepart/dyadic layers separately restored if one wants a whole component theorem.

At `A~N^(1/2)`, the first desired region begins beyond

\[
\beta=10/19.
\]

### Why (G370.22) is genuinely weaker

It asks for only **one fixed coefficient matrix**

\[
\kappa(d)\kappa(e)\Xi_{A,M}(d,e),
\]

not arbitrary separated coefficients and not a multiplier family that can isolate `d=1`. It is allowed to exploit cancellation across different canonical factorization branches before any positive norm.

A per-dyadic-`(D,E)` theorem is also logically safe if `Xi` remains present and the dyadic pieces are recombined with their signs; it is stronger than (G370.22), but still does not recover the forbidden endpoint. The weakest theorem is the single aggregate (G370.22).

No audited existing theorem is being claimed to prove (G370.22). It is a theorem interface.

---

## 9. Finite exact checker

`outputs/G370/check_g370.py` independently verifies:

1. for every `2<=y<=1000`,
   \[
   \sum_{mf=y}\kappa(m)\log f=-\mu(y)\log y;
   \]
2. for every `2<=y<=1000`,
   \[
   \sum_{ef=y}\mu(e)\log f=\Lambda(y);
   \]
3. the squarefree prime-peel identity (G370.1) for `u<=5000`;
4. Lemma G370.A for all 4400 squarefree `u<50000` satisfying `P^+(u)<sqrt(u)`;
5. `(d,e)=1` and `kappa(u)=kappa(d)kappa(e)` on every checked split;
6. the explicit non-product selector witness in Section 4;
7. the exact exponent identities `77/76` and `49/48`.

Checker output:

```text
balanced cases checked: 4400
non-product selector witness: (23, 305, 7015, 67, 105, 7035)
G370 exact finite checks passed
```

These are finite algebraic guardrails, not evidence for the infinite conjecture.

---

## 10. Classification

| Statement | G370 status |
|---|---|
| all-small prime peel recombines exactly to `kappa(u)` | **proved lemma** |
| Baker Theorem 2 reaches strict `p<Q^(1/2)` | **NO; primary-source theorem boundary** |
| every large primitive all-small squarefree core has a balanced split | **proved lemma** |
| `kappa(u)=kappa(d)kappa(e)` on the canonical split | **proved lemma** |
| canonical selector is a single separated product | **FALSE; finite exact witness + structural dependence** |
| coefficient-blind separated Fourier orthogonality closes H5 | **NO; method-specific exponent no-go** |
| opening full `kappa=mu*mu` exposes `d=1/e=1` | **exact** |
| physical `d=1` endpoint is a fixed-target two-Mobius log-lift slice | **exact** |
| unrestricted full-fiber `d=1` coefficient equals `-Lambda(y)/log y` | **exact** |
| restricted all-small endpoint equals full `-Lambda/log` | **FALSE in general** |
| every `d/e` dyadic theorem retaining the canonical selector implies the endpoint | **NO; overclaim rejected** |
| any multiplier-stable full-factorization theorem whose span contains `1_{d=1}` implies the endpoint | **proved linear-span criterion** |
| exact canonical aggregate (G370.22) is known | **OPEN** |
| Route135 zero mode | **remains closed** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The all-small core is structurally more factorable, but the gain is inseparable from a coupled canonical selector. If that selector is thrown away to fit an ordinary separated theorem, the factorization endpoints return and one recreates fixed-target hard slices; if the selector is retained, the naive endpoint objection disappears, but no current coefficient-blind reciprocal estimate is strong enough at the H5 wall.

So the correct missing object is not “a theorem for every `d/e` cell.” It is the one selector-aware, nonlocal signed multilinear reciprocal estimate (G370.22), or something genuinely stronger that still preserves the selector coupling before positive localization.

**Goldbach remains OPEN.**
