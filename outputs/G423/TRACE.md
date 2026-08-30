# G423 TRACE — dedicated primary-source search for a two-prime M2 theorem

Date: 2026-08-30
Child: G423
Durable task: `goldbach-g423-260830`
Logical session: `s_f01e83bfc30483ac2099422e`
Status during writing: research complete, final RESULT pending freeze

## 0. Protocol / independence

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G423.md`;
- current parent synthesis needed to identify the literal M2 target, principally Routes 162, 165 and 172.

I did not read a sibling G423 theorem-search RESULT/TRACE. In particular, this child is not based on an unpublished sibling theorem verdict. The withdrawn Dong–Robles–Zeindler arXiv:2601.00292 v1 was returned by literature search but is excluded under the project source guardrail and is not used below.

All writes made by this child are under `outputs/G423/`.

Goldbach remains OPEN.

---

## 1. Exact M2 target recovered from the parent synthesis

The robust M2 atom is the residual-free balanced-semiprime cell

\[
u=p_1p_2,
\qquad q\asymp Q=N^{1/2},
\qquad p_1,p_2\asymp P=N^{\beta/2},
\qquad \frac47<\beta<\frac7{12},
\]

with reciprocal phase

\[
 e_q\!\left(K\overline{p_1p_2}\right)
 =e\!\left(\frac{K\overline{p_1}\,\overline{p_2}}q\right),
\]

where the numerator is fixed/adversarial and the full varying-modulus family `q~Q` must be retained.

The current direct Fouvry–Shparlinski barrier is

\[
Q P^{7/4}
=N^{1/2+7\beta/8}
=N^{1+(7\beta-4)/8}.
\]

Write

\[
\Delta_{\rm semi}(\beta)=\frac{7\beta-4}{8}.
\]

Then the direct bound is `N^(1+Delta_semi+o(1))`; on this interval

\[
0<\Delta_{\rm semi}(\beta)<\frac1{96},
\]

with limiting worst deficit `1/96` at `beta -> 7/12`.

The trivial complete family has size

\[
QP^2=N^{1/2+\beta};
\]

thus the existing Fouvry–Shparlinski mechanism has already earned a `P^(1/4)` saving over triviality. A replacement theorem must improve **that** averaged bound, not merely be nontrivial against `QP^2`.

---

## 2. Primary-source corpus independently cached

Fresh/current primary PDFs were cached under `outputs/G423/sources/`. Exact SHA-256 values used in this audit:

- Fouvry–Shparlinski 2011: `fs2011.pdf` — `BF269DB43E53BC028382BED61D7295D4E0C4FC475D06B9A51B7250D443AFD89D`.
- Baker 2012: `baker2012.pdf` — `2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.
- Irving 2013/2014: `irving2013.pdf` — `E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`.
- Bettin–Chandee: `bc2015.pdf` — `439665281E775E8369E222C959F2CAD0221AA57DC7D1338EFDAE1C99029D7F20`.
- Bourgain–Garaev reciprocal intervals, prime modulus: `bourgain_garaev2012.pdf` — `937F881BD7DE4BD5937618543A3516EA876232A1EA87E44F89E16D5FE711474D`.
- Bourgain–Garaev residue rings/composite modulus: `bourgain_residue_rings2013.pdf` — `3746ADB39E0A64BDBAB19F49596E9623BA943CA505211B95224ED0CA04D8D785`.
- Shparlinski, short products of primes: `shparlinski_short_products2019.pdf` — `EAD3A77CC6080C811B1845F10B0520B06DF559788B463161F695DB95FF421336`.
- Kerr–Shparlinski–Wu–Xi: `kerr_shparlinski_wu_xi2023.pdf` — `CBBCAEAF8E0F67CD467FEC60BE903433E6598D122F74FE1DD3FE7A8C7C81D63C`.
- Wright 2026: `wright2026.pdf` — `C2DFE4E9C470D483E1A8FD2929A5124739E9EC97EA403F4DEBF5F42C1AB31229`.
- Pascadi 2025/2026: `pascadi2026.pdf` — `88F94994462840E2B03BD9CEA38776FA3B65D1023DC6DFE00475BB1FCEB47E8E`.
- Milićević–Qin–Wu 2025: `mqw2025.pdf` — `F53A2EF9040B1C6573A2290B372A0FE9C4FEFDA61882281CA6CE4EE90FC163C6`.
- Blomer–Pascadi 2026: `blomer_pascadi2026.pdf` — `D2E5B377F427390E55B8B24917BC9712C220F037BFEC295CCAE882D1A6C76F5A`.
- Guria 2024: `guria2024.pdf` — `88D137315C9C3491824999CA99502876D1BE3F53226801A6F89B1F187D0FF7A8`.
- Shen 2026: `shen2026.pdf` — `2F202A2B0C0395FFD84E95705CA46E90068A2C742EE5619D345938B3C351C946`.
- Friedlander–Kurlberg–Shparlinski products in residue classes: `products_residue2008.pdf` — `FDF1CB420467CCE8340EA7634C0650548D45369FD96935BEBD60B1FF2858108E`.

Additional exploratory PDFs are cached but are not load-bearing in the final verdict.

Current web/arXiv search through 2026-08-30 also checked the recent Maynard–Pandey–Radziwiłł linear-prime exponential-sum preprint (arXiv:2608.14777). Its kernel is linear additive `e(n alpha)`, not reciprocal-product, so it gives no literal M2 attachment.

---

## 3. Baseline source mechanism: Fouvry–Shparlinski averaged double reciprocal bound

Fouvry–Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), §2.3, especially Lemma 4 and Corollary 5 (primary PDF physical p.9 for the double-sum statement), consider

\[
\mathcal S(a,q,\beta,L,M,(M_\ell))
=\sum_{\substack{\ell\le L\\(\ell,q)=1}}
\sum_{\substack{m\le M_\ell\\(m,q)=1}}
\beta_m e_q(a\bar\ell\bar m),
\]

with an arbitrary bounded inner coefficient sequence. Their averaged Corollary 5 gives schematically

\[
\sum_{q\sim Q}|\mathcal S_q|
\ll Q^{o(1)}\bigl(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\bigr).
\]

At `L=M=P=N^(beta/2)`, the two exponents are

\[
E_{FS,1}=\frac58+\frac{5\beta}{8},
\qquad
E_{FS,2}=\frac12+\frac{7\beta}{8}.
\]

Since `beta>1/2`, `E_FS,2` is the binding term. This is exactly

\[
E_{FS}=\frac12+\frac{7\beta}{8}
=1+\frac{7\beta-4}{8}.
\]

G423 takes this exact parent target as the barrier to beat. The purpose here is not to reopen the previously certified route-specific coefficient insertion, but to locate a strictly stronger published two-prime theorem.

---

## 4. Exact two-prime reciprocal theorem at fixed modulus: Shparlinski 2019

Igor Shparlinski, *On short products of primes in arithmetic progressions* (primary arXiv source cached; published version 2019), §5, Lemma 5.3 (physical p.8) defines

\[
S_k(a;x)=\sum_{p_1,\dots,p_k\le x}e_m(a\overline{p_1\cdots p_k})
\]

and for `k=2`, `x>=m^(1/2)`, `f=(a,m)`, proves

\[
S_2(a;x)\ll x\left(\frac{fx}{m}+1\right)(m/f)^{1/2}.
\]

For the primitive M2 scale `m=q~Q`, `x~P`, `P<Q`, this is

\[
S_2(K;P)\ll P Q^{1/2+o(1)}.
\]

It is an excellent **kernel match**:

- two genuine prime variables are legal;
- composite modulus is legal;
- fixed adversarial primitive numerator is legal.

But it is a **fixed-modulus theorem**. Restoring the entire `q~Q` family by triangle inequality costs `Q`, giving

\[
Q^{3/2}P=N^{3/4+\beta/2}.
\]

Relative to the averaged FS barrier,

\[
\left(\frac34+\frac\beta2\right)
-\left(\frac12+\frac{7\beta}{8}\right)
=\frac{2-3\beta}{8}>0
\]

throughout `4/7<beta<7/12`; the miss ranges from `1/28` at `4/7` to `1/32` at `7/12`.

**Verdict:** exact kernel, wrong averaging strength.

---

## 5. Bourgain–Garaev inverse-set / bilinear reciprocal results

### 5.1 Prime modulus

Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, Theorems 7–10 (physical pp.6–8), give direct estimates for

\[
\sum_{x_1\in I_1}\sum_{x_2\in I_2}
\alpha_1(x_1)\alpha_2(x_2)e_p(a\bar x_1\bar x_2),
\]

with arbitrary bounded coefficient sequences. Thus prime indicators are legal by taking coefficients supported on primes in the intervals.

Theorem 8 is explicit. In the balanced M2 range `P=p^beta`, `beta>1/2`, the forced choice in the theorem's integer parameters is `k_1=k_2=1`, which reduces to

\[
|S_p|\ll Pp^{1/2+o(1)}.
\]

This is the same fixed-modulus exponent as Shparlinski's elementary two-prime consequence. Summing a complete `Q`-sized modulus family would again give

\[
N^{3/4+\beta/2},
\]

worse than the FS averaged barrier.

Theorem 9 gives, balanced,

\[
|S_p|\ll p^{15\beta/8+o(1)},
\]

so complete absolute restoration gives

\[
N^{1/2+15\beta/16+o(1)},
\]

which exceeds the FS exponent by `beta/16`.

Theorem 7 states a qualitative `p^{-delta}` saving in a wide prime-modulus range, but its statement does not supply a `delta` large enough to compare with the exact G423 threshold. A fixed-modulus estimate

\[
|S_q|\ll P^2q^{-\delta}
\]

would have to satisfy

\[
\delta>\frac\beta4
\]

to beat `Q P^(7/4)` after the `Q`-family is restored. The explicit Theorem-8 specialization only gives `delta=beta-1/2`, and

\[
\beta-\frac12<\frac\beta4
\]

for every `beta<2/3`, hence throughout M2.

Moreover Theorems 7–10 are prime-modulus theorems, whereas G423 needs the complete varying family, including composite moduli.

### 5.2 Composite modulus / residue rings

Bourgain–Garaev, *Kloosterman sums in residue rings*, Theorem 3 (physical p.3) gives the analogous arbitrary-coefficient bilinear reciprocal sum for general modulus `m`. At `P=m^beta`, `beta>1/2`, the explicit specialization again gives

\[
|S_m|\ll Pm^{1/2+o(1)}.
\]

Thus the modulus issue is fixed, but the complete modulus-family restoration still gives `N^(3/4+beta/2)`, losing to the already available averaged FS estimate.

**Verdict:** exact reciprocal-product kernel, but no sufficiently strong varying-modulus average.

---

## 6. One-prime reciprocal averages: Fouvry–Shparlinski / Baker / Irving

These are structurally close but do not monetize the second prime.

### 6.1 Baker 2012

Roger Baker, *Kloosterman sums with prime variable*, Theorem 2 (physical p.2), proves

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\qquad Q^{1/2}\le x\le2Q,
\]

for the one-prime reciprocal sum `S_q(a;x)`.

If one freezes `p_1`, applies the max-over-numerator theorem to `p_2`, and restores `p_1` absolutely, the two powers become

\[
E_{B,1}=\frac{11}{20}+\frac{9\beta}{10},
\qquad
E_{B,2}=\frac12+\frac{23\beta}{24}.
\]

Both are worse than `E_FS`; at `beta=7/12` the misses are respectively `31/480` and `7/144`.

### 6.2 Irving

A. J. Irving, *Average bounds for Kloosterman sums over primes*, Theorem 1.1 (physical p.2) requires `x>=Q^(2/3)` for the max-over-residue average. Here `x=P=Q^beta` with `beta<7/12<2/3`, so it does not apply.

Irving Theorem 1.3 reaches `x>=Q^(1/2)` but assumes one **fixed integer numerator** `a`. After freezing `p_1`, the one-prime numerator is `K\bar p_1 (mod q)`, which changes with `q`; therefore Theorem 1.3 cannot be substituted for the max theorem.

### 6.3 Guria 2024

Rachita Guria, Theorem 1.2 and the proof discussion around the nonzero frequencies (physical pp.3–5), obtains a determinant-counting asymptotic with prime entries by using an **average of one-prime Kloosterman fractions** (Irving). The second prime in her final application is introduced through the outer coefficient/choice `alpha`, not as a theorem for

\[
e_q(K\bar p_1\bar p_2).
\]

Thus this recent two-prime application does not supply the missing M2 two-prime reciprocal theorem.

**Verdict:** full q-average exists, but only one inverse prime is controlled; absolute restoration of the other prime loses too much, or the length/numerator hypotheses fail.

---

## 7. Bettin–Chandee: exact signed varying-q map by semiprime compression, but exponent too weak

Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1 (primary PDF physical p.2), controls

\[
B(M,D,A)
=\sum_{a\sim A}\sum_{m\sim M}\sum_{d\sim D}
\alpha_m\beta_d\nu_a\,e\!\left(\vartheta a\bar m/d\right)
\]

for arbitrary coefficient sequences.

There is a literal G423 map with no illegal prime freezing:

- compress `m=p_1p_2`, so `M=P^2=N^beta`;
- denominator `d=q~Q=N^(1/2)`;
- `alpha_m` is the semiprime convolution coefficient; its L2 norm is `P N^{o(1)}` because a product of two primes in the same dyadic interval has bounded multiplicity;
- `beta_q` is the actual varying-modulus coefficient, with norm `Q^(1/2)N^{o(1)}`;
- take `A=1`, `vartheta=K`.

For a physical numerator `|K|<=N^(1+o(1))`, the source factor `(1+|K|A/(MD))^(1/2)` is harmless because `MD=N^(beta+1/2)>N`.

The two BC terms become

\[
E_{BC,1}=\frac{11\beta}{10}+\frac{17}{40},
\qquad
E_{BC,2}=\beta+\frac7{16}.
\]

The first term dominates throughout M2. Relative to the FS barrier,

\[
E_{BC,1}-E_{FS}
=\frac{9\beta-3}{40}>0.
\]

At `beta=7/12`, this miss is `9/160`.

Even the smaller second term fails to improve FS; its excess is

\[
E_{BC,2}-E_{FS}=\frac{2\beta-1}{16},
\]

which reaches `1/96` at `beta=7/12`.

**Verdict:** exceptionally clean coefficient/interface match, but quantitatively weaker than the existing averaged FS term.

---

## 8. Wright 2026 trilinear Kloosterman fractions

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, Theorem 2.1 and Corollary 2.2 (physical p.4), improves BC specifically when the denominator contains a **fixed factor** `R`.

Two potential maps fail:

1. **Product-compression, `R=1`.** Then Wright Theorem 2.1 reduces to the underlying BC estimate (the paper explicitly notes this), so it supplies no new M2 saving.
2. **Reciprocity then fix one prime as `R`.** Additive reciprocity may rewrite the phase with denominator `p_1p_2`, so one can fix `p_2` and regard it as the fixed denominator factor. But the complete `p_2~P` family must then be restored outside the theorem; this polynomial `P` cost destroys the gain. The theorem does not sum over the varying fixed factor `R`.

Wright's progression Corollary 2.2 is also far outside the scale. If `X=P^2=N^beta` and the modulus is `Q=N^(1/2)`, then

\[
Q=X^{1/(2\beta)},
\]

where `1/(2 beta)` lies roughly between `6/7` and `7/8`; the corollary's modulus range is only around `X^(1/2+1/66)` (or `X^(45/89)` in the alternate range).

**Verdict:** new 2026 theorem, but its fixed-factor improvement is not an average over the missing second prime and its progression range is radically too small for M2.

---

## 9. 2025–26 complete-Kloosterman bilinear breakthroughs: wrong kernel

This was the most important current-literature check because the headline savings are new and strong.

### 9.1 Pascadi

Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, Theorem 1.1 (physical p.3), gives for fixed general modulus `c`

\[
\sum_{m\le M,n\le N}\alpha_m\beta_n S(am,n;c)
\ll \|\alpha\|\|\beta\|c^{1-1/700+o(1)}
\]

in the stated square-root-length regime, with a stronger `1/276` exponent under an L-infinity assumption. Theorem 1.2 can save about `c^{-1/12}` for favorable factorized moduli such as products of two comparable primes.

### 9.2 Milićević–Qin–Wu

Djordje Milićević, Xinhua Qin and Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, Theorem 1.1 (physical p.2), gives power-saving bounds for

\[
\sum_{m,n}\alpha_m\beta_n\operatorname{Kl}_2(cmn;q)
\]

for every modulus `q`, with `q^{-1/100+eps}` saving in the square-root regime quoted in the primary paper.

### 9.3 Blomer–Pascadi July 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, Theorem 1.1 (physical p.1), is the strongest current general-modulus complete-Kloosterman statement audited. It bounds

\[
\sum_{m\in I,n\in J}\alpha_m\beta_n S(am,n;c)
\]

and in the critical square-root range saves `c^{-1/32+o(1)}` over the complete-Kloosterman trivial scale. Its general range beats triviality for lengths

\[
c^{13/28+\epsilon}<N<c^{7/12-\epsilon}.
\]

The upper endpoint `7/12` is numerically strikingly close to M2, but this is **not an attachment**. The kernel is the complete Kloosterman sum

\[
S(am,n;c)=\sum_{x\bmod c}^{*}e_c(amx+n\bar x),
\]

whereas M2 needs the single reciprocal-product phase

\[
e_c(K\bar m\bar n).
\]

There is no substitution of variables turning one kernel into the other. Completing a reciprocal variable introduces a **full dual frequency family**; for example the exact multiplicative/additive completion identity produces complete Kloosterman sums together with Fourier coefficients of the prime-supported sequence. The published theorems above do not include that full dual-frequency family and do not average the physical modulus `q~Q` simultaneously.

Therefore their power-saving exponents cannot simply be transplanted to M2. Even a favorable heuristic comparison of headline savings would not be a source-legal proof.

Kerr–Shparlinski–Wu–Xi 2023 has the same basic mismatch: its Theorem 2.1/Corollary 2.2 concern complete (possibly weighted) Kloosterman sums, not the reciprocal-product phase, and the modulus is fixed.

**Verdict:** major current advances, but wrong kernel and wrong averaging architecture.

---

## 10. Spectral/Kuznetsov route audit

The modern spectral/Kuznetsov bilinear literature produces kernels of the form

\[
S(m,n;c),\qquad \operatorname{Kl}_2(mn;c),
\]

possibly with level/modulus averages. The M2 atom is not a complete Kloosterman kernel; it is one incomplete reciprocal phase with **two prime-supported inverse variables**.

A formal completion of one prime variable is not free because its coefficient is a prime indicator. It creates a full dual family whose Fourier coefficients are prime exponential sums. Completing both variables creates a two-dimensional dual object; the complete-Kloosterman bilinear theorems audited above do not include this object. A Cauchy/Parseval treatment returns at best the familiar fixed-modulus Fourier-operator scale `P q^(1/2)` before restoring `q`, which is already known to be too weak.

Thus no audited Kuznetsov/spectral statement has the literal theorem interface

- two incomplete inverse-prime variables of length `q^beta`, `beta~0.57–0.58`;
- one varying modulus `q~Q` summed as a full family;
- a fixed adversarial numerator;
- divisor-bounded/signed modulus weights.

---

## 11. Inverse-set energy and products-in-residue-classes results

### 11.1 Bourgain–Garaev / residue-ring inverse energy

These are genuinely about the correct reciprocal-product phase and allow arbitrary interval-supported coefficients. Their explicit fixed-modulus bounds were ledgered in §5 and are too weak after `q` restoration.

### 11.2 Friedlander–Kurlberg–Shparlinski products in residue classes

Theorems 4–6 concern representations of residue classes by products involving primes for a **fixed prime modulus**, with lengths near the modulus. They are congruence-counting statements and do not supply a uniform Fourier coefficient at a fixed adversarial reciprocal numerator in the M2 length `P=q^beta`, `beta<7/12`.

### 11.3 Shparlinski 2019

This is the closest prime-specific result because it explicitly defines `S_2(a;x)` with two reciprocal primes. Its `P sqrt(q)` fixed-modulus bound is quantitatively insufficient after the complete modulus family is restored.

No audited energy theorem supplies a new averaged-over-moduli power saving beyond the FS `P^(1/4)` gain.

---

## 12. Exact exponent comparison table

Let

\[
E_* = \frac12+\frac{7\beta}{8}.
\]

This is the exponent to beat.

### Exact-kernel fixed-modulus two-prime bound

Shparlinski Lemma 5.3 / Bourgain–Garaev explicit `k=1`, after complete q restoration:

\[
E_{2p,\mathrm{fixed}}=\frac34+\frac\beta2,
\]

and

\[
E_{2p,\mathrm{fixed}}-E_* = \frac{2-3\beta}{8}
\in \left(\frac1{32},\frac1{28}\right).
\]

### Bourgain–Garaev Theorem 9 (prime modulus), after q restoration

\[
E_{BG9}=\frac12+\frac{15\beta}{16},
\qquad
E_{BG9}-E_* = \frac\beta{16}>0.
\]

### Baker one-prime average + absolute second-prime restoration

\[
E_{B,1}=\frac{11}{20}+\frac{9\beta}{10},
\qquad
E_{B,2}=\frac12+\frac{23\beta}{24}.
\]

Both exceed `E_*`.

### Bettin–Chandee semiprime compression

\[
E_{BC,1}=\frac{17}{40}+\frac{11\beta}{10},
\qquad
E_{BC,2}=\frac7{16}+\beta,
\]

with first term dominant and

\[
E_{BC,1}-E_* = \frac{9\beta-3}{40}>0.
\]

At the top endpoint `beta=7/12`:

- FS barrier: `97/96`;
- fixed-modulus exact-kernel restoration: `25/24`, miss `1/32`;
- BG Theorem 9 restoration: `67/64`, miss `7/192`;
- Baker terms: `43/40` and `305/288`;
- BC terms: `16/15` and `49/48`.

No audited theorem produces an exponent below `97/96`, let alone below `1`, at that hardest edge.

---

## 13. What theorem would actually suffice?

A source statement tailored to the exact M2 geometry would look as follows.

Let `4/7+sigma <= beta <= 7/12-sigma`,

\[
Q=N^{1/2+o(1)},\qquad P=N^{\beta/2+o(1)}.
\]

For any divisor-bounded modulus coefficients `c_q`, prime-supported bounded smooth weights `alpha_p,beta_p`, and every fixed adversarial primitive numerator `K`, prove

\[
\left|
\sum_{q\sim Q}c_q
\sum_{p_1\sim P}\sum_{p_2\sim P}
\alpha_{p_1}\beta_{p_2}
1_{(p_1p_2,q)=1}
e_q(K\overline{p_1p_2})
\right|
\ll QP^{7/4}N^{-\eta}
\]

for some fixed `eta=eta(sigma)>0`.

Any such theorem with `eta>0` **strictly beats the currently binding FS exponent**.

For a theorem that by itself closes the full residual-free M2 cell down to `N^(1-o(1))`, one needs

\[
\eta>\Delta_{\rm semi}(\beta)=\frac{7\beta-4}{8}.
\]

Uniformly up to the top endpoint this means an additional `N^{-1/96-epsilon}` gain over the FS barrier.

Equivalent useful normalizations at `beta=7/12` are:

- an additional `Q^{-1/48-epsilon}` gain over `Q P^(7/4)`, or
- an additional `P^{-1/28-epsilon}` gain over `Q P^(7/4)`.

A stronger L1/max version

\[
\sum_{q\sim Q}\max_{(K,q)=1}
\left|\sum_{p_1,p_2\sim P}\alpha_{p_1}\beta_{p_2}
e_q(K\overline{p_1p_2})\right|
\ll QP^{7/4}N^{-\eta}
\]

would also suffice and would be especially robust to the route's modulus weights.

The **new ingredient** relative to the literature must be one of:

1. simultaneous two-prime inverse cancellation **and** q-family averaging;
2. an averaged inverse-set energy theorem whose gain exceeds the current FS `P^(1/4)` saving;
3. a completion theorem that transfers the new 2025–26 complete-Kloosterman bilinear gains to the reciprocal-product kernel while controlling the entire dual-frequency and varying-q families.

No audited primary source states such a theorem.

---

## 14. Final research verdict before RESULT freeze

**THEOREM-INTERFACE GAP CERTIFICATE.**

As of 2026-08-30, among the audited primary sources, no source-legal published/preprint theorem beats

\[
\boxed{QP^{7/4}=N^{1+(7\beta-4)/8}}
\]

for the exact residual-free balanced-semiprime M2 reciprocal family with the complete varying-modulus average and fixed adversarial numerator.

The source landscape splits cleanly:

- exact two-prime reciprocal kernel: available at fixed modulus, but too weak after restoring q;
- one-prime reciprocal q-average: available, but restoring the second prime loses too much or the source length/numerator condition fails;
- Bettin–Chandee/Wright reciprocal-fraction technology: legal product-compression/fixed-factor maps exist, but their full exponent ledger is weaker than FS at M2;
- 2025–26 Pascadi/Milićević–Qin–Wu/Blomer–Pascadi breakthroughs: strong, current, and valid, but concern **complete Kloosterman kernels**, not the M2 reciprocal-product phase, and do not include the required completion + full q-family architecture;
- inverse-set/product-residue theorems: no sufficient averaged power appears.

This is a negative literature/interface result, not a no-go theorem against future methods.

Goldbach remains OPEN.

## Freeze / validation record

Final `RESULT.md` pre-freeze SHA-256: `099F6F12308C336C95DB228A759ABC4CFEA50F972912959D115297BECE32925C`.

Validation before freeze:
- all child-created project artifacts are under `outputs/G423/`;
- `git diff --check -- outputs/G423` clean;
- scoped Git status only reports `outputs/G423/` as untracked;
- secret scan over `outputs/G423` clean;
- no Lean/lake command run;
- no push performed.
