# G167 RESULT — current 2026 Kloosterman technology does **not** extend Route089 into the strict high-high sector

Date: 2026-08-29  
Durable child: `goldbach-g167-260829`  
Logical session: `s_eb970bfd1c54e5c1985b520b`

## Executive verdict

**BLOCKED AT THE THEOREM INTERFACE / NO GOLDBACH CLOSURE.**

I independently audited the certified Route088 root bridge and then tried to push the residual Route089 high-high sector through the strongest current 2026 bilinear-Kloosterman inputs I could legally attach: Pascadi's published 2026 non-abelian amplification theorem, the newer Blomer–Pascadi all-moduli theorem, Wright's 2026 fixed-factor Kloosterman-fraction theorem, and the corrected current status of Dong–Robles–Zeindler arXiv:2601.00292.

The central hostile conclusion is:

> The Route088 reciprocal phase is already in the right form for Bettin–Chandee, which is why Route088 wins at the double root **without Cauchy**. To manufacture a Pascadi-style **bilinear Kloosterman-sum** object from the strict high-high remainder while retaining an arbitrary Möbius coefficient, the first standard legal move is a Cauchy/dispersion step in one Möbius variable. That step creates a family of product moduli `q=lcm(a1,a2)` of generic size `A^2`, plus an outer square root and about `A^2` modulus pairs. After all of those factors are restored, the available 2026 Kloosterman savings are far too small.

For `A=N^alpha`, `C=N^gamma`, with `alpha,gamma >= 1/2` in the power-scale high-high region, the **most favorable** use of Pascadi's factor-sensitive theorem (granting primitive multipliers, ideal factorization of every modulus, perfect smooth separation, and ignoring only `N^{o(1)}` losses) yields

\[
E_{\rm Pas}^{\rm best}(\alpha,\gamma)
=
\frac38+rac{13}{12}\min(\alpha,\gamma)
+rac13\max(\alpha,\gamma)
\qquad (1<\alpha+\gamma<3/2),
\]

and therefore

\[
\boxed{E_{\rm Pas}^{\rm best}\ge \frac{13}{12}>1.}
\]

For `alpha+gamma>=3/2` the theorem no longer even supplies the optimized power factor used above, and the restored exponent is larger still. Thus the genuinely covered strict high-high phase for the required target `o(N/log N)` is

\[
\boxed{\varnothing.}
\]

At the double root the bookkeeping can be stated especially transparently. The Cauchy/completion transform produces `q\asymp N` and formal Kloosterman index lengths `\asymp \sqrt q`; nevertheless one of those index sequences is extremely sparse because the original Route088 frequency has length `H\asymp1`. If a fixed-modulus theorem saved `q^{-\delta}` at this point, the **whole Route089 box** would have theorem-produced exponent

\[
\boxed{\frac98-\frac{\delta}{2}}.
\]

To beat `N`, one would need `delta>1/4`. Pascadi's best balanced-semiprime saving is `delta=1/12`, giving `13/12`; Blomer–Pascadi's all-moduli critical saving is `delta=1/32`, giving `71/64`. Both are much too small. This does **not** say the actual Goldbach block is that large; it says these fixed-modulus theorems attach only after a normalization loss that makes their stated bounds non-useful, so the usable estimate reverts to the pre-existing/trivial one.

Wright does not fix the obstruction: under the exact Route088 gcd normalization his fixed denominator factor is naturally `R=1`, and Wright explicitly says the `R=1` case is Bettin–Chandee (7.2). A nontrivial fixed `R` is available only on specially restricted denominator families and cannot cover prime/near-prime `a_0` states. The corrected Dong–Robles–Zeindler preprint explicitly retracts its originally advertised improved fraction bound after a missing `L^2` factor; that obsolete improvement is not used here.

Route088 itself remains a real positive result: G165/G166 independently certified the smooth fixed-share root/interior off-zero estimate, including the center `N^{39/40+epsilon}`. G167 only says that the newer bilinear-Kloosterman machinery does **not** continue that bridge into the strict high-high parity region through the natural Cauchy/completion interface.

All Poisson zero modes, all Cauchy `K=0` diagonals, and the exact `d=1` centered atom are retained for Route085/global recombination.

---

## 1. Exact inherited high-high object

The certified symmetric coordinate is

\[
T_N=
\sum_{ab+cd=N}
\mu(a)\mu(c)\log b\,G_N(d),
\qquad
G_N(1)=\mathfrak S(N),\qquad G_N(d)=\log d\ (d>1).
\]

For `d>1`, this is the ordinary von-Mangoldt Goldbach convolution after exact convolution expansion. Route089 removes, in the theorem-facing sense, the low-Möbius-divisor regions by BV and the double-root fixed-share collar by the certified Route088 Bettin–Chandee lemma. What survives has

\[
a,c>\sqrt N/\log^K N
\]

with shorter complementary factors `b,d`, while the exact `d=1` term

\[
\mathfrak S(N)C_\mu(N)
\]

remains outside all local deletions and stays globally coupled as required by Route085/G151.

On a smooth fixed-share `d>1` box write

\[
a\asymp A,\quad c\asymp C,
\quad AB\asymp N,\quad CD\asymp N.
\]

The nonzero Route088 Poisson modes, after exact gcd extraction, are the starting point for G167.

---

## 2. Exact Route088 gcd/Poisson normalization

Let

\[
g=(a,c),\qquad a=ga_0,\qquad c=gc_0,
\qquad N=gN_0.
\]

On nonzero Möbius support, `a,c` are squarefree; hence `g,a0,c0` are pairwise coprime and

\[
\mu(a)\mu(c)=\mu(a_0)\mu(c_0).
\]

The equation becomes

\[
a_0b+c_0d=N_0,
\qquad
d\equiv N_0\overline{c_0}\pmod{a_0}.
\]

Poisson summation in the smooth `d` variable gives the exact reciprocal phase

\[
e\!\left(N_0h\frac{\overline{c_0}}{a_0}\right),
\]

with natural nonzero frequency length

\[
H_g\asymp \frac{a_0}{D}
\asymp \frac{AC}{gN},
\]

and prefactor

\[
\frac{D}{a_0}\asymp\frac{gD}{A}.
\]

G165/G166 already certified that, in a smooth fixed-share interior box, the remaining dependence of the Fourier amplitude on `(a0,c0,h)` can be separated at fixed/polylogarithmic cost; the `h=0` mode is an exact local lattice main and is retained.

For the obstruction it is enough to consider the unavoidable generic `g=1` component. If a theorem cannot close this favorable component, summing `g|N` cannot repair the missing power. Hence for the exponent audit below I write

\[
H:=\frac{AC}{N},\qquad D\asymp \frac NC,
\]

and suppress only `N^{o(1)}`/polylogarithmic factors.

The off-zero box then has the schematic, theorem-faithful form

\[
\mathcal E(A,C)
\asymp
\frac DA
\sum_{c\asymp C}\mu(c)
\sum_{a\asymp A}\sum_{0<|h|\lesssim H}
\mu(a)\nu_h(a,c)
 e\!\left(Nh\frac{\bar c}{a}\right),
\tag{2.1}
\]

where the separated coefficient families have the expected `L^2` norms and no positive power loss.

---

## 3. Why Pascadi does not attach directly to (2.1)

Pascadi/Blomer–Pascadi bound bilinear forms in **complete Kloosterman sums**

\[
\sum_m\sum_n \alpha_m\beta_n S(um,n;q)
\]

for a fixed modulus `q` and a unit multiplier `u mod q`.

Equation (2.1), by contrast, is a Kloosterman **fraction** in the variable `c`, with an arbitrary Möbius coefficient `mu(c)`. Completing the short `c` interval modulo `a` before removing that coefficient would require control of the additive Fourier transform of a Möbius-weighted interval. No cited 2026 Kloosterman theorem supplies such control; assuming it would import precisely the missing Möbius cancellation.

The strongest standard legal bridge I found is therefore the usual dispersion move: Cauchy in one Möbius variable, expand the square, and only then complete the now-unweighted residue variable. The symmetric orientation is also audited below.

This is the decisive distinction from Route088: Bettin–Chandee acts **before** this Cauchy step, while Pascadi-style Kloosterman sums appear only **after** it.

---

## 4. Cauchy and the exact product modulus

Apply Cauchy in `c` to (2.1):

\[
|\mathcal E(A,C)|^2
\le
\left(\frac DA\right)^2 C\,\mathcal Q,
\]

where

\[
\mathcal Q
=
\sum_{c\asymp C}
\left|
\sum_{a\asymp A}\sum_{h\asymp H}
\alpha_{a,h}
 e\!\left(Nh\frac{\bar c}{a}\right)
\right|^2.
\tag{4.1}
\]

After expansion, a pair `(a1,a2)` contributes phase

\[
e\!\left(
N\left(h_1\frac{\bar c}{a_1}-h_2\frac{\bar c}{a_2}\right)
\right).
\]

Put

\[
r=(a_1,a_2),\qquad
q=\operatorname{lcm}(a_1,a_2)=\frac{a_1a_2}{r}.
\]

Because the `a_i` are squarefree, `q` is squarefree. On `(c,q)=1`, the two inverses combine exactly as

\[
e\!\left(
N K\frac{\bar c}{q}
\right),
\qquad
K=h_1\frac{a_2}{r}-h_2\frac{a_1}{r}.
\tag{4.2}
\]

For the generic coprime pairs `r=1`, which form the natural large family,

\[
\boxed{q=a_1a_2\asymp A^2},
\qquad
\boxed{K=h_1a_2-h_2a_1}.
\tag{4.3}
\]

The multiplier in Pascadi is `N mod q` (more generally `N/g mod q` before specializing `g=1`). Pascadi's theorem requires this multiplier to be a unit. That is **not automatic**. To make the hostile test maximally favorable to the proposed method, Sections 5–7 grant `(N,q)=1`; nonprimitive states are therefore an additional obligation, not a hidden source of saving.

---

## 5. Completion and the real two-index geometry

For a smooth `c` weight, completion modulo the generic `q=a_1a_2` gives

\[
\sum_c W(c/C)e\!\left(NK\frac{\bar c}{q}\right)
=
\frac Cq
\sum_{k\in\mathbb Z}
\widehat W(kC/q)
S(k,NK;q).
\tag{5.1}
\]

Thus the first Kloosterman index has dual length

\[
\boxed{R\asymp q/C\asymp A^2/C.}
\tag{5.2}
\]

The determinant index `K` lies in an interval of span

\[
\boxed{L\asymp AH\asymp A^2C/N.}
\tag{5.3}
\]

Since the high-high side has `C>sqrt(N)` on a fixed power scale,

\[
\frac LR=\frac{C^2}{N}>1,
\]

so in Pascadi's notation the longer index is `M=L` and the shorter is `N_{\rm Pas}=R`.

There is a crucial sparsity that a length-only slogan misses. The pair `(h1,h2)` has only `O(H^2)` choices. For generic coprime `(a1,a2)` and `H<A`, the map

\[
(h_1,h_2)\mapsto K=h_1a_2-h_2a_1
\]

is injective up to bounded multiplicity away from `K=0`. Consequently the `K`-coefficient sequence has

\[
\|\beta_K\|_2\ll H\,N^{o(1)},
\tag{5.4}
\]

not `L^{1/2}`. The completion-index coefficient has

\[
\|\alpha_k\|_2\ll R^{1/2}N^{o(1)}.
\tag{5.5}
\]

At the exact double root `A=C=N^{1/2}`,

\[
q\asymp N,\qquad R\asymp L\asymp N^{1/2}=\sqrt q,\qquad H\asymp1.
\]

So the **interval endpoints** look perfectly critical for Pascadi, but the determinant-index sequence contains only `O(1)` genuinely populated coefficients per modulus pair. The root geometry is therefore not a free dense `sqrt(q) x sqrt(q)` bilinear form.

---

## 6. The complete `K=0` diagonal is retained

Cauchy introduces diagonal/degenerate configurations and they must not be discarded.

The literal diagonal `a1=a2, h1=h2` contributes

\[
\mathcal Q_{\rm diag}\ll AHC\,N^{o(1)}.
\]

Restoring the outer Cauchy factor gives

\[
\mathcal E_{\rm diag}
\ll
\frac DA\sqrt C\,(AHC)^{1/2}N^{o(1)}
=
\boxed{(NC)^{1/2}N^{o(1)}}.
\tag{6.1}
\]

There are also `K=0` configurations with `a1 != a2`. Writing `r=(a1,a2)`, `a1=ru`, `a2=rv`, `(u,v)=1`, the equation `h1v=h2u` forces `h1=ut`, `h2=vt`. Since `h_i<=H<A`, this requires `r\gtrsim A/H`. A crude dyadic count gives only

\[
\sum_{r\gtrsim A/H}
\left(\frac Ar\right)^2\frac{Hr}{A}
\ll AH\log A,
\]

so all `K=0` configurations obey the same bound (6.1) up to `N^{o(1)}`.

For `C=N^gamma` with fixed `gamma<1`, (6.1) has exponent `(1+gamma)/2<1` and is harmless. As `gamma->1`, it degenerates to the main scale. This is exactly the small-`d` / endpoint warning already visible in G162 (e.g. the surviving odd `d=3` strip). The diagonal is therefore **bounded where it is genuinely interior and retained elsewhere**; it is never declared zero.

---

## 7. Pascadi 2026: even the ideal factorization gives an empty high-high phase

The exact published factor-sensitive theorem (Pascadi, Theorem 7.1 in the GAFA paper) has, for `1<=N_{\rm Pas}<=M<=q`, the form

\[
\sum_{m,n}\alpha_m\beta_n S(um,n;q)
\ll
\|\alpha\|_2\|\beta\|_2 q^{1+o(1)}
\left(
\frac{dM^3N_{\rm Pas}}{q^3}
+rac{fM^2}{q^2}
+rac f{d^2}
\right)^{1/6},
\tag{7.1}
\]

for a permitted factorization `q=dd'e`, with `d'|d`, `(d,e)=1`, and `f` the maximal integer with `f^2|qd`.

For our generic squarefree modulus `q=a1a2`, choose the favorable specialization `d' = 1`, `d|q`. Then `f=d`. Substituting

\[
M=L=\frac{A^2C}{N},\qquad
N_{\rm Pas}=R=\frac{A^2}{C},\qquad
q=A^2
\]

gives

\[
G(d):=
\frac{dL^3R}{q^3}+rac{dL^2}{q^2}+rac1d.
\tag{7.2}
\]

Now

\[
\frac{L^3R/q^3}{L^2/q^2}
=
\frac{LR}{q}
=
\frac{A^2}{N}>1
\]

through the strict power high-high region, so the first positive term dominates the second. Writing

\[
A=N^\alpha,\qquad C=N^\gamma,\qquad s=\alpha+\gamma,
\]

we therefore have, even if `d` were allowed to be an arbitrary positive real rather than an actual divisor of `q`,

\[
G(d)\ge dN^{2s-3}+d^{-1}.
\tag{7.3}
\]

For `1<s<3/2`, the continuous optimum is

\[
d\asymp N^{3/2-s},
\qquad
G_{\min}\asymp N^{s-3/2}.
\tag{7.4}
\]

This is deliberately **more favorable** than the actual arithmetic divisor problem. In particular, smooth/factor-rich moduli are already granted their ideal divisor.

For one generic modulus pair, (5.1), (5.4), (5.5), and (7.1) give

\[
\mathcal Q_{a_1,a_2}
\ll
\frac Cq R^{1/2}H q^{1+o(1)}G_{\min}^{1/6}.
\tag{7.5}
\]

There are `A^2N^{o(1)}` generic ordered pairs. The available theorem is fixed-modulus; grouping equal `q` only changes multiplicities by divisor-type factors, so no theorem permits cancellation across this product-modulus family. After the pair sum and the outer Cauchy square root,

\[
|\mathcal E(A,C)|
\ll
N^{1/2}A C^{1/4}
G_{\min}^{1/12}N^{o(1)}.
\tag{7.6}
\]

Hence, for this orientation,

\[
E_{\rm Pas,c}(\alpha,\gamma)
=
\frac38+rac{13}{12}\alpha+rac13\gamma,
\qquad 1<s<3/2.
\tag{7.7}
\]

Cauchy in the other Möbius variable gives the symmetric exponent

\[
E_{\rm Pas,a}(\alpha,\gamma)
=
\frac38+rac{13}{12}\gamma+rac13\alpha.
\tag{7.8}
\]

Thus the best orientation is

\[
\boxed{
E_{\rm Pas}^{\rm best}
=
\frac38+rac{13}{12}\min(\alpha,\gamma)
+rac13\max(\alpha,\gamma).
}
\tag{7.9}
\]

For `alpha,gamma>=1/2`, every coefficient on the right is positive, so the minimum occurs at the double root:

\[
\boxed{
E_{\rm Pas}^{\rm best}\ge
\frac38+\frac{13}{24}+\frac16
=rac{13}{12}>1.
}
\tag{7.10}
\]

If `s>=3/2`, the optimum (7.4) would demand `d<1`; the positive factor in (7.2) is then `\gg1`, so the best restored base exponent is already

\[
\min\left(rac12+\alpha+\frac\gamma4,
          \frac12+\gamma+\frac\alpha4\right)>1.
\tag{7.11}
\]

Therefore the phase diagram supplied by Pascadi's theorem for the Route089 strict high-high target is

\[
\boxed{\text{no power-scale high-high point is certified at }o(N/\log N).}
\]

### Root calibration

At `alpha=gamma=1/2`, the generic modulus can be the favorable balanced semiprime `q=p_1p_2` with `p_i\asymp\sqrt q`; this is precisely the anatomy where Pascadi advertises the strong `q^{-1/12}` critical saving. Yet the restored Route089 exponent is

\[
\frac98-\frac1{24}=\boxed{\frac{13}{12}}.
\]

Equivalently, a hypothetical fixed-modulus saving `q^{-delta}` would yield

\[
E_{\rm whole}=\frac98-\frac\delta2,
\]

so a fixed-modulus theorem would need

\[
\boxed{\delta>\frac14}
\]

merely to cross exponent `1` through this interface. The available `1/12` is not close enough.

This also explains why Route088 is stronger at the root: it applies Bettin–Chandee directly to the pre-Cauchy fraction and avoids the `9/8` post-Cauchy baseline entirely.

---

## 8. Modulus anatomy audit

The natural modulus after Cauchy is not arbitrary; it is

\[
q=\operatorname{lcm}(a_1,a_2),
\]

and is squarefree on Möbius support.

### 8.1 Prime modulus

For a generic off-diagonal pair with both `a_i\asymp A>1`, `q` is not prime. A prime `q` can occur only in highly overlapping/diagonal-style configurations (for example both `a_i` supported on the same prime), where `q` is closer to size `A` than `A^2` and belongs in the separate large-gcd/diagonal ledger. Prime-modulus theorems therefore do not describe the generic family created by dispersion.

### 8.2 Balanced semiprime

If `a1,a2` are distinct primes of size `A`, then

\[
q=a_1a_2\asymp A^2
\]

is exactly a balanced semiprime. This is the most favorable headline case of Pascadi's non-abelian theorem. The root calculation (7.10) already grants its `q^{-1/12}` saving and still fails after Cauchy/family restoration.

### 8.3 Smooth/factor-rich squarefree modulus

Such moduli give the most flexibility in choosing Pascadi's factor `d`. Equation (7.4) grants an **ideal continuous factor** `d\asymp N^{3/2-s}`, even when no actual divisor lies there. The resulting exponent is still `>=13/12`. Hence extra smoothness cannot rescue this interface.

### 8.4 Generic composite / near-prime issues

Pascadi's single-author theorem has factorization-sensitive strengths and a near-prime weakness in its headline formulation. The newer Blomer–Pascadi theorem supplies a uniform all-moduli bound, so I do not hide near-prime states behind a favorable factorization assumption. Section 9 shows that even this newer all-moduli theorem is too weak after the same normalization.

Separately, before Cauchy the Route088 denominator is the Möbius variable `a0`, which can itself be prime or near-prime. This becomes decisive for Wright's fixed-factor theorem in Section 10: no nontrivial common fixed denominator factor is available uniformly on those states.

### 8.5 Nonprimitive multiplier

Pascadi requires the multiplier `u` to lie in `(Z/qZ)^x`. Here `u=N/g`. The condition `(N/g,q)=1` is not automatic. The exponent failure above grants primitivity, so nonprimitive moduli cannot improve the conclusion; they must be decomposed/reduced and retained in any future proof rather than silently removed.

---

## 9. Blomer–Pascadi 2026: newer all-moduli bounds still attach too late

The newer preprint Blomer–Pascadi, arXiv:2607.24311, proves for all moduli that at the critical balanced length `sqrt(q)` one saves

\[
q^{-1/32}
\]

over the relevant trivial bound. Under the same root Cauchy/completion normalization this would give

\[
\boxed{
E_{\rm BP,root}=\frac98-\frac1{64}=\frac{71}{64}>1.
}
\tag{9.1}
\]

Thus the newer headline theorem is also unusable for extending Route089 through this post-Cauchy interface.

The full asymmetric theorem does not open a hidden high-high wedge. In the orientation above, with

\[
q=A^2,\qquad M=L=A^2C/N,\qquad N_{\rm BP}=R=A^2/C,
\]

its explicit positive saving factor contains the summand

\[
\frac{M^{1/15}}{q^{1/15}}
=
\left(\frac CN\right)^{1/15}.
\tag{9.2}
\]

After the outer Cauchy square root, this single unavoidable term already makes the numerical right-hand side of that theorem at least the exponent

\[
E_{\rm BP,c}^{\rm forced}
=
\frac12+\alpha+\frac\gamma4+rac{\gamma-1}{30}.
\tag{9.3}
\]

The symmetric orientation is obtained by interchanging `alpha,gamma`. Over `alpha,gamma>=1/2`, its minimum is again at the root:

\[
\boxed{
E_{\rm BP}^{\rm forced}\ge \frac{133}{120}>1.
}
\tag{9.4}
\]

This is a lower bound on the **stated theorem's substituted right-hand side**, not on the underlying arithmetic sum; it proves only that this theorem statement cannot certify the Goldbach-scale target through the present normalization.

The Blomer–Pascadi paper also proves an exceptional-spectrum large sieve. That is a spectral large sieve at a fixed level `q`; it is not a theorem averaging the varying product moduli `q=lcm(a1,a2)` in (4.1). It therefore does not remove the `A^2` pair-family aggregation used above.

---

## 10. Wright 2026 fixed-factor trilinear fractions

Wright studies

\[
\mathcal B(M,N,A;R)
=
\sum_{a,m,n}
\nu_a\alpha_m\beta_n
 e\!\left(\vartheta\frac{a\bar m}{nR}\right),
\qquad (m,nR)=1,
\]

and obtains an improvement when the denominator has a **fixed factor** `R`.

The exact Route088 reciprocal phase is

\[
e\!\left((N/g)h\frac{\overline{c_0}}{a_0}\right).
\]

The natural identification is therefore

\[
m=c_0,\qquad n=a_0,\qquad A_{\rm Wright}=H,\qquad
\vartheta=N/g,\qquad \boxed{R=1}.
\tag{10.1}
\]

One may not set `R=g`: after exact gcd extraction the inverse is modulo `a0`, not modulo `ga0`; indeed `(c,a)=g` would make the latter inverse illegal.

Wright's primary source explicitly states that for `R=1` his theorem is Bettin–Chandee (7.2). Therefore it supplies no new generic Route089 high-high region beyond the already-certified Route088 BC analysis.

A nontrivial `R` can be extracted only after restricting to a subfamily `a0=nR` carrying one common fixed divisor `R`. That may be useful for specially designed factorable packets, but it does not cover the full high-high sector: prime/near-prime `a0` has no nontrivial fixed factor shared across a dyadic family. Those states may not be hidden.

I also found an internal exponent inconsistency in the cached current Wright TeX: the displayed theorem's third term has `A^{-1/20}`, while the final displayed line of the proof has `A^{-3/10}`. This audit conservatively uses the theorem statement and does not claim any extra saving from the stronger-looking proof line. The issue is immaterial here because the exact generic Route088 mapping already has `R=1`.

---

## 11. Corrected Dong–Robles–Zeindler 2026 status

The January preprint arXiv:2601.00292 originally advertised an improved bilinear Kloosterman-fraction bound. Its **current author correction** says that equation (2.53) missed a factor `L^2`, turning `L^5` into `L^7`; the rest of the argument remains valid but **does not lead to the claimed improved bound**.

Therefore:

- I do not use the stale abstract's advertised balanced `1/12` fraction improvement;
- the corrected paper supplies no new theorem that enlarges Route088/BC into the strict high-high sector for G167;
- any future citation of the original advertised improvement in this project should be treated as obsolete unless the authors issue a new corrected theorem.

---

## 12. Phase diagram and what is actually left

### Certified before G167

- Low Möbius divisor: BV-type discrepancy control below the square-root cutoff, with local principal terms retained.
- Smooth fixed-share double-root/interior: Route088 + G165/G166 direct Poisson→Bettin–Chandee off-zero control, including center `N^{39/40+epsilon}` and open root segment `2/5<alpha,gamma<3/5` on `alpha+gamma=1`.

### G167 post-Cauchy Pascadi/2026 phase

For the strict power high-high quadrant

\[
\alpha\ge\frac12,\qquad \gamma\ge\frac12,
\]

the best favorable Pascadi exponent obeys

\[
E_{\rm Pas}^{\rm best}\ge13/12,
\]

and the newer Blomer–Pascadi all-moduli theorem also has no substituted right-hand side below exponent `1`. Hence

\[
\boxed{
\text{new high-high region certified by current 2026 Kloosterman-sum theorems through this interface} = \varnothing.
}
\]

The transition from the positive Route088 result to this negative G167 result is structural, not contradictory: Route088 is a direct trilinear-fraction estimate **before Cauchy**; Pascadi is a bilinear complete-Kloosterman estimate available only **after Cauchy/completion** in this coordinate.

### Diagonals/mains still present

- Route088 `h=0` local lattice mains remain in the exact partition ledger.
- The Cauchy `K=0` family is retained; it is `<<sqrt(NC)N^{o(1)}` only away from the short-`d` endpoint.
- The exact `d=1` centered atom `mathfrak S(N)C_mu(N)` remains globally coupled under Route085.
- Fixed/small odd `d`, including the G162 `d=3` affine Möbius-prime survivor, is not killed by this analysis.

---

## 13. What theorem would actually be needed next

The audit isolates the missing feature more sharply than “a stronger Kloosterman bound”. A useful next input must avoid paying the full fixed-modulus Cauchy/product-pair budget. Plausible theorem shapes are:

1. a **modulus-averaged** bilinear Kloosterman/dispersion theorem over the structured family
   \[
   q=\operatorname{lcm}(a_1,a_2),
   \]
   strong enough to exploit cancellation across the `A^2` product-modulus pairs rather than triangle-summing them;
2. a direct reciprocal-fraction theorem that retains a long Möbius coefficient and acts **before** the destructive Cauchy step, extending Bettin–Chandee/Wright into the power high-high geometry;
3. an affine/binary Möbius correlation input of Chowla type adapted to the fixed-even-target short-`b,d` residual, possibly coupled to the Route085 centered atom rather than bounding it separately.

A merely stronger fixed-modulus critical Kloosterman theorem with a small exponent improvement is not enough. At the double-root calibration, the post-Cauchy interface would require a saving beyond `q^{-1/4}` just to recover a power below `N`; the current `q^{-1/12}` and `q^{-1/32}` savings are structurally insufficient.

Goldbach remains open.

---

## 14. Primary/current source status used in this audit

1. **Alexandru Pascadi**, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geometric and Functional Analysis, published 2026-08-21; arXiv:2511.08445. Checked the current published theorem statements, including the factor-sensitive Theorem 7.1 and the balanced-semiprime `q^{-1/12}` example.
2. **Valentin Blomer and Alexandru Pascadi**, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026-07-27). Checked cached primary TeX, including the all-moduli balanced theorem with critical saving `q^{-1/32}`, the full asymmetric theorem, and the fixed-level exceptional-spectrum large sieve.
3. **Thomas Wright**, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (current 2026 version). Checked cached primary TeX, especially the fixed-factor theorem and its statement that `R=1` recovers Bettin–Chandee (7.2).
4. **Sandro Bettin and Vorrapan Chandee**, *Trilinear forms with Kloosterman fractions*, primary cached TeX. Independently checked Theorem `thm:boundTri`, perturbation Remark `ptrmk`, and determinant Corollary `c1`.
5. **Anji Dong, Nicolas Robles, Dirk Zeindler**, *Bilinear forms with Kloosterman fractions and applications*, arXiv:2601.00292. Checked the current correction notice: missing `L^2` in (2.53), `L^5` becomes `L^7`, and the advertised improved bound no longer follows.
