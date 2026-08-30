# G364 RESULT — joint prime × signed-κ lower-prime attack

Date: 2026-08-30  
Durable child: `goldbach-g364-260830`  
Logical session: `s_febe7da6e8978afcb6e6bca7`

## Verdict

**No new unconditional H5 subregion is deleted. Goldbach remains OPEN.**

The main output is instead a quantitative obstruction / missing-theorem interface for the lower-prime part of Route139.

At the worst primitive Route139 layer
\[
A=N^{1/2},\qquad Q=A,\qquad M=N^\beta,
\]
write the peeled prime and signed residual lengths as
\[
P=N^\tau,\qquad R_0=N^\rho,\qquad \tau+\rho=\beta,
\]
with Baker's prime window
\[
Q^{1/2}\lesssim P\lesssim Q,
\qquad \frac14\le \tau\le\frac12.
\]
Here `R_0` denotes the dyadic residual-`r` length, not the earlier roughness parameter.

Route139's existing Baker estimate, after restoring `r` by absolute values, has primitive exponents
\[
\boxed{E_{B,1}=\frac{11}{20}+\beta-\frac{\tau}{5}},
\qquad
\boxed{E_{B,2}=\frac12+\beta-\frac{\tau}{12}}.
\tag{G364.1}
\]
Thus the already-certified upper-prime component is precisely the fixed-margin region
\[
\boxed{
\tau>\max\left(\frac14,5\beta-\frac94,12\beta-6\right).
}
\tag{G364.2}
\]
At the H5 wall `\beta=10/19`, the first Baker threshold is `\tau>29/76`; at `\beta=13/24`, the second threshold reaches `\tau>1/2`.  The lower-prime problem is therefore not a vague slogan: it is the remaining band between `\tau=1/4` and (G364.2).

### New proved quantitative facts

1. **[proved_lemma] The most direct sign-preserving joint `p×r` multiplicative-Fourier bound is still too weak.**  On a primitive squarefree modulus `q\asymp Q`, for
   \[
   T_q(C)=\sum_{p\sim P}\alpha_p\sum_{r\sim R_0}\beta_r
   e_q(C\overline{pr}),
   \qquad \beta_r\asymp \kappa(r),
   \]
   multiplicative Fourier expansion on `(Z/qZ)^*` gives
   \[
   \boxed{|T_q(C)|\ll q^{1/2}\|\alpha\|_2\|\beta\|_2.}
   \tag{G364.3}
   \]
   Since
   \[
   \|\alpha\|_2\ll P^{1/2}(\log N)^{O(1)},
   \qquad
   \|\beta\|_2\ll R_0^{1/2}(\log N)^{3/2},
   \]
   this is
   \[
   |T_q(C)|\ll (qPR_0)^{1/2}(\log N)^{O(1)}.
   \tag{G364.4}
   \]
   Restoring the `q\asymp Q` family, while using the same Route139 cancellation of the Poisson prefactor against the frequency length, yields
   \[
   Q^{3/2}(PR_0)^{1/2}N^{o(1)}
   =N^{\frac32\alpha+\frac12\beta+o(1)}.
   \tag{G364.5}
   \]
   Hence at `\alpha=1/2`
   \[
   \boxed{E_{\rm joint}=\frac34+\frac\beta2.}
   \tag{G364.6}
   \]
   It is power-saving only for `\beta<1/2`, so it misses the entire live H5 corridor `\beta>10/19`.

   Numerically the deficit is small but exact:
   \[
   E_{\rm joint}-1=\frac{\beta-1/2}{2}.
   \]
   Therefore at the two requested landmarks the missing power is
   \[
   \boxed{N^{1/76}\quad(\beta=10/19)},
   \qquad
   \boxed{N^{1/48}\quad(\beta=13/24)}.
   \tag{G364.7}
   \]
   Equivalently, in the modulus scale `Q=N^{1/2}`, an extra factor between `Q^{-1/38}` and `Q^{-1/24}` is required beyond this bare joint `L^2` estimate.

2. **[proved_lemma] Mere Cauchy/orthogonality in the Poisson frequency does not repair (G364.6).**  In the primitive layer the frequency length is
   \[
   J\asymp \frac{AM}{N}=N^{\beta-1/2}.
   \]
   Expanding a second moment over `j` produces product-congruence energy for `pr`.  Since `PR_0=N^\beta>Q=N^{1/2}`, the main collision term is already of size `(PR_0)^2/Q`; after the `J^{-1}` Poisson normalization, the same power `3/4+\beta/2` reappears.  Thus simple `j`-averaging plus Parseval is not the missing ingredient.

3. **[proved_lemma] The exact amount of signed-residual saving needed on top of Baker is modest.**  Suppose one could replace the termwise residual restoration by a genuinely joint theorem of the schematic form
   \[
   \boxed{
   \sum_{q\asymp Q}
   \left|\sum_{r\asymp R_0}\kappa(r)w_r
   \sum_{p\asymp P\atop p\ {m prime}}(\log p)w_p
   e_q(C_{q,r}\bar p)\right|
   \ll
   R_0^{1-\sigma}
   \left(Q^{11/10}P^{4/5}+QP^{11/12}\right)N^{o(1)},
   }
   \tag{G364.8}
   \]
   uniformly in the actual fixed-target numerator/gcd/frequency families.  The crucial point is that (G364.8) preserves Baker's `q,p` powers while gaining `R_0^{-\sigma}` from the signed residual instead of replacing Baker by a generic bilinear `L^2` estimate.

   In the primitive layer this changes (G364.1) to
   \[
   E_{1,\sigma}=\frac{11}{20}+\beta-\frac\tau5-\sigma(\beta-\tau),
   \]
   \[
   E_{2,\sigma}=\frac12+\beta-\frac\tau{12}-\sigma(\beta-\tau).
   \tag{G364.9}
   \]
   Over the unresolved lower-prime interval, the worst residual-saving demand occurs at the smallest Baker prime `\tau=1/4`.  A sufficient uniform condition is
   \[
   \boxed{
   \sigma>\frac{\beta-1/2}{\beta-1/4}.
   }
   \tag{G364.10}
   \]
   The required exponent therefore rises only from
   \[
   \boxed{\sigma>\frac{2}{21}\quad\text{at }\beta=\frac{10}{19}}
   \]
   to
   \[
   \boxed{\sigma>\frac17\quad\text{at }\beta=\frac{13}{24}}.
   \tag{G364.11}
   \]
   The second Baker term requires less: at the same endpoints its requirements are `5/252` and `1/14` respectively.

   Consequently, **a uniform residual gain `R_0^{-1/7-\varepsilon}` of Baker-compatible type would close the entire requested lower-prime corridor up to every fixed margin below `\beta=13/24`.**  A square-root residual gain `R_0^{-1/2}` would be far stronger than necessary.

4. **[proved_lemma] The generic joint character bound gets only halfway to the hardest Baker endpoint.**  At `\tau=1/4`, the first Baker exponent is
   \[
   E_{B,1}=\frac12+\beta,
   \]
   while (G364.6) is
   \[
   E_{\rm joint}=\frac34+\frac\beta2.
   \]
   Thus the generic sign-preserving `L^2` step removes exactly half of the excess `\beta-1/2` but leaves the other half.  At `\beta=10/19`, this changes the first-term excess from `1/38` to `1/76`; at `\beta=13/24`, from `1/24` to `1/48`.  This explains quantitatively why simply saying “do Cauchy in `r` before taking absolute values” is not enough.

No theorem audited in G364 supplies (G364.8) for the complete Route139 fixed-target squarefree modulus family.

---

## 1. Exact lower-prime geometry inherited from Route139

Route139 starts from the cube-free support of
\[
\kappa=\mu*\mu.
\]
If `\kappa(m)\ne0`, write uniquely
\[
m=uv^2,
\qquad u,v\ \text{squarefree},\quad (u,v)=1,
\]
and on squarefree `u>1` use
\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\tag{G364.12}
\]
After the Route125 gcd split and writing `u=rp`, the nonzero Poisson phase has the form
\[
e_{a_0}\!\left(K\overline{rp}\right)
\tag{G364.13}
\]
(up to the already-audited fixed invertible factors `h,v^2` and primitive phase descent).  The residual coefficient `\kappa(r)` is signed.  G364's purpose was to avoid the Route139 step
\[
\sum_r |\kappa(r)|\,|S_{a_0}(K\bar r;P)|
\]
which loses all cancellation in `r`.

For the power ledger it is enough to inspect the primitive worst layer
\[
g=h=v=1.
\]
If even this optimistic layer is not controlled by a candidate joint estimate, gcd overlap or square parts cannot manufacture a theorem for it.  Conversely, any claimed whole-H5 deletion would still have to restore the nonprimitive layers separately.

With
\[
Q=N^{\alpha},\quad P=N^\tau,\quad R_0=N^\rho,
\quad \tau+\rho=\beta,
\]
Baker's theorem requires `Q^{1/2}\lesssim P\lesssim Q`.  At `\alpha=1/2`, this is exactly `1/4\le\tau\le1/2`.

Substituting `\rho=\beta-\tau` into Route139's certified primitive exponents gives (G364.1).  Solving each inequality `E_{B,i}<1` gives
\[
\tau>5\beta-\frac94,
\qquad
\tau>12\beta-6,
\]
which proves (G364.2).  Their crossover is at
\[
\beta=\frac{15}{28}.
\]
So the upper-prime Baker boundary moves continuously from `29/76` at the BC wall to `1/2` at `13/24`.

---

## 2. Proof of the joint multiplicative-Fourier lemma

Let `q` be squarefree and assume the phase numerator `C` is primitive modulo `q`.  Put
\[
K_q(x)=e_q(C\bar x),\qquad x\in(\mathbb Z/q\mathbb Z)^*.
\]
For a Dirichlet character `\chi\pmod q`, its multiplicative Fourier coefficient is
\[
\widehat K_q(\chi)
=\sum_{x\bmod q}^*e_q(C\bar x)\overline{\chi(x)}.
\]
After inversion `y=\bar x` and CRT, this is a product of local Gauss/Ramanujan sums.  At each prime `\ell\mid q`, a nonprincipal local character contributes magnitude `\sqrt\ell`, while the principal local character contributes magnitude `1`.  Hence
\[
\boxed{|\widehat K_q(\chi)|\le q^{1/2}.}
\tag{G364.14}
\]

Multiplicative Fourier inversion gives
\[
T_q(C)
=\frac1{\varphi(q)}
\sum_{\chi\bmod q}
\widehat K_q(\chi)
A(\chi)B(\chi),
\]
where
\[
A(\chi)=\sum_{p\sim P}\alpha_p\chi(p),
\qquad
B(\chi)=\sum_{r\sim R_0}\beta_r\chi(r).
\]
If `P,R_0<q`, as on the primitive lower-prime layers under discussion, character orthogonality and Cauchy give
\[
\sum_\chi|A(\chi)|^2
=\varphi(q)\sum_p|\alpha_p|^2,
\qquad
\sum_\chi|B(\chi)|^2
=\varphi(q)\sum_r|\beta_r|^2,
\]
up to harmless coprimality deletions.  Combining with (G364.14) proves (G364.3).

For the residual coefficient, on squarefree support
\[
|\kappa(r)|^2=4^{\omega(r)}.
\]
The Euler product for
\[
\sum \mu^2(r)4^{\omega(r)}r^{-s}
\]
has a fourth-order zeta pole times an Euler product regular at `s=1`; standard divisor-function majorants therefore give
\[
\sum_{r\le R_0}\mu^2(r)4^{\omega(r)}
\ll R_0(\log 2R_0)^3.
\tag{G364.15}
\]
This proves the stated `L^2` norm and (G364.4).

If primitive phase descent shrinks the modulus below `P` or `R_0`, residue collisions only worsen the orthogonality bound by factors of the shape `(1+P/q')^{1/2}` or `(1+R_0/q')^{1/2}`.  Thus the primitive layer used in (G364.6) is the optimistic version of this method.  Since it already fails for `\beta>1/2`, nonprimitive descent cannot rescue the generic character argument.

---

## 3. Current theorem-interface audit

### 3.1 Baker 2012 — exactly the `p` strength we want, but no signed `r` average

Primary source: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2.  Cached primary text was read directly from `outputs/G206/sources/baker_2012.txt`; G206's RESULT/TRACE were not used.

Baker defines
\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p)
\]
and proves
\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon,
\qquad Q^{1/2}\le x\le2Q.
}
\tag{G364.16}
\]
The averaging variable is the outer modulus `q`; the numerator can be maximized separately for each `q`.  This is why Route139 may set the numerator to one depending on a frozen `r`, but exactly that freezing forces the subsequent `\sum_r|\kappa(r)|` restoration.

G364 found no statement in Baker's theorem that allows the signed `r` family to remain inside (G364.16).

### 3.2 Bettin–Chandee — collapsing `pr` returns Route135

Primary source: S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234–1262; arXiv:1502.00769.  The cached primary TeX was read directly.

Their theorem controls
\[
\sum_{a\sim A,m\sim M,n\sim N\atop(m,n)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]
with arbitrary independent coefficient sequences and the well-known two-term bound used in Route135.

For (G364.13), reciprocity can put the product `pr` into a single inverse variable.  But then `p` and `r` are collapsed into one coefficient indexed by `u=pr`; summing the prime-peel identity reconstructs the original `\kappa(u)` coefficient.  The result is exactly the Route135 BC geometry, whose fixed-margin wall at `A\asymp N^{1/2}` is `\beta<10/19`.

Trying instead to keep `p` and `r` separate makes the BC numerator depend on the other inverse variable (schematically `a\equiv C\bar r\pmod q`), so the coefficient is no longer an independent `\nu_a`.  Thus the published three-variable theorem does not compose Baker's prime gain with signed-residual cancellation.  A genuine four-variable/structured-coefficient theorem would be needed.

### 3.3 Wright 2026 — fixed denominator factor is not a variable signed residual

Primary source: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (2026), cached TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Wright's main Kloosterman-fraction theorem improves Bettin–Chandee when an **exact fixed factor** `R` divides the denominator.  That `R` is not an averaging variable with coefficient `\kappa(r)`.  Setting it equal to the Route139 residual requires freezing `r`, which reintroduces precisely the absolute restoration G364 is trying to avoid.

The associated unbalanced-convolution corollary is also not legally substitutable pre-Poisson.  Its discrepancy theorem averages outer progression moduli `q` with a **fixed integer residue `a`** satisfying, in the widest directly relevant clauses, `|a|\le X/12` (or a much smaller bound).  In the Goldbach application the fixed residue is the target integer `N`, while the product size is `X\asymp mf\lesssim N`; the required small-residue hypothesis fails.  Replacing `N` by `N\bmod q` separately for each varying modulus changes the fixed theorem parameter with `q` and is an illegal transfer.

### 3.4 Fouvry–Kowalski–Michel–Sawin 2025/26 — perfect product geometry, excluded sheaf

Current source checked: É. Fouvry, E. Kowalski, P. Michel, W. Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459 (current 2026 version).

Their Type-II theorem is structurally tempting because it treats
\[
\sum_{m,n}\alpha_m\beta_n K(m^b n^c)
\]
for prime modulus and arbitrary coefficient sequences.  Taking
\[
K(x)=e_q(C/x)
\]
would match the Route139 product `x=pr` exactly.

However their Definition 1.2 requires the underlying sheaf to be **gallant**: the geometric monodromy action is irreducible and its identity component is a simple algebraic group (in particular rank at least `2`), or the finite monodromy contains a quasisimple normal core.  The kernel `e_q(C/x)` is a rank-one Artin–Schreier pullback.  It is therefore not gallant, so the theorem does not apply.  This is an exact theorem-hypothesis failure, not merely an exponent mismatch.

### 3.5 Pascadi / Blomer–Pascadi 2025–2026 — complete Kloosterman sums, different kernel

Alexandru Pascadi's *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums* (arXiv:2511.08445; GAFA, published 21 Aug 2026) gives strong Type-II estimates for bilinear forms in complete Kloosterman sums `S(am,n;c)` for composite moduli.  The July 2026 Blomer–Pascadi work likewise advances bilinear complete-Kloosterman estimates.

The Route139 joint kernel is the rank-one reciprocal additive character
\[
e_q(C\overline{pr}),
\]
not a complete Kloosterman sum with a free summation variable.  No direct specialization found in these papers turns their complete-sum theorem into (G364.8) while preserving the fixed-target numerator and the signed residual.

### 3.6 Xu–Zhang 2026 — closest new candidate, not certified here

Sen Xu and Tianping Zhang, *Bounds on bilinear sums of generalized Kloosterman sums over arbitrary sets*, J. Number Theory 281 (2026), 373–396, DOI `10.1016/j.jnt.2025.09.027`, is especially relevant: the published abstract explicitly advertises bilinear estimates with two variables from arbitrary subsets of `F_p`, and search-indexed text indicates reciprocal phases of the same broad finite-field type.

G364 does **not** promote this to a usable theorem.  The full theorem statement/hypotheses were not available from an auditable primary full text in this run (the publisher blocked full-text access), while the available metadata is insufficient to verify all size hypotheses.  Moreover the paper works over a prime field/fixed prime modulus; Route139 requires the complete squarefree reduced-modulus family together with the outer `q` average.  Even a useful prime-modulus component would therefore not by itself delete the whole lower-prime H5 band.

This is the most plausible specific theorem to re-audit if a primary full text becomes available, but no G364 claim depends on it.

### 3.7 Withdrawn DRZ preprint is not used

Anji Dong, Nicolas Robles, Dirk Zeindler, arXiv:2601.00292 v1, claimed an improvement to bilinear Kloosterman fractions.  The current e-print note states that a missing `L^2` factor destroys the claimed improved bound.  Per the G364 task packet it is withdrawn/unusable and contributes no input here.

### 3.8 Binary Möbius context

Banks–Shparlinski, *Multiple sums with the Möbius function* (Q. J. Math. 77 (2026), 109–; arXiv:2506.08787), explicitly distinguishes tractable ternary-type Möbius sums from binary analogues that remain out of reach.  This is context only; no theorem from that paper is invoked as an estimate for G364.

---

## 4. Why a square-root residual gain would be decisive

It is useful to separate two facts:

- Baker already supplies a strong modulus-averaged reciprocal estimate for the prime variable.
- The residual `\kappa(r)` has substantial signed structure, but current generic ways of exposing that structure discard Baker's prime gain.

If a future theorem achieved the natural square-root residual improvement in (G364.8), `\sigma=1/2`, then
\[
E_{1,1/2}=\frac{11}{20}+\frac\beta2+\frac{3\tau}{10},
\]
\[
E_{2,1/2}=\frac12+\frac\beta2+\frac{5\tau}{12}.
\tag{G364.17}
\]
For `\beta\le13/24` and `1/4\le\tau\le1/2`, both are strictly below `1`; at the top corner `(\beta,\tau)=(13/24,1/2)`, the second is only `47/48`.  Thus a genuine `R_0^{1/2}`-scale cancellation theorem would have comfortable room, not a knife-edge gain.

This also shows that the correct research objective is **not** to improve Baker's prime exponents by a large amount.  The smallest missing ingredient is cancellation in the residual family that can be composed with Baker without applying absolute values between the two variables.

---

## 5. Weakest specialized missing theorem

For the requested corridor it is enough to prove a fixed-target theorem with the following qualitative interface.

For every fixed `\varepsilon>0`, every fixed-margin dyadic Route139 block with
\[
\frac{10}{19}+\varepsilon<\beta<\frac{13}{24}-\varepsilon,
\qquad
\frac14+\varepsilon\le\tau\le\frac12-\varepsilon,
\qquad
\rho=\beta-\tau,
\]
and for the exact reduced-modulus/gcd/frequency family produced by Route125/139, prove the Baker-shaped bound (G364.8) with
\[
\boxed{
\sigma>rac{\beta-1/2}{\beta-1/4}+c(\varepsilon)
}
\tag{G364.18}
\]
(or any stronger uniform `\sigma>1/7+c(\varepsilon)` throughout the entire corridor).

The theorem must:

- average the **actual outer reduced moduli** before absolute values, as Baker does;
- keep the residual `\kappa(r)` inside the estimate;
- be uniform for every fixed even Goldbach target `N`;
- allow the numerator dependence generated by fixed `N`, gcd descent and Poisson frequency;
- survive primitive-modulus descent and the complete `g,h,v,j` family restoration;
- not replace the fixed target by an average over targets, shifts, or residues.

A theorem of this strength would be a genuine new lower-prime component lemma.  G364 found no established theorem with this interface.

---

## 6. Claim ledger

- Route139 primitive lower-prime exponent formula (G364.1): **PROVED from the parent-certified Route139 ledger**.
- Exact existing Baker threshold (G364.2): **PROVED algebraically**.
- Multiplicative-Fourier joint bound (G364.3)–(G364.6): **PROVED LEMMA** on the optimistic primitive squarefree layer.
- Deficit `N^{1/76}` at `10/19` and `N^{1/48}` at `13/24`: **PROVED arithmetic consequence**.
- Simple `j`-second-moment removes the deficit: **NO**; its collision term returns the same power.
- Needed Baker-compatible residual gain (G364.10)–(G364.11): **PROVED sufficient exponent ledger**.
- Uniform `R_0^{-1/7-\varepsilon}` Baker-compatible residual saving closes the requested lower-prime corridor: **CONDITIONAL** on the missing theorem and the already-certified Route139 family restoration.
- Bettin–Chandee directly supplies that theorem: **NO**, product collapse / coefficient-dependence obstruction.
- Wright 2026 directly supplies it: **NO**, fixed denominator factor and fixed-small-residue hypotheses mismatch.
- FKMS 2025/26 directly supplies it with `K(x)=e_q(C/x)`: **NO**, rank-one kernel violates the gallant-sheaf hypothesis.
- Pascadi / Blomer–Pascadi complete-Kloosterman results directly supply it: **NO theorem map identified**.
- Xu–Zhang 2026 supplies a certified full Route139 theorem: **NOT ESTABLISHED**; highly relevant prime-field candidate, but exact primary theorem interface was not available and prime modulus alone is incomplete.
- DRZ arXiv:2601.00292: **WITHDRAWN / UNUSABLE** for the claimed improvement.
- New unconditional deleted H5 subregion from G364: **NONE**.
- Goldbach conjecture: **OPEN**.

## Bottom line

G364 does not close the lower-prime H5 band, but it reduces the vague request “use the sign of `\kappa(r)` jointly with the prime” to a sharply quantified theorem target.

At `A\asymp N^{1/2}`, the direct sign-preserving `p×r` `L^2` mechanism stops at `\beta<1/2`; it misses the current BC wall by only `N^{1/76}` and the Route139 top by `N^{1/48}`.  The missing theorem need not deliver square-root cancellation in `r`: preserving Baker's existing prime/modulus exponents while gaining only `R_0^{-2/21-o(1)}` near `10/19`, rising to `R_0^{-1/7-o(1)}` near `13/24`, is already enough.

That is the exact lower-prime interface exposed by G364.  No audited 2026 theorem currently supplies it for the complete fixed-target squarefree-modulus family.  Goldbach remains OPEN.
