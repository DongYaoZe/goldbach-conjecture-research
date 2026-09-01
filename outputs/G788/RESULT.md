# G788 — M1 varying-modulus Burgess replacement on the high projector

## Status

**Verdict: NO-GO for all standard fiberwise Burgess / positive large-sieve replacements tested here; one new exact obstruction lemma is proved. M1 remains OPEN. Goldbach remains OPEN.**

The useful output of G788 is not a new `K^{-δ}` estimate. It is a sharper identification of what such an estimate would have to control.

G719 and G737 already show that the fresh low product-conductor collar is power-small, while the restored high product-conductor projector is almost the identity on the exact physical locus. G788 proves that the latter statement has a Hilbert-space strengthening: **the high projector contains a rank-one coherent line in every varying-modulus fiber whose evaluation norm is `1-o(1)`.** Consequently, any method that first treats each modulus/character fiber independently and then takes a positive `ℓ²` norm has guaranteed saving exactly `K^0`; it cannot deliver any fixed `K^{-δ}` on the generic high sector.

The obstruction is not a tiny exceptional family of high characters. It is a coherent superposition using essentially the entire high-conductor mass. A successful replacement for Burgess must therefore preserve and exploit arithmetic signs **across different modulus fibers** `q_i=q_0+a_0j_i` before Cauchy–Schwarz/absolute values erase them.

---

## 1. Frozen inherited geometry and scale

We work with the fixed adversarial even target `N` and do not average in `N`.

From the frozen G719/G737 branch, in the M1 regime

\[
Q=N^{1/2},\qquad K=N^\kappa,\qquad A=Q/K=N^{1/2-\kappa},\qquad R=QK^{-o(1)},
\]

with hostile endpoint

\[
\kappa\le 1/12.
\]

The trivial centered envelope is

\[
A R K^2 N^{o(1)}.
\]

The physical two-row affine geometry is

\[
q_i=q_0+a_0j_i,
\]

and, for a pair of rows, G719 records

\[
q_2-q_1=a_0\Delta,\qquad \Delta=j_2-j_1.
\]

Thus fixing a nonzero row slope and a modulus fixes at most one physical `a_0`; fixing a row pair and `(q_1,q_2)` also fixes `a_0` (with only divisor-many multiplicity after the broader row-difference restoration used in G719).

For the fresh double multiplicative detector, write

\[
D_i=\frac1{\varphi(q_i)}\sum_{\chi_i\bmod q_i}
\chi_i(a_0b_iN_0^{-1}).
\]

Put

\[
g=(q_1,q_2),\qquad L=[q_1,q_2].
\]

G719 proves that the product map from detector pairs to characters modulo `L` is surjective with kernel size `φ(g)`, and hence the normalized exact product-conductor mass is

\[
m_d=\frac{\varphi^*(d)}{\varphi(L)}.
\]

For a fixed `ρ>0`, let

\[
D=LK^{-\rho}.
\]

G737 proves on the exact physical support

\[
M_{\rm low}(D;L):=\sum_{\substack{d\mid L\\d\le D}}
\frac{\varphi^*(d)}{\varphi(L)}
\ll K^{-\rho}N^{o(1)},
\]

and therefore

\[
M_{\rm hi}(D;L)=1-M_{\rm low}(D;L)
=1+O(K^{-\rho}N^{o(1)}).
\]

The low collar is already deletable. G788 focuses only on the high mass.

---

## 2. New exact lemma: the high-projector coherent line

### Lemma 2.1 — fiber evaluation norm

Fix one physical state `s`, hence fixed detector moduli `(q_1,q_2)` and `L=[q_1,q_2]`. Let `X_s` be the finite set of detector character pairs `(χ_1,χ_2)`, equipped with normalized counting measure

\[
\mu_s(\chi_1,\chi_2)=\frac1{\varphi(q_1)\varphi(q_2)}.
\]

Let `H_s\subset X_s` be the pairs whose product character has conductor `>LK^{-ρ}`. Let

\[
M_{\rm hi}(s)=\mu_s(H_s).
\]

For arbitrary unit-modulus phases `z_s(χ_1,χ_2)` define the high evaluation functional

\[
T_s(F)=\mathbb E_{\mu_s}
\bigl[1_{H_s}(\chi_1,\chi_2)
F(\chi_1,\chi_2)z_s(\chi_1,\chi_2)\bigr].
\]

Then, as a functional on `L^2(X_s,\mu_s)`,

\[
\boxed{\ \|T_s\|=M_{\rm hi}(s)^{1/2}.\ }
\]

Moreover equality is attained by the coherent vector

\[
F_s^{\rm coh}(\chi_1,\chi_2)
=\frac{1_{H_s}(\chi_1,\chi_2)\overline{z_s(\chi_1,\chi_2)}}
{M_{\rm hi}(s)^{1/2}}.
\]

#### Proof

Cauchy–Schwarz gives

\[
|T_s(F)|\le
\|1_{H_s}z_s\|_2\,\|F\|_2
=M_{\rm hi}(s)^{1/2}\|F\|_2.
\]

For `F=F_s^{coh}` the `L^2` norm is one and

\[
T_s(F_s^{\rm coh})=M_{\rm hi}(s)^{1/2}.
\]

So the upper bound is exact. ∎

### Physical specialization

On the exact physical locus, G737 has

\[
a_0b_iN_0^{-1}\equiv 1\pmod{q_i},
\]

so every detector character evaluates to `1`. Therefore the physical phase is simply

\[
z_s(\chi_1,\chi_2)=1,
\]

and the coherent extremizer is the normalized indicator of the whole high sector:

\[
F_s^{\rm coh}=1_{H_s}/M_{\rm hi}(s)^{1/2}.
\]

Using the G737 high-mass estimate,

\[
\|T_s\|
=\bigl(1-O(K^{-\rho}N^{o(1)})\bigr)^{1/2}
=1-O(K^{-\rho}N^{o(1)}).
\]

Hence there is **no uniform fixed-power gain in `K`** from the high projector plus a fiberwise positive `L^2` estimate:

\[
\boxed{\text{guaranteed generic-high saving from such a method}=K^0.}
\]

This is stronger than merely saying that the high projector is almost identity pointwise. It identifies an exact norm-one obstruction direction.

---

## 3. Direct-sum consequence: why positive large-sieve norms cannot repair it

Let `S` be any collection of physical states, for example the states generated by `a_0\asymp A` together with the remaining M1 variables. Form the Hilbert direct sum

\[
\mathcal H=\bigoplus_{s\in S}L^2(X_s,\mu_s).
\]

The block-diagonal evaluation operator

\[
T=\bigoplus_{s\in S}T_s
\]

has

\[
\|T\|=\sup_{s\in S}\|T_s\|
=1-O(K^{-\rho}N^{o(1)})
\]

on the generic hard core.

Therefore a proof architecture of the form

1. fix the physical modulus state `s`;
2. estimate the high character fiber in absolute value or positive `ℓ²` norm;
3. sum/average the resulting nonnegative quantities over `s`;

cannot create a `K^{-δ}` saving for any fixed `δ>0` merely from high-conductor projection.

Equivalently, if

\[
u_s:=F_s^{\rm coh}
\]

and an arithmetic fiber vector is decomposed as

\[
F_s=c_su_s+F_s^\perp,
\qquad \langle F_s^\perp,u_s\rangle=0,
\]

then the high evaluation functional sees precisely the coherent component. The difficult object has been reduced to controlling the **signed cross-fiber coefficients `c_s`**. The orthogonal complement is not the obstruction.

This identifies the actual target for a future varying-modulus theorem.

### Sign discipline

All physical Möbius, `κ`-decomposition, root-number and other arithmetic signs are to be retained inside the signed coefficients attached to `s` and to the character vector. G788 does **not** infer cancellation from those signs after passing to a positive norm. The norm calculation above is a no-go statement: once positivity is taken fiberwise, the coherent line survives with norm `1-o(1)`.

The one-count structure is also preserved: a physical `a_0` state is not replicated to manufacture an artificial interval in a fixed modulus fiber.

---

## 4. Moving-modulus occupancy: the fixed-character Burgess interval is absent

### Lemma 4.1 — singleton occupancy of a fixed modulus fiber

For fixed `q_0` and fixed nonzero row index `j`,

\[
q(a_0)=q_0+ja_0
\]

is injective in `a_0`.

Hence a fixed modulus `q` receives at most one physical `a_0`.

For a fixed row pair with `\Delta=j_2-j_1\ne0`, the relation

\[
q_2-q_1=a_0\Delta
\]

again determines `a_0` uniquely. In the wider row-restored form used in G719, fixing `(q_1,q_2)` leaves only divisor-many `N^{o(1)}` physical states, never an interval of length `A`.

#### Consequence

Classical Burgess is powerful only after one fixes a character/modulus and sums that character along a genuine interval. Formally G719 obtained a favorable Burgess exponent if such an `A`-interval existed. The physical graph has instead

\[
\boxed{\text{fixed modulus fiber length}=1\quad
(\text{or at most }N^{o(1)}\text{ after row restoration}).}
\]

Thus the formal fixed-character Burgess gain cannot attach. Replacing Burgess with another theorem whose cancellation variable is still an interval **inside each fixed modulus fiber** does not change this obstruction.

The exact `K` saving contributed by this interface is therefore again

\[
K^0.
\]

---

## 5. Literature audit: what current large-sieve / average-character technology does and does not provide

The following literature was checked only for a theorem interface that could act **before** the high projector becomes flat. No literature theorem below is used to claim the desired M1 estimate.

### 5.1 Klurman–Shparlinski–Teräväinen (2025): almost-all moduli short character sums

Primary source: O. Klurman, I. E. Shparlinski, J. Teräväinen, *On Artin's conjecture on average and short character sums*, Bulletin of the London Mathematical Society 57 (2025), 2429–2443, DOI `10.1112/blms.70103`; arXiv `2412.13355`.

Their Theorem 1.2 states, in particular, that under its displayed conditions on `x,y,λ`, for all but `O(x^{0.49})` natural moduli `q\le x`, uniformly over primitive `χ (mod q)`,

\[
\left|\sum_{a\le y}\chi(a)\right|
\ll \frac{y}{(\log y)^{\lambda\log2-1}}.
\]

This is genuinely an almost-all-moduli result and is stronger than a single fixed-character statement in that sense. But its character sum is still a standard interval sum **after `q` is fixed**. M1 supplies only one physical `a_0` to each fixed `q(a_0)` fiber, so there is no corresponding interval to insert into the theorem.

It is worth quantifying that the exceptional-set size itself is not the issue. Taking the comparison scale `x\asymp Q`, the hostile endpoint gives

\[
K\le Q^{1/6},\qquad A=Q/K\ge Q^{5/6}.
\]

Thus an `O(Q^{0.49})` exceptional set would occupy at most

\[
Q^{0.49-5/6}=Q^{-103/300}
\le K^{-103/50}
\]

of the `A` physical states, **if** the theorem attached to them in the required way. It does not. So exceptional-modulus density is harmless in this comparison; the missing interface is cross-modulus cancellation on the graph.

Also, the displayed theorem gives logarithmic/subpower cancellation per good modulus rather than the required generic fixed `K^{-δ}` by itself.

### 5.2 Standard multiplicative character large sieve

The proof of the same 2025 theorem explicitly invokes a multiplicative large-sieve moment of the usual form

\[
\sum_{q\le x}\sum_{\chi\bmod q}^{*}
\left|\sum_n a_n\chi(n)\right|^{2k},
\]

where there is a **common coefficient sequence in the inner summation variable** for the characters/moduli being averaged.

The M1 physical graph is structurally different. For each `q=q(a_0)` there is only one corresponding physical `a_0`, so a faithful fixed-`q` inner sequence is a singleton. If one instead allows an arbitrary different coefficient vector for every modulus, the spaces become a direct sum and the large-sieve mechanism loses the common-variable collision that creates cancellation. This is exactly the situation covered by the direct-sum obstruction in §3.

Therefore the standard multiplicative character large sieve, without an additional cross-fiber arithmetic identity, supplies

\[
\boxed{K^0}
\]

on the generic high projector.

### 5.3 Sparse-modulus additive large sieve

Primary source checked directly from the project cache: R. C. Baker, M. Munsch, I. E. Shparlinski, *Additive energy and a large sieve inequality for sparse sequences* (`literature/baker_munsch_shparlinski_2103.12659_clean/main.tex`).

Their general sparse-modulus quantity has the interface

\[
\sum_j\sum_{(a,m_j)=1}
\left|\sum_{n=M+1}^{M+N}a_n e(an/m_j)\right|^2,
\]

again with one common coefficient sequence `a_n`, and the improvement depends on additive energy of the modulus sequence.

This is a valuable theorem for sparse additive moduli, but it is not a varying-all-order-Dirichlet-character estimate on the M1 coherent line. Replacing the common sequence by arbitrary modulus-dependent singleton vectors again degenerates to the direct-sum norm. No `K^{-δ}` follows for the M1 high projector.

### 5.4 Fixed-order reciprocity / quadratic large sieves hit a negligible sector

The 2026 primary source checked is Z. Liu, *Explicit quadratic large sieve inequality*, Acta Arithmetica 223 (2026), 227–252, DOI `10.4064/aa250722-27-1`. It gives an explicit Heath-Brown-type large sieve for **quadratic characters**.

For higher fixed order, a representative primary source is V. Blomer, L. Goldmakher, B. Louvel, *L-functions with n-th order twists*, IMRN (2014), arXiv `1112.1650`, whose main tool includes a large sieve for `n`-th order characters.

These are not generic-all-order estimates. In fact the fraction of the G788 high character fiber lying in any fixed-order sector can be counted exactly.

Assume the hard-core `L` is squarefree, as in the relevant detector counting. The character group modulo `L` is

\[
X(L)\cong\prod_{p\mid L}X(p),
\qquad X(p)\cong C_{p-1}.
\]

For fixed integer `m\ge1`, the number of product characters `ψ` satisfying `ψ^m=1` is

\[
\#X(L)[m]
=\prod_{p\mid L}\gcd(m,p-1)
\le m^{\omega(L)}.
\]

Because the detector-pair product map has uniform fiber size, the normalized mass of pairs whose product character has order dividing `m` is

\[
\frac{\#X(L)[m]}{\varphi(L)}
\le \frac{m^{\omega(L)}}{\varphi(L)}.
\]

For fixed `m` and hard-core `L=N^{1-o(1)}`,

\[
\frac{m^{\omega(L)}}{\varphi(L)}=N^{-1+o(1)}.
\]

Thus quadratic, cubic, quartic, or any other **fixed-order** reciprocity sector occupies only `N^{-1+o(1)}` of the detector mass, whereas the generic high projector has mass `1-o(1)`.

So fixed-order reciprocity large sieves can at most delete an already negligible exceptional sector; they do not touch the coherent generic high line. This statement is only for fixed `m`; no claim is made uniformly for order growing with `N`.

### 5.5 2026 Kloosterman/character technology

The project cache also contains Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters* (`literature/blomer_pascadi_2607.24311/main.tex`), whose abstract gives a new saving for bilinear Kloosterman forms through quadratic-character structure, and Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions* (`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`).

These are important current cross-modulus technologies, but their proved interfaces concern Kloosterman/bilinear or trilinear structures, not the all-order Dirichlet-character coherent section above. G788 found no legitimate black-box insertion from them that preserves the M1 signs and one-count geometry and yields `K^{-δ}`.

---

## 6. Exact saving ledger

| Sector / attempted mechanism | Rigorous saving available here | Why |
|---|---:|---|
| Fresh low product-conductor collar `d\le LK^{-ρ}` | `K^{-ρ}N^{o(1)}` | inherited exact G737 mass deletion |
| Inherited primitive low-product-conductor resonance | fixed power on the inherited Route277 branch | inherited G719/G737 high-overlap forcing; not re-proved here |
| Fixed-order product characters `ψ^m=1`, fixed `m` | `N^{-1+o(1)}` normalized mass | exact torsion count `∏_{p|L}gcd(m,p-1)/φ(L)` |
| KST almost-all exceptional modulus set, comparison only | at most `Q^{-103/300}\le K^{-103/50}` fraction **if attachment existed** | `A\ge Q^{5/6}` vs. exceptional `Q^{0.49}`; attachment absent |
| Fixed-character Burgess on the physical graph | `K^0` | fixed modulus contains one physical `a_0` (or `N^{o(1)}` after restoration), not length `A` |
| Standard multiplicative character large sieve after fiberization | `K^0` | common inner sequence disappears; direct-sum/singleton geometry |
| Sparse additive large sieve used as a black box | `K^0` for this high-character problem | wrong transform/interface; modulus-dependent singleton vectors give no generic cross-fiber gain |
| High projector + any fiberwise positive `L²` estimate | **exactly `K^0` guaranteed** | operator norm `sqrt(M_hi)=1-O(K^{-ρ}N^{o(1)})` |
| Quadratic/fixed-order reciprocity large sieve | no generic-high gain | only `N^{-1+o(1)}` of all-order character mass |

The only fixed-power saving presently available on the fresh character side is therefore the already-known low-conductor deletion. The generic high-conductor mass remains the hard piece.

---

## 7. What a successful replacement theorem must look like

A useful varying-modulus Burgess replacement cannot be merely a stronger estimate for

\[
\sum_{n\in I}\chi(n)
\]

with `χ` fixed, nor merely a positive average over independently fixed character fibers.

It must control a genuinely cross-fiber signed expression in which

\[
a_0\longmapsto (q_1(a_0),q_2(a_0))
=(q_0+a_0j_1,q_0+a_0j_2)
\]

is allowed to vary inside the oscillatory object itself.

Schematically, after retaining all Möbius/`κ`/root-number signs in a signed arithmetic weight `W(a_0,\ldots;\chi_1,\chi_2)`, one needs a theorem of the shape

\[
\left|
\sum_{a_0\asymp A}
\frac{1}{\varphi(q_1(a_0))\varphi(q_2(a_0))}
\sum_{(\chi_1,\chi_2)\in H_{a_0}}
W(a_0,\ldots;\chi_1,\chi_2)
\right|
\le
K^{-\delta}\,(\text{natural signed envelope})
\]

for some fixed `δ>0`, **before** replacing `W` by `|W|`, a square norm, or independent modulus-fiber envelopes.

The new lemma says more precisely what must be beaten: the theorem must annihilate or decorrelate the coherent section

\[
a_0\longmapsto u_{a_0}=1_{H_{a_0}}/M_{\rm hi}(a_0)^{1/2}
\]

using arithmetic covariance between different moduli. No amount of generic high-conductor projection alone reduces this section.

Plausible future routes therefore have to introduce an additional identity that couples distinct `a_0` fibers — for example a reciprocity transformation valid for the **full-order** character packet, or a bilinear/trilinear completion turning the moving character packet into a Kloosterman-type object with proven cross-modulus cancellation. G788 found no existing theorem that accomplishes this without changing the physical problem.

---

## 8. Adversarial checks

1. **No target averaging.** `N` is fixed throughout. Almost-all-moduli literature is used only as a comparison/no-go test.
2. **No fake interval.** The map `a_0\mapsto q_0+ja_0` is kept physical; the same `A` values are never placed inside one fixed character fiber.
3. **No sign recycling.** Möbius, `κ` and root-number signs are not claimed to cancel after a positive norm. The positive-norm calculation is used only to prove an obstruction.
4. **No conflation of low and high resonance.** Low product conductor is power-small. The new high resonance is a rank-one coherent superposition of almost all high characters, not a low-conductor exceptional set.
5. **No overclaim from fixed-order reciprocity.** Quadratic or fixed-`m` theorems cover only `N^{-1+o(1)}` normalized mass; no claim is made for growing character order.
6. **Finite diagnostics are not proof.** `check_g788.py` only checks finite identities/examples corresponding to the exact algebra above.
7. **Sibling status.** G719 and G737 were read as frozen/hash-identified inherited outputs. No unfinished sibling is promoted to theorem status here.

---

## 9. Final classification

### Proved in G788

- Exact high-projector fiber evaluation norm:
  \[
  \|T_s\|=M_{\rm hi}(s)^{1/2}=1-O(K^{-\rho}N^{o(1)}).
  \]
- Therefore any block-diagonal/fiberwise positive `L²` route has generic-high guaranteed saving `K^0`.
- The obstruction is a rank-one coherent line per physical modulus fiber, built from essentially the whole high-conductor character mass.
- Fixed nonzero affine row `q=q_0+ja_0` has singleton physical occupancy in `a_0`; the fixed-character Burgess interval is absent.
- For squarefree hard-core `L`, the fixed-order product-character sector has normalized mass
  \[
  \prod_{p\mid L}\gcd(m,p-1)/\varphi(L)
  \le m^{\omega(L)}/\varphi(L)=N^{-1+o(1)}
  \]
  for fixed `m`.

### Not proved

- No varying-modulus/vector-valued Burgess theorem yielding `K^{-δ}` on the coherent high line was constructed.
- No standard mixed-character or sparse large-sieve theorem found in the audited literature attaches to the physical moving-modulus graph with the required signed structure.
- No reciprocity theorem covering the generic all-order high packet was found.
- M1 is not closed.
- Goldbach is not proved.

**Final verdict: G788 converts “varying-modulus Burgess missing” into a sharper structural target: control the signed cross-modulus coherent line before positivity. The generic high-sector saving available from the tested fiberwise technology is exactly `K^0`. Goldbach remains OPEN.**
