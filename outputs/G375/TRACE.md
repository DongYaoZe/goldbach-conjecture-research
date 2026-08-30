# G375 TRACE — literature mining prime × signed residual reciprocal averages

Date: 2026-08-30
Role: research / literature audit
Status at start: Goldbach OPEN. This child is an independent theorem-interface audit, not a proof claim.

## 0. Discipline and sources read

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G375.md`;
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`;
- `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`;
- primary/cached primary texts listed in the source ledger below.

I did not read sibling RESULT/TRACE files belonging to independent duplicate children. A copy of Baker's primary article text stored under `outputs/G206/sources/baker_2012.txt` was used only as a source cache; no G206 RESULT/TRACE was read.

No Lean/lake command and no git push was run.

The packet explicitly says the Dong–Robles–Zeindler arXiv:2601.00292v1 item is withdrawn/unusable. I did not use it as an input theorem.

---

## 1. Exact Route139 object to match

Route139 factors a nonzero cubefree `kappa=mu*mu` coefficient and peels a prime from the squarefree part. In the primitive reduced-modulus layer, after fixing the other outer coordinates, the relevant nonzero Fourier component has the schematic shape

\[
T(Q,R,P;K)
 =\sum_{q\asymp Q} w_q
   \sum_{r\asymp R}\kappa(r)\,W_r
   \sum_{\substack{p\asymp P\\p\text{ prime}}}
       (\log p)W_p\,
       e_q\!\left(K\overline{rp}\right),
\tag{375.1}
\]

with `(rp,q)=1`. Here `q=a_0=A/g` is an arbitrary reduced modulus, not restricted to primes; `K` contains the fixed even target `N` through the Poisson frequency/numerator and other frozen invertible factors. Smooth dyadic weights and harmless logarithmic factors are suppressed in (375.1).

The prime peel identity behind this is, for squarefree `u>1`,

\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\tag{375.2}
\]

Thus if `u=rp` on a dyadic prime block, the residual sign is literally `kappa(r)`. The desired theorem must save before replacing `kappa(r)` by `|kappa(r)|`.

### Required feature vector

A direct whole-block theorem should simultaneously supply:

1. genuine analytic use of `p` being prime;
2. the signed `kappa(r)`/Möbius-type residual retained jointly;
3. reciprocal product phase `e_q(K overline{rp})` or a legally equivalent form;
4. arbitrary/composite moduli `q` in the Route139 family, preferably with the `q~Q` average;
5. exact treatment of primitive and nonprimitive numerators;
6. uniformity for each fixed adversarial even `N` (no target/shift average replacing it);
7. a useful range that reaches lower-prime blocks beyond the already closed Route135 region.

The literature search below is judged against this exact vector, not merely against the word “Kloosterman”.

---

## 2. Primitive/nonprimitive phase audit

If `(K,q)=1`, then for fixed `r` with `(r,q)=1`,

\[
e_q(K\overline{rp})
=e_q((K\bar r)\bar p),
\]

and `K\bar r` is primitive modulo `q`. This is exactly the situation in which Baker's `max_(a,q)=1` theorem applies after freezing `r`.

If `d=(K,q)>1`, write `q=dq'`, `K=dK'`. For `(rp,q)=1`, the inverse of `rp` modulo `q` reduces to the inverse modulo `q'`, so

\[
e_q(K\overline{rp})=e_{q'}(K'\overline{rp}),
\qquad (K',q')=1.
\tag{375.3}
\]

This algebraic descent is exact, but it changes the physical modulus from `q` to `q'=q/d`. Any analytic theorem must therefore regroup by the gcd/descent factor and restore the multiplicity of original `q`'s. One may not simply declare every numerator primitive without paying this reorganization. Route139 already flags this as a surviving complement.

The fixed target `N` itself is not fatal for the prime-only theorems below when they are uniform/maximal in the primitive numerator: after exact descent, `N` is merely part of the allowed numerator. The fatal issue is instead the lack of a theorem that retains the residual `r` jointly over the required composite-modulus family.

---

## 3. Prime-specific reciprocal theorems

### 3.1 Roger C. Baker, 2012 — closest prime-specific match

Primary source: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), no. 4, 351–372, Theorem 2, journal p. 352.

With

\[
S_q(a;x)=\sum_{\substack{x<p\le 2x\\(p,q)=1}} e_q(a\bar p),
\]

Theorem 2 gives, for every fixed epsilon and

\[
Q^{1/2}\le x\le 2Q,
\]

\[
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_ε
\bigl(Q^{11/10}x^{4/5}+Qx^{11/12}\bigr)Q^ε.
\tag{375.4}
\]

Features:

- genuine prime variable: YES;
- arbitrary/composite moduli: YES;
- average over `q~Q`: YES;
- primitive numerator: YES, through the maximum `(a,q)=1`;
- fixed target: compatible after exact gcd descent;
- signed residual `r`: NO.

Route139 mapping: freeze `r`, set `a=K\bar r (mod q)`, use (375.4), then sum over `r`. This is exactly the already-certified upper-prime component of Route139. The step

\[
\sum_r \kappa(r)(\cdots)
\longrightarrow
\sum_r |\kappa(r)|\,|\cdots|
\tag{375.5}
\]

is the decisive loss; `sum_{r~R}|kappa(r)| = R(log R)^{O(1)}`. Hence Baker does not supply joint prime-residual cancellation.

### 3.2 Fouvry–Shparlinski, 2011

Primary source: Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), no. 3, 285–314, Theorem 3.1, journal p. 297.

For the same prime reciprocal sum `S_q(a;x)`, uniformly for `(a,q)=1` and

\[
x^{3/4}\le q\le x^{4/3},
\]

Theorem 3.1 states

\[
S_q(a;x)
\ll_ε
\bigl(x^{15/16}+q^{1/4}x^{2/3}\bigr)q^ε.
\tag{375.6}
\]

This uses genuine prime structure, works for arbitrary integer `q`, and is fixed-target compatible after primitive descent. It is an individual-modulus estimate, not the Baker-strength `q` average, and again has no signed residual family.

The same paper's Corollary 2.6 (journal p. 296) gives an average over moduli for a double reciprocal sum with generic bounded coefficients, but it is not simultaneously a genuine-prime theorem and a signed residual theorem. It therefore occupies the same “one feature at a time” gap.

### 3.3 Korolev, 2019

Primary source: M. A. Korolev, *Kloosterman sums with primes to composite moduli*, arXiv:1911.09981, Theorem 1, preprint p. 3.

Korolev treats

\[
T_q(a,b;X)=\sum_{n\le X}'\Lambda(n)e_q(a\bar n+bn)
\]

for composite `q`, fixed modulus, and under `(ab,q)=1`, with power-saving ranges beginning at `X>=q^{3/4+epsilon}` and a piecewise saving factor `Delta` stated in the theorem. This is genuine-prime/composite-modulus technology, but Theorem 1 is nonhomogeneous and its hypothesis `(ab,q)=1` excludes the literal specialization `b=0` required for (375.1). The paper discusses earlier homogeneous composite-modulus estimates, but none introduces the signed residual or the `q` average needed here.

Conclusion from the prime-specific group: Baker is the closest because it has exactly the arbitrary-composite `q` average, but every available mapping freezes `r`.

---

## 4. Signed reciprocal-fraction theorems

### 4.1 Duke–Friedlander–Iwaniec, 1997 baseline

Primary source: W. Duke, J. Friedlander, H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43, Theorems 1 and 2, journal p. 24.

They bound, for arbitrary complex coefficients,

\[
B(M,N)=\sum_{m\asymp M}\sum_{n\asymp N\atop(m,n)=1}
\alpha_m\beta_n e_n(a\bar m),
\tag{375.7}
\]

including the Theorem 2 bound

\[
B(M,N)\ll_ε
\|\alpha\|_2\|\beta\|_2
(a+MN)^{3/8}(M+N)^{11/48+ε}.
\tag{375.8}
\]

Arbitrary signs are legal, but primality is not exploited: a prime-supported coefficient is merely an arbitrary `L^2` coefficient. Also the modulus is the denominator variable `n`, not Baker's outer average over a separate `q` family.

### 4.2 Bettin–Chandee, 2015/2018

Primary source: Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769, Theorem 1, preprint p. 2; published Adv. Math. 328 (2018), 1234–1262.

They define

\[
\mathcal B(M,N,A)
=\sum_{a\asymp A,m\asymp M,n\asymp N\atop(m,n)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]

with arbitrary complex coefficients and prove

\[
\begin{aligned}
\mathcal B(M,N,A)
\ll_ε &\ \|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}\\
&\times\left((AMN)^{7/20+ε}(M+N)^{1/4}
 +(AMN)^{3/8+ε}(AN+AM)^{1/8}\right).
\end{aligned}
\tag{375.9}
\]

This is the engine already used in Route135. It can preserve `kappa(r)` signs if the variables are encoded as generic coefficients, but then it makes no analytic use of `p` being prime. Collapsing `rp` to a generic inverse variable therefore returns to BC geometry rather than converting Route139's peel into a stronger theorem.

### 4.3 Thomas Wright, 2026

Primary source: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026), Theorem 2.1, preprint p. 4.

Wright defines

\[
\mathcal B(M,N,A;R)
=\sum_{a,m,n\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\tag{375.10}
\]

and, for `M << N^2` and `R << M^A` (fixed large exponent `A` in this hypothesis), proves the displayed Theorem 2.1 bound with an improvement over substituting `NR` into Bettin–Chandee.

The critical mapping guardrail is notation: Wright's `R` is a **fixed factor of the denominator `nR`**. Route139's residual `r` is a signed, varying factor inside the inverse variable `rp` in

\[
e_q(K\overline{rp}).
\]

They are not the same coordinate. Wright therefore does not provide a theorem that retains the Route139 residual while exploiting the prime.

Wright's Corollary 2.2 / Theorem 2.3 then improve Fouvry–Radziwiłł dispersion for generic divisor-bounded convolutions under a Siegel–Walfisz hypothesis. These are valuable modulus-average results but again do not supply a prime-specific reciprocal estimate for the joint `(r,p)` object.

---

## 5. Trace-function and complete-Kloosterman near misses

### 5.1 Fouvry–Kowalski–Michel, 2014

Primary source: Étienne Fouvry, Emmanuel Kowalski, Philippe Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), arXiv:1211.6043.

- Theorem 1.5, preprint pp. 3–4: power-saving sums of a **non-exceptional trace weight modulo a prime modulus `p0`** over genuine primes; nontrivial down to roughly `X>p0^{3/4+epsilon}`.
- Theorem 1.7, preprint p. 4: analogous Möbius-vs-trace estimate, but as a separate one-variable correlation.
- Theorem 1.17, preprint p. 10: for non-exceptional trace weight `K` modulo the prime `p0`, arbitrary coefficients on `m~M,n~N`,

\[
\sum_{m,n}\alpha_m\beta_nK(mn)
\ll \|\alpha\|_2\|\beta\|_2(MN)^{1/2}
\left(p_0^{-1/4}+M^{-1/2}
 +\frac{p_0^{1/4}(\log p_0)^{1/2}}{N^{1/2}}\right).
\tag{375.11}
\]

This is structurally important: with `alpha_r=kappa(r)` and `beta_p=(log p)1_prime`, it can retain the two variables jointly through `K(rp)`. But the theorem is for **prime modulus only**, and the prime support is treated merely as an arbitrary coefficient in Theorem 1.17; Theorems 1.5 and 1.7 exploit primes/Möbius separately, not simultaneously. Route139 needs all arbitrary composite `a_0` moduli, so restricting to prime moduli cannot estimate the full family.

### 5.2 Pascadi, 2026

Primary source: Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445; Geom. Funct. Anal. (online 21 Aug 2026). Theorem 7.1, preprint p. 36.

For fixed composite `c=dd'e`, arbitrary complex coefficients and a unit `a mod c`, Pascadi bounds

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\]

with a sixth-root power-saving expression depending on `d`, the squarefull parameter `f`, `M,N,c`.

This is a fixed-modulus theorem for **complete classical Kloosterman sums** `S(am,n;c)`, not an incomplete reciprocal fraction `e_c(K overline{rp})`, and it does not contain a prime-specific inner variable or an outer `c` average. No direct Route139 substitution is legal.

### 5.3 Milićević–Qin–Wu, 2025

Primary source: Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550v1, Theorem 1.1, preprint p. 2.

For **every positive integer modulus `q`**, arbitrary `alpha,beta`, and `(c,q)=1`, if

\[
1\le M\le Nq^{1/4},\qquad M^{7/5}N<q^{3/2},\qquad MN\le q^{5/4},
\]

they prove

\[
\sum_{m\le M,n\le N}\alpha_m\beta_n\,\mathrm{Kl}_2(cmn;q)
\ll q^ε\|\alpha\|_2\|\beta\|_2(MN)^{1/2}
\left(M^{-1/2}q^{1/6}+M^{-3/25}N^{-3/10}q^{1/5}+(MN)^{-3/16}q^{11/64}\right).
\tag{375.12}
\]

This is one of the closest 2025–26 **arbitrary-modulus, arbitrary-signed-coefficient** results. But its kernel is the normalized complete Kloosterman sum `Kl_2(cmn;q)`, not the inverse exponential `e_q(K overline{mn})`; it is per fixed `q`, not a `q~Q` average; and prime support in one coefficient is generic rather than analytically exploited. Completion of the inverse exponential introduces an additional dual Fourier variable and does not turn (375.1) directly into (375.12). Thus no exponent from (375.12) can legally be imported into Route139 without a new transformation theorem.

### 5.4 Blomer–Pascadi, July 2026

Primary source: Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, Theorem 1.1, preprint p. 1.

For every modulus `c`, arbitrary complex sequences on intervals of length at most `N<=c`, and a unit `a`, they bound

\[
\sum_{m,n\atop(m,n,c)=1}\alpha_m\beta_nS(am,n;c)
\]

by

\[
\|\alpha\|_2\|\beta\|_2c^{1+o(1)}
\left(\frac{N^{1/8}}{c^{3/32}}+
\frac{N^{5/16}}{c^{3/16}}+
\frac{N^{2/3}}{c^{7/18}}\right)
\tag{375.13}
\]

in the balanced-length statement. This improves the complete-Kloosterman side for all moduli, but has the same interface mismatch as Pascadi/MQW: complete Kloosterman kernel, fixed modulus, generic coefficients, no genuine-prime gain.

### 5.5 Fouvry–Radziwiłł / distribution theorems

Fouvry–Radziwiłł, *Level of distribution of unbalanced convolutions* (arXiv:1811.08672; Ann. Sci. ENS 55 (2022)), and Wright's 2026 refinement average discrepancies over `q`, but their hypotheses concern multiplicative convolution coefficients and a Siegel–Walfisz component. They do not directly estimate the signed reciprocal product phase (375.1) with a genuinely prime variable. Fixed residue `a` is allowed, so fixed target is not their defect; the phase/weight interface is.

---

## 6. Quantitative Route139 ledger: why freezing r only helps upper primes

Use the Route139 power coordinates, in the primitive squarefree worst layer (`delta=eta=nu=0`):

\[
A=N^\alpha,\qquad M=N^\beta,\qquad
Q=A=N^\alpha,
\]

and write

\[
P=N^\tau,\qquad R=N^\rho,
\qquad \rho+\tau=\beta.
\tag{375.14}
\]

After freezing `r`, applying Baker, and restoring the residual family by absolute values, Route139's two exponents become

\[
\begin{aligned}
E_1&=\frac{11}{10}\alpha+\frac45\beta+\frac15\rho
=\boxed{\frac{11}{10}\alpha+\beta-\frac15\tau},\\
E_2&=\alpha+\frac{11}{12}\beta+\frac1{12}\rho
=\boxed{\alpha+\beta-\frac1{12}\tau}.
\end{aligned}
\tag{375.15}
\]

Both must be `<1` by a fixed margin for power saving.

Baker's range itself requires

\[
Q^{1/2}\lesssim P\lesssim Q,
\qquad \frac\alpha2\lesssim\tau\lesssim\alpha.
\tag{375.16}
\]

At the square-root face `alpha=1/2`:

- upper prime edge `tau=alpha=1/2`:
  \[
  E_1=\beta+9/20,\qquad E_2=\beta+11/24,
  \]
  hence the binding condition is
  \[
  \beta<13/24=0.541666\ldots;
  \]
  this is the known Route139 extension beyond the BC wall `10/19=0.526315...`;

- lower Baker edge `tau=alpha/2=1/4`:
  \[
  E_1=\beta+1/2,\qquad E_2=\beta+23/48,
  \]
  so already `E_1<1` forces
  \[
  \boxed{\beta<1/2},
  \]
  which does not even reach the Route135 live exterior.

At the BC wall `beta=10/19`, (375.15) demands

\[
\tau>5\left(\frac{11}{20}+\frac{10}{19}-1\right)
=\frac{29}{76}=0.381578\ldots
\tag{375.17}
\]

from `E_1<1`; the `E_2` condition is weaker there. Since `Q=N^{1/2}`,

\[
\boxed{P>Q^{29/38}=Q^{0.763157\ldots}}
\tag{375.18}
\]

is already required merely to touch the BC wall using the freeze-`r` Baker route. This quantifies “upper-prime component” precisely.

Therefore improving Baker's numerical exponent while continuing to freeze `r` is not the structural target. A new theorem needs a gain in the **joint `(r,p)` sum** that avoids the full `R^{1+o(1)}` restoration.

---

## 7. Reusable no-go and missing theorem interface

### Lemma 375.A — freeze-residual no-go for Route139

Consider a Route139 dyadic primitive layer in which `r~R`, `p~P` and `(rp,q)=1`. Suppose an input theorem controls only the prime sum after all `r`-coordinates are frozen, uniformly in the primitive numerator, and the proof then uses triangle inequality over `r`. Then the resulting estimate necessarily pays

\[
\sum_{r\asymp R}|\kappa(r)|=R(\log R)^{O(1)}.
\tag{375.19}
\]

For Baker Theorem 2 this yields exactly (375.15). In particular at `alpha=1/2` its lower allowed prime edge `P~Q^{1/2}` requires `beta<1/2`, so such a procedure cannot delete any part of the live Route135 exterior `beta>=10/19` at that edge.

**Status:** proved lemma from the exact Route139 exponent ledger plus the elementary average order bound for `|mu*mu|` on cubefree/squarefree-supported residuals. No conjecture is used.

### Lemma 375.B — generic-coefficient collapse

If instead `rp` is combined into one generic coefficient and one applies DFI/BC/Wright-style arbitrary-coefficient reciprocal estimates without using the prime support analytically, the prime peel has supplied no new source of cancellation: the theorem is already of the generic signed-coefficient type available before the peel. Such a substitution may reprove a BC-controlled region but does not, by itself, constitute a theorem crossing Route135's BC exterior.

This is a theorem-interface statement, not a lower bound forbidding all clever uses of BC descendants.

### Minimal missing interface

A genuinely new input should resemble

\[
\boxed{
\sum_{q\asymp Q}
\left|
\sum_{r\asymp R}\gamma_r
\sum_{\substack{p\asymp P\\p\ \mathrm{prime}}}
(\log p)\,\omega_{q,r,p}
 e_q(A_q\overline{rp})
\right|
\le \mathcal E(Q,R,P)
}
\tag{375.20}
\]

(or a stronger signed `q` aggregate sufficient for Route139), where

- `q` runs over arbitrary composite integers, not only primes;
- `|gamma_r|` is divisor-bounded and the theorem is valid in particular for `gamma_r=kappa(r)`;
- `A_q` is any primitive residue after exact gcd descent and may depend on fixed `N` and frozen outer coordinates;
- smooth weights may depend on dyadic outer parameters with controlled derivatives;
- the estimate gains over `R` times the Baker prime-only bound in a range with `P` below `Q^{29/38}` at the square-root face, ideally reaching or crossing `P~Q^{1/2}`;
- the theorem remains valid after the required gcd/descent regrouping.

No checked 2010–2026 primary theorem supplies this full interface.

---

## 8. Candidate matrix

| Source | Prime analytically used? | signed residual joint? | reciprocal `overline{rp}`? | composite modulus? | modulus average? | fixed-N compatible? | Route139 verdict |
|---|---|---|---|---|---|---|---|
| Fouvry–Shparlinski 2011 Thm 3.1 | yes | no | prime inverse only | yes | no | yes after descent | prime-only near miss |
| Baker 2012 Thm 2 | **yes** | **no** | prime inverse only | **yes** | **yes** | yes after descent | closest prime-specific; already Route139 component |
| Korolev 2019 Thm 1 | yes | no | nonhomogeneous inverse+linear | yes | no | unit numerator only | literal `b=0` not covered |
| DFI 1997 Thms 1–2 | no, generic coefficients | yes | generic inverse variable | denominator variable | not Baker q-average | yes | generic-coefficient near miss |
| Bettin–Chandee Thm 1 | no, generic coefficients | yes | yes in trilinear fraction | variable denominator | internal trilinear | yes | exactly Route135 technology |
| Wright 2026 Thm 2.1 | no, generic coefficients | yes | yes | fixed denominator factor | applications average q | yes | Wright `R` is denominator factor, not residual |
| FKM 2014 Thm 1.17 | no prime gain in Type II | **yes** | trace `K(rp)` can model inverse at prime modulus | **prime modulus only** | no | yes at unit residue | strong structural near miss |
| Pascadi 2026 Thm 7.1 | no | yes | **complete Kloosterman**, not fraction | yes | no | unit `a` | kernel mismatch |
| Milićević–Qin–Wu 2025 Thm 1.1 | no | yes | **complete Kl2**, not fraction | **all q** | no | unit `c` | strongest all-q complete-Kl near miss |
| Blomer–Pascadi 2026 Thm 1.1 | no | yes | **complete Kloosterman**, not fraction | **all c** | no | unit `a` | newest all-modulus complete-Kl near miss |

The matrix shows the missing corner cleanly: the “prime analytically used” column and the “signed residual joint” column are never simultaneously accompanied by arbitrary composite-modulus averaging in the correct reciprocal-product phase.

---

## 9. Primary-source ledger

1. Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372, Theorem 2, p. 352. Primary text independently inspected from cached article text.
2. Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314, Theorem 3.1 p. 297; Corollary 2.6 p. 296. Primary journal PDF inspected.
3. W. Duke, J. Friedlander, H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43, Theorems 1–2 p. 24. Primary author PDF inspected.
4. Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769, Theorem 1 p. 2; Adv. Math. 328 (2018), 1234–1262. Primary arXiv PDF/source inspected.
5. Étienne Fouvry, Emmanuel Kowalski, Philippe Michel, *Algebraic trace functions over the primes*, arXiv:1211.6043; Duke Math. J. 163 (2014). Theorems 1.5 pp. 3–4, 1.7 p. 4, 1.17 p. 10. Primary arXiv PDF/source inspected.
6. M. A. Korolev, *Kloosterman sums with primes to composite moduli*, arXiv:1911.09981, Theorem 1 p. 3. Primary arXiv PDF inspected.
7. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, Theorem 2.1 p. 4, Corollary 2.2 p. 4, Theorem 2.3 p. 5. Primary v2 PDF/source inspected.
8. Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672; Ann. Sci. ENS 55.2 (2022), 537–568. Primary source inspected for theorem architecture.
9. Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445; Geom. Funct. Anal. (online 21 Aug 2026), Theorem 7.1 preprint p. 36. Primary PDF/publication text inspected.
10. Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550v1 (10 Nov 2025), Theorem 1.1 p. 2. Primary arXiv PDF inspected.
11. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (27 Jul 2026), Theorem 1.1 p. 1. Primary source inspected.
12. Dong–Robles–Zeindler arXiv:2601.00292v1: explicitly marked withdrawn/unusable by the G375 task packet; **not used**.

---

## 10. Conclusion

The closest theorem to the full desired interface remains Baker 2012 on the prime-specific side and FKM/BC/Wright on the joint-signed side, but they meet only after sacrificing precisely the feature Route139 needs. The newest 2025–26 complete-Kloosterman theorems close a different gap (general composite fixed moduli with arbitrary coefficients) and do not directly convert to the reciprocal prime × signed-residual modulus average.

The first exact obstruction is therefore not a missing epsilon in Baker: it is the absence, among the checked literature, of a theorem coupling prime analytics and residual-sign cancellation **before** the residual family is counted absolutely.

Goldbach remains OPEN.

## Freeze record

RESULT.md frozen read-only before digest. SHA-256: `3c3cc1736942d7e6803f8defc7889c5fc063e89d0c98e2843fe2499cb12fa51b`.
No subsequent RESULT.md edits permitted for this child.

