# G596 RESULT — H4 exceptional bad branch after primitive collapse

Date: 2026-08-31  
Durable child: `goldbach-g596-260831`  
Logical session: `s_8446da1797fb222e75f3becf`

## Verdict

**PARTIAL POSITIVE STRUCTURAL DELETION + EXACT ALIGNED EXCEPTIONAL-MAIN TARGET. Goldbach remains OPEN.**

After the physical H4 gcd collapse and the ratio-Mellin localization, the possible Guo/KMT exceptional real-character contribution can be sharpened substantially.

Let
\[
g=(Bu,C),\qquad Bu=ga,\qquad C=gc,\qquad M=c-an,
\qquad (a,c)=1.
\]
On the nonzero squarefree primitive projector support, the all-\(\tau\) factor collapse is
\[
\boxed{
 \mathcal P_{Bu}^{(\tau)}(C-Bun)
 =\mathbf 1_{\mu^2(g)=1}\mathbf 1_{(M,g)=1}
   \mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M),
}
\tag{596.1}
\]
where
\[
\mathcal P_1^{(\tau)}(M)
=\sum_{kE=M}\mu(E)\log k\,(k/E)^{i\tau}.
\]
G596 rechecked the termwise proof; no character theorem is used in (596.1).

Let \(\chi=\chi_0\) be the unique possible primitive real Guo/KMT exceptional character, conductor \(q_0\), with real simple zero \(\beta_0\). Its exact ratio-twisted projector transform is
\[
\boxed{
 \sum_{M\ge1}\frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
 =-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
}
\tag{596.2}
\]
Hence the exceptional denominator zero gives a pole at
\[
s_0=\beta_0-i\tau
\]
with exact residue
\[
\boxed{
 \mathfrak c_\chi(\tau)
 =-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
}
\tag{596.3}
\]
In particular
\[
\boxed{\mathfrak c_\chi(0)=-1.}
\tag{596.4}
\]
This is a genuine exceptional pole, not the ordinary ratio-Mellin principal density removed in Route250.

The new sharpening is that after (596.1) the exceptional mode has an exact **multiplicative-Fourier coefficient** on the primitive affine line. On the unit group modulo \(q_0\), put
\[
F_{a,c}(r)=\chi(c-ar)
\]
and
\[
\boxed{
 \kappa(a,c;q_0)
 =\frac1{\varphi(q_0)}
   \sum_{r\in(\mathbb Z/q_0\mathbb Z)^\times}
   \chi(r)\chi(c-ar).
}
\tag{596.5}
\]
This is exactly the coefficient of the same exceptional character \(\chi(r)\) when \(F_{a,c}\) is expanded in multiplicative characters. It is therefore the coefficient that couples the projector exceptional pole to the dangerous outer Möbius twist \(\mu(n)\chi(n)\).

Write the conductor of the primitive real character as
\[
q_0=2^\nu q_{\rm odd},\qquad \nu\in\{0,2,3\},
\]
with \(q_{\rm odd}\) odd squarefree, and put
\[
r_{\rm odd}=\frac{q_{\rm odd}}{(q_{\rm odd},c)}.
\]
For every odd prime \(p\mid q_0\), the normalized local factor in (596.5) is exactly
\[
\boxed{
\kappa_p(a,c)=
\begin{cases}
 \chi_p(-a),&p\mid c,\\[2mm]
 0,&p\nmid c,\ p\mid a,\\[2mm]
 -\chi_p(-a)/(p-1),&p\nmid ac.
\end{cases}}
\tag{596.6}
\]
The 2-adic primitive factor has absolute value at most one. Consequently
\[
\boxed{
 (a,r_{\rm odd})>1\quad\Longrightarrow\quad
 \kappa(a,c;q_0)=0,
}
\tag{596.7}
\]
and otherwise
\[
\boxed{
 |\kappa(a,c;q_0)|\le \frac1{\varphi(r_{\rm odd})}.
}
\tag{596.8}
\]
On the fully aligned branch
\[
q_0\mid c
\]
one has the pointwise identity on units
\[
\chi(c-an)=\chi(-a)\chi(n),
\]
so
\[
\boxed{
 \kappa(a,c;q_0)=\chi(-a),\qquad |\kappa|=1.
}
\tag{596.9}
\]
Thus G596 obtains a genuine exact component deletion: whenever an odd residual conductor prime also divides the primitive slope \(a\), the **full-conductor same-exceptional-character pole channel vanishes identically**. This is a deletion of the exceptional channel only; it is not a deletion of the whole H4 component.

The strongest remaining face is exactly the fully aligned one. There the outer Möbius sign does not generically help. At \(\tau=0\), (596.4) and (596.9) leave the outer sequence
\[
\boxed{
 \mu(n)\chi(n),
}
\tag{596.10}
\]
up to the fixed factor \(\chi(-a)\) and the physical smooth/local Euler weights. But
\[
\boxed{
 \sum_{n\ge1}\frac{\mu(n)\chi(n)}{n^s}=\frac1{L(s,\chi)},
}
\tag{596.11}
\]
which has a pole at the same exceptional zero \(s=\beta_0\). Therefore the outer Möbius factor is **not** a legal source of cancellation on the aligned branch; it is precisely the second exceptional direction.

After restoring the progression spacing, the exceptional spectral density carries \(q_0/\varphi(q_0)\), not \(1/\varphi(q_0)\). Hence there is no hidden \(q_0^{-1}\) saving. On the clean unit primitive model the mandatory double-residue functional is
\[
\boxed{
 \mathfrak M_{\rm dbl}^{(\tau)}(a,c;W)
 =-\frac{q_0}{\varphi(q_0)}
   \kappa(a,c;q_0)
   \frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)^2}
   \int x^{\beta_0-1}(c-ax)^{\beta_0-i\tau-1}W(x)\,dx.
}
\tag{596.12}
\]
The actual H4 term additionally carries the physical scalar
\[
\mu(u)\mu(g)g^{-i\tau}
\]
and explicit finite gcd/localizer factors. Formula (596.12) is the exact product of the two pole residues on the clean unit face; it is **not** asserted here as a complete current-theorem asymptotic for the localized H4 component.

At \(\tau=0\) and full alignment this becomes
\[
\boxed{
 \mathfrak M_{\rm dbl}^{(0)}
 =-\frac{q_0}{\varphi(q_0)}
   \frac{\chi(-a)}{L'(\beta_0,\chi)}
   \int x^{\beta_0-1}(c-ax)^{\beta_0-1}W(x)\,dx,
}
\tag{596.13}
\]
again before the signed outer \(u,g\) restoration.

No audited theorem proves that the physical outer sum of (596.12) is \(O_A(XY(\log N)^{-A})\) uniformly in the actual subpower H4 \(u\)-range and the full material \(|\tau|\le(\log N)^D\) range. The weakest honest aligned-branch successor theorem must therefore:

1. extract (596.12), with all actual gcd/localizer factors, uniformly in material \(\tau\);
2. prove arbitrary-log cancellation of its **signed outer \(u,g\) sum**, or prove an exact physical recombination with another exceptional main;
3. prove the centered nonexceptional remainder at the required H4 scale.

A theorem which simply declares the exceptional mode to be error is false at the level of the pole ledger.

Goldbach remains **OPEN**.

---

## 1. Primitive collapse and target/conductor anatomy

The physical heavy H4 coordinate is
\[
kE+Bun=C.
\]
Let
\[
g=(Bu,C),\quad Bu=ga,\quad C=gc.
\]
Then \((a,c)=1\), and on the primitive collapsed face
\[
M=c-an,\qquad kE=gM.
\]
Because \(g\mid E\) is forced by \((k,Bu)=1\), squarefree Möbius support implies that nonsquarefree \(g\) contributes zero. If \((M,g)>1\), a second copy of a prime of \(g\) must enter \(k\), contradicting \((k,g)=1\). Otherwise write \(E=gE'\), obtaining (596.1) term by term.

For the Guo/KMT exceptional conductor define the residual conductor of this primitive target by
\[
\boxed{
 r_g:=\frac{q_0}{(q_0,c)}
 =\frac{q_0}{(q_0,C/g)}.
}
\tag{596.14}
\]
The global heavy-target residual is
\[
\rho_C=\frac{q_0}{(q_0,C)}.
\]
Prime by prime,
\[
\boxed{\rho_C\mid r_g.}
\tag{596.15}
\]
Guo's one-conductor criterion therefore gives:

- if \(r_g>\Omega\), the primitive face is arithmetically exceptional-free;
- only \(r_g\le\Omega\) can carry the \(q_0\) exceptional main;
- full phase alignment is the strict subbranch \(r_g=1\), i.e. \(q_0\mid c\).

Thus primitive collapse can turn a globally bad target \(\rho_C\le\Omega\) into a good individual gcd face.

There is also an exact p-adic form of the fully aligned condition. For every prime \(p\mid q_0\),
\[
q_0\mid C/(Bu,C)
\]
is equivalent to
\[
\boxed{
 v_p(C)\ge v_p(Bu)+v_p(q_0).
}
\tag{596.16}
\]
Hence if for some \(p\mid q_0\)
\[
v_p(C)<v_p(B)+v_p(q_0),
\]
then the fully aligned branch is empty for every \(u\) in that H4 cell. Otherwise every aligned \(u\) must satisfy
\[
\boxed{
 v_p(u)\le v_p(C)-v_p(B)-v_p(q_0).
}
\tag{596.17}
\]
This is genuine forced p-adic sparsity. It is not by itself a uniform arbitrary-log saving for fixed adversarial \(C\).

On top of (596.16), (596.1) requires \(g\) squarefree. Thus any face with a square dividing \((Bu,C)\) already vanishes before the exceptional analysis.

---

## 2. Exact exceptional pole after the ratio twist

The character transform (596.2) is elementary Dirichlet-series algebra:
\[
\sum_k\chi(k)\log k\,k^{-(s-i\tau)}=-L'(s-i\tau,\chi),
\]
while
\[
\sum_E\mu(E)\chi(E)E^{-(s+i\tau)}=\frac1{L(s+i\tau,\chi)}.
\]
Multiplication gives (596.2).

If \(L(\beta_0,\chi)=0\) is simple, then the denominator vanishes at \(s_0=\beta_0-i\tau\), so the residue is exactly (596.3). The special value (596.4) follows without an estimate.

This recovers G567's exceptional pole in the post-collapse \(q=1\) coordinate and shows why it survives the ordinary principal centering.

A normalization guardrail is essential. Character orthogonality on a reduced progression gives a factor \(1/\varphi(q_0)\) in the **sum over one residue class**, but that class has spacing \(q_0\). Re-expressed as a local spectral density on the physical integer variable, the factor is
\[
\boxed{q_0/\varphi(q_0).}
\tag{596.18}
\]
This is exactly analogous to the usual prime density on reduced residue classes. Using \(1/\varphi(q_0)\) as a pointwise density would manufacture a false \(q_0^{-1}\) saving.

---

## 3. Multiplicative Fourier coefficient of the dangerous outer mode

Restrict first to \((n,q_0)=1\). On the finite group \(G=(\mathbb Z/q_0\mathbb Z)^\times\), expand
\[
\chi(c-an)=\sum_{\psi\bmod q_0}\widehat F(\psi)\psi(n),
\]
where
\[
\widehat F(\psi)=\frac1{\varphi(q_0)}
 \sum_{r\in G}\chi(c-ar)\overline{\psi(r)}.
\]
The exceptional outer Möbius direction is \(\psi=\chi\), since its Dirichlet series is \(1/L(s,\chi)\). Its coefficient is exactly \(\kappa\) from (596.5).

For odd \(p\mid q_0\), the local Jacobi sum is
\[
J_p(a,c)=\sum_{r\in\mathbb F_p^\times}\chi_p(r)\chi_p(c-ar).
\]
Because \((a,c)=1\), there are only three cases.

If \(p\mid c\), then \(p\nmid a\) and
\[
J_p=(p-1)\chi_p(-a).
\]
If \(p\nmid c\) but \(p\mid a\), then \(c-ar\equiv c\) and
\[
J_p=\chi_p(c)\sum_{r\ne0}\chi_p(r)=0.
\]
If \(p\nmid ac\), the quadratic polynomial \(r(c-ar)\) has two distinct roots, so the classical quadratic character sum is
\[
J_p=-\chi_p(-a).
\]
Dividing by \(p-1\) gives (596.6). CRT then proves (596.7)--(596.8) over the odd squarefree conductor.

The 2-adic primitive conductor is only \(1,4\), or \(8\). Its normalized local coefficient is bounded by one but can have magnitude one even on a partially aligned 2-adic face. Therefore G596 takes **no** generic saving from the 2-primary residual conductor.

For full alignment \(q_0\mid c\), the stronger pointwise identity
\[
\chi(c-an)=\chi(-a)\chi(n)
\]
holds on units, proving (596.9) with the exact 2-adic factor included.

### Nonunit n-layers

The full-conductor \(q_0\) pole channel is supported on the unit layer. If \(p\mid(n,q_0)\) and \(p\mid c\), then \(p\mid(c-an)\) and the projector exceptional character vanishes. If \(p\mid n\) but \(p\nmid c\), the local \(p\)-component of \(\chi(c-an)\) is constant; after writing \(n=pm\), the remaining character has conductor missing that primitive \(p\)-factor. Thus the primitive conductor \(q_0\) exceptional pole cannot survive on that layer.

This is another exact component deletion in the exceptional ledger, not a whole H4 estimate.

---

## 4. Why the fully aligned outer Möbius sign is dangerous

On \(q_0\mid c\) and \(\tau=0\), the projector exceptional residue is \(-1\) and
\[
\chi(c-an)=\chi(-a)\chi(n).
\]
Therefore the surviving exceptional spectral piece is proportional to
\[
-\chi(-a)\sum_n\mu(n)\chi(n)V(n),
\]
with a smooth positive-scale H4 weight \(V\).

The Euler product identity (596.11) shows that the same real zero \(\beta_0\) is now a pole of the outer Möbius transform. Hence the operation “keep the physical \(\mu(n)\) and hope it cancels the exceptional main” is not source-legal: the physical sign has landed in exactly the pretentious character direction that KMT isolates.

At nonzero \(\tau\), the scalar residue changes to (596.3), but the same multiplicative character channel persists. Since the material ratio-Mellin range includes \(\tau=0\), no uniform all-\(\tau\) theorem may bypass this face.

The remaining outer \(u\)-sign is also not automatically favorable. The complete physical scalar is
\[
\mu(u)\mu(g)g^{-i\tau}\kappa(a,c;q_0).
\]
On a clean fully aligned unit face with \((Bg,q_0)=1\), the factor \(\kappa=\chi(-Bu/g)\) contains \(\chi(u)\). Thus the outer family can again contain \(\mu(u)\chi(u)\), while actual H4 permits a short/subpower \(u\)-range. No current theorem gives the required uniform arbitrary-log cancellation there.

---

## 5. The mandatory double residue and the exact weakest theorem

The pole of \(1/L(s,\chi)\) at \(\beta_0\) has residue
\[
1/L'(\beta_0,\chi).
\]
Combining it with the projector pole (596.3), the progression-density normalization (596.18), and the same-character coefficient \(\kappa\) gives the clean-face double residue (596.12).

The exponents in the integral are densities, not summatory exponents: a pole at \(s=\sigma\) contributes local density proportional to \(x^{\sigma-1}\). This keeps (596.12) on the correct H4 physical \(Y\)-scale when \(\beta_0\approx1\).

Actual H4 smooth ratio-Mellin weights, the condition \((M,g)=1\), and fixed finite gcd restrictions modify the integral by explicit local factors/finite residue splittings. They do not move either pole. G596 deliberately does not promote (596.12) to a complete asymptotic without a theorem controlling these localized remainders.

The weakest honest theorem for the fully aligned bad branch is therefore an **exceptional double-residue extraction theorem**:

> uniformly for every populated primitive H4 face, fixed adversarial target, legal smooth localizer, and material \(|\tau|\le(\log N)^D\), write the full exceptional contribution as the explicitly localized version of (596.12) plus \(O_A(XY(\log N)^{-A})\); then prove either that the signed outer sum of those explicit mains is \(O_A(XY(\log N)^{-A})\), or that they cancel under an exact physical recombination retained by the route.

Merely proving the centered nonexceptional remainder is not enough. The explicit main can be coherent and must stay in the ledger.

---

## 6. What G596 deletes and what it does not

### Exact exceptional-channel deletions

The primitive full-conductor exceptional pole is absent on any of the following:

1. \(r_g=q_0/(q_0,C/g)>\Omega\) — Guo/KMT arithmetic good face;
2. nonsquarefree \(g=(Bu,C)\) — zero already from primitive Möbius collapse;
3. nonunit outer layer carrying a factor of \(q_0\) — the full primitive conductor is lost or \(\chi(M)=0\);
4. unit bad face with an odd prime \(p\mid r_{\rm odd}\) and \(p\mid a\) — exact Jacobi coefficient \(\kappa=0\);
5. any structural cell for which (596.16) is impossible — fully aligned face empty.

These are genuine component deletions of the exceptional pole channel.

### Quantitative but insufficient attenuation

If \((a,r_{\rm odd})=1\) but \(r_{\rm odd}>1\), the same-character channel is attenuated by at least
\[
1/\varphi(r_{\rm odd}).
\]
On the Guo bad branch one only knows \(r_g\le\Omega\). This attenuation is not uniformly an arbitrary power of \(\log N\), and the 2-adic residual may give no attenuation at all. No whole-face deletion is claimed from (596.8).

### Surviving hard core

The maximally coherent core is
\[
\boxed{
 q_0\mid C/g,\qquad \mu^2(g)=1,\qquad (M,gq_0)=1,
}
\tag{596.19}
\]
with \(\kappa=\chi(-a)\). It contains the exact double-pole direction (596.12). This is the first exceptional bad-branch theorem wall after primitive collapse.

---

## 7. Primary-source audit

G596 used the cached primary sources directly.

### Guo 2026 v3

`sections/09_exceptional_modulus.tex` proves that all relevant KMT calls are governed by at most one primitive real Landau--Page conductor \(q_0\), gives the ineffective lower bound \(q_0\gg_A R^A\) for every fixed \(A\), and identifies exceptional shifts by
\[
q_0/(q_0,h)\le\Omega.
\]
Its progression argument first performs gcd reduction before applying KMT. This is why G596 attaches the exceptional character to the **primitive reduced target** \(c=C/g\), not naively to the unreduced product \(gM\).

`sections/08_progression_fourier.tex` supplies the exact moving-residue/gcd reduction used in that interpretation.

### Klurman--Mangerel--Teräväinen

The direct KMT source keeps one most-correlated real character main in the real-valued hybrid theorem. Its Möbius specialization explicitly excludes moduli induced by one exceptional primitive real conductor and explains that this exclusion is necessary under a Siegel-zero scenario. The explicit-formula section shows the exceptional zero is real, simple and unique in the relevant window.

Therefore G596 never treats the exceptional character as a principal term or an automatically negligible error.

---

## 8. Finite diagnostics

Two in-memory exact diagnostics were run; no diagnostic output is used as evidence for Goldbach.

1. **Odd Jacobi product:** 3,032 cases over odd squarefree conductors built from \(3,5,7,11\) verified (596.6)--(596.9), including exact zero when a residual prime divides \(a\).
2. **2-adic primitive factors:** the primitive real characters modulo \(4\) and \(8\) verified full-alignment coefficient \(\chi(-a)\) and confirmed that partial 2-adic alignment can still have normalized magnitude one.
3. **p-adic physical alignment:** exhaustive small checks verified
   \[
   p\mid C/(Bu,C)\iff v_p(C)\ge v_p(Bu)+1
   \]
   for odd conductor primes, the \(v_p(q_0)=1\) instance of (596.16).

---

## 9. Claim classification

| Claim | G596 classification |
|---|---|
| post-collapse projector transform (596.2) | **proved exact algebra** |
| exceptional pole location/residue (596.3) | **proved exact residue algebra** |
| `tau=0` residue equals `-1` | **proved** |
| primitive target residual `r_g=q0/(q0,C/g)` | **proved / inherited Guo criterion** |
| fully aligned p-adic condition (596.16) | **proved** |
| same-exceptional-mode coefficient `kappa` | **proved exact finite-group Fourier identity** |
| odd local factors (596.6) | **proved** |
| `(a,r_odd)>1` kills full-conductor exceptional channel | **proved component deletion** |
| nonunit n-layer carries full q0 exceptional pole | **NO; conductor drops / character vanishes** |
| `q0|c` gives full coherence `kappa=chi(-a)` | **proved** |
| outer `mu(n)` automatically cancels aligned main | **false; its transform is `1/L(s,chi)` with the same pole** |
| hidden `1/q0` saving from character normalization | **false; physical density restores `q0/phi(q0)`** |
| double-residue functional (596.12) | **exact pole product on clean unit model; mandatory main for a future localized theorem** |
| current theorem proves signed outer cancellation of (596.12) | **not found / OPEN** |
| whole H4 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 10. Frozen source ledger

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G596.md`: `638FE0648A16D6F5D0187B9B0CA92B451C8C60666A482CFD144E7E1FD80A198D`
- Route250: `7089255C325322FBA4B6A4F85EC207B8D00346C035FCD3800CB95D3894750E34`
- Route251: `AE503D8CA493F83CF214577F5D89D745DD02BAEB8BE0E005405554D3ABE39399`
- Route256: `48AE01A284D0F6942C6AADBF9963BC7D974DA11AF2D985771A0D80EA3128779F`
- G538 RESULT: `E45F211084AEC9C89436DE93130122A0D847E8B8221BFD1CA3E7043F18367BF6`
- G552 RESULT: `405EA4596CE9363829EE95174C141D8B79CBE2BCA9D0FD152A8154D0553A5194`
- G567 RESULT: `BC59B4A21412000C7696251A7DA7852369EF588A53C647623D5AC639F806BF66`
- G573 RESULT: `24EF9A144DABF70E22DE50B2AE74F19892BF15582012B01F2DECC26AED8DFCE3`
- G581 RESULT: `53F559D89FAC9CB988AC73B114D5842632A6363FFE4A38B43F02E96914731229`
- Guo progression section: `F60C71C31635EC954921B32C535076BF0AD96A35FC2EF6A9A4475D18D3DF43FA`
- Guo exceptional section: `698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`
- KMT `mainthms.tex`: `48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6`
- KMT `multiplicative.tex`: `E40AABFFE29A72DE54EE4C898B803C13FD4CDE0F2BEE7CC973D0022FE3BD19F0`

No Lean/lake command was used. No push was performed.
