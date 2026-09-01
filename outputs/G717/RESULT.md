# G717 RESULT — hostile audit of the I30 pair-Gram reformulation and repaired normalization

Date: 2026-08-31  
Durable child: `goldbach-g717-260831`

## Verdict

\[
\boxed{\textbf{PASS WITH A TYPING REPAIR AND A SHARPER NORMALIZATION OBSTRUCTION}}
\]

The central mathematical no-go in G713/Route366 survives hostile audit:

1. the product of the two positive Rankin--Selberg self-Grams is a genuine positive Gram on the **Cartesian pair family**;
2. at an unramified prime square `p^2`, any one standard Rankin--Selberg Gram has rank at most `2`, whereas an explicit two-side product Gram has rank `4`;
3. the natural `GL2 x GL2 -> GL4` tensor lift does not dominate the required coefficientwise product, already on the same explicit `p^2` example.

There is, however, one precision repair. If the two one-side Grams live on different moving sets `I` and `J`, the pair-family kernel is literally

\[
\boxed{G_{\rm pair}=G_+\otimes G_-},
\]

not the unqualified matrix expression `G_+\circ G_-`. Equivalently, after lifting both kernels to the common Cartesian index `I\times J`, their Schur product is exactly `G_+\otimes G_-`. The corresponding feature vectors are `f_i\otimes g_j`. Thus the G713 rank argument used the correct object, but Route366 should state the Cartesian-index lift explicitly. “Khatri--Rao” is harmless shorthand only after a compatible common row indexing has been specified.

G717 also sharpens the repaired Route344 normalization substantially. For

\[
A_v(\chi;\alpha)=\frac{\overline\chi(\alpha)\tau_v(\chi)}{\varphi(v)},
\qquad
w_\chi=\frac{d_\chi}{(S,d_\chi)},
\]

the exact width-weighted character mass

\[
\mathfrak M(v,S):=
\sum_{\chi\bmod v}|A_v(\chi;\alpha)|^2 w_\chi
\]

satisfies

\[
\boxed{
\mathfrak M(v,S)\asymp \frac{v}{(S,v)}
}
\]

with absolute power-scale constants; an exact Euler-factor formula is given below. Therefore Gauss Parseval does **not** neutralize the `sqrt(w_chi)` source normalization unless the uniform cusp width itself is power-small.

More importantly, if the generalized-cusp labels `u mod g_chi`, `g_chi=(S,d_chi)`, are also separated by a positive Cauchy step, then the joint coefficient-square mass

\[
\mathfrak J(v,S):=
\sum_{\chi\bmod v}|A_v(\chi;\alpha)|^2
w_\chi\,\#(\mathbf Z/g_\chi\mathbf Z)^\times
\]

obeys

\[
\boxed{\mathfrak J(v,S)=v^{1+o(1)}}.
\]

Thus deep overlap may kill the **width** factor, but then the same power reappears as a moving cusp-family multiplicity if one treats the cusp packet separately. The correct successor theorem must keep the character--cusp packet coherent, just as the original physical Kloosterman identity keeps its one-count structure coherent.

Finally, G717 separates two quantities that G702/G713 necessarily kept intertwined:

- the **physical geometric energy** is still the hostile-certified object with coefficient-blind bound
  \[
  \mathcal E_{\rm phys}\ll P^{6+o(1)},
  \]
  target `P^(11/2-2delta+o(1))`, and same-`b` diagonal `P^(5+o(1))`;
- what Route344 withdrew is certification that a **source-facing repaired spectral positive majorant**, after independently separating characters/cusps/widths, also has raw norm `P^(6+o(1))` on every overlap cell.

So the physical missing gain remains `P^(1/2+2delta)`. The unresolved issue is to realize that gain through the repaired spectrum **without first paying a new residual-conductor family factor**.

**I30 remains OPEN. Goldbach remains OPEN.**

---

## 1. Frozen inputs and direct source checks

G713 is frozen and hash-valid. Route366 is therefore audited here as a completed child result, not provisional planning evidence.

The relevant certified/repaired ancestry is:

- Route305/G649: exact physical I30 shifted-level energy and coefficient-preserving DFI split;
- Route319/G665: two moving spectra with common `q,r,d,k`, with the ABL-coprime cells source-certified;
- Route344/G684: general-cusp repair with coherent Gauss characters, character-wise primitive levels, cusp labels and exact `sqrt(w_chi)` source normalization;
- G697/G702: Pascadi--Thorner has a real two-moving PSD Rankin--Selberg inequality, but not a product-Gram large sieve for the repaired physical packet.

Two primary sources were re-opened directly in G717.

### Pascadi--Thorner

Proposition `prop:inequality-RS-covers(ii)` in the primary TeX literally accepts two finite moving sets and bounds a weighted pair Rankin--Selberg coefficient sum squared by a product of two positive self-Gram forms. This confirms the algebraic two-moving PSD step.

Their power-saving Theorem `thm:large_sieve2` and the general covered-coefficient large sieve still sum over one moving family with an optional fixed partner; they do not estimate the product-Gram covariance produced after the two-moving PSD step.

### Drappeau

For a singular cusp `a` of `Gamma_0(q)` with multiplier modulo `q0`, Proposition `prop:grand-crible` bounds the regular spectral large-sieve quantities by

\[
\big(T^2+q_0^{1/2}\mu(\mathfrak a)N^{1+\varepsilon}\big)\|a_N\|_2^2,
\]

where, for cusp denominator `W`,

\[
\mu(\mathfrak a)=\frac{(W,q/W)}{q}.
\]

For the Route344 character-wise realization

\[
q=L_\chi=S d_\chi,
\quad W=S,
\quad g_\chi=(S,d_\chi),
\quad w_\chi=d_\chi/g_\chi,
\]

this gives exactly

\[
\boxed{\mu(\mathfrak a)=\frac1{S w_\chi}}.
\tag{1.1}
\]

This source factor will be used below as a partial compensation diagnostic, not as a completed I30 estimate.

---

## 2. Correct pair-family Gram identity

Let the plus moving family be indexed by `i in I`, with feature vectors `f_i`, and the minus family by `j in J`, with feature vectors `g_j`. Write

\[
G_+(i,i')=\langle f_i,f_{i'}\rangle,
\qquad
G_-(j,j')=\langle g_j,g_{j'}\rangle.
\]

The PSD Rankin--Selberg step produces a pair family indexed by

\[
I\times J.
\]

Define the pair feature

\[
h_{i,j}=f_i\otimes g_j.
\]

Then

\[
\begin{aligned}
G_{\rm pair}((i,j),(i',j'))
&=\langle f_i\otimes g_j,f_{i'}\otimes g_{j'}\rangle\\
&=G_+(i,i')G_-(j,j')\\
&=(G_+\otimes G_-)((i,j),(i',j')).
\end{aligned}
\tag{2.1}
\]

Therefore

\[
\boxed{G_{\rm pair}=G_+\otimes G_-}.
\tag{2.2}
\]

If one first lifts the two kernels to the common pair index by

\[
\widetilde G_+((i,j),(i',j'))=G_+(i,i'),
\qquad
\widetilde G_-((i,j),(i',j'))=G_-(j,j'),
\]

then

\[
\boxed{
\widetilde G_+\circ\widetilde G_-=G_+\otimes G_-.
}
\tag{2.3}
\]

This is the precise Schur-product formulation.

Hence G713's Gram conclusion is mathematically correct, but writing `G_+\circ G_-` without the pair-index lift is ill-typed when the two moving families are different sets. The exact feature operation is a row-wise tensor product on the Cartesian family; standard Khatri--Rao terminology applies only after a compatible common indexing convention is fixed.

**Classification:** `PASS WITH TYPING REPAIR`.

---

## 3. Prime-square rank obstruction — PASS

At an unramified prime `p`, let `A_pi` denote the Satake multiset of a standard automorphic representation. The `p^2` coefficient of a standard Rankin--Selberg Euler factor has the Cauchy decomposition

\[
\lambda_{\pi\times\widetilde\pi'}(p^2)
=
 s_{(2)}(A_\pi)\overline{s_{(2)}(A_{\pi'})}
+
 s_{(1,1)}(A_\pi)\overline{s_{(1,1)}(A_{\pi'})}.
\tag{3.1}
\]

There are only the two partitions of `2`. Consequently, on any finite family, a **single standard Rankin--Selberg `p^2` Gram has rank at most `2`**, irrespective of the ambient degree.

Now take two explicit tempered GL2 local feature vectors

\[
u=(-1,1),\qquad v=(2,1),
\]

in the coordinates `(s_(2),s_(1,1))`. Their one-side Gram is

\[
K=
\begin{pmatrix}
2&-1\\
-1&5
\end{pmatrix},
\qquad
\det K=9,
\]

so `rank(K)=2`.

For two independent moving sides, the correct pair Gram is

\[
K\otimes K,
\]

and therefore

\[
\boxed{\operatorname{rank}(K\otimes K)=4}.
\tag{3.2}
\]

If `0<=A<=B` in PSD order, then `ker(B) subset ker(A)`, hence

\[
\operatorname{rank}(A)\le\operatorname{rank}(B).
\]

Thus no rank-`<=2` standard RS `p^2` Gram can PSD-dominate the rank-`4` pair Gram `K\otimes K`.

This is a structural obstruction, not an exponent comparison.

**Classification:** G713 `p^2` rank no-go **PASS**.

---

## 4. Natural tensor lift still fails coefficientwise

For two GL2 Satake features, the degree-two Schur identities for the tensor product are

\[
\begin{aligned}
s_{(2)}(A\otimes B)
&=s_{(2)}(A)s_{(2)}(B)+s_{(1,1)}(A)s_{(1,1)}(B),\\
s_{(1,1)}(A\otimes B)
&=s_{(2)}(A)s_{(1,1)}(B)+s_{(1,1)}(A)s_{(2)}(B).
\end{aligned}
\tag{4.1}
\]

For

\[
u=(-1,1),\qquad v=(2,1),
\]

these give

\[
(s_{(2)},s_{(1,1)})(A\otimes B)=(-1,1).
\]

Hence the standard self-RS `p^2` coefficient of the natural tensor lift is

\[
|-1|^2+|1|^2=2.
\]

By contrast, the product of the two one-side self-RS coefficients is

\[
(|-1|^2+|1|^2)(|2|^2+|1|^2)=2\cdot5=10.
\]

Therefore

\[
\boxed{10>2}.
\tag{4.2}
\]

The natural GL4 tensor representation does not give the needed coefficientwise majorant, even on this clean unramified prime-square cell.

This is compatible with Ramakrishnan's representation-level tensor-product theorem: automorphic packaging does not imply the required coefficientwise domination for the specific Gram product.

**Classification:** G713 tensor no-go **PASS**.

---

## 5. Exact width-weighted Gauss mass

Route344/G684 gives, for a residual modulus `v`,

\[
e_v(\alpha c_0)
=
\sum_{\chi\bmod v}
A_v(\chi;\alpha)\overline\chi(c_0),
\qquad
A_v(\chi;\alpha)
=
\frac{\overline\chi(\alpha)\tau_v(\chi)}{\varphi(v)}.
\tag{5.1}
\]

For the primitive parent of `chi`, let

\[
d_\chi=\operatorname{cond}(\chi),
\qquad
w_\chi=\frac{d_\chi}{(S,d_\chi)}.
\tag{5.2}
\]

Ordinary Parseval says

\[
\sum_\chi |A_v(\chi;\alpha)|^2=1,
\]

but the source-normalized Kuznetsov packet contains `sqrt(w_chi)`. The relevant character Cauchy mass is therefore

\[
\mathfrak M(v,S)
=
\sum_{\chi\bmod v}|A_v(\chi;\alpha)|^2w_\chi.
\tag{5.3}
\]

### 5.1 Odd prime powers

Let `p^r || v` and `a=v_p(S)`.

If `r>=2`, every imprimitive character modulo `p^r` has zero Gauss sum at modulus `p^r`. This follows directly by grouping the additive Gauss sum into cosets of its smaller conductor; the remaining nontrivial additive geometric progression sums to zero. The principal character also has zero Gauss sum because the relevant Ramanujan sum is `mu(p^r)=0`.

Thus only primitive characters of conductor `p^r` survive. Their normalized Gauss-square masses sum to one, and each has

\[
w_\chi=p^{(r-a)_+}.
\]

Hence

\[
\boxed{
\mathfrak M_p=p^{(r-a)_+}
\qquad(r\ge2).
}
\tag{5.4}
\]

If `r=1`, the principal character contributes `|tau|^2=1`, while the `p-2` nonprincipal characters are primitive and have `|tau|^2=p`. Therefore

\[
\mathfrak M_p=
\begin{cases}
\displaystyle
\frac{1+p^2(p-2)}{(p-1)^2}
=p-\frac1{p-1},&a=0,\\[2mm]
1,&a\ge1.
\end{cases}
\tag{5.5}
\]

This recovers G713's prime-cell computation and identifies it as the first member of a complete prime-power formula.

### 5.2 The 2-adic factor

The same conductor-coset argument works for `2^r` when `r>=2`: only primitive characters contribute and their normalized Gauss-square masses sum to one. Hence

\[
\mathfrak M_2=2^{(r-a)_+},\qquad r\ge2.
\tag{5.6}
\]

For modulus `2` there is only the principal character, so

\[
\mathfrak M_2=1.
\tag{5.7}
\]

Thus no high 2-adic residual power is being silently discarded.

### 5.3 Global formula

By CRT, absolute Gauss weights and widths factor over prime powers. Put

\[
w_0:=\frac{v}{(S,v)}.
\]

Then

\[
\boxed{
\mathfrak M(v,S)
=
w_0\,c_2(v,S)
\prod_{\substack{p\parallel v\\p\text{ odd},\ p\nmid S}}
\left(1-\frac1{p(p-1)}\right),
}
\tag{5.8}
\]

where `c_2=1/2` only in the exceptional case `2||v` and `2 not| S`, and `c_2=1` otherwise.

Because

\[
\sum_p\frac1{p(p-1)}<\infty,
\]

the Euler product in (5.8) is bounded away from zero. Therefore

\[
\boxed{
\mathfrak M(v,S)\asymp \frac{v}{(S,v)}.
}
\tag{5.9}
\]

This is the exact power-scale meaning of the `sqrt(w_chi)` repair.

**Classification:** new `proved_lemma` in G717.

---

## 6. Which p-adic cells neutralize width?

Use the original Route344 local notation on a live residual prime:

\[
e=v_p(q),
\qquad
M=v_p(S)=v_p(s)+v_p(c),
\qquad
r=e-M>0.
\]

For `r>=2`, Gauss support forces the primitive conductor exponent `t=r`, so

\[
v_p(w_\chi)=\max(r-M,0)=\max(e-2M,0).
\tag{6.1}
\]

For `r=1`, the same conclusion holds at power scale, with the principal-character exception included explicitly in §5.

Thus the live cells split into three local regimes.

### Zero overlap: `M=0`

The residual prime does not divide `S`. This is locally the ABL-coprime geometry. If this happens at every residual prime, `(S,v)=1` and Route319/G665 already supplies the source-certified special coprime normalization. Re-opening such a cell through the general-cusp character packet and then paying (5.9) would be an artificial loss.

### Shallow overlap: `0<M<e/2`

Then

\[
\boxed{v_p(w_\chi)=e-2M>0}
\]

on the primitive Gauss support. The source `sqrt(w_chi)` factor creates a genuine positive-power normalization debt **before** cusp-label multiplicity is considered.

This is the sharp local width-danger region.

### Deep overlap: `M>=e/2` but `M<e`

Then

\[
\boxed{w_\chi=1}
\]

for every character with nonzero Gauss weight at power scale. So the width factor itself is exactly neutral.

This repairs the loose phrase “deep overlap can have polynomial `sqrt(w)`”: polynomial width occurs in zero/shallow overlap; once `M>=e/2`, the character-wise dilation is width one.

However, §7 shows that deep overlap is **not yet fully normalization-safe**, because the missing power can reappear as cusp-family multiplicity.

---

## 7. Character plus cusp labels: the power returns

The exact G684 packet contains

\[
\sum_{u\bmod g_\chi}^{*},
\qquad
g_\chi=(S,d_\chi).
\]

If a positive argument separates both `chi` and `u`, Cauchy introduces the coefficient-square mass

\[
\mathfrak J(v,S)
:=
\sum_{\chi\bmod v}
|A_v(\chi;\alpha)|^2
w_\chi\,\varphi(g_\chi),
\tag{7.1}
\]

with the convention `phi(1)=1`.

For a prime power `p^r || v`, `r>=2`, only primitive conductor `p^r` survives. Hence

\[
\mathfrak J_p=
\begin{cases}
p^r,&v_p(S)=0,\\
\varphi(p^r),&v_p(S)>0.
\end{cases}
\tag{7.2}
\]

Indeed, for positive overlap,

\[
w_\chi\varphi(g_\chi)
=p^{r-\min(a,r)}\varphi(p^{\min(a,r)})
=\varphi(p^r).
\]

For odd `r=1`, the principal-character correction gives

\[
\mathfrak J_p=
\begin{cases}
\displaystyle p-\frac1{p-1},&a=0,\\[2mm]
\displaystyle
\frac{1+p(p-2)(p-1)}{(p-1)^2},&a>0,
\end{cases}
\tag{7.3}
\]

and modulus `2` contributes `1` at `r=1`. The `2^r`, `r>=2`, formula is again (7.2).

By multiplicativity and the standard lower bound `phi(v)=v^{1-o(1)}`,

\[
\boxed{
\mathfrak J(v,S)=v^{1+o(1)}.
}
\tag{7.4}
\]

This has an important interpretation.

- In shallow overlap, the debt is visible already in `w_chi>1`.
- In deep overlap, `w_chi=1`, but then `g_chi=d_chi` on the dominant primitive support and the same power reappears as the number of moving cusp labels.
- In a fully ABL-coprime cell, `g_chi=1` but `w_chi` can be large; the existing special ABL normalization avoids paying this artificial general-cusp family mass.

Therefore **overlap depth does not by itself make the full repaired spectral family power-neutral**. A successful overlap theorem must exploit the exact one-count partition of ordinary Kloosterman terms across `(chi,u)` rather than apply a blind positive family count.

**Classification:** new `proved_lemma` / normalization guardrail.

---

## 8. Drappeau large sieve gives a partial, not complete, compensation

There is nevertheless a real source-level cancellation mechanism.

For one character of conductor `d=d_chi`, at level

\[
L_\chi=S d,
\]

Drappeau's cusp factor is, from (1.1),

\[
\mu(\mathfrak a)=\frac1{S w_\chi}.
\]

The Fourier index is `n=w_chi k`. If the base physical `k` lies on a dyadic scale `K`, then the source sequence length is

\[
N\asymp w_\chi K.
\]

Consequently the `N`-dependent large-sieve coefficient is

\[
\boxed{
 d^{1/2}\mu(\mathfrak a)N
 =\frac{K\sqrt d}{S},
}
\tag{8.1}
\]

and the explicit width cancels from this part of the printed theorem.

This shows that `sqrt(w_chi)` should **not** simply be multiplied into every old exponent ledger by hand: the source normalization contains compensating factors.

But (8.1) is not a complete cancellation theorem. The exact spectral packet still has the outside coefficient `sqrt(w_chi)` and the moving cusp sum; if characters/cusps are separated positively, their coefficient norm is governed by (7.4). Drappeau's proposition is for a fixed source cusp and does not itself supply the missing joint `(chi,u)` one-count large sieve.

Thus (8.1) is a genuine partial compensation channel, while the global overlap normalization remains open.

---

## 9. Repaired physical energy ledger: what is actually certified

Return to the exact physical Route305/G649 object

\[
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b).
\tag{9.1}
\]

Its physical energy is

\[
\mathcal E_{\rm phys}=
\sum_{d,k}|\mathcal C_{d,k}|^2.
\tag{9.2}
\]

The hostile-certified coefficient-blind bound is

\[
\boxed{\mathcal E_{\rm phys}\ll P^{6+o(1)}}.
\tag{9.3}
\]

The sufficient target is

\[
\boxed{P^{11/2-2\delta+o(1)}},
\tag{9.4}
\]

and the same-`b` diagonal is

\[
\boxed{P^{5+o(1)}}.
\tag{9.5}
\]

These statements concern the **physical geometric sum before the repaired spectral reparametrization**. Route344 does not change (9.1) or (9.2), so it does not invalidate the physical `P^6` bound.

What Route344 correctly withdrew is the stronger statement

> “after opening every repaired character, primitive conductor, generalized cusp and width, a coefficient-blind positive spectral norm still has raw size `P^6`.”

That statement is not certified.

The exact physical deficit remains

\[
\boxed{
P^{1/2+2\delta}
}
\tag{9.6}
\]

from (9.3) to (9.4). A correct spectral theorem should recover this physical gain without first paying an artificial character/cusp family loss.

### A crude normalization-only envelope

If one nevertheless applies Cauchy separately over both repaired character/cusp packets, (7.4) gives a possible factor

\[
\mathfrak J(v_+,S_+)\mathfrak J(v_-,S_-)
=(v_+v_-)^{1+o(1)}.
\]

Since both residual moduli divide the common DFI modulus `q`,

\[
v_+v_-\le q^2,
\qquad q\ll P^{1/2+o(1)},
\]

so this crude family separation can lose as much as

\[
\boxed{P^{1+o(1)}}.
\tag{9.7}
\]

If one informally bolted (9.7) onto the old `P^6` coordinate, the envelope could look as bad as `P^7`. **G717 does not certify `P^7` as the actual repaired energy.** It is only a guardrail showing why a theorem that first separates all repaired local families can demand an extra full power that is absent from the physical problem.

---

## 10. Power-neutral cells versus unresolved cells

The strongest safe classification found is the following.

### Fully power-neutral / already certified

1. **Dead residual cells `v=1`.** There is no Gauss-character or generalized-cusp residual packet.
2. **Globally ABL-coprime residual cells `(S,v)=1`.** Route319/G665 already source-certifies these by the special coprime ABL normalization. One should not reopen them through the more expensive general-cusp packet and then pay its artificial family mass.
3. **Subpower residual conductor `v=P^{o(1)}`.** Even a crude repaired family separation costs only `P^{o(1)}` and cannot change a fixed exponent margin.

### Width-neutral but not fully certified

If every live residual prime satisfies

\[
M\ge e/2,
\]
then `w_chi=1` on Gauss support, so the explicit `sqrt(w_chi)` repair is power-neutral. But the cusp packet can have

\[
g_\chi=d_\chi
\]
with polynomially many labels. The full spectral positive norm is therefore not certified as power-neutral unless that cusp packet is handled jointly.

### Definitely unresolved normalization cells

Every genuine positive-power overlap cell with

\[
(S,v)>1,
\qquad v=P^{\Omega(1)},
\]
requires a joint character--cusp compensation theorem before the old spectral `P^6` ledger is reused.

The sharpest local danger is the shallow range

\[
0<M<e/2,
\]
where a positive width loss is visible even before cusp multiplicity. Deep overlap removes that width loss but not the whole `(chi,u)` family issue.

This is more precise than classifying all overlap cells by `sqrt(w)` alone.

---

## 11. Consequence for Route366 / the next theorem

Route366 should be maintained with the following repairs.

1. Replace the unqualified phrase “Schur/Khatri--Rao Gram” by
   
   \[
   \boxed{\text{Cartesian pair-family Kronecker Gram, equivalently lifted Schur Gram}.}
   \]

2. Keep the `p^2` rank-`4` versus rank-`2` obstruction exactly as stated in substance.
3. Keep the natural tensor-lift `10>2` failure exactly.
4. Replace the isolated prime-cell `sqrt(w)` warning by the general theorem
   
   \[
   \mathfrak M(v,S)\asymp v/(S,v).
   \]
5. Add the stronger warning that positive separation of both character and cusp labels costs
   
   \[
   \mathfrak J(v,S)=v^{1+o(1)}.
   \]
6. Distinguish the certified physical energy `P^6` from an uncertified repaired **spectral majorant** of the same size.

The most useful successor is therefore not “find one larger standard RS family.” The rank obstruction blocks that simple route. Nor should one first split the repaired local packets into independent positive norms. The needed theorem is a **joint pair-family spectral estimate that keeps**

- common physical `q,r,d,k`;
- both balanced arrays;
- coherent Gauss weights;
- character-wise primitive levels;
- all generalized-cusp labels;
- the common base `k` before the two dilations;
- Maaß, holomorphic and Eisenstein spectra;
- the original one-count structure.

At the physical level it still has to produce the old gain

\[
\boxed{P^{1/2+2\delta}}.
\]

No audited current theorem supplies this repaired product-Gram/cusp-family covariance.

---

## 12. Edge-case and sign audit

- The hard Route305/319 packet already has material nonzero/far `k`; G717 does not discard a new `k=0` main term.
- The same-`b` physical diagonal remains `P^(5+o(1))`, subcritical for fixed `delta<1/4`.
- Principal characters at residual exponent `r=1` are included explicitly in (5.5), (5.7) and (7.3).
- Imprimitive characters for prime-power residual exponent `r>=2` are not charged falsely: their modulus-level Gauss sums vanish.
- High 2-adic residual powers are included in §5.2 and §7.
- No target averaging is introduced.
- No physical Möbius/kappa/root-number sign is reused after the inherited positive energy step.
- The cusp-label factor in §7 is a **positive-separation guardrail**, not an assertion that the exact physical one-count packet intrinsically has that multiplicity.

---

## 13. Diagnostic

`outputs/G717/checker.py` verifies with exact integer/rational arithmetic:

- `K=[[2,-1],[-1,5]]`, `det(K)=9`, pair rank `4`;
- product/tensor prime-square comparison `10>2`;
- G713's prime weighted mass formula;
- all prime-power width-mass formulas used above, including the 2-adic cases;
- the shallow/deep overlap valuation partition for `1<=e<=12`;
- joint character/cusp coefficient masses at prime powers.

Latest diagnostic output:

```text
G717 CHECKER PASS
K= [[2, -1], [-1, 5]] det= 9 pair-rank= 4
tensor comparison product/tensor= 10 2
prime weighted masses: {3: '5/2', 5: '19/4', 7: '41/6', 11: '109/10'}
cell counts: {'abl_zero_overlap': 12, 'width_one_overlap': 36, 'shallow_gap': 30}
```

The checker is diagnostic only; the proofs are the algebra/local conductor arguments above.

---

## 14. Provenance

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
45bca6d602058b429a333910963f0913fc62dfbbf1e05c3620c201a45e73043a  tasks/G717.md
721b65e86d28c971678a49fa76334901e983c80bb377e1e4eab6ebc745e36098  outputs/G713/RESULT.md
de60b9f415c5b500d6523fcc2d2c3e61edd58fd0c2392e1ad8feab0d00a47a8b  synthesis/PARENT_ROUTE_366_repaired_candidate_I30_Schur_product_Gram.md
1d292d84efe357ddaa6f7c65afa79b6887c26b9e17f2e7256ff02b160436629f  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
21fcd83f9a03b0f0bced2ee8bb893504014feb43a276eda10521c2ac6e997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
bc970df2f38144a7632f39a87acdca837dcfc96c39d0e6a447759ff8fc276166  outputs/G697/RESULT.md
98a4649086e2b9c0e39d7d5fd6066ab798738d0a9af753445308a73108c4424f  outputs/G702/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34  outputs/G665/RESULT.md
4998504f027df388cb17e132caeaee0b86d6f5b534306edd7b2f23fa1f35baeb  outputs/G713/sources/V4_PascadiThorner_LargeSieve.tex
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

No withdrawn/corrected theorem is used positively. No Lean/lake. No push.

## Bottom line

G713's main structural obstruction is real: the repaired two-moving PSD step naturally produces a rank-richer **pair-family product Gram**, and a single standard Rankin--Selberg family cannot absorb it at `p^2`; the obvious tensor lift also fails coefficientwise.

G717 sharpens where the source-normalization debt lives. The `sqrt(w_chi)` character mass is essentially the uniform width `v/(S,v)`, while a blind positive separation of the entire character--cusp packet costs essentially the full residual conductor `v`. The physical `P^6` energy has not disappeared, but a repaired spectral proof must recover the local one-count coherence rather than inherit `P^6` after an untracked family separation.

\[
\boxed{\textbf{Route366: PASS WITH TYPING/NORMALIZATION REPAIR; I30 OPEN.}}
\]

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
