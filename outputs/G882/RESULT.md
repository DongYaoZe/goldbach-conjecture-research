# G882 RESULT — conductor-1 principal source-projector H4 branch

Date: 2026-09-01  
Durable session: `s_3a8e0a908838a163c559b468`

## Verdict

\[
\boxed{\textbf{POSITIVE CONVENTION CLOSURE / THE CONDUCTOR-1 OUTER-ONLY SUBTYPE IS NOT A LIVE H4 BRANCH}}
\]

G785/G831 correctly retained a possible source-projector label `xi=1` because the phrase “primitive real quadratic” had not been frozen with an explicit convention excluding conductor `1`. G882 resolves that convention-sensitive branch without guessing the terminology.

The ordinary principal projector pole is real and exact. For

\[
\mathcal P_1^{(\tau)}(m)
=\sum_{ab=m}\mu(b)\log a\,(a/b)^{i\tau},
\]

\[
\boxed{
\sum_{m\ge1}\frac{\mathcal P_1^{(\tau)}(m)}{m^s}
=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
}
\tag{882.1}
\]

For `tau != 0`, its ordinary pole at `s=1+i tau` has exact local coefficient model

\[
\boxed{
\mathfrak p_\tau(m)
=m^{i\tau}\left(
\frac{\log m}{\zeta(1+2i\tau)}
+\left(\frac1\zeta\right)'(1+2i\tau)
\right),
}
\tag{882.2}
\]

with the removable central value

\[
\boxed{\mathfrak p_0(m)=1.}
\tag{882.3}
\]

At `tau=0`, `P_1^(0)=Lambda`, so the ordinary pole-centered coefficient is literally `Lambda(m)-1`.

However, **this ordinary pole does not create a new live H4 branch**. On the outer-only exceptional ledger one has exactly

\[
\eta_d=\operatorname{prim}(\xi\psi_d)=\chi_*,
\qquad
q_*=q_\xi d,
\tag{882.4}
\]

where `d` is an odd squarefree dangerous-mask product and `(d,q_xi)=1`. If the source label is the conductor-1 principal character,

\[
\boxed{\xi=1\quad\Longrightarrow\quad q_\xi=1,
\qquad d=q_*.}
\tag{882.5}
\]

Thus the entire exceptional conductor is forced into the nonprincipal mask selection. In particular:

1. if the synchronized exceptional conductor has a nontrivial 2-primary part, the `xi=1` outer-only branch is **exactly empty**, because `d` is odd;
2. if the branch survives, `q_*` is odd squarefree and its exact dangerous-mask coefficient contains
   \[
   \boxed{
   \lambda_{1,q_*}(h)
   =\frac{\mu(q_*)}{\varphi(q_*)}\chi_*(c_ha_h),
   }
   \tag{882.6}
   \]
   up to label-preserving local mask factors.

The synchronized H4 exceptional zero satisfies

\[
1-\beta_*\ll_A(\log N)^{-73/100},
\qquad
\log q_*\ll_A\sqrt{\log N}.
\tag{882.7}
\]

G882 re-read the KMT primary source. Its proof of the Möbius corollary states that, for fixed `epsilon>0`, every modulus `m<=X^{epsilon^200}` carrying a real zero deeper than

\[
1-c_0/\log(X^{\epsilon^{200}})
\]

is a multiple of one exceptional integer

\[
q_0\gg_B(\log X)^B
\]

for every fixed `B`, by Landau--Page plus Siegel.

Choose an auxiliary source scale

\[
\log X_\dagger=K_A\sqrt{\log N}
\tag{882.8}
\]

with `K_A` large enough that `q_*<=X_dagger^{epsilon^200}`. From (882.7),

\[
(1-\beta_*)\log(X_\dagger^{\epsilon^{200}})
\ll_A(\log N)^{-23/100}\to0,
\tag{882.9}
\]

so for sufficiently large fixed adversarial `N`, `q_*` itself belongs to the KMT/Siegel exceptional-modulus set at scale `X_dagger`. Therefore its common exceptional divisor `q_0` divides `q_*`, and for every fixed `B`,

\[
\boxed{
q_*\gg_{A,B}(\log X_\dagger)^B
\gg_{A,B}(\log N)^{B/2}.
}
\tag{882.10}
\]

Renaming `B` gives the useful form

\[
\boxed{
q_*\gg_{A,C}(\log N)^C
\quad\text{for every fixed }C.
}
\tag{882.11}
\]

The constant is ineffective, as expected for a Siegel-theorem consequence; effectivity is not needed for a fixed-log component classification.

Because every surviving conductor-1 branch has odd squarefree `q_*`, each local prime satisfies `p-1>=sqrt(p)`, hence

\[
\boxed{\varphi(q_*)\ge\sqrt{q_*}.}
\tag{882.12}
\]

Combining (882.11)--(882.12), for every fixed `C`,

\[
\boxed{
\frac1{\varphi(q_*)}\ll_{A,C}(\log N)^{-C}.
}
\tag{882.13}
\]

The remaining label-preserving dangerous-mask collar does not destroy this gain. If `D_+` is the full odd dangerous-prime product, frozen G734 gives the exact mask `l^1` factor

\[
\sum_{e\mid D_+}\frac1{\varphi(e)}
=\frac{D_+}{\varphi(D_+)}.
\tag{882.14}
\]

An elementary bound is enough here. For squarefree odd `D`,

\[
\log\frac D{\varphi(D)}
=\sum_{p\mid D}\log\left(1+\frac1{p-1}\right)
\le2\sum_{p\mid D}\frac1p.
\]

If the distinct prime divisors are ordered increasingly, the `j`-th is at least `j+1`, so

\[
\sum_{p\mid D}\frac1p\le H_{\omega(D)+1}
\ll\log(\omega(D)+2).
\]

Thus

\[
\boxed{
\frac D{\varphi(D)}\ll(1+\omega(D))^2
\ll(1+\log D)^2.
}
\tag{882.15}
\]

The hostile-certified H4 cutoff has `log D_+=O_A((log log N)^4)`, so (882.15) is only `L^{o(1)}` for `L=log N`. Consequently the complete label-preserving collar multiplied by the forced exceptional selection still satisfies, for every fixed requested precision `C`,

\[
\boxed{
\frac1{\varphi(q_*)}\frac{D_+}{\varphi(D_+)}
\ll_{A,C}(\log N)^{-C}.
}
\tag{882.16}
\]

This bound is obtained **before any positive norm and before using any physical Möbius sign**. It therefore applies uniformly to the whole conductor-1 descendant relative to the same unsigned physical one-count envelope used in the mask restoration. No divisor-factor cancellation inside `P_1`, no target average, and no second use of a sign is required.

Hence the convention-sensitive subtype has the exact status

\[
\boxed{
\text{`xi=1` outer-only: exact ordinary zeta pole present, but the complete physical subtype is arbitrary-log negligible from forced }d=q_*.
}
\tag{882.17}
\]

So G785/G831 may safely remove the sentence “possible conductor-1 ordinary-prime-pole survivor” from the **live** H4 frontier. The remaining one-sided outer-only frontier can be stated with `q_xi>1` without making a terminological assumption about whether the principal conductor-1 character is called quadratic.

This does **not** delete the nonprincipal outer-only centered remainders or the long `v` residue, and it does not touch either matched exceptional branch. H4 and Goldbach remain OPEN.

---

## 1. Dependency gate and dispatch chronology

G882 obeyed the explicit dispatch rule concerning G824/G830.

At the G882 dependency gate:

- `outputs/G824/RESULT.md` had SHA-256
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`
  and a matching `RESULT.sha256`; it had therefore become frozen/hash-valid. G882 did **not** need it positively.
- `outputs/G830/RESULT.md` existed with SHA-256
  `87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`
  but `outputs/G830/RESULT.sha256` was still absent. G830 was therefore **not** frozen evidence and was not used positively.

Positive project inputs used by G882 were hash-validated before use:

- G785: `008a687a9c4c9d6738e55b424af99f3e1b477f1308346d8a416f3f882390b98f`;
- G831: `5a3353b3ef6439ab003c7d1352b603e3dcc017136778fa63d89154051e8df517`;
- G734: `e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf`;
- G735: `706aa72ea527bb782d3df9e5c417a4d11bd38ad5561bba56612d608ec4499832`;
- G716: `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- G567: `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`;
- G572: `cac2ce76dbd141fe9f58ba4b7da6e13c27613034860ce773607fd25db1458ceb`.

The research protocol SHA-256 is
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`, and the G882 task packet SHA-256 is
`b72e89615defa8568171d6c4aecce9a1fe9f774d3421071c7183a1980fbc7865`.

---

## 2. Exact ordinary principal projector pole

For `Re(s)>1`, separation of the divisor factors gives

\[
\begin{aligned}
\sum_m\frac{\mathcal P_1^{(\tau)}(m)}{m^s}
&=\left(\sum_a\log a\,a^{-(s-i\tau)}\right)
  \left(\sum_b\mu(b)b^{-(s+i\tau)}\right)\\
&=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
\end{aligned}
\]

This is exact and uses no theorem.

For `tau!=0`, put

\[
s_\tau=1+i\tau,
\qquad w=s-s_\tau.
\]

The numerator has the Laurent expansion

\[
-\zeta'(1+w)=w^{-2}+O(1),
\]

while the reciprocal denominator is analytic at `1+2i tau`:

\[
\frac1{\zeta(1+2i\tau+w)}
=a_\tau+b_\tau w+O(w^2),
\]

where

\[
a_\tau=\frac1{\zeta(1+2i\tau)},
\qquad
b_\tau=\left(\frac1\zeta\right)'(1+2i\tau).
\]

Hence the principal part is

\[
\frac{a_\tau}{w^2}+\frac{b_\tau}{w}.
\tag{882.18}
\]

Now

\[
\sum_{m\ge1}\frac{m^{i\tau}\log m}{m^s}
=-\zeta'(s-i\tau),
\qquad
\sum_{m\ge1}\frac{m^{i\tau}}{m^s}
=\zeta(s-i\tau).
\]

Therefore the Dirichlet series of (882.2) is exactly

\[
-a_\tau\zeta'(s-i\tau)+b_\tau\zeta(s-i\tau),
\tag{882.19}
\]

which has exactly the principal part (882.18). Thus the ordinary coefficientwise centered projector

\[
\boxed{
\mathcal P_{1,\mathrm{ord}}^{\circ,(\tau)}(m)
:=\mathcal P_1^{(\tau)}(m)-\mathfrak p_\tau(m)
}
\tag{882.20}
\]

has no ordinary pole at `s=1+i tau`.

At `tau=0`,

\[
\mathcal P_1^{(0)}=\mu*\log=\Lambda
\]

and the removable limit of (882.2) is `1`, so

\[
\boxed{
\mathcal P_{1,\mathrm{ord}}^{\circ,(0)}(m)=\Lambda(m)-1.
}
\tag{882.21}
\]

This is precisely the ordinary prime-density singularity already identified in frozen G567/G572. G882 does not use the earlier aggregate deletion as a second cancellation; (882.20) is recorded to identify the exact zeta pole requested by the task.

**Classification:** `proved_lemma`.

---

## 3. Exact conductor-1 outer-only support

Frozen G734/G716 gives the real dangerous-mask descendant

\[
\eta_d=\xi\psi_d,
\qquad
\operatorname{cond}(\eta_d)=q_\xi d,
\qquad
(d,q_\xi)=1,
\tag{882.22}
\]

with `d` odd squarefree.

The outer-only condition is

\[
\eta_d=\chi_*,
\qquad \xi\ne\chi_*.
\]

If `xi=1`, its primitive conductor is one and (882.22) becomes

\[
\eta_d=\psi_d,
\qquad
\operatorname{cond}(\eta_d)=d.
\]

Primitive labels are unique, so `eta_d=chi_*` forces

\[
\boxed{d=q_*}. 
\tag{882.23}
\]

This is stronger than saying merely that `q_*|d`: the exact coprime product conductor gives equality.

Because `d` is odd squarefree, (882.23) immediately deletes every synchronized exceptional character with a nontrivial 2-primary conductor from the conductor-1 source branch.

On a surviving row the exact quadratic mask coefficient from G734 is

\[
\lambda_{\xi,d}(h)
=\frac{\mu(d)}{\varphi(d)}\psi_d(c_ha_h),
\]

so (882.23) gives (882.6). The character factor is a unit on surviving dangerous support.

No physical Möbius sign has been used in this derivation.

**Classification:** `proved_lemma` from frozen exact conductor algebra.

---

## 4. The exceptional conductor is super-polylogarithmic at the synchronized H4 scale

This section is the only positive external-theorem step new to G882.

Let

\[
L=\log N.
\]

Frozen G735 gives the synchronized bounds

\[
q_*\le T_{N,A},
\qquad
\log T_{N,A}=O_A(L^{1/2}),
\tag{882.24}
\]

and

\[
\delta_*:=1-\beta_*\ll_A L^{-73/100}.
\tag{882.25}
\]

Fix once and for all a sufficiently small positive KMT parameter `epsilon`. The directly read KMT primary TeX (`mainthms.tex`, proof of `cor_mobius`) states:

> among moduli `m<=X^{epsilon^200}` having a real character zero greater than `1-c0/log(X^{epsilon^200})`, all such `m` are multiples of one integer `q0`, and by Landau--Page plus Siegel, `q0 >> (log X)^B` for every fixed `B`.

Choose

\[
X_\dagger=\exp(K_A L^{1/2})
\tag{882.26}
\]

with `K_A` sufficiently large, depending only on the fixed H4 precision parameters and this fixed `epsilon`, so that (882.24) implies

\[
q_*\le X_\dagger^{\epsilon^{200}}.
\tag{882.27}
\]

Also

\[
\delta_*\log(X_\dagger^{\epsilon^{200}})
\ll_A L^{-73/100+1/2}
=L^{-23/100}\to0.
\tag{882.28}
\]

Hence eventually

\[
\beta_*>1-\frac{c_0}{\log(X_\dagger^{\epsilon^{200}})}.
\tag{882.29}
\]

So the modulus `m=q_*` is literally one of the KMT/Siegel exceptional moduli at the auxiliary scale `X_dagger`. Therefore the KMT integer `q0` divides `q_*`, and

\[
q_*\ge q_0\gg_B(\log X_\dagger)^B
\asymp L^{B/2}.
\]

Since `B` is arbitrary, (882.11) follows.

This is not an application of KMT's short-progression variance theorem to the physical H4 target. It uses only the explicit Landau--Page/Siegel exceptional-modulus consequence printed inside the primary proof. The auxiliary `X_dagger` is a source parameter chosen to place the already-synchronized exceptional conductor and zero inside that statement; it does not replace or average the fixed Goldbach target.

### Source/current-status check

Primary local source:

- Klurman--Mangerel--Teräväinen, `outputs/G610/sources/kmt_mainthms.tex`, SHA-256
  `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

The current publication page was checked on 2026-09-01: *Multiplicative functions in short arithmetic progressions*, Proceedings of the London Mathematical Society 127 (2023), 366--446, DOI `10.1112/plms.12546`, remains presented as a published research article; no withdrawal/correction notice affecting this result was found. The arXiv record `1909.12280` also remains available.

**Classification:** `literature` for the KMT/Siegel exceptional-conductor lower bound, with the scale attachment (882.26)--(882.29) a `proved_lemma`.

---

## 5. Forced mask coefficient gives arbitrary-log deletion

On the only possible surviving conductor-1 row, `q_*` is odd squarefree. Therefore

\[
\varphi(q_*)=\prod_{p\mid q_*}(p-1)
\ge\prod_{p\mid q_*}\sqrt p
=\sqrt{q_*},
\]

proving (882.12). From (882.11), for any fixed `C`, request the conductor lower bound with exponent `2C+10`, say. Then

\[
\frac1{\varphi(q_*)}
\le q_*^{-1/2}
\ll_{A,C}L^{-C-5}.
\tag{882.30}
\]

It remains only to account for other label-preserving local mask factors. Frozen G734's exact squarefree mask ledger gives the whole quadratic `l^1` cost `D_+/phi(D_+)`. The elementary proof of (882.15) shows

\[
\frac{D_+}{\varphi(D_+)}
\ll(1+\log D_+)^2.
\tag{882.31}
\]

Frozen H4 conductor support gives

\[
\log D_+=O_A((\log\log N)^4),
\]

so (882.31) is less than `L` to any prescribed positive fixed power for sufficiently large `N`. Combining with the spare powers in (882.30) proves (882.16).

The important chronological point is that this factor belongs to the exact character expansion of the gcd mask. It is present **before** any later absolute value or analytic projector estimate. Thus we may bound the conductor-1 descendant by its physical unsigned one-count envelope multiplied by (882.16). We do not need to estimate `P_1^(tau)` by a divisor-function pointwise bound, and we do not spend or reuse `mu(v)`, `mu(n)`, `mu(t_h)`, kappa signs, or root-number signs.

Therefore, on either the short-`v` or completed-long `v` outer-only packet,

\[
\boxed{
\mathcal A_{\xi=1,\,\eta=\chi_*}
=O_{A,C}\bigl(\mathcal S_{\rm phys}L^{-C}\bigr)
\quad\text{for every fixed }C,
}
\tag{882.32}
\]

where `S_phys` is the same unsigned physical one-count scale used by the maintained mask/cell ledger.

If the exceptional slot is empty, the branch is empty before this argument. If `q_*` has a 2-primary factor, it is empty by (882.23). Otherwise (882.32) deletes it.

**Classification:** `proved component deletion`, literature-dependent only through the super-polylogarithmic exceptional-conductor lower bound.

---

## 6. What happens to the ordinary zeta pole?

There are three logically distinct facts.

### 6.1 The pole exists

The principal source projector has the exact ordinary pole (882.18). At `tau=0` it is the prime density inside `Lambda`; it is not legal to call the free projector zero-free or DH-repelled.

### 6.2 It is not a new cancellation identity

G882 does **not** find an involution or physical sign that cancels this pole against another mask summand. Mask restoration is linear, and distinct character summands are not multiplied into one another. The exact pole model is simply (882.2).

### 6.3 The containing physical subtype is already negligible

Before one needs to decide whether to shift through the zeta pole, the outer-only identity forces `d=q_*`, and the mask coefficient is arbitrary-log small by Section 5. Therefore the zeta pole is contained in a component whose complete physical one-count envelope is already negligible at any requested fixed logarithmic precision.

So the requested trichotomy is resolved as:

\[
\boxed{
\text{ordinary pole: genuine; cancellation with another physical term: not needed/not claimed; separate live branch: NO.}
}
\tag{882.33}
\]

---

## 7. Relation to Route250/G567/G572 ordinary centering

Frozen Route250/G567/G572 already identified the same ordinary ratio-Mellin density and hostile-certified its aggregate deletion using the surviving long outer Möbius sum. At the primitive `q=1` coordinate, the exact center is precisely `p_tau`, with `p_0=1`.

This is a useful consistency check, but G882 deliberately does **not** rely on applying that earlier aggregate deletion a second time after the dangerous-mask character expansion. Doing so would risk ambiguous chronology about which outer sign had already been spent.

Instead:

1. (882.20) identifies the same ordinary pole coefficientwise;
2. (882.23) identifies the conductor-1 exceptional descendant exactly;
3. (882.32) deletes that descendant purely from its forced mask conductor coefficient.

Thus no principal-density sign is reused.

---

## 8. Revised unmatched H4 frontier

G882 changes only the convention-sensitive line of G785/G831.

### Projector-only

Unchanged. The exceptional projector pole model is deleted as in G785/G831; the pole-centered fixed-reflection remainder remains open.

### Outer-only, source conductor `q_xi>1`

Unchanged. For short `v`, the explicit macroscopic `n` pole model is deleted and a centered fixed-reflection core survives. For completed long `v`, the exact survivor is G831's combined functional

\[
\mu(v)\chi_*(v)\,b_*^\circ(n)\,Q_{\xi,\tau}(c_h-a_hvn),
\]

equivalently the `v` residue plus fully centered remainder. These remain open.

### Outer-only, source conductor `q_xi=1`

Revised by G882:

\[
\boxed{\text{DELETE to arbitrary-log precision by }d=q_*\text{ and }1/\varphi(q_*).}
\tag{882.34}
\]

There is no separate live ordinary-prime-pole subtype.

### Matched short/long

Untouched. G882 does not alter the matched short finite exceptional main or the matched long residue problem.

Therefore H4 remains open for the same substantive fixed-target exceptional/centered correlations, but one convention-only branch is removed from the frontier.

---

## 9. Finite diagnostics

`outputs/G882/CHECKER.py` uses only the Python standard library. It verifies:

1. `P_1^(0)(m)=Lambda(m)` for `1<=m<1200`;
2. `phi(q)>=sqrt(q)` for 2,026 odd squarefree `q<5000`;
3. the exact squarefree mask identity
   \[
   \sum_{d\mid D}\frac1{\varphi(d)}=\frac D{\varphi(D)}
   \]
   on 900 cases;
4. finite conductor-support bookkeeping for the conductor-1 product model;
5. the elementary collar bound used in (882.15) on 1,200 cases.

Recorded output:

```text
G882 EXACT/FINITE DIAGNOSTICS PASS
projector_zero_twist_checks 1199
odd_squarefree_phi_checks 2026
mask_l1_identity_checks 900
conductor_support_checks 9702
collar_bound_checks 1200
finite checks are diagnostic only
```

The finite computation is diagnostic only; the infinite statements above are proved algebraically or imported from the stated primary theorem.

---

## 10. Claim-status ledger

| Claim | G882 status |
|---|---|
| source `xi=1` is excluded by terminology alone | **NOT assumed** |
| principal projector transform (882.1) | **proved_lemma** |
| exact ordinary pole model (882.2) | **proved_lemma** |
| removable central value `p_0=1` | **proved_lemma / inherited hostile check** |
| `P_1^(0)=Lambda` | **proved_lemma** |
| coefficientwise ordinary centering (882.20) | **proved_lemma** |
| outer-only conductor identity `q_*=q_xi d` | **frozen exact input** |
| `xi=1` forces `d=q_*` | **proved_lemma** |
| nontrivial 2-primary `q_*` permits `xi=1` outer-only | **NO / exact deletion** |
| surviving `q_*` is odd squarefree | **proved_lemma** |
| forced quadratic mask coefficient has `1/phi(q_*)` | **proved_lemma from frozen mask formula** |
| synchronized `q_*<=exp(O_A(sqrt(log N)))` and `1-beta_*<<L^-73/100` | **frozen input** |
| KMT/Siegel implies `q_*>>_C L^C` for every fixed C after scale attachment | **literature + proved attachment** |
| `phi(q_*)>=sqrt(q_*)` | **proved_lemma** |
| full label-preserving mask collar costs only `L^{o(1)}` | **proved_lemma from exact l1 identity + elementary bound** |
| complete `xi=1` outer-only subtype arbitrary-log negligible relative to physical one-count | **PROVED COMPONENT DELETION** |
| ordinary zeta pole cancels with another physical term | **NOT CLAIMED / unnecessary** |
| conductor-1 subtype is a separate live H4 branch | **NO** |
| nonprincipal outer-only long survivor | **OPEN / unchanged** |
| matched short/long branches | **OPEN / unchanged** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G882 conductor-1 convention closure.** Do not decide by terminology whether the conductor-1 principal character counts as a “primitive real quadratic” source projector. Admit it provisionally. Its primitive projector has the exact ordinary transform `-zeta'(s-i tau)/zeta(s+i tau)` and ordinary coefficient model `p_tau(m)=m^{i tau}(log m/zeta(1+2i tau)+(1/zeta)'(1+2i tau))`, with `p_0=1` and `P_1^(0)=Lambda`. On an outer-only exceptional descendant, however, the exact primitive conductor law `q_*=q_xi d` gives `d=q_*` when `q_xi=1`. Since dangerous-mask `d` is odd squarefree, every exceptional conductor with nontrivial 2-primary part gives an empty branch; otherwise the mask coefficient contains exactly `mu(q_*)chi_*(c_ha_h)/phi(q_*)`. At the synchronized H4 scale, KMT's primary Landau--Page/Siegel exceptional-modulus lemma attaches with an auxiliary `log X_dagger~sqrt(log N)` and implies `q_*>>(log N)^C` for every fixed C. Hence `1/phi(q_*)<<_C(log N)^-C`, while all remaining label-preserving mask factors cost only `D_+/phi(D_+)=L^{o(1)}`. Therefore the entire conductor-1 outer-only subtype is arbitrary-log negligible relative to the existing physical unsigned one-count envelope before any positive norm or Möbius-sign use. The ordinary zeta pole is genuine but is not a new live H4 branch. The remaining outer-only frontier may safely impose `q_xi>1`; matched branches and the nonprincipal centered/long-residue walls remain open. H4 and Goldbach remain open.

\[
\boxed{\textbf{H4 OPEN; Goldbach OPEN.}}
\]
