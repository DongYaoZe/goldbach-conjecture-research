# G587 RESULT — hostile source audit of the G581 Type-I Möbius-BV attachment and centering order

Date: 2026-08-31  
Durable child: `goldbach-g587-260831`  
Logical session: `s_4442f908510c4f6a60ff2bf8`

## Verdict

**PASS WITH A SHARPENING.**

G587 independently audited the two interfaces assigned in `tasks/G587.md` without assuming G586.

1. **The G581 small-modulus Type-I Möbius-BV attachment is source-legal exactly with its stated guardrails.**  The primary Siebert--Wolke Corollary 1 itself gives the required root-minus-logarithms modulus range, a maximum over **all** residue classes, and a maximum over all endpoints. Murty--Vatwani Proposition 3 is a faithful restatement.
2. Smooth partial summation, fixed-polylog coefficient losses, material ratio-twist derivatives, and the physical `u/g` restoration all preserve arbitrary logarithmic saving. The modulus gate must remain literal:
   \[
   D\le Y^{1/2}(\log Y)^{-B},
   \]
   where `B` is chosen after enlarging the requested source exponent to absorb every fixed polylogarithmic loss.
3. **The G581 centering commutator is algebraically correct and genuinely nonzero coefficientwise.** Original physical `q=Bu` centering cannot simply be replaced pointwise by `q=1` centering after the all-`tau` collapse.
4. G587 proves a useful sharpening: on the inherited macroscopic heavy-H4 bulk, the **complete commutator is itself arbitrary-log negligible after the physical outer sums**. Thus original-`q` centering and collapsed `q=1` centering are globally equivalent up to `O_A(XY(\log N)^{-A})`, although they are not coefficientwise equal.

The sharpening does **not** close the balanced centered core. At `tau=0`, the globally equivalent `q=1` centered face still contains the fixed-target reflected Möbius--prime correlation
\[
\sum_n\mu(n)(\Lambda(c-an)-1)W(n),
\]
so no whole-H4 deletion follows.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

---

## 1. Exact source theorem: direct Siebert--Wolke and Murty--Vatwani audit

G587 read both primary sources directly.

### 1.1 Siebert--Wolke, Math. Z. 122 (1971), pp. 327--341

The complete GDZ primary scan is preserved under

`outputs/G587/sources/siebert_wolke/`.

On printed p.328, immediately after Satz 2, the authors state that the Möbius function satisfies the hypotheses of Satz 1 and give **Korollar 1**. In modern notation it is precisely:

> For every `A>0` there is `B=B(A)>0` such that
> \[
> \boxed{
> \sum_{d\le x^{1/2}/(\log x)^B}
> \max_{r\pmod d}\max_{y\le x}
> \left|\sum_{n\le y\atop n\equiv r\ (d)}\mu(n)\right|
> \ll_A \frac{x}{(\log x)^A}.
> }
> \tag{587.1}
> \]

The displayed `max` is over **all residue classes** `r mod d`; no `(r,d)=1` hypothesis is present. This point matters for G581 because the physical residue `c\bar a mod d` need not be reduced when `(c,d)>1`.

The source also contains the endpoint maximum `max_{y<=x}` needed for arbitrary smooth interval partial summation. There is no need to manufacture a maximal inequality from a non-maximal theorem.

### 1.2 Murty--Vatwani, *A remark on a conjecture of Chowla*

The author-hosted primary PDF is preserved as

`outputs/G587/sources/murty_vatwani_chowla.pdf`.

Printed p.115, Proposition 3 explicitly cites Siebert--Wolke Corollary 1 and reproduces (587.1): same root-minus-logs range, same `max_{a (mod q)}`, same `max_{y<=x}`, same arbitrary-log right side.

Therefore the literature quotation in G581 is accurate.

**Classification:** `literature`, primary-source verified.

---

## 2. Independent audit of the all-τ physical collapse

Put
\[
q=Bu,
\qquad g=(q,C),
\qquad q=ga,
\qquad C=gc,
\qquad M=c-an,
\]
so
\[
C-qn=gM,
\qquad (a,c)=1,
\qquad (a,M)=1.
\tag{587.2}
\]

For
\[
\mathcal P_q^{(\tau)}(m)
=\sum_{kE=m\atop(k,q)=1}
\mu(E)(\log k)(k/E)^{i\tau},
\]
G587 independently reproduces the G581 identity
\[
\boxed{
\mathcal P_q^{(\tau)}(gM)
=I_g(M)\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M),
}
\tag{587.3}
\]
where
\[
I_g(M):=1_{\mu^2(g)=1}1_{(M,g)=1}.
\]

Indeed a nonzero term has squarefree `E`, while `(k,q)=1` forces `(k,g)=1`. Every prime factor of `g` must be placed in `E`. Hence `g` must be squarefree; if `p|g` also divides `M`, the second copy of `p` in `gM` would have to occur in `k`, impossible. Conversely, on the surviving support `E=gE'` is a bijective substitution and gives the factor `mu(g)g^{-i tau}`.

This remains exact with physical factor localizers:
\[
W_E(E)\mapsto W_E(gE').
\]
For fixed physical `u`, `g` is constant, so a normalized dyadic derivative of `W_E(gE')` has the same scale as before. No polynomial family or variation loss is created by the collapse itself.

At `tau=0`,
\[
\mathcal P_1^{(0)}=\Lambda,
\]
so
\[
\mathcal P_q^{(0)}(gM)=I_g(M)\mu(g)\Lambda(M).
\tag{587.4}
\]

`checker.py` independently tests (587.3) on 23,644 small complex-valued cases; this is diagnostic only. The argument above is the proof.

**Classification:** `proved_lemma`.

---

## 3. Exact Type-I Möbius-BV lemma

Fix one physical `(u,g)` state, hence fixed coprime `(a,c)`. Let
\[
D\le Y^{1/2}(\log Y)^{-B}.
\tag{587.5}
\]
Suppose
\[
|\alpha_d|\le (\log N)^{C_0}
\]
and, on `n~Y`, each weight `F_d` satisfies
\[
\|F_d\|_\infty+\operatorname{Var}(F_d)
\le (\log N)^{C_1}.
\tag{587.6}
\]
Then for every requested `A>0`, after choosing the source exponent larger by a constant depending on `C_0+C_1` and then choosing the corresponding `B`, one has
\[
\boxed{
\sum_{d\le D}\alpha_d
\sum_{n\asymp Y\atop d\mid(c-an)}
\mu(n)F_d(n)
\ll_A Y(\log N)^{-A}.
}
\tag{587.7}
\]
Here the conversion from `log Y` to `log N` uses the inherited macroscopic-`Y` heavy-H4 regime; equivalently one may retain the source conclusion as `Y(log Y)^{-A}`.

### 3.1 Residue legality

If
\[
d\mid(c-an)
\]
and `(a,c)=1`, then `(a,d)=1`: otherwise a prime dividing both `a` and `d` would divide `c`. Hence
\[
n\equiv c\bar a\pmod d.
\tag{587.8}
\]
This is one residue class. It need not be reduced, but (587.1) maximizes over all classes, so there is no hidden source mismatch.

### 3.2 Smooth partial summation

Let
\[
M_{d,r}(z)=\sum_{n\le z\atop n\equiv r(d)}\mu(n).
\]
On an interval `[L,U]` Abel summation gives
\[
\sum_{L<n\le U\atop n\equiv r(d)}\mu(n)F_d(n)
=
M_{d,r}(U)F_d(U)-M_{d,r}(L)F_d(L)
-
\int_L^U M_{d,r}(t)F_d'(t)dt.
\]
Consequently
\[
\left|\sum\mu(n)F_d(n)\right|
\le
\max_{z\ll Y}|M_{d,r}(z)|
\left(2\|F_d\|_\infty+\operatorname{Var}(F_d)\right).
\tag{587.9}
\]
Summing `d` and using (587.1) proves (587.7).

This is exactly why the **maximal endpoint norm** in the primary theorem matters.

### 3.3 Coefficient guardrail

The argument permits any `d`-dependent coefficient and weight satisfying fixed-polylog bounds (587.6). It does **not** automatically permit a generic `N^{o(1)}` or unrestricted divisor-bounded grouped coefficient. Pointwise divisor functions can exceed every fixed power of `log N` on exceptional integers.

Thus G581's guardrail is essential: the source theorem deletes bounded/polylog Type-I pieces, not an arbitrary Vaughan/Heath--Brown decomposition wholesale.

**Classification:** `literature-dependent proved component lemma`.

---

## 4. Ratio-twist derivative ledger

The n-dependent material factor generated by the collapsed physical projector has the model form
\[
M^{i\tau}=(c-an)^{i\tau}.
\]
On the inherited physical factor cell,
\[
gM=C-Bun\asymp C,
\qquad M\asymp c,
\]
and
\[
\frac{aY}{c}
=rac{(Bu/g)Y}{C/g}
=\frac{BuY}{C}
\asymp1
\tag{587.10}
\]
because `u~X` and `BXY~C`.

Therefore
\[
Y\left|\frac{d}{dn}M^{i\tau}\right|
\ll |\tau|,
\]
and, for every fixed derivative order `j`,
\[
Y^j\left|\frac{d^j}{dn^j}M^{i\tau}\right|
\ll_j(1+|\tau|)^j.
\tag{587.11}
\]
For the material range
\[
|\tau|\le(\log N)^D,
\]
these are fixed powers of `log N`.

The same conclusion holds for
\[
\mathfrak p_\tau(M)
=M^{i\tau}(a_\tau\log M+b_\tau),
\]
because G567's already-audited coefficient bounds give
\[
|a_\tau|+|b_\tau|\le(\log N)^{O_D(1)}.
\]
Combining with any inherited smooth localizer preserves (587.6).

This argument depends on the physical support `M~c`; it does not justify a weight crossing the endpoint `M=0`.

**Classification:** `proved_lemma` from the inherited physical geometry and G567 coefficient bounds.

---

## 5. Restoration over u and g

The Möbius-BV theorem is a positive norm in the `n`-progression variable. Once it is invoked, no further cancellation from that `mu(n)` sign is credited.

For every physical `u`,
\[
g=(Bu,C)
\]
is deterministic. Thus one applies (587.7) to that fixed `(a,c,g)` and then pays the outer `u` family absolutely. This costs its natural size `X`:
\[
\sum_{u\asymp X}Y(\log N)^{-A}
\ll XY(\log N)^{-A}.
\tag{587.12}
\]
There is **no independent additional `g` family** to restore. Grouping the same `u` values by their gcd `g` is merely a one-count partition.

On the surviving all-`tau` support, the multiplier
\[
\mu(g)g^{-i\tau}
\]
has modulus one. It may be retained, but no cancellation from it is used after the positive BV norm.

Finally,
\[
g\le Bu\ll BX=N^{o(1)}.
\tag{587.13}
\]
Since `Y` is macroscopic on the assigned heavy-H4 bulk, for every fixed `B` and all sufficiently large `N`,
\[
g<Y^{1/2}(\log Y)^{-B}.
\tag{587.14}
\]
This fact is useful in the centering audit below.

**Classification:** `proved restoration ledger`.

---

## 6. Centering does not commute coefficientwise

G567's physical center is
\[
\Pi_{q,\tau}(x)=\frac{\varphi(q)}q\mathfrak p_\tau(x),
\qquad
\mathcal R_q^{(\tau)}=\mathcal P_q^{(\tau)}-\Pi_{q,\tau}.
\]
Using (587.3), with physical `q=ga=Bu`, gives the exact identity
\[
\boxed{
\mathcal R_{ga}^{(\tau)}(gM)
=I_g(M)\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M)
-\frac{\varphi(ga)}{ga}\mathfrak p_\tau(gM).
}
\tag{587.15}
\]

If instead one collapses and centers at `q=1`,
\[
\mathcal R_1^{(\tau)}(M)
=\mathcal P_1^{(\tau)}(M)-\mathfrak p_\tau(M),
\]
then
\[
\boxed{
\mathcal R_{ga}^{(\tau)}(gM)
=I_g(M)\mu(g)g^{-i\tau}\mathcal R_1^{(\tau)}(M)
+\mathcal C_{g,a,\tau}(M),
}
\tag{587.16}
\]
where
\[
\boxed{
\mathcal C_{g,a,\tau}(M)
=I_g(M)\mu(g)g^{-i\tau}\mathfrak p_\tau(M)
-\frac{\varphi(ga)}{ga}\mathfrak p_\tau(gM).
}
\tag{587.17}
\]
Already at `tau=0,g=1`,
\[
\mathcal C_{1,a,0}=1-\frac{\varphi(a)}a,
\]
which is generally nonzero.

Therefore the G581 noncommutation statement is correct.

**Classification:** `proved_lemma`.

---

## 7. New G587 sharpening: the commutator is globally negligible on the heavy bulk

Although (587.17) is not zero coefficientwise, its contribution after the actual outer H4 sums is arbitrary-log small.

Define
\[
\mathfrak C_\tau(C)
:=
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\mathcal C_{g,a,\tau}(M)W_\tau(u,n).
\tag{587.18}
\]
The target `C` remains fixed and adversarial.

### 7.1 Second commutator term

Because
\[
ga=Bu,
\qquad gM=C-Bun,
\]
the second term in (587.17) is exactly
\[
\Pi_{Bu,\tau}(C-Bun).
\]
G567 already proves that its complete physical contribution is
\[
O_{A,D}(XY(\log N)^{-A}).
\tag{587.19}
\]

### 7.2 First commutator term

If `g` is nonsquarefree it is zero. If `g` is squarefree, expand
\[
1_{(M,g)=1}
=\sum_{d\mid g\atop d\mid M}\mu(d).
\tag{587.20}
\]
For fixed `u`, the first term becomes
\[
\mu(g)g^{-i\tau}
\sum_{d\mid g}\mu(d)
\sum_{n\asymp Y\atop d\mid(c-an)}
\mu(n)\mathfrak p_\tau(M)W_\tau(u,n).
\tag{587.21}
\]
By (587.14), every `d|g` lies inside the Siebert--Wolke range. By Section 4, the weight in the inner sum has fixed-polylog sup norm and total variation. Therefore (587.7), or simply enlargement from `d|g` to all `d<=g` in the positive source norm, yields uniformly for each `u`
\[
(587.21)\ll_{A,D}Y(\log N)^{-A}.
\tag{587.22}
\]
Paying the `u` family absolutely gives
\[
\ll_{A,D}XY(\log N)^{-A}.
\]

Combining (587.19) and (587.22):
\[
\boxed{
\mathfrak C_\tau(C)
\ll_{A,D}XY(\log N)^{-A}
}
\tag{587.23}
\]
uniformly for material `|tau|<=log^D N` on the inherited macroscopic heavy-H4 bulk.

Hence, **globally but not coefficientwise**, one may replace the original physical center by the transported `q=1` center:
\[
\boxed{
\begin{aligned}
&\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\mathcal R_{Bu}^{(\tau)}(C-Bun)W_\tau(u,n)\\
={}&
\sum_{u\asymp X}\mu(u)\mu(g)g^{-i\tau}
\sum_{n\asymp Y}\mu(n)I_g(M)
\mathcal R_1^{(\tau)}(M)W_\tau(u,n)
+O_{A,D}(XY(\log N)^{-A}).
\end{aligned}
}
\tag{587.24}
\]

This is the main sharpening supplied by G587.

**Classification:** `proved_lemma`, using the directly audited Siebert--Wolke theorem plus the already-certified G567 physical-density deletion.

---

## 8. What the sharpening does not solve

At `tau=0`,
\[
\mathcal P_1^{(0)}(M)=\Lambda(M),
\qquad
\mathfrak p_0(M)=1,
\]
so
\[
\mathcal R_1^{(0)}(M)=\Lambda(M)-1.
\tag{587.25}
\]
Thus (587.24) still contains, on the clean `g=1` face,
\[
\sum_{n\asymp Y}\mu(n)(\Lambda(c-an)-1)W(n).
\tag{587.26}
\]
The smooth `-1` term is easy, but the fixed reflected Möbius--prime part remains the same hard correlation.

Likewise, the Type-I lemma (587.7) only removes exposed root-minus-logs divisor moduli with controlled coefficients. Balanced Type-II pieces are not estimated by Siebert--Wolke after the first positive norm; the relevant Möbius sign would already have been spent.

Therefore G587 certifies a **component theorem and a centering-order simplification**, not whole-H4 cancellation.

---

## 9. Guardrails / failure modes explicitly excluded

- **No target average:** `C` is fixed throughout.
- **No reduced-residue fiction:** the source theorem allows all residues.
- **No root equality:** the positive theorem requires the explicit logarithmic gap in (587.5).
- **No generic `N^{o(1)}` coefficient promotion:** fixed-polylog coefficient/variation bounds are required.
- **No sign reuse:** after the positive Möbius-BV norm, `mu(n)` is spent; the outer `u` family is paid absolutely.
- **No extra gcd multiplicity:** `g=(Bu,C)` is deterministic for each `u`.
- **No endpoint `M=0` derivative claim:** ratio-twist smoothness uses physical `M~c` support.
- **No G586 assumption:** G587 did not use G586.
- **No whole-H4 claim:** the balanced centered fixed-target survivor remains open.

---

## 10. Primary/source provenance

Project inputs:

- `00_RESEARCH_PROTOCOL.md` SHA-256  
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G587.md` SHA-256  
  `8D0198ADADD0B918A1A12CBE008213BE868A84B720C7608F82CE4E37F4BD04D4`
- `outputs/G581/RESULT.md` SHA-256  
  `53F559D89FAC9CB988AC73B114D5842632A6363FFE4A38B43F02E96914731229`
- `outputs/G567/RESULT.md` SHA-256  
  `BC59B4A21412000C7696251A7DA7852369EF588A53C647623D5AC639F806BF66`
- `outputs/G568/RESULT.md` SHA-256  
  `F789BE7BB4DE02E5C17B65A472CED65550A43176A64A5507137BF12AEF48CB90`
- `outputs/G552/RESULT.md` SHA-256  
  `405EA4596CE9363829EE95174C141D8B79CBE2BCA9D0FD152A8154D0553A5194`

Primary literature:

1. H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327--341. Complete GDZ scan preserved in `outputs/G587/sources/siebert_wolke/`; Corollary 1 is on `p328.jpg`. GDZ METS SHA-256:  
   `96F754BE985430C4315A76F9913CC0448371DCDE6FD29E209B7A226DF6870D1A`.
2. M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123, Proposition 3. Primary PDF SHA-256:  
   `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

No withdrawn or corrected result is used positively.

---

## Final classification

| Item | G587 verdict |
|---|---|
| Siebert--Wolke exact root-minus-logs range | **PRIMARY PASS** |
| max over all residues | **PRIMARY PASS** |
| max endpoint norm | **PRIMARY PASS** |
| Murty--Vatwani Prop. 3 quotation | **PASS** |
| smooth partial summation | **PROVED** |
| fixed-polylog coefficient loss | **PROVED / absorb by source exponent** |
| generic divisor-bounded coefficient | **NOT AUTOMATICALLY COVERED** |
| material ratio-twist derivative loss | **POLYLOG / PASS on `M~c` support** |
| restoration over `u/g` | **NATURAL `X` ONLY / PASS** |
| G581 all-`tau` collapse | **INDEPENDENTLY REPRODUCED** |
| centering commutes coefficientwise | **NO** |
| centering commutes globally modulo arbitrary-log error on assigned bulk | **YES — new G587 sharpening** |
| balanced centered fixed-target core | **OPEN** |
| whole H4 | **OPEN** |
| Goldbach | **OPEN** |

\[
\boxed{\text{G581 Type-I attachment: HOSTILE SOURCE PASS, WITH GLOBAL CENTERING SHARPENING.}}
\]
