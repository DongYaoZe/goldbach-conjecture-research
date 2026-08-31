# G710 RESULT — pre-determinant two-circle/four-structure M1 covariance attack

Date: 2026-08-31
Durable child: `goldbach-g710-260831`
Logical session: `s_59b1b2c3e49f4f9b6599561f`

## Verdict

**EXACT PRE-DETERMINANT REFORMULATION + STRONGER FLATNESS GUARDRAIL + BURGESS NONRESONANT NEAR-MISS. NO FIXED `K^{-delta}` CLOSURE OF THE LOW-EXCESS M1 COVARIANCE. M1 remains OPEN. Goldbach remains OPEN.**

G710 attacks the hostile-certified Routes289/304/343 survivor before the determinant fibre is analytically imposed. The main positive output is an exact two-circle formulation showing precisely where the determinant fibre is created and why inserting a character detector merely “slightly earlier” is still often tautological.

On the reduced primitive/subpower-gcd packet write

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad
b_{j,k}=B_j+q_jk,
\qquad a_0B_0-q_0c_0=N_0.
\]

For two rows set

\[
\Delta=j_2-j_1,\qquad q_i=q_{j_i},\qquad b_i=b_{j_i,k}.
\]

The physical pair may be viewed before determinant elimination through the two exact equations

\[
E_i:=a_0b_i-q_i r_0-N_0=0,\qquad i=1,2,
\]

with one common physical quotient variable `r0` (equivalently the exact common-`k`/common-`u` one-count structure after the standard affine change of variables). Then

\[
\boxed{
1_{E_1=0}1_{E_2=0}
=
\int_0^1\!\int_0^1
 e(\alpha E_1-\beta E_2)\,d\alpha\,d\beta.
}
\tag{710.1}
\]

The phase is

\[
\boxed{
\alpha E_1-\beta E_2
=a_0(\alpha b_1-\beta b_2)
-r_0(\alpha q_1-\beta q_2)
-N_0(\alpha-\beta).
}
\tag{710.2}
\]

Thus, before either orthogonality is executed, the two Möbius structures and the two true centered semiprime structures are simultaneously present. This is the correct place where a genuinely new delta/circle, mixed-character, reciprocity, spectral, or four-variable dispersion theorem would have to act.

The second exact output is a no-free-lunch lemma stronger than the Route343/G694 post-determinant flatness statement:

> **Once even one physical equation `a0 b_i-q_i r0=N0` has already been imposed, its natural additive or multiplicative detector is termwise flat.**

Indeed, on the primitive unit face,

\[
a_0b_i\equiv N_0\pmod{q_i},
\]

so for every Dirichlet character modulo `q_i`,

\[
\boxed{
\chi_i(a_0b_i\overline{N_0})=1.
}
\tag{710.3}
\]

The additive orthogonality detector likewise equals one termwise on the selected support. Therefore it is not enough to say “insert characters before passing to the final determinant fibre.” A useful character transform must act **before either individual physical equation has been projected to its exact support**, or must estimate the two delta constraints simultaneously.

G710 also finds a genuine quantitative near-miss. Suppose a simultaneous multiplicative expansion produces a nonprincipal product character whose primitive conductor

\[
C_\psi=N^{1-o(1)}
\]

is near the huge-lcm scale. The physical `a0` length is

\[
A=Q/K=N^{1/2-\kappa},\qquad \kappa<1/12
\]

on compact strict M1 cells. Heath-Brown's primary-source Burgess bound (cube-free/primitive-conductor form) with `r=3` gives

\[
\sum_{a_0\sim A}\psi(a_0)
\ll
A^{2/3}C_\psi^{1/9+o(1)},
\]

hence, relative to the trivial length `A`,

\[
\boxed{
A^{-1}\left|\sum_{a_0\sim A}\psi(a_0)\right|
\ll
N^{-1/18+\kappa/3+o(1)}
\le N^{-1/36+o(1)}.
}
\tag{710.4}
\]

So an individual **near-full-conductor nonresonant mixed-character mode really has fixed-power room**.

However this does not produce the physical theorem after character reconstruction. If one freezes the other variables and uses characters merely to detect a single sparse residue condition modulo `C_psi`, the principal density is `A/C_psi`, whereas the normalized average of the nonprincipal Burgess errors is still of size `A N^{-1/36+o(1)}`. At the worst strict endpoint the ratio of this error to the sparse principal density is

\[
\boxed{C_\psi N^{-1/36+o(1)}=N^{35/36+o(1)}.}
\tag{710.5}
\]

Thus modewise Burgess plus triangle inequality is far too weak to reconstruct the rare physical selector. The saving can survive only through a **joint covariance across the whole character family and the two semiprime/Möbius structures**, not through an individual-character estimate followed by absolute summation.

No current primary theorem checked here supplies that joint four-slot estimate. Consequently G710 does not prove

\[
\mathcal M_{\rm low}
\ll A R K^{2-\delta}N^{o(1)}
\]

for any fixed `delta>0`.

---

## 1. Hostile-certified starting packet

Use Routes289/304/343. At fixed-power resolution,

\[
Q=N^{1/2},\qquad A=Q/K,
\qquad R=QK^{-o(1)},
\qquad K_R=RK/Q=K^{1-o(1)}.
\tag{710.6}
\]

The hard packet may impose:

- large row separation `|Delta|=K^{1-o(1)}`;
- low shared modulus/conductor gcd and huge lcm;
- own and cross unit conditions;
- no shared physical semiprime prime;
- true centered semiprime coefficients `beta_K^circ` on both copies;
- exterior physical signs `mu(q1)mu(q2)`;
- the exact common-`u` selector from Route304;
- deletion of every high-excess determinant-valuation component `h_{q1}(Delta)>K^eta` for a prescribed fixed `eta>0`.

On the low-excess survivor,

\[
gh_{q_1}(\Delta)\le K^{\eta+o(1)},
\]

and the separated determinant cofactor is coprime to both moduli and both physical semiprimes. Route343 also proves that character/additive detection after the final determinant is flat.

The inherited trivial centered mean-square scale is

\[
\boxed{A R K^2N^{o(1)}.}
\tag{710.7}
\]

Any fixed power `K^{-delta}` over this scale is enough for the M1 component.

---

## 2. Exact two-circle lift before the determinant

The determinant relation is not primitive data; it is produced by eliminating the common quotient from two physical equations.

On one reduced gcd fibre define

\[
E_i=a_0b_i-q_i r_0-N_0.
\]

Equation (710.1) is exact because integer orthogonality gives

\[
\int_0^1e(\alpha E)\,d\alpha=1_{E=0}.
\]

Expanding gives (710.2). This representation has four arithmetic coefficient locations before any norm:

\[
\mu(q_1),\qquad \mu(q_2),\qquad
\beta_K^\circ(b_1),\qquad
\overline{\beta_K^\circ(b_2)}.
\tag{710.8}
\]

The physical `r0` is common to the two equations, so the one-count coupling is not discarded. In the determinant-fibre coordinate this is the same coupling later encoded by Route304's exact normalized common-`u` projector.

This is the theorem-facing coordinate G710 recommends. It is not itself an estimate.

---

## 3. Exact lemma: the determinant fibre is one collapsed circle frequency

Put

\[
\xi=\alpha-\beta,\qquad \eta=\beta,
\qquad \alpha=\xi+\eta.
\]

Then

\[
\boxed{
\alpha E_1-\beta E_2
=\xi E_1+\eta(E_1-E_2).
}
\tag{710.9}
\]

The `eta`-orthogonality first imposes

\[
E_1-E_2=0,
\]

i.e.

\[
a_0(b_1-b_2)-r_0(q_1-q_2)=0.
\tag{710.10}
\]

Since

\[
q_2-q_1=a_0\Delta,
\]

this gives

\[
\boxed{b_2-b_1=r_0\Delta.}
\tag{710.11}
\]

The remaining `xi`-orthogonality imposes `E1=0`. Combining (710.11) with `E1=0`,

\[
\begin{aligned}
q_2b_1-q_1b_2
&=(q_1+a_0\Delta)b_1-q_1(b_1+r_0\Delta)\\
&=\Delta(a_0b_1-q_1r_0)\\
&=N_0\Delta.
\end{aligned}
\]

Hence

\[
\boxed{q_2b_1-q_1b_2=N_0\Delta.}
\tag{710.12}
\]

So the hostile-certified determinant fibre is exactly what appears after one of the two circle directions has already been collapsed.

**Consequence.** A proof that first executes one orthogonality and only afterward inserts a determinant character/Kuznetsov detector has returned to the Route343/G694 flat coordinate. Any genuinely new pre-determinant argument must keep both frequency directions analytically active long enough for the four arithmetic structures to interact.

**Status:** `proved_lemma`.

---

## 4. Stronger flatness: even a single selected physical equation kills its own detector

Route343/G694 proves that after (710.12), characters modulo the separated determinant cofactor satisfy a termwise ratio identity. G710 moves the warning one step earlier.

Assume only

\[
E_i=a_0b_i-q_i r_0-N_0=0.
\]

On the primitive affine face

\[
(a_0N_0b_i,q_i)=1.
\]

Modulo `q_i`,

\[
a_0b_i\equiv N_0.
\]

Therefore for every character `chi_i mod q_i`,

\[
\chi_i(a_0b_i\overline{N_0})=1.
\]

Similarly

\[
\boxed{
\frac1{q_i}\sum_{s\bmod q_i}
 e_{q_i}(s(a_0b_i-N_0))=1
}
\tag{710.13}
\]

on the physical support.

This rules out another tempting shortcut:

> impose `E1=E2=0` separately, then factor each congruence by characters, and hope the two character families create cancellation.

At that point both character factors are exact identities. The useful transform has to be part of the process that estimates the delta conditions, not a representation inserted after their support has already been selected.

This does **not** prove that all pre-delta character methods fail. It says precisely when they become tautological.

**Status:** `proved_lemma`.

---

## 5. Mixed-character Burgess calculation: real room on nonresonant modes

The preceding no-go motivates inserting multiplicative characters before the physical congruence projection is completed.

Suppose, after legal primitive reduction, a mode contains a primitive product character `psi` whose conductor is near the full lcm scale:

\[
C_\psi=N^{1-o(1)}.
\tag{710.14}
\]

This is the nonresonant sector. Low-conductor product characters are a separate resonant family and are not covered by the following estimate.

The M1 exponent notation has

\[
K=N^\kappa,\qquad \kappa<1/12
\]

on compact strict cells, hence

\[
A=N^{1/2-\kappa}.
\]

Heath-Brown's direct primary statement of Burgess gives, for cube-free primitive conductor and integer `r>=2`,

\[
\sum_{x<n\le x+A}\psi(n)
\ll_{r,\epsilon}
A^{1-1/r}C_\psi^{(r+1)/(4r^2)+\epsilon}.
\tag{710.15}
\]

For `r=2`, relative to `A`, the exponent is

\[
-\frac1{16}+\frac\kappa2,
\]

which is at most `-1/48` when `kappa<=1/12`.

For `r=3`, it is

\[
-\frac1{18}+\frac\kappa3,
\]

which is at most `-1/36` at the same endpoint. Thus (710.4) follows.

This is a genuine fixed-power character estimate, unlike the logarithmic scalar Möbius-BDH near miss upstream.

But it is only an **individual mode estimate**. It does not yet estimate the complete M1 covariance.

---

## 6. Why triangle-summing Burgess modes cannot reconstruct the physical sparse selector

Freeze all variables except the short `a0` variable and imagine using character orthogonality modulo a near-full conductor `C_psi` to detect the required residue. The principal term has cardinality scale

\[
\frac{A}{C_\psi}.
\tag{710.16}
\]

A normalized character expansion averages the nonprincipal character sums, so a uniform Burgess estimate leaves error scale

\[
A N^{-1/36+o(1)}
\tag{710.17}
\]

at the worst strict endpoint. Dividing by (710.16),

\[
\frac{A N^{-1/36}}{A/C_\psi}
=C_\psi N^{-1/36}
=N^{35/36+o(1)}.
\]

Thus the physical residue is far too sparse for modewise Burgess plus triangle inequality.

This calculation is not a theorem that the full joint character method fails: the semiprime sums and the outer conductor family have not yet been used. It identifies exactly what a successful theorem must exploit. The gain must come from **covariance across character modes / conductors / semiprime polynomials before absolute values**, not from bounding every character separately.

**Status:** `proved quantitative no-go for the modewise-triangle mechanism`.

---

## 7. Delta/circle and spectral route audit

### 7.1 One-frequency delta/circle

Executing either one of the two orthogonalities in (710.1) first creates (710.10) or one individual physical equation. Sections 3--4 show that subsequent detector insertion is structurally flat. Therefore a one-frequency-first circle architecture is not a new route.

### 7.2 Two-frequency circle

Keeping both `alpha,beta` active is exact and preserves the four arithmetic slots. But no audited theorem was found that gives a fixed `K` power for the resulting linked two-frequency family with:

- two Möbius coefficients on the moving affine moduli;
- two centered prime-times-prime coefficients;
- a common physical quotient / one-count selector;
- fixed adversarial target `N`;
- low-excess but otherwise moving determinant geometry.

This is the sharp live direction, not a proved estimate.

### 7.3 Bettin--Chandee determinant corollary

Primary Corollary 1 treats

\[
m_1n_2-m_2n_1=\Delta
\]

with arbitrary arithmetic sequences on `n1,n2`, but derivative-controlled smooth weights on `m1,m2`. The M1 packet contains four indispensable arithmetic structures (710.8). Assigning two of them to the arbitrary slots leaves the other two in smooth slots. Thus the source still has two arithmetic slots too few.

No positive G710 estimate is imported from Bettin--Chandee.

### 7.4 Ganguly--Guria determinant surface

The directly read primary theorem gives an asymptotic for the smoothly weighted surface

\[
xy-zw=r
\]

with error `O(r^theta X^{1+epsilon})`. Its displayed theorem has smooth product weights, not four arbitrary arithmetic coefficient sequences. The spectral mechanism is powerful precedent for the geometry, but the theorem cannot be quoted after inserting both Möbius factors and both centered semiprime factors.

No positive G710 estimate is imported from this theorem.

### 7.5 Reciprocity / post-completion spectral transforms

Reciprocity can rewrite phases generated before the determinant, but if one first uses a positive norm to isolate one semiprime or one modulus family, the corresponding physical sign/centered covariance has been erased and cannot later be reused. G710 found no exact transformation to a current fixed-modulus two-array Kloosterman theorem without making this loss.

---

## 8. Sharpened missing theorem

The shortest theorem is best stated **before determinant elimination**.

Let `X` denote the complete hostile-certified low-excess state apart from the two physical delta constraints, with all smooth/gcd/conductor/localizer data included in `W_X`. Let

\[
E_i(X)=a_0b_i-q_i r_0-N_0.
\]

Define the signed four-structure packet

\[
\mathfrak F_{\rm pre}
:=
\sum_X
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)
\overline{\beta_K^\circ(b_2)}
W_X
1_{E_1(X)=0}1_{E_2(X)=0},
\tag{710.18}
\]

where `X` retains the same common physical quotient and affine row-difference geometry that maps exactly to Route304's common-`u` selector after determinant elimination.

A sufficient successor theorem is: for some fixed `delta>0`,

\[
\boxed{
|\mathfrak F_{\rm pre}|
\ll A R K^{2-\delta}N^{o(1)}.
}
\tag{710.19}
\]

Equivalently, insert (710.1) and prove the same aggregate gain while **both circle frequencies remain active** until the four arithmetic structures have been jointly estimated.

A theorem that first collapses one frequency, takes a positive norm, or replaces either true centered semiprime coefficient by a generic absolute sequence is stronger/different and does not automatically imply the desired signed covariance.

A useful mixed-character version of (710.19) would separate:

1. near-full-conductor nonresonant modes, where Burgess already supplies individual fixed-power room; and
2. low-conductor/resonant product-character modes, which require a separate arithmetic treatment;

and would prove that the nonresonant gain survives the normalized character aggregation and common-quotient selector. G710 does not prove such a vector-valued estimate.

---

## 9. Exact diagnostics

`outputs/G710/CHECKER.py` verifies finite algebra/exponent identities only. Current output:

```text
ALL G710 EXACT CHECKS PASSED
affine_four_corner_checks 900
two_circle_phase_checks 2
finite_delta_checks 7
physical_detector_flat_modes 7
Burgess relative exponents at kappa=1/12: r=2 -1/48 r=3 -1/36
Burgess-vs-sparse-detector exponent gap 35/36
```

The checker verifies:

- exact affine four-corner/determinant identities on finite examples;
- the change `(alpha,beta)->(xi,eta)` in the two-circle phase;
- recovery of the determinant after one difference-frequency delta and one physical delta;
- single-equation additive/multiplicative detector flatness on finite unit examples;
- the Burgess endpoint exponents and sparse-detector gap.

Finite tests are diagnostic, not proofs of the asymptotic theorem.

---

## 10. Claim classification

| Claim | G710 status |
|---|---|
| Routes289/304/343 low-excess M1 packet | **hostile-certified input** |
| exact two-circle identity (710.1)--(710.2) | **proved_lemma / exact** |
| determinant fibre equals collapse of one circle-frequency direction plus the remaining physical delta | **proved_lemma** |
| single physical equation makes its own additive/character detector termwise flat | **proved_lemma** |
| post-determinant detector gives a free power | **refuted upstream and reconfirmed** |
| near-full primitive product-character Burgess mode has fixed power | **literature-dependent proved estimate on that mode** |
| endpoint nonresonant relative saving `N^{-1/36+o(1)}` | **proved from Burgess source under stated conductor hypothesis** |
| modewise Burgess + triangle reconstructs sparse physical selector | **refuted quantitatively** |
| Bettin--Chandee Cor.1 supplies four arithmetic slots | **primary-source no-match** |
| Ganguly--Guria smooth determinant theorem supplies four arithmetic slots | **primary-source no-match** |
| two-frequency four-slot covariance (710.19) | **OPEN** |
| fixed `K^{-delta}` full low-excess M1 gain | **OPEN** |
| whole M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 11. Provenance

Project inputs read directly:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G710.md` — `e9452540c2a0b5d311a319d5bdf0c4482a1ceeadca00a3e902e771cfbeca0aa4`;
- Route289 — `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`;
- Route304 — `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`;
- Route343 — `ca9e5738d378b4a60dce2b242b983be0ed6d679cd74bf85a631e722d0381a4a6`;
- G694 RESULT — `7ed2d2b303ad3ae6b9f38795e457ec5f4198e1a9fa49f6dcb96b19c8c39f7457`.

Supporting hostile ancestry was also inspected directly, including G549/G563/G631/G641/G678.

Primary sources read directly:

1. D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2, cached text SHA-256 `fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`. Used positively only for the explicitly stated nonresonant primitive-character estimate (710.15).
2. Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, primary TeX SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`. Corollary 1 read directly; used as a no-match comparison only.
3. Sumit Ganguly and Rachita Guria, determinant-equation preprint cached primary TeX SHA-256 `f02f3f23a0c21c37866b2243673596ee816210522a7dad3ac816e1f34af08441`. The smooth determinant-surface theorem was read directly and used only as a no-match/geometric precedent.

No withdrawn/corrected theorem is used positively. No target averaging is used. No Lean/lake. No push.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
