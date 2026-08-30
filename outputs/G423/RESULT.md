# G423 RESULT — primary-source search for a two-prime M2 theorem

## Verdict

**THEOREM-INTERFACE GAP CERTIFICATE.**

For the exact residual-free balanced-semiprime M2 atom

\[
q\asymp Q=N^{1/2},\qquad
p_1,p_2\asymp P=N^{\beta/2},\qquad
\frac47<\beta<\frac7{12},
\]

with phase

\[
e_q\!\left(K\overline{p_1p_2}\right),
\]

complete varying-`q` family and fixed adversarial numerator, I found **no source-legal theorem, among the audited primary literature current through 2026-08-30, that improves the existing Fouvry–Shparlinski averaged barrier**

\[
\boxed{QP^{7/4}
=N^{1/2+7\beta/8}
=N^{1+(7\beta-4)/8}.}
\]

The literature contains strong results for each of the following nearby problems separately:

1. two-prime reciprocal products at a **fixed** modulus;
2. one-prime reciprocal sums **averaged over moduli**;
3. arbitrary-coefficient Kloosterman fractions after semiprime compression;
4. very strong 2025–26 bilinear forms with **complete Kloosterman sums**.

But no audited theorem simultaneously provides the two prime inverses, the complete physical modulus family, and the fixed-target numerator at a power better than `QP^(7/4)`.

This is a negative literature/interface result, not a proof that such an estimate is impossible.

**Goldbach remains OPEN.**

---

## Exact target and deficit

The raw complete-family trivial scale is

\[
QP^2=N^{1/2+\beta}.
\]

The current FS barrier has already saved `P^(1/4)`:

\[
QP^{7/4}=N^{1+\Delta_{\rm semi}(\beta)},
\qquad
\Delta_{\rm semi}(\beta)=\frac{7\beta-4}{8}.
\]

On `4/7<beta<7/12`,

\[
0<\Delta_{\rm semi}(\beta)<\frac1{96},
\]

with limiting worst deficit `1/96` at the upper endpoint.

Thus a candidate theorem must be compared to `QP^(7/4)`, not merely to the trivial `QP^2` scale.

---

## Closest exact-kernel theorem: Shparlinski two-prime reciprocal sum

Igor Shparlinski, *On short products of primes in arithmetic progressions*, §5, Lemma 5.3 (primary PDF physical p.8), studies exactly

\[
S_2(a;x)=\sum_{p_1,p_2\le x}e_m(a\overline{p_1p_2})
\]

and, for `x>=m^(1/2)` and `f=(a,m)`, proves

\[
S_2(a;x)\ll x\left(\frac{fx}{m}+1\right)(m/f)^{1/2}.
\]

At the primitive M2 scale this gives, for each fixed `q`,

\[
S_2(K;P)\ll P Q^{1/2+o(1)}.
\]

It permits two genuine primes, composite moduli, and a fixed adversarial numerator. The failure is purely the missing modulus average. Restoring all `q~Q` by triangle inequality gives

\[
Q^{3/2}P=N^{3/4+\beta/2},
\]

and

\[
\left(\frac34+\frac\beta2\right)
-\left(\frac12+\frac{7\beta}{8}\right)
=\frac{2-3\beta}{8}>0.
\]

The miss is between `1/28` and `1/32` in the M2 interval.

So this theorem has the **right kernel but the wrong averaging strength**.

---

## Bourgain–Garaev inverse-set results

### Prime modulus

Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, Theorems 7–10 (primary physical pp.6–8), bound

\[
\sum_{x_1\in I_1}\sum_{x_2\in I_2}
\alpha_1(x_1)\alpha_2(x_2)e_p(a\bar x_1\bar x_2)
\]

with arbitrary bounded interval-supported coefficients. Prime indicators are therefore legal.

At `P=p^beta`, `beta>1/2`, the explicit Theorem 8 specialization (`k_1=k_2=1`) gives only

\[
Pp^{1/2+o(1)}.
\]

After complete modulus restoration this is again `N^(3/4+beta/2)`.

Theorem 9 gives, after restoration,

\[
N^{1/2+15\beta/16+o(1)},
\]

which exceeds the FS exponent by `beta/16`.

A generic fixed-modulus estimate

\[
P^2q^{-\delta}
\]

would need

\[
\boxed{\delta>\beta/4}
\]

to beat FS once `Q` moduli are restored. The explicit Bourgain–Garaev specialization only gives `delta=beta-1/2`, which is smaller throughout `beta<2/3`. The qualitative `p^{-delta}` statement in Theorem 7 does not state a sufficiently large `delta`, so no stronger numerical conclusion may be imported from it.

### Composite modulus

Bourgain–Garaev, *Kloosterman sums in residue rings*, Theorem 3 (primary physical p.3), supplies the analogous arbitrary-coefficient reciprocal-product theorem for general modulus. Its explicit M2 specialization is again `P m^(1/2+o(1))`, so the full modulus-family restoration is still weaker than FS.

---

## One-prime reciprocal averages do not survive restoration of the second prime

### Baker

Roger Baker, *Kloosterman sums with prime variable*, Theorem 2 (primary physical p.2), proves

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\qquad Q^{1/2}\le x\le2Q.
\]

Freezing `p_1`, applying this to `p_2`, and restoring `p_1` absolutely gives exponents

\[
\frac{11}{20}+\frac{9\beta}{10},
\qquad
\frac12+\frac{23\beta}{24},
\]

both strictly worse than `1/2+7beta/8`.

### Irving

A. J. Irving, *Average bounds for Kloosterman sums over primes*, Theorem 1.1 (primary physical p.2), requires the prime length `x>=Q^(2/3)`. M2 has

\[
x=P=Q^\beta,
\qquad \beta<7/12<2/3,
\]

so it misses the range.

Irving Theorem 1.3 reaches `Q^(1/2)` but assumes one fixed integer numerator. After freezing `p_1`, the numerator for the `p_2` sum is `K\bar p_1 (mod q)`, which varies with `q`, so the theorem's fixed-numerator hypothesis is not preserved.

### Guria 2024

Rachita Guria's two-prime determinant application (Theorems 1.2–1.3) uses an Irving-type **one-prime** reciprocal average after Poisson. The second prime is introduced through an outer coefficient/application, not through a theorem for `e_q(K\bar p_1\bar p_2)`. It therefore does not improve M2.

---

## Bettin–Chandee gives a legal signed-q map, but loses quantitatively

Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1 (primary physical p.2), accepts arbitrary coefficient sequences. There is an exact product-compression map:

\[
m=p_1p_2\asymp P^2=N^\beta,
\qquad d=q\asymp Q=N^{1/2}.
\]

The semiprime coefficient has

\[
\|\alpha\|_2\ll P N^{o(1)},
\]

and the varying-`q` coefficient has norm `Q^(1/2)N^(o(1))`. For `|K|<=N^(1+o(1))`, the theorem's numerator-size factor is harmless because `P^2Q=N^(beta+1/2)>N`.

The two resulting powers are

\[
E_{BC,1}=\frac{17}{40}+\frac{11\beta}{10},
\qquad
E_{BC,2}=\frac7{16}+\beta.
\]

The first dominates, and

\[
E_{BC,1}-E_{FS}
=\frac{9\beta-3}{40}>0.
\]

At `beta=7/12`, the BC exponents are `16/15` and `49/48`, while FS is `97/96`.

Thus BC is a very clean theorem-interface match, but it does **not** improve the existing M2 exponent.

---

## Wright 2026 does not add the missing second-prime average

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, Theorem 2.1 and Corollary 2.2 (primary physical p.4), improve BC when the denominator has a **fixed factor** `R`.

- With `R=1`, the theorem reduces to the BC underlying estimate and gives no new M2 saving.
- After additive reciprocity one may try to freeze one prime as `R`, but the complete `p_2~P` family must then be restored outside the theorem, losing a polynomial factor `P`.
- The progression corollary is on the wrong scale: with `X=P^2=N^beta`, M2 has
  \[
  Q=X^{1/(2\beta)}\asymp X^{0.86\text{--}0.875},
  \]
  while Wright reaches only about `X^(1/2+1/66)` (or `X^(45/89)` in the alternate range).

Therefore Wright's 2026 improvement does not provide a source-legal M2 gain.

---

## Current complete-Kloosterman breakthroughs: strong theorem, wrong kernel

I audited the major current results:

1. Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, Theorems 1.1–1.2 (primary p.3).
2. Milićević–Qin–Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, Theorem 1.1 (primary p.2).
3. Valentin Blomer–Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, Theorem 1.1 (primary p.1).
4. Kerr–Shparlinski–Wu–Xi, *Bounds on bilinear forms with Kloosterman sums*, especially Theorem 2.1 / Corollary 2.2.

These results provide genuine power savings for kernels such as

\[
S(am,n;c)
=\sum_{x\bmod c}^{*}e_c(amx+n\bar x)
\]

or normalized `Kl_2(cmn;q)`. Blomer–Pascadi in particular achieves a `c^{-1/32+o(1)}` critical-range saving and beats triviality for general moduli in a length range extending up to `c^(7/12-epsilon)`.

But M2 needs

\[
e_c(K\bar m\bar n),
\]

which is not a complete Kloosterman kernel. There is no literal substitution identifying these two objects.

Completing one or both reciprocal prime variables produces a **full dual-frequency family** whose coefficients are Fourier transforms of the prime-supported sequences. The cited theorems do not include this dual family together with the physical `q~Q` average. Applying Cauchy/Parseval at that interface returns at best the already-insufficient fixed-modulus Fourier scale before `q` restoration.

Hence the 2025–26 complete-Kloosterman breakthroughs cannot be transplanted by exponent analogy.

The withdrawn Dong–Robles–Zeindler arXiv:2601.00292 v1 was excluded and is unusable under the project guardrail.

---

## Other recent/current sources audited

- Shparlinski's products-in-residue-classes results: fixed-modulus congruence distribution, not the required reciprocal Fourier coefficient at the M2 length.
- Shen 2026, *A problem of D. H. Lehmer in short intervals. II*, Theorem 4: a second-moment average over moduli for a Lehmer discrepancy, built from a different one-dimensional inverse/bilinear transformation; it is not a two-prime reciprocal-product theorem for a fixed adversarial numerator.
- Maynard–Pandey–Radziwiłł, arXiv:2608.14777: strong new **linear** exponential sums over primes, but wrong kernel.

None provides the missing statement.

---

## Quantitative theorem that would suffice

Let

\[
Q=N^{1/2+o(1)},\qquad
P=N^{\beta/2+o(1)},
\qquad
\frac47+\sigma\le\beta\le\frac7{12}-\sigma.
\]

A direct theorem of the following shape would strictly improve the current M2 barrier:

\[
\boxed{
\left|
\sum_{q\sim Q}c_q
\sum_{p_1,p_2\sim P}
\alpha_{p_1}\beta_{p_2}
1_{(p_1p_2,q)=1}
 e_q(K\overline{p_1p_2})
\right|
\ll QP^{7/4}N^{-\eta}
}
\]

for arbitrary divisor-bounded `c_q`, prime-supported bounded smooth weights, every fixed adversarial primitive `K`, and some `eta=eta(sigma)>0`.

A stronger L1/max version over `q` would also suffice.

To **close** the residual-free M2 cell by itself, rather than merely beat FS, one needs

\[
\eta>\frac{7\beta-4}{8}.
\]

Uniformly up to `beta=7/12`, this is an extra `N^{-1/96-epsilon}` over the current FS term. Equivalent top-edge formulations are an additional

\[
Q^{-1/48-\varepsilon}
\]

or

\[
P^{-1/28-\varepsilon}
\]

over `QP^(7/4)`.

This gives a precise future theorem target: a **two-prime reciprocal bilinear estimate with simultaneous varying-modulus cancellation**, or an averaged inverse-set-energy/completion theorem strong enough to produce the same gain.

---

## Reusable statement

> **M2 source-interface certificate (G423).** At `Q=N^(1/2)`, `P=N^(beta/2)`, `4/7<beta<7/12`, the primary literature audited through 2026-08-30 contains no source-legal theorem improving the complete-family reciprocal-semiprime bound `QP^(7/4)=N^(1+(7beta-4)/8)` for `e_q(K overline(p1 p2))`. Exact-kernel two-prime results are fixed-modulus and lose after restoring `q`; one-prime q-averages lose on restoration of the second prime; Bettin–Chandee/Wright are quantitatively weaker in the literal maps; and current Pascadi/Milićević–Qin–Wu/Blomer–Pascadi results concern complete Kloosterman kernels and do not include the necessary completion/dual-frequency plus varying-q architecture.

**Goldbach remains OPEN.**
