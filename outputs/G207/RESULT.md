# G207 RESULT — hostile audit of the prime–prime complement

Date: 2026-08-30  
Durable child: `goldbach-g207-260830`  
Logical session: `s_97ce58e3e02cd37a06075d47`

## Executive verdict

**BLOCKED / NO CURRENT-THEOREM CLOSURE OF THE FULL PRIME–PRIME CELL.**

For

\[
pb+qd=N,
\qquad p,q\asymp N^t\text{ primes},
\qquad b,d\asymp N^{1-t},
\qquad 17/33<t<9/17,
\]

none of the current theorem attempts audited here controls the **complete centered prime–prime cell** after both prime families, the Poisson frequency family, all prefactors, and the original logarithmic weights are restored.

The closest current theorem near the representative point

\[
t=21/40
\]

is still the direct Bettin–Chandee trilinear Kloosterman-fraction estimate. Its binding normalized exponent is

\[
\boxed{813/800=1+13/800}.
\]

Thus a genuinely new prime-aware reciprocal/product-progression input need only improve the binding BC contribution by an additional

\[
\boxed{N^{-13/800-\varepsilon}}
\]

at `t=21/40` (equivalently `P^{-13/420-\varepsilon}` for `P=N^{21/40}`) to cross the `N`-scale robustly. This is substantially less than the full saving one would need starting from the trivial prime-family bound, but no audited theorem supplies it.

Goldbach remains open.

---

## 1. Route093 forbids the tempting zero-mode deletion

The prime–prime cell is a **partial arithmetic anatomy**, not a complete smooth Möbius shell. On this anatomy

\[
\mu(p)\mu(q)=+1.
\]

Therefore its local principal/zero term does not inherit the reciprocal-zeta cancellation of the complete shell. Route093 forbids deleting this partial zero mode.

This matters because the physical prime–prime principal term is not small. With

\[
P=N^t,\qquad B=N^{1-t},\qquad H=P/B=N^{2t-1},
\]

there are about `P/log P` choices in each prime family and local lattice density `B/P=1/H`. Hence the unweighted principal count has scale

\[
\frac{P}{\log P}\frac{P}{\log P}\frac{B}{P}
\asymp \frac{N}{(\log N)^2}.
\]

The actual symmetric-coordinate physical packet carries

\[
\log b\,\log d\asymp(\log N)^2
\]

on an interior fixed share, so the natural weighted scale is `~N`.

Consequently:

> **Prime density is not a negligibility argument for the physical packet.**

The two `1/log` prime densities are canceled by the two physical logarithmic weights.

---

## 2. Centered off-zero normalization

For `(p,N)=1`, use

\[
qd\equiv N\pmod p
\]

and Poisson summation in the short `d` interval. Because `t>1/2`, `B<P`, and the nonzero frequency length is

\[
H=P/B=N^{2t-1}.
\]

The prefactor is `B/P=H^{-1}`. The theorem-facing off-zero packet is therefore schematically

\[
\mathcal E_{pp}
\sim
\frac{B}{P}
\sum_{p\asymp P\atop p\text{ prime}}
\sum_{0<|h|\lesssim H}
\sum_{q\asymp P\atop q\text{ prime}}
\nu_{p,q,h} e_p(Nh\bar q),
\tag{2.1}
\]

with smooth bounded amplitudes after fixed-share separation. Crucially,

\[
\boxed{(B/P)H=1}.
\]

Thus a theorem used for fixed `p,h` must later pay for the full outer `p`-prime family. Several plausible-looking arguments fail precisely at this restoration step.

The sparse exceptional states `p|N` are retained separately and are not used to manufacture a fake power saving. The `q=p` reciprocal singularity belongs to the same exceptional ledger; physically `p=q` forces `p|N`.

---

## 3. Tool-by-tool hostile audit

| Input | What it really gives | Full prime–prime verdict |
|---|---|---|
| Prime density / Brun–Selberg | logarithmic thinning | **FAIL**: physical `log b log d` restores the logs; no power saving |
| FKM prime trace sums | power saving for a prime sum at one fixed prime modulus | **FAIL** after restoring the other prime family; only reaches `t<24/47` |
| Bettin–Chandee | direct pre-Cauchy arbitrary-coefficient trilinear fraction bound | **BEST CURRENT**, but stops at `t<17/33` |
| Maynard Type II / Zhang-style | above-half distribution for suitably factorable moduli | **FAIL for prime moduli**; `t<9/17` is not a prime-modulus corridor |
| Wright fixed-factor fractions | improves BC when denominator has a common fixed factor `R>1` | **FAIL generically**; varying primes force uniform `R=1`, which Wright says is BC |
| Pascadi / Blomer–Pascadi after Cauchy | fixed-modulus complete-Kloosterman savings | **FAIL badly** after product-modulus pair family + outer square root are restored |

The details follow.

---

## 4. FKM prime trace sums do not survive restoration of both prime families

For fixed reduced `p,h`, the reciprocal phase

\[
q\mapsto e_p(Nh\bar q)
\]

is a bounded-conductor rank-one trace function. Fouvry–Kowalski–Michel, Theorem 1.5, gives on a smooth interval with `q\asymp p\asymp P` a saving `p^{-\eta}` for every `\eta<1/24`. Optimistically,

\[
\sum_{q\asymp P\atop q\text{ prime}}e_p(Nh\bar q)
\ll P^{23/24+\varepsilon}.
\]

Equation (2.1) then gives, after restoring the complete outer `p`-prime family,

\[
\mathcal E_{pp}^{FKM}
\ll
P\cdot P^{23/24+\varepsilon}
=N^{47t/24+\varepsilon}
\]

up to logarithms. Therefore

\[
\boxed{t<24/47\approx0.510638}
\]

is the power range. Since

\[
24/47<17/33,
\]

FKM does not even reach the present BC frontier.

At `t=21/40`,

\[
\boxed{47t/24=329/320=1+9/320}.
\]

The failure is structural, not a poor choice of orientation: swapping `p` and `q` gives the same fixed-modulus theorem plus the same missing outer prime family.

The newer 2025 bilinear-trace-function paper of Fouvry–Kowalski–Michel–Sawin does not currently furnish a black-box replacement. Its stated general theorem is for gallant sheaves of rank at least two; its rank-one reciprocal discussion is an application template requiring separate diagonal analysis, and in any case the finite-field modulus remains fixed rather than averaged over the varying prime family in (2.1).

---

## 5. Bettin–Chandee remains the closest theorem

Bettin–Chandee's theorem permits arbitrary coefficient sequences. Restricting two long coefficient families to primes reduces their `L^2` norms by logarithms but gives no new `N`-power.

In the certified symmetric Route094 normalization, on the diagonal `p,q\asymp N^t`, the two BC terms have exponents

\[
E_{BC,1}(t)=\frac3{20}+\frac{33}{20}t,
\qquad
E_{BC,2}(t)=\frac{15}{8}t.
\]

The first is binding. Hence

\[
E_{BC,1}(t)<1
\iff
\boxed{t<17/33}.
\]

At `t=21/40`,

\[
\boxed{E_{BC,1}=813/800=1+13/800},
\qquad
E_{BC,2}=63/64<1.
\]

So only the first BC term fails, and by a relatively small fixed amount. This is the sharpest current-theorem deficit found in G207.

---

## 6. Maynard's `9/17` corridor is factorable, not prime

The relevant Maynard Zhang-style Type-II mechanism assumes a large modulus with a usable polynomial factorization. In the G207 normalization, if the total modulus exponent is `t` and the required factor has exponent `rho`, the favorable inequalities reduce to

\[
\frac{12t-4}{5}<\rho<1-t
\]

up to epsilon collars.

At `t=21/40`, this is

\[
\boxed{23/50<\rho<19/40}.
\]

Route097's witness `rho=37/80` lies inside this interval, explaining the factorable-modulus corridor.

But a prime modulus `p\asymp N^t` has only the polynomial-scale decompositions

\[
1\cdot p,\qquad p\cdot1,
\]

i.e. factor exponents `0` and `t`. Neither lies in the legal interval. Assigning the entire prime to the asymmetric factor does not help because the accompanying sequence-length inequalities then fail.

Therefore:

\[
\boxed{\text{Maynard coverage below }9/17\text{ does not cover the prime-modulus cell.}}
\]

This is the most important correction to the tempting “`21/40<9/17`, therefore Maynard handles it” inference.

---

## 7. Wright's fixed factor cannot be manufactured from a varying prime modulus

Wright proves an improvement for trilinear Kloosterman fractions whose denominator contains a **fixed** factor `R`. The primary source explicitly notes that

\[
R=1
\]

recovers Bettin–Chandee (7.2).

For a dyadic family of varying prime moduli there is no nontrivial common fixed divisor. Thus the only uniform full-family choice is `R=1`, giving no improvement beyond BC.

If instead one fixes one prime `p` and sets `R=p`, one has removed the `p`-family from the theorem. Summing the theorem over all `p\asymp P` afterwards restores precisely the prime-family factor that the proposed gain was supposed to avoid.

Hence Wright does not produce a full prime–prime theorem.

---

## 8. Post-Cauchy Kloosterman technology attaches too late

The direct G207 object is a reciprocal fraction. To turn it into a complete Kloosterman-sum problem while retaining a long arithmetic coefficient, the standard legal bridge is Cauchy/dispersion.

Cauchy in the prime-modulus family creates off-diagonal pairs `p_1,p_2`. For distinct primes,

\[
\operatorname{lcm}(p_1,p_2)=p_1p_2\asymp P^2.
\]

One must then restore roughly `P^2/(log P)^2` modulus pairs and take the outer Cauchy square root. Current Pascadi and Blomer–Pascadi inputs are fixed-modulus theorems; they do not average this structured product-modulus family for free.

Prime selectors modify `L^2` norms only by logarithms and do not remove that power-scale cost. Under the favorable normalization already derived for this post-Cauchy interface, the best symmetric exponent benchmark is

\[
E_{post}(t)=\frac38+\frac{17}{12}t.
\]

At `t=21/40`,

\[
\boxed{E_{post}=179/160=1+19/160}.
\]

This is far worse than the direct BC exponent `813/800`.

The correct conclusion is not that the true prime–prime block has size `N^{179/160}`. It is that the current fixed-modulus Kloosterman theorem statements attach only after a normalization loss that makes their numerical upper bounds useless for the Goldbach target.

---

## 9. What theorem is actually missing near `t=21/40`

Let

\[
P=N^{21/40},
\qquad B=N^{19/40},
\qquad H=P/B=N^{1/20}.
\]

### 9.1 Weakest natural reciprocal theorem

A theorem tailored to the actual off-zero object could prove, for the smooth amplitudes generated by the Goldbach fixed-share Poisson transform,

\[
\boxed{
\sum_{p\asymp P\atop p\text{ prime},\ p\nmid N}
\sum_{q\asymp P\atop q\text{ prime}}
\sum_{0<|h|\lesssim H}
\nu_{p,q,h}e_p(Nh\bar q)
\ll
\frac{P^2}{(\log N)^C}
}
\tag{9.1}
\]

for a sufficiently large fixed `C`.

The trivial prime-family size of the left side is about

\[
H\frac{P^2}{(\log P)^2}.
\]

Thus (9.1) asks, at the power level, for roughly one full factor

\[
\boxed{H=N^{1/20}}
\]

of cancellation across the **combined** prime-prime-frequency family, plus logarithms. This is the raw theorem target if one starts from triviality.

Crucially, both prime families must be inside the theorem. A fixed-`p` theorem followed by triangle summation is exactly what failed for FKM.

### 9.2 Equivalent product-progression theorem

Before Poisson, an equivalent useful theorem would control the centered fixed-target progression

\[
q d\equiv N\pmod p
\]

with

\[
p,q\asymp N^{21/40}\text{ prime},
\qquad d\asymp N^{19/40},
\qquad b=(N-qd)/p\asymp N^{19/40}.
\]

The theorem need only give sufficient **signed** cancellation over the complete prime-modulus family; an L1 Elliott–Halberstam statement would be stronger than necessary. But it must genuinely handle prime moduli above the square-root barrier and the `q`-prime family internally. A Maynard-style factorability hypothesis is not allowed because the moduli themselves are prime.

### 9.3 Minimal improvement beyond current BC

Starting from the best current theorem rather than from triviality, much less is needed.

At `t=21/40`, BC gives `N^{813/800+o(1)}` on the binding term. Therefore the weakest robust fixed-power upgrade is

\[
\boxed{N^{-13/800-\varepsilon}}
\]

relative to that BC term. Since `P=N^{21/40}`, this is

\[
\boxed{P^{-13/420-\varepsilon}}.
\]

An exact `N^{-13/800}` gain together with enough logarithmic saving would also suffice for `o(N/log N)`; the strict epsilon target is the clean safe formulation.

This is the main quantitative output of G207.

---

## 10. Physical positivity is a different possible escape, but is not yet certified

The failure of the centered-discrepancy theorem does **not** imply the physical prime–prime packet is harmful to every architecture.

For `d>1`, the physical symmetric-coordinate sign on this cell is favorable:

\[
\mu(p)\mu(q)=+1,
\qquad
\log b\,G_N(d)=\log b\log d\ge0.
\]

Therefore a fully certified one-sided **physical** decomposition of the Route099 type could simply retain/drop this nonnegative packet in a lower-bound argument rather than prove cancellation inside it.

But that move is legal only after the global main term and all local principal pieces have been allocated exactly. Route093 forbids first centering the cell, deleting its principal term, and then appealing to physical positivity. Route099 is presently a candidate architecture, not a certified theorem-level closure.

Accordingly G207 records:

- **centered prime–prime discrepancy:** currently blocked in `17/33<t<9/17`;
- **physical prime–prime packet:** main-bearing and nonnegative on the same-parity `d>1` cell, potentially droppable only under a future certified one-sided global decomposition.

---

## 11. Claim status

### Verified / disproved theorem matches

- **Verified:** prime density plus the physical logarithmic weights leaves main scale `~N`; logarithmic sparsity alone does not kill the packet.
- **Verified:** FKM prime trace savings, after outer-prime restoration, reach only `t<24/47`.
- **Verified:** BC's binding diagonal boundary is `t<17/33`; at `21/40` the excess is `13/800`.
- **Verified:** the relevant Maynard above-half corridor requires nontrivial modulus factorization; a prime modulus cannot realize the needed exponent split.
- **Verified:** Wright's uniform prime-modulus specialization has `R=1`, and the primary source identifies this with BC.
- **Verified structural obstruction:** fixed-modulus post-Cauchy Kloosterman theorems must be applied after product-modulus family creation; restoring that family makes them weaker than direct BC for this cell.

### Open / candidate

- A direct full-family prime–prime reciprocal theorem of (9.1).
- A signed prime-modulus product-progression theorem above square root for the `21/40 + 19/40` convolution.
- A BC-plus improvement of at least `N^{-13/800-\varepsilon}` at `t=21/40`.
- A fully certified Route099 one-sided physical decomposition that makes prime–prime cancellation unnecessary.

---

## 12. Primary sources used

1. É. Fouvry, E. Kowalski, P. Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), 1683–1736, arXiv:1211.6043 — Theorem 1.5, Remark 1.6.
2. S. Bettin, V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), cached primary TeX — Theorem `thm:boundTri`.
3. J. Maynard, arXiv:2006.08250, cached primary source — Main/Second/Extended and Zhang-style Type-II interfaces.
4. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 — fixed-factor theorem and `R=1` comparison with BC.
5. Valentin Blomer, Alexandru Pascadi, arXiv:2607.24311 — all-moduli bilinear Kloosterman bounds.
6. É. Fouvry, E. Kowalski, P. Michel, Will Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459 — general gallant theorem and rank-one discussion §9.10.

No Lean/lake was used. No push was performed.
