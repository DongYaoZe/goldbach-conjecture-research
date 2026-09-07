# G943 RESULT — canonical hostile integration of the new H4 exceptional deletions

Date: 2026-09-01

## Verdict

\[
\boxed{\textbf{CANONICAL INTEGRATION PASS / STRICTLY SMALLER EXCEPTIONAL FRONTIER, BUT H4 REMAINS OPEN.}}
\]

At one fixed sufficiently large adversarial even target `N`, the frozen G831/G832 and the new frozen G879/G880/G881/G882 deletions are mutually compatible. Their correct integration is **not** a product of all savings. They act on different, mostly disjoint primitive-label and physical-length sectors.

The exact result is a six-piece mutually exclusive exceptional survivor partition. The strongest new compression is:

- matched short-v: the deep collar is deleted by G881, leaving only `h<exp(D_A(log log N)^2)`, and G832 simultaneously forces the exact doubled/singleton primitive-g support inside that survivor;
- matched long-v in the legal actual-conductor/Mellin corridor: G879 deletes the contour remainder and G880 deletes the extracted residue whenever the physical factor scale satisfies `K>=sqrt(q_*)(1+log q_*)(log N)^{B_A}`; only a short-k endpoint residue remains in that corridor;
- unmatched outer-only: G882 removes the entire source-conductor-one subtype, so the live outer-only branch may be stated with `q_xi>1`;
- unmatched centered remainders from G831 remain open.

No legal exact cross-branch cancellation was found. In particular, the conductor-one mask gain cannot be moved into the matched branch, the G832 Walsh zero acts only on shared-singleton modes of the matched short physical support, and no spent Möbius/kappa/root-number/character sign can be reused after positivity.

\[
\boxed{\text{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency status and the G830 guardrail

Positive inputs are frozen/hash-valid G609, G610, G716, G732, G755, G784, G831, G832, G835, and G879–G882. Full hashes are recorded in `TRACE.md`.

G830 is **not** a positive premise. Its current `RESULT.md` hash is

`87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`,

but it is writable and has no `RESULT.sha256`. It is therefore only provisional independent corroboration of frozen G784.

This matters because G943 does not silently promote an unfinished sibling.

---

## 2. Exact fixed-N label and sign chronology

Write

\[
u=hv,\qquad g_h=(Bh,C)=h t_h,\qquad
a_h=B/t_h,\qquad c_h=C/(h t_h).
\]

On physical squarefree support,

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{943.1}
\]

So there is no independent `mu(h)` to recover later.

For the synchronized primitive exceptional character `chi_*`, G610's exact same-character coefficient is

\[
\kappa(a,c;q_*)=\frac1{\varphi(q_*)}\sum_{x\bmod q_*}\chi_*(x)\chi_*(c-ax).
\tag{943.2}
\]

On the fully coherent exceptional face it is an exact unit orientation sign, including the repaired 2-adic `r=2` faces. In the later H4 formulas this is carried by the exact `sigma(r_h^*)`/orientation factor; it is **not** an independent random sign or family.

All inherited root/collar/root-number factors remain inside the physical row coefficient until an estimate is taken. G943 introduces no new root-number transform and never credits a root-number sign after a positive norm has erased it.

For one dangerous-mask descendant `eta_d=prim(xi psi_d)`, the exact primitive-label classes are

\[
\boxed{
\begin{array}{ll}
\text{matched:}&\xi=\chi_*,\quad \eta_d=\chi_*,\\
\text{projector-only:}&\xi=\chi_*,\quad \eta_d\ne\chi_*,\\
\text{outer-only:}&\xi\ne\chi_*,\quad \eta_d=\chi_*.
\end{array}}
\tag{943.3}
\]

For genuinely nonprincipal mask `d>1`, `(d,q_xi)=1` and `cond(eta_d)=q_xi d`, hence `eta_d!=xi`. Thus the three sectors in (943.3) are additive and mutually exclusive; unmatched poles cannot multiply across the mask sum to create a matched pole.

---

## 3. Matched short-v: G881 + G832 commute exactly

Let

\[
L:=\log N,\qquad \ell:=\log L,
\qquad H_A:=\exp(D_A\ell^2).
\tag{943.4}
\]

G881 proves that the complete matched short exceptional contribution from

\[
 h\ge H_A
\]

is `O_A(XY L^{-A})`. Equivalently the deep collar `v<=X/H_A` is arbitrary-log negligible. The surviving matched short packet satisfies

\[
\boxed{h<H_A.}
\tag{943.5}
\]

This remains a **finite** short-v polynomial; no third v-pole is inserted.

G832 is an exact support theorem and therefore may be intersected with (943.5) without any extra analytic loss. For

\[
z=hvn,
\]

every target prime on a nonzero physical row has valuation at most two. Doubled target primes are forced into both `h` and `n`; only singleton target primes can remain binary. On the primitive-g support,

\[
\boxed{e=e_q(z)D(z)f,\qquad f\mid T(z),}
\tag{943.6}
\]

and the shared-simple coordinate is

\[
\boxed{a=A_2(z)b,\qquad b\mid A_1(z).}
\tag{943.7}
\]

All nonzero shared-singleton Walsh modes vanish exactly. But for the optional primitive-g singleton set `T(z)` the arithmetic Walsh factors are nonzero. Therefore G832 removes dimensions/support but supplies **no free deletion** of the remaining matched short packet.

The canonical matched-short survivor is (943.5) together with the exact zero-extension/support restrictions (943.6)–(943.7) and all original physical localizers.

---

## 4. Matched long-v: the corridor is reduced to short k

For a genuinely Mellin-admissible matched row supported on `v~V_h`, G879 hostile-certifies the aggregate G784 theorem on

\[
\boxed{
\log V_h\ge C_A^\sharp\bigl(\ell^2+\log q_*\bigr).
}
\tag{943.8}
\]

On this corridor, the contour remainder is `O_A(XY L^{-A})`; the corrected matched residue is extracted, not canceled.

G880 then restores the physical ratio transform before positivity and rewrites the shifted derivative as a literal signed factor sum. The corridor residue has the form

\[
\sum_k \chi_*(k)(\log k)k^{-\beta_*}\,\mathcal A_{N,\chi_*,A}(k),
\tag{943.9}
\]

where `A` retains the complete target-sharing coefficient, including `sigma(r_h^*)`, `mu(t_h)`, `chi_*(-B/t_h)`, `Gamma_{h,*}(beta_*)`, `G_C(beta_*)`, all affine endpoints and all one-count/factor/ratio localizers.

G880 proves weighted Pólya–Vinogradov cancellation before any later positive restoration. Hence every corridor cell with

\[
\boxed{
K\ge K_A(q_*):=
\sqrt{q_*}(1+\log q_*)L^{B_A}
}
\tag{943.10}
\]

is `O_A(XY L^{-A})`.

Therefore the **smallest matched-long survivor on the legal corridor** is

\[
\boxed{
\mathfrak R^*_{\rm corr,short-k}
:=\text{(943.9) restricted to }K<K_A(q_*).
}
\tag{943.11}
\]

This is a genuine short-k endpoint correlation, not a scalar derivative obstruction.

Rows which fail (943.8), or fail the actual post-x Mellin-seminorm gate, remain outside this extraction theorem. They include high actual conductor relative to the physical v-length, insufficient v-length, and unsplit hard breakpoints. G880 cannot be applied there because its starting residue has not been legally produced.

---

## 5. Unmatched projector-only survivor

For

\[
\xi=\chi_*,\qquad \eta_d\ne\chi_*,
\]

G831 subtracts the exact exceptional projector coefficient model and deletes that singular model by Deuring–Heilbronn cancellation in the nonexceptional moving character.

The exact survivor is the pole-centered fixed-reflection correlation

\[
\boxed{\mathcal U_{\rm proj}}
\tag{943.12}
\]

of G831 (831.12), with every physical mask/root/collar/one-count factor retained.

None of G879–G882 deletes (943.12). It is a live canonical exceptional remainder.

---

## 6. Unmatched outer-only survivors and G882 convention closure

For

\[
\xi\ne\chi_*,\qquad \eta_d=\chi_*,
\]

G831 proves the progression deletion of every term containing the macroscopic n-pole model whenever

\[
q_\xi>1.
\tag{943.13}
\]

The short-v survivor is

\[
\boxed{\mathcal U_{\rm out,short}}
\tag{943.14}
\]

with the exceptional moving sequence centered in `n`.

The long-v survivor is most canonically kept in G831's **combined** form

\[
\boxed{
\mathcal U_{\rm out,long}
\sim
b_*(v)b_*^\circ(n)
Q_{\xi,\tau}(c_h-a_hvn)
}
\tag{943.15}
\]

with the full physical weight understood. Expanding `b_*(v)` splits (943.15) into the explicit v-residue plus the fully centered remainder, but that expansion is not an additional deletion.

G882 resolves the only convention-sensitive source-projector case. If `xi=1`, the exact primitive conductor law forces

\[
d=q_*.
\tag{943.16}
\]

The dangerous-mask coefficient therefore contains `1/phi(q_*)`. The KMT/Landau–Page/Siegel exceptional-modulus consequence, attached at the synchronized H4 scale, makes `q_*` larger than every fixed power of `log N`; for surviving odd squarefree `q_*`, `phi(q_*)>=sqrt(q_*)`. After the exact label-preserving mask collar is restored, the complete conductor-one subtype is arbitrary-log negligible.

Thus

\[
\boxed{\xi=1\text{ outer-only is deleted; the live outer-only frontier may impose }q_\xi>1.}
\tag{943.17}
\]

The ordinary zeta pole of the principal projector is genuine, but it is contained in a physical subtype already negligible by (943.16)–(943.17); it is not a separate live H4 branch.

---

## 7. Hostile overlap and cancellation audit

The integrated deletions have the following exact relationship.

### 7.1 G879 and G880 are nested

G879 says

\[
\text{matched long row}=
\text{corrected residue}+O_A(L^{-A})
\]

on the legal corridor. G880 acts on **that residue**. Therefore one must not count the G879 and G880 savings as two independent factors. Their combined statement is simply (943.11).

### 7.2 G881 and G879/G880 are disjoint

G881 acts on the finite short-v branch. G879/G880 require the completed long-v/Mellin branch. The maintained short/long partition is exact. There is no overlap to multiply or cancel.

### 7.3 G832 refines support but does not create a new estimate

G832 may be intersected with the G881 survivor because both concern the matched physical short exceptional packet. The forced doubled-prime coordinates cease to be Walsh variables, and shared-singleton nonzero Walsh modes vanish. But the optional primitive-g singleton multipliers are all nonzero. Hence the intersection is strictly smaller in support, not arbitrary-log small.

### 7.4 G882 does not transfer to matched residues

The key G882 gain is the forced identity `d=q_*` in the `xi=1` **outer-only** branch. Matched primitive-label coherence does not force this identity; indeed genuinely nonprincipal mask descendants cannot be matched. Therefore no `1/phi(q_*)` factor from G882 may be inserted into (943.11) or the matched-short survivor.

### 7.5 No cross-label exact cancellation

Projector-only, outer-only and matched packets have different primitive-label pairs. They are additive components of the mask expansion. No audited identity supplies equal physical weights with opposite signs between those sectors. In particular, a projector-only pole from one summand and an outer-only pole from another do not multiply into, or cancel, a matched double/triple residue.

### 7.6 Sign chronology forbids a hidden second cancellation

- `mu(h)` is already gone by (943.1).
- `mu(t_h)`, exact `kappa/sigma` orientation, character factors and inherited root-number/collar factors remain literal until a theorem is applied.
- G880 spends the recovered `chi_*(k)` sign in the weighted character-sum estimate.
- G881 takes absolute values only after isolating `h>=H_A`, and then never reuses Möbius/kappa/root-number/Walsh signs.
- G882 obtains the `1/phi(q_*)` gain at the exact mask-expansion stage before positivity and never reuses physical signs afterward.

Therefore no individual-task saving has been double-spent in the canonical integration.

---

## 8. Canonical exceptional survivor theorem

For every fixed requested `A>0`, after choosing the fixed logarithmic constants in the frozen component theorems, the complete synchronized H4 exceptional contribution at one fixed sufficiently large even target `N` is, up to `O_A(XY L^{-A})`, supported on the following **six mutually exclusive pieces**:

\[
\boxed{
\begin{array}{ll}
\mathbf{M\!-\!S}:&
\text{matched short-v, }h<H_A,\text{ with exact G832 physical primitive-g support};\\[1mm]
\mathbf{M\!-\!LC\!-\!SK}:&
\text{matched long-v, legal corridor (943.8), extracted residue with }K<K_A(q_*);\\[1mm]
\mathbf{M\!-\!LO}:&
\text{matched long-v outside the legal corridor/Mellin interface};\\[1mm]
\mathbf{U\!-\!P}:&
\text{projector-only pole-centered fixed-reflection remainder};\\[1mm]
\mathbf{U\!-\!OS}:&
\text{outer-only }q_\xi>1\text{ short-v centered remainder};\\[1mm]
\mathbf{U\!-\!OL}:&
\text{outer-only }q_\xi>1\text{ long-v combined survivor (943.15).}
\end{array}}
\tag{943.18}
\]

The conductor-one outer-only subtype is deleted and is **not** a seventh survivor.

Equation (943.18) is the smallest canonical integration justified by the frozen inputs. It is strictly sharper than listing G831/G832/G879/G880/G881/G882 independently, because it resolves their scope overlap and removes redundant branches.

---

## 9. Smallest current theorem targets

There is no single scalar “last exceptional term” common to all six pieces. The sharp successor targets are branchwise.

### Matched corridor target

The cleanest newly exposed target is

\[
\boxed{
\sum_{k<K_A(q_*)}
\chi_*(k)(\log k)k^{-\beta_*}
\mathcal A_{N,\chi_*,A}(k),
}
\tag{943.19}
\]

with the **literal full** target-sharing/affine coefficient. A useful theorem must exploit correlation between short `k` and `A(k)`; a stronger scalar bound for `L'(beta_*-2i tau,chi_*)` is insufficient.

### Matched short target

Prove cancellation in the finite `h<H_A` packet after the exact G832 reduction (943.6)–(943.7), retaining the singleton primitive-g/localizer structure. Raw divisor-state counting or Walsh algebra alone is insufficient.

### Matched outside-corridor target

Either enlarge the actual-conductor/Mellin extraction beyond (943.8) or directly estimate the unextracted physical long-v functional without pretending a third residue exists.

### Unmatched targets

New centered fixed-reflection estimates are required for (943.12), (943.14), and (943.15). The outer-only v-residue in the expansion of (943.15) is still a genuine short-contour obstruction because the physical v-scale is subpower.

No current audited theorem supplies all these estimates.

---

## 10. Primary-source/current-status audit

G943 directly checked the current primary records behind every external theorem used positively by the integrated component results.

1. **Benli–Goel–Twiss–Zaman**, arXiv:2410.06082, current **v3** dated 2026-01-08; related DOI `10.1090/proc/17450`. The current primary text contains Corollary 1.1 and the primitive-character Phragmen–Lindelof lemma used in the actual-conductor contour arguments. No later arXiv revision or withdrawal was listed at the 2026-09-01 audit.
2. **Tao–Teräväinen**, arXiv:2107.02158, current **v4** dated 2023-11-09; published JEMS 27 (2025), DOI `10.4171/JEMS/1404`. The primary Siegel-zero section explicitly obtains `1/L'(beta_*,chi_*) << 1`. No correction/withdrawal notice affecting this use was found on the current arXiv/journal records checked.
3. **Klurman–Mangerel–Teräväinen**, arXiv:1909.12280, current **v5** dated 2023-06-19; published PLMS 127 (2023), DOI `10.1112/plms.12546`. The primary proof of the Möbius corollary states the Landau–Page/Siegel exceptional-modulus divisibility and `q_0 >> (log X)^A` lower bound used in G882. No correction/withdrawal notice affecting this use was found on the current records checked.

G880's weighted Pólya–Vinogradov lemma was proved internally from finite Fourier analysis, so it introduces no additional external theorem dependency.

---

## 11. Claim-status ledger

| Claim | G943 status |
|---|---|
| fixed-N primitive-label partition | **proved exact / frozen ancestry** |
| physical sign identity (943.1) | **proved exact / frozen hostile input** |
| coherent kappa/orientation factor is exact, not a free sign | **proved exact / G610** |
| G830 used positively | **NO — provisional corroboration only** |
| G879 aggregate matched-long corridor remainder deletion | **frozen hostile-certified input** |
| G880 long-k matched residue deletion | **frozen proved component theorem** |
| G881 deep-short matched deletion | **frozen proved component theorem** |
| G832 support/Walsh reduction intersects G881 survivor | **proved by exact support intersection** |
| optional primitive-g singleton Walsh cube has a free zero | **NO / refuted by G832** |
| G882 conductor-one outer-only deletion | **frozen literature-dependent component theorem** |
| conductor-one gain transfers to matched branch | **NO / scope mismatch** |
| matched short and matched long deletions overlap | **NO / exact short-long partition** |
| unmatched projector-only centered remainder deleted | **NO / OPEN** |
| unmatched outer-only `q_xi>1` centered survivors deleted | **NO / OPEN** |
| matched corridor short-k residue deleted | **NO / OPEN** |
| matched outside-corridor long-v branch deleted | **NO / OPEN** |
| hidden cross-label sign cancellation found | **NO** |
| target averaging used | **NO** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G943 canonical H4 exceptional integration.** Work at one fixed sufficiently large adversarial even `N`. Keep primitive labels and physical sign chronology exact. The exceptional family splits additively into matched `(chi_*,chi_*)`, projector-only `(chi_*,eta!=chi_*)`, and outer-only `(xi!=chi_*,chi_*)` sectors; a nonprincipal dangerous mask cannot be matched because primitive conductors multiply. On matched short-v, G881 deletes `h>=exp(D_A(loglog N)^2)` and G832 simultaneously restricts the surviving `h<H_A` packet to the exact forced doubled/singleton primitive-g support, killing nonzero shared-singleton Walsh modes but not the primitive-g singleton cube. On matched long-v, G879 deletes the aggregate contour remainder on `log V_h>=C_A^sharp((loglog N)^2+log q_*)`; G880 then deletes the extracted residue for `K>=sqrt(q_*)(1+log q_*)(log N)^{B_A}`, leaving only a short-k endpoint residue inside the corridor. Rows outside the genuine Mellin/actual-conductor corridor remain open. G831 leaves the projector-only centered remainder and the `q_xi>1` outer-only short/long centered survivors. G882 deletes the convention-sensitive `xi=1` outer-only subtype because `d=q_*` forces an arbitrary-log-small `1/phi(q_*)` mask coefficient. These deletions are nested or disjoint as stated; their savings may not be multiplied, and no exact cross-label cancellation or reusable Möbius/kappa/root-number sign is present. Up to arbitrary fixed logarithmic error the live exceptional frontier is exactly the six pieces in (943.18). H4 and binary Goldbach remain open.

\[
\boxed{\textbf{H4 OPEN; Goldbach OPEN.}}
\]
