# G375 RESULT — prime × signed residual reciprocal averages

## Verdict

**Negative certificate / theorem near-miss, with a quantitative no-go for the freeze-residual strategy.**

I found no checked 2010–2026 primary theorem that simultaneously controls the Route139 object

\[
\sum_{q\asymp Q} w_q
\sum_{r\asymp R}\kappa(r)
\sum_{\substack{p\asymp P\\p\text{ prime}}}(\log p)
W_{q,r,p}\,e_q(K_q\overline{rp})
\tag{375.1}
\]

while retaining all of the following: genuine analytic use of primality, the signed residual before absolute values, arbitrary/composite moduli with the needed modulus family, fixed-target uniformity, and exact primitive/nonprimitive descent.

The closest **prime-specific** result is Baker 2012, Theorem 2 (Acta Arith. 156.4, p. 352): it averages genuine prime reciprocal sums over arbitrary/composite `q~Q`, but Route139 must freeze `r` before applying it. Restoring `r` by triangle inequality is exactly the loss already measured in Route139.

The closest **joint-signed** families are Bettin–Chandee/DFI/Wright and FKM. They preserve arbitrary coefficients jointly, but either do not exploit primality or require prime modulus. The newest Pascadi, Milićević–Qin–Wu, and Blomer–Pascadi theorems handle arbitrary coefficients for complete Kloosterman-sum kernels over general composite moduli, not the incomplete reciprocal product phase (375.1), and do not supply the required `q` average plus prime-specific gain.

This is a literature/interface certificate, not a proof that no future theorem of the required kind can exist. Route135's zero Fourier mode is already closed and is not reopened here; the relevant theorem-scale objective for every newly deleted box remains `o(N/log N)` after all outer family counts.

---

## Exact Route139 target

Route139 uses `kappa=mu*mu`. For squarefree `u>1`,

\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\tag{375.2}
\]

On a dyadic peeled block `u=rp`, the coefficient of the genuine prime is still the signed residual `kappa(r)`. After the Route125 gcd reduction and Poisson step, fixing harmless outer coordinates leaves the reciprocal phase

\[
e_{a_0}(K\overline{rp}),\qquad q=a_0=A/g.
\]

Thus a useful new theorem must gain in `(r,p)` **jointly**. A prime-only theorem followed by

\[
\left|\sum_r\kappa(r)T_r\right|
\le \sum_r|\kappa(r)|\,|T_r|
\tag{375.3}
\]

pays the full residual-family size and is precisely the already-audited Route139 component method.

---

## Candidate theorem ledger

### Baker 2012 — closest prime-specific theorem

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), no. 4, 351–372, **Theorem 2, p. 352**.

For

\[
S_q(a;x)=\sum_{x<p\le2x,(p,q)=1}e_q(a\bar p),
\]

and `Q^(1/2)<=x<=2Q`,

\[
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_ε
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^ε.
\tag{375.4}
\]

- **Averaging variable:** arbitrary integer/composite moduli `q~Q`.
- **Coefficients:** genuine prime indicator; no extra signed residual.
- **Primitive condition:** `(a,q)=1`, with a maximum over the primitive numerator.
- **Fixed target:** legal after exact gcd descent because the numerator may be any primitive residue; no target average is used.
- **Route139 mapping:** freeze `r`, replace `a` by `K\bar r`, apply (375.4), then restore `sum|kappa(r)|`. This is exactly the already-certified upper-prime component, not a whole residual theorem.

### Fouvry–Shparlinski 2011

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), **Theorem 3.1, p. 297**:

\[
S_q(a;x)\ll_ε
(x^{15/16}+q^{1/4}x^{2/3})q^ε,
\quad x^{3/4}\le q\le x^{4/3},\quad(a,q)=1.
\tag{375.5}
\]

This genuinely uses primes and permits composite `q`, but is an individual-modulus prime-only estimate. Corollary 2.6 (p. 296) has a modulus-average generic double reciprocal sum, but not the genuine-prime-plus-signed-residual combination.

### Korolev 2019

M. A. Korolev, *Kloosterman sums with primes to composite moduli*, arXiv:1911.09981, **Theorem 1, p. 3**, treats

\[
\sum_{n\le X}'\Lambda(n)e_q(a\bar n+bn)
\]

for composite `q` in power-saving ranges, but assumes `(ab,q)=1`. Therefore the theorem does **not** literally specialize to the homogeneous Route139 phase by setting `b=0`. It also has no joint signed residual and no `q~Q` average.

### Duke–Friedlander–Iwaniec 1997

W. Duke, J. Friedlander, H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), **Theorems 1–2, p. 24**. For arbitrary complex `alpha_m,beta_n`, they bound

\[
\sum_{m\asymp M,n\asymp N,(m,n)=1}
\alpha_m\beta_n e_n(a\bar m),
\]

including

\[
\ll_ε \|\alpha\|_2\|\beta\|_2
(a+MN)^{3/8}(M+N)^{11/48+ε}.
\tag{375.6}
\]

Signed residuals are allowed as generic coefficients, but prime support is not analytically exploited and there is no separate Baker-style composite-modulus average.

### Bettin–Chandee 2015/2018

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769, **Theorem 1, preprint p. 2**, published Adv. Math. 328 (2018), 1234–1262.

For arbitrary complex coefficients,

\[
\mathcal B(M,N,A)
=\sum_{a,m,n,(m,n)=1}
\alpha_m\beta_n\nu_a e\!\left(\vartheta\frac{a\bar m}{n}\right),
\]

their Theorem 1 gives the standard two-term BC bound

\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+ε}(M+N)^{1/4}
 +(AMN)^{3/8+ε}(AN+AM)^{1/8}\right).
\tag{375.7}
\]

This is already Route135 technology. It preserves signs but treats a prime-supported coefficient generically, so the Route139 peel does not create a new analytic gain.

### Wright 2026

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, **Theorem 2.1, p. 4**.

Wright defines

\[
\mathcal B(M,N,A;R)
=\sum_{a,m,n,(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\tag{375.8}
\]

and proves an improved BC-type bound when `M<<N^2` and `R<<M^A`.

**Mapping failure:** Wright's `R` is a **fixed denominator factor**. Route139's `r` is a varying signed residual inside the inverse variable `rp`. Identifying them is illegal. Wright's Corollary 2.2 / Theorem 2.3 improve unbalanced-convolution dispersion but do not add prime-specific cancellation to (375.1).

### Fouvry–Kowalski–Michel 2014

Étienne Fouvry, Emmanuel Kowalski, Philippe Michel, *Algebraic trace functions over the primes*, arXiv:1211.6043; Duke Math. J. 163 (2014).

- **Theorem 1.5, pp. 3–4:** genuine primes against a non-exceptional trace weight, **prime modulus only**.
- **Theorem 1.7, p. 4:** Möbius against a trace weight, separately.
- **Theorem 1.17, p. 10:** for prime modulus `p_0`, arbitrary `alpha,beta`,

\[
\sum_{m,n}\alpha_m\beta_nK(mn)
\ll \|\alpha\|_2\|\beta\|_2(MN)^{1/2}
\left(p_0^{-1/4}+M^{-1/2}
 +p_0^{1/4}(\log p_0)^{1/2}N^{-1/2}\right).
\tag{375.9}
\]

Theorem 1.17 is the closest **joint product** theorem: one can insert `alpha_r=kappa(r)` and a prime-supported `beta_p`. But it treats that prime support as a generic coefficient and requires the modulus itself to be prime, whereas Route139 must handle arbitrary composite `a_0`. The prime-specific Theorem 1.5 and Möbius-specific Theorem 1.7 do not combine the two signs in one theorem.

### Pascadi 2026

Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445; GAFA 2026, **Theorem 7.1, preprint p. 36**.

Arbitrary signed coefficients and composite fixed modulus are allowed, but the kernel is the **complete** classical Kloosterman sum `S(am,n;c)`. There is no genuine prime inner variable and no `q` average. The incomplete reciprocal exponential (375.1) does not map directly to this theorem.

### Milićević–Qin–Wu 2025

Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550v1, **Theorem 1.1, p. 2**.

For every positive integer modulus `q`, arbitrary complex `alpha,beta`, and `(c,q)=1`, under

\[
M\le Nq^{1/4},\qquad M^{7/5}N<q^{3/2},\qquad MN\le q^{5/4},
\]

they prove

\[
\sum_{m\le M,n\le N}\alpha_m\beta_n\mathrm{Kl}_2(cmn;q)
\ll q^ε\|\alpha\|_2\|\beta\|_2(MN)^{1/2}
\left(M^{-1/2}q^{1/6}+M^{-3/25}N^{-3/10}q^{1/5}+(MN)^{-3/16}q^{11/64}\right).
\tag{375.10}
\]

This is a strong all-modulus arbitrary-coefficient theorem, but for a **complete Kloosterman kernel**, per fixed modulus. It does not directly estimate `e_q(K overline{rp})`, does not average `q`, and does not use a prime-supported variable analytically. Completion introduces an extra Fourier variable rather than yielding (375.10) by substitution.

### Blomer–Pascadi 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, **Theorem 1.1, p. 1**.

For all moduli `c` and arbitrary complex coefficients it improves bilinear forms in complete Kloosterman sums, including a `c^{-1/32}` saving in the critical square-root-length range. This is the newest powerful general-modulus complete-Kloosterman result checked, but it has the same kernel/fixed-modulus/no-prime-specific mismatch as Pascadi/MQW.

### Fouvry–Radziwiłł and dispersion results

Fouvry–Radziwiłł's unbalanced-convolution theorem and Wright's improvements average progression discrepancies over `q` with a Siegel–Walfisz coefficient. They are fixed-residue compatible but do not directly estimate the reciprocal product phase with a genuine prime and signed residual.

### Withdrawn source guardrail

Dong–Robles–Zeindler arXiv:2601.00292v1 is marked withdrawn/unusable in the G375 packet. **No theorem from it is used here.**

---

## Quantitative ledger

Let, in the worst primitive squarefree Route139 layer,

\[
A=N^\alpha,\quad M=N^\beta,\quad Q=N^\alpha,
\quad P=N^\tau,\quad R=N^\rho,
\quad \rho+\tau=\beta.
\tag{375.11}
\]

Freezing `r`, applying Baker, and then restoring `sum_r|kappa(r)|` gives exactly

\[
\boxed{
E_1=\frac{11}{10}\alpha+\beta-\frac15\tau,
\qquad
E_2=\alpha+\beta-\frac1{12}\tau.
}
\tag{375.12}
\]

Baker requires `alpha/2 <= tau <= alpha` up to dyadic/logarithmic margins.

At `alpha=1/2`:

- `P~Q`, `tau=1/2`: `E_1=beta+9/20`, `E_2=beta+11/24`; the binding threshold is
  \[
  \beta<13/24=0.541666\ldots,
  \]
  giving Route139's genuine but component-only extension beyond Route135's `10/19` wall.

- `P~Q^{1/2}`, `tau=1/4`: `E_1=beta+1/2`; hence
  \[
  \boxed{\beta<1/2},
  \]
  so the lower Baker edge cannot touch the live BC exterior `beta>=10/19`.

At the BC wall `beta=10/19`, the stronger Baker condition is

\[
\tau>\frac{29}{76}=0.381578\ldots.
\tag{375.13}
\]

Since `Q=N^{1/2}`, this is

\[
\boxed{P>Q^{29/38}=Q^{0.763157\ldots}}.
\tag{375.14}
\]

Thus the known freeze-residual machinery is quantitatively an **upper-prime** theorem. The missing lower-prime theorem must cancel the signed residual jointly, not merely improve a logarithm or a small exponent in the prime-only bound.

The theorem-scale target inherited from the parent is explicitly

\[
\boxed{o(N/\log N)}
\]

after all outer-family counts. A candidate theorem cannot be certified from its inner saving alone; every `r`, gcd-descent, dyadic, and smooth-family multiplicity must be restored.

---

## Primitive/nonprimitive and fixed-N audit

For `(K,q)=1` and `(r,q)=1`, Baker applies with numerator `K\bar r`, and its maximum over primitive numerators is uniform in the fixed target `N` contained in `K`.

For `d=(K,q)>1`, write `q=dq'` and `K=dK'`. On `(rp,q)=1`,

\[
e_q(K\overline{rp})=e_{q'}(K'\overline{rp}),\qquad(K',q')=1.
\tag{375.15}
\]

This exact descent changes the modulus length and requires regrouping by `d`; it is not free. No theorem below is credited with the nonprimitive region unless its hypotheses actually allow it. In particular:

- Baker/FS require primitive numerator;
- Korolev Theorem 1 assumes `(ab,q)=1`;
- FKM works modulo a prime and the inverse trace weight is supported on units;
- Pascadi/MQW/Blomer–Pascadi state unit parameters for their complete-Kloosterman forms.

None of the positive mappings replaces fixed `N` by an average over targets. Fixed-target uniformity is therefore preserved in the statements actually credited here; the remaining obstruction is theorem shape, not target averaging.

---

## Reusable statement

### G375 freeze-residual no-go

Suppose a Route139 argument estimates each fixed-residual prime sum

\[
\sum_{p\asymp P\atop p\text{ prime}}
(\log p)W_p e_q(K\bar r\bar p)
\]

by a theorem uniform in its primitive numerator, and only afterwards sums over `r` by triangle inequality. Then it necessarily pays

\[
\sum_{r\asymp R}|\kappa(r)|=R(\log R)^{O(1)}.
\]

For Baker Theorem 2 this reproduces (375.12). At the square-root face it cannot reach `beta>=10/19` at `P~Q^{1/2}`, and merely reaching the BC wall requires `P>Q^{29/38}`. Therefore **any continuation that freezes `r` and restores it absolutely cannot turn Baker's lower prime edge into a new Route135-exterior deletion.**

This is a proved theorem-interface no-go for that procedure, not a lower bound on the original signed sum.

### Minimal missing theorem

A useful new input should control, for arbitrary composite `q~Q`,

\[
\sum_{q\asymp Q}
\left|
\sum_{r\asymp R}\gamma_r
\sum_{p\asymp P\atop p\text{ prime}}
(\log p)\omega_{q,r,p}
 e_q(A_q\overline{rp})
\right|
\tag{375.16}
\]

(or a stronger fixed signed `q` aggregate), uniformly for divisor-bounded signed `gamma_r` including `kappa(r)`, primitive `A_q` obtained from the exact fixed-`N` gcd descent, and smooth Route139 weights. It must gain over `R` times the prime-only bound in a range extending below `P=Q^{29/38}` at `alpha=1/2`, ideally to/below the `Q^{1/2}` transition.

No checked theorem supplies this interface.

---

## Goldbach

**OPEN.** G375 does not close the Route139 complements or binary Goldbach.
