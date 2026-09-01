# G831 TRACE — hostile duplicate of G785 unmatched exceptional pole-centering deletion

Date: 2026-09-01
Durable session: `s_8c1871163537ddfa4acd4c3e`
Task: `tasks/G831.md`

## 0. Scope and protocol

I treated the adversarial even target `N` as fixed throughout. No target averaging was used as a positive substitute. I did not run Lean/lake and did not push. This child writes only under `outputs/G831`.

The requested audit axes were:

1. coefficientwise pole subtraction;
2. projector-only deletion;
3. outer-only short/long reductions;
4. Deuring--Heilbronn (DH) usage;
5. progression twists;
6. contour-height independence;
7. principal source-projector convention;
8. exact surviving unmatched functional and PASS/REPAIR/FAIL.

## 1. Frozen/project inputs independently read

The following artifacts were read, not merely cited:

- `outputs/G785/RESULT.md`, SHA-256
  `008a687a9c4c9d6738e55b424af99f3e1b477f1308346d8a416f3f882390b98f`;
  its sidecar agrees exactly.
- `outputs/G734/RESULT.md`, SHA-256
  `e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf`.
- `outputs/G735/RESULT.md`, SHA-256
  `706aa72ea527bb782d3df9e5c417a4d11bd38ad5561bba56612d608ec4499832`.
- `outputs/G756/RESULT.md`, SHA-256
  `c64054ca37afeb3b356aaaaf23dfd89ee5ca4aa27e46dbb2a1d23c026bfe1565`.
- `outputs/G716/RESULT.md`, SHA-256
  `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`.
- `outputs/G609/RESULT.md`, SHA-256
  `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`.
- `outputs/G732/RESULT.md`, SHA-256
  `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`.

I also inspected G709 only as an intermediate provenance source. G716 explicitly records the known G709 frozen-artifact provenance defect and independently repairs the mathematical primitive-label statement, so no positive conclusion below depends on treating G709 as a clean frozen source.

## 2. Primary sources independently read / status checked

### 2.1 Benli--Goel--Twiss--Zaman, arXiv:2410.06082v3

Local source read:
`outputs/G756/sources/benli_goel_twiss_zaman_2410.06082v3.html`, SHA-256
`679af7661a8f76c082e70bbc0bc36b8785ec08e6dc02dd9fbe28d41298fa771f`.

The live arXiv record was checked on 2026-09-01: current version is v3, revised 2026-01-08; related DOI is `10.1090/proc/17450`. No withdrawal/correction notice was visible on the current arXiv record.

Corollary 1.1 was read directly. Its hypotheses are exactly:

- `T >= 4`;
- `q > 400000`;
- `mathscr L_q(s)=prod_{chi mod q} L(s,chi)` has a real zero
  `beta_1 > 1 - 1/(10 log q)`;
- every *another* zero `rho=beta+i gamma` with `beta>1/2`, `|gamma|<=T`
  satisfies the explicit repulsion formula with
  `c1=10,c2=1,c3=107,c4=1/16`.

This is the load-bearing DH theorem used by G735/G756/G785.

### 2.2 Ford--Maynard--Tao, arXiv:1511.04468

Local source read:
`outputs/G692/sources/landau_page/ford_maynard_tao_1511.04468.txt`, SHA-256
`91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

Lemma 2.1 was read directly: for primitive characters of conductor at most `Q`, zeros are in the usual Landau--Page separated region apart from at most one real quadratic exceptional character, unique for that `Q`. The live arXiv record remains present and gives the published Springer reference; no withdrawal notice was visible.

### 2.3 Klurman--Mangerel--Teräväinen, arXiv:1909.12280v5

Local source read:
`outputs/G692/sources/kmt/linnik.tex`, SHA-256
`39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

The live arXiv record was checked: v5, revised 2023-06-19, journal reference Proc. London Math. Soc. 127(2), 366--446 (2023). No withdrawal notice was visible.

The source explicitly discusses pointwise `L'/L` bounds away from zeros and the Hadamard-factorization zero-sum mechanism. This is sufficient for the cost model invoked after DH: on a contour separated from all relevant zeros, logarithmic derivative growth is controlled by the zero distance and `log(q(|t|+2))`.

### 2.4 Tao--Teräväinen, arXiv:2107.02158v4

Local source read:
`outputs/G290/sources/tt_2107.02158/sieve.tex`, SHA-256
`c5d099fa00638e27e4ad3ad6702ee328322e36e5be392539953bd447e99b2d93`.

The live arXiv record was checked: v4, revised 2023-11-09, with related JEMS DOI `10.4171/JEMS/1404`; no withdrawal notice was visible.

In the Siegel-zero section the source gives, near the exceptional zero beta,

`L'/L(s,chi)=1/(s-beta)+O(log q)`

and

`L(s,chi) >> |s-beta|`,

and explicitly concludes by taking the limit that

`1/L'(beta,chi) << 1`.

Thus G785's use of `r_*=1/L'(beta_*,chi_*)=O(1)` is source-supported.

## 3. Re-derived physical algebra and sign chronology

The exact one-mask unmatched packet is, schematically but with the physical coefficient retained,

\[
\mathcal A_{\xi,d}
=
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v,n}
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{h,v,\tau}(n)
\,\frac{d\tau}{2\pi}.
\]

The target-sharing split is

\[
u=hv,\qquad g_h=(Bh,C)=h t_h,
\qquad a_h=B/t_h,
\qquad c_h=C/(h t_h),
\]

and the exact physical Möbius identity is

\[
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
\]

Therefore there is no independent `mu(h)` left to spend. I found no step in G785 that reuses it after the identity or after an absolute-value restoration.

For a dangerous real mask product `d`, the primitive moving label is

\[
\eta_d=\xi\psi_d.
\]

The G716 hostile repair certifies that primitive labels, not ambient imprimitive lifts, control the poles; finite Euler factors from imprimitive lifting are nonzero for `Re(s)>0` and cannot create a near-one pole. Distinct mask summands add linearly and cannot recombine into a multiplicative matched pole.

## 4. Coefficientwise pole subtraction — independent check

For any Dirichlet series

\[
D(s)=\sum_{m\ge1}a(m)m^{-s}
\]

with a simple pole at `s=s0` of residue `r`, define

\[
a^\circ(m)=a(m)-r m^{s_0-1}.
\]

Because

\[
\sum_{m\ge1}m^{s_0-1}m^{-s}=\zeta(s-s_0+1),
\]

one has coefficientwise, in the common half-plane of absolute convergence and then meromorphically,

\[
\sum a^\circ(m)m^{-s}=D(s)-r\zeta(s-s_0+1),
\]

whose residue at `s0` is zero. This is an exact algebraic identity, not a contour approximation.

For the exceptional projector

\[
F_{*,\tau}(s)
=-\frac{L'(s-i\tau,\chi_*)}{L(s+i\tau,\chi_*)},
\]

the denominator zero is at

\[
s_\tau=\beta_*-i\tau.
\]

Since `L(s+i tau,chi_*)=L'(beta_*,chi_*)(s-s_tau)+...`, the residue is exactly

\[
c_\tau
=-\frac{L'(\beta_*-2i\tau,\chi_*)}
        {L'(\beta_*,\chi_*)}.
\]

Hence

\[
Q_{*,\tau}^\circ(m)
=Q_{\chi_*,\tau}(m)-c_\tau m^{\beta_*-i\tau-1}
\]

is the exact coefficientwise projector-centering. At `tau=0`, `c_0=-1`, so

\[
Q_{*,0}^\circ(m)=\chi_*(m)\Lambda(m)+m^{\beta_*-1}.
\]

For the moving exceptional sequence

\[
b_*(n)=\mu(n)\chi_*(n),\qquad
\sum b_*(n)n^{-s}=1/L(s,\chi_*),
\]

define

\[
r_*:=1/L'(\beta_*,\chi_*),
\qquad
b_*^\circ(n)=b_*(n)-r_*n^{\beta_*-1}.
\]

This exactly subtracts the exceptional pole. The Tao--Teräväinen source gives `r_*=O(1)`.

No sign is erased or reused in these identities; they are coefficient identities before estimation.

## 5. DH size calculation and contour cost

Write `L=log N`, `ell=loglog N`. The synchronized exceptional zero satisfies the much narrower bad-zero depth used upstream,

\[
\delta_*:=1-\beta_*\ll L^{-73/100}.
\]

All unmatched progression twists produced below have logarithmic conductor and the independently chosen Mellin/Perron height bounded by `O_A(sqrt L)`. Applying BGZT Corollary 1.1 at a common modulus containing both `chi_*` and the comparison character gives for every other relevant zero

\[
1-\Re\rho \gg_A \frac{\log L}{\sqrt L}.
\]

The key numerator in BGZT is

\[
\log\frac{1}{\delta_*(c_1\log q+c_2\log T+c_3)}
\asymp \log L,
\]

because `delta_*` is a negative power of `L` stronger than `L^{-1/2}` while `log q+log T=O(sqrt L)`.

For a macroscopic variable `Z=N^{eta_0+o(1)}`, shifting by

\[
\Delta\asymp \frac{\log L}{\sqrt L}
\]

gives

\[
Z^{-\Delta}
=\exp(-c\sqrt L\log L+o(\sqrt L\log L)).
\]

The standard zero-distance `L'/L` bound can be as large as about `L/log L` pointwise on such a contour, but the horizontal travel is only `O(Delta)`; integrating logarithmic derivatives therefore costs only `exp(O_A(sqrt L))`. The numerator `L'` and finite Euler/local factors have at most the same subexponential-in-`sqrt L log L` scale in the present conductor/height box. Hence the geometric gain dominates and yields arbitrary fixed negative powers of `log N`.

This confirms the basic quantitative budget used by G785.

## 6. Independent contour-height audit

G756 correctly warned that the existing Route278 ratio-Fourier variable `tau` is not automatically a new Mellin/Perron height.

G609 supplies the missing physical regularity. On each maintained tensor/factor cell it proves fixed-polylog mixed normalized seminorms in the ratio and physical product variables. Along the affine row

\[
M=c-an,\qquad M\asymp c,\qquad aY/c\asymp1,
\]

so normalized `n` derivatives are fixed linear combinations of the physical normalized derivatives. For every fixed derivative order the weight has `L^{O(1)}` seminorms uniformly on material `|tau|<=L^D` ranges.

Multiplication by either explicit pole model

\[
M^{\beta_*-i\tau-1}
\quad\text{or}\quad
n^{\beta_*-1}
\]

preserves this property: each normalized derivative contributes only a fixed polynomial in `1+|tau|` and in `an/M=O(1)` on support. Therefore repeated Mellin integration by parts permits an *independent* new truncation

\[
T_c=L^{D_c}
\]

for arbitrarily fixed `D_c` chosen from the requested log-saving budget. Boundary states are not silently absorbed: they remain the already-segregated boundary/end-point pieces from the maintained H4 architecture.

Thus G785 does not reuse the old ratio-Fourier height illegally.

## 7. Projector-only branch

Here

\[
\xi=\chi_*,\qquad \eta_d\ne\chi_*.
\]

Insert

\[
Q_{*,\tau}=Q_{*,\tau}^\circ+c_\tau M^{\beta_*-i\tau-1},
\qquad M=c_h-a_hvn.
\]

For fixed legal `(h,v,tau)`, the pole-model contribution is a smooth macroscopic sum in `n` twisted by the nonexceptional moving character `eta_d`. The primitive conductor of `eta_d` is controlled by the hostile-certified mask ledger, and DH at the independent low height gives arbitrary-log cancellation in `n`. The restoration over `v` is paid absolutely by the existing one-count/subpower physical ledger; no Möbius sign is reused.

Therefore the explicit projector pole model is deletable, and the exact survivor is

\[
\boxed{
\mathcal U_{\mathrm{proj}}
=
\int
\sum_h \mathcal B_{\chi_*,d,h,\tau}
\sum_{v,n}
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{*,\tau}^\circ(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi}.
}
\]

No audited one-variable theorem presently bounds this fixed-reflection centered correlation.

## 8. Outer-only branch: progression twist audit

Here

\[
\xi\ne\chi_*,\qquad \eta_d=\chi_*.
\]

G734 gives the exact conductor relation

\[
q_*=q_\xi d,
\qquad (d,q_\xi)=1,
\]

where `d` is the unique odd squarefree complementary dangerous conductor factor. The 2-primary cases `q_* in {4,8}` cannot occur in this genuine outer-only branch.

For a fixed `v`, put

\[
A=a_hv,\qquad M=c_h-An.
\]

The physical row gives `(A,c_h)=1` and

\[
A\le Bu\le q_{orig}\le Q_{partial},
\qquad \log A=O_A(ell^4).
\]

Writing the reflected `M`-sum in the progression `M congruent c_h (mod A)` and applying character orthogonality produces twists `xi theta`, `theta mod A`.

For `q_xi>1`, the coherence/dangerous-prime geometry prevents `xi theta` from becoming either the principal character or `chi_*`:

- every odd conductor prime of `xi` lies in the coherent target side and, because `(A,c_h)=1`, does not divide `A`, so `theta` cannot cancel it;
- the exceptional complementary factor `d` is dangerous and is also absent from `A`, so `xi theta` cannot acquire the missing `d` needed to equal `chi_*`;
- the 2-primary coherent collar similarly leaves `A` odd when cancellation would otherwise be possible.

Thus every relevant progression twist is genuinely nonexceptional. Its primitive conductor is at most the product of the source conductor and `A`, hence remains in the synchronized `exp(O_A(sqrt L))` logarithmic box. The `1/phi(A)` orthogonality normalization cancels the number of characters, so no extra factor `A` is lost.

This validates G785's progression anti-principal / anti-exceptional step for every nonprincipal source projector.

## 9. Outer-only short branch

On a short `v` block,

\[
b_*(n)=r_*n^{\beta_*-1}+b_*^\circ(n).
\]

For `q_xi>1`, the first term becomes exactly the progression problem from section 8, so DH deletes it by arbitrary-log saving. The exact short survivor is

\[
\boxed{
\mathcal U_{\mathrm{out,short}}
=
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v\ \mathrm{short}}
\sum_n
b_*^\circ(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi},
\qquad q_\xi>1.
}
\]

The finite short `v` sum has no independent third Dirichlet pole. This centered fixed-target correlation remains open.

## 10. Outer-only long branch — cleaner exact reduction

G785 expands both moving variables. A cleaner hostile check is to center only the macroscopic `n` direction first:

\[
b_*(v)b_*(n)
=b_*(v)\big(r_*n^{\beta_*-1}+b_*^\circ(n)\big).
\]

For each fixed `v`, the entire `n`-pole term

\[
r_* b_*(v)n^{\beta_*-1}
\]

is exactly the progression problem of section 8. Since `|b_*(v)|<=1` and physical long `v` satisfies only

\[
\log V=O_A(ell^4),
\]

one may restore `v` absolutely after the macroscopic `n` saving. This deletes *all terms containing the macroscopic n-pole model at once*.

Therefore the exact combined long survivor is

\[
\boxed{
\mathcal U_{\mathrm{out,long}}
=
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v,n}
 b_*(v)b_*^\circ(n)
 Q_{\xi,\tau}(c_h-a_hvn)
 W_{h,v,\tau}(n)
\frac{d\tau}{2\pi},
\qquad q_\xi>1,
}
\]

with

\[
b_*(v)=\mu(v)\chi_*(v).
\]

This form is exact modulo the already-proved arbitrary-log deletion and visibly preserves the original `v` Möbius sign.

Expanding `b_*(v)=r_*v^{\beta_*-1}+b_*^\circ(v)` recovers G785's two survivors exactly:

\[
\mathcal U_{\mathrm{out,long}}
=
\boxed{\mathcal R_{v\text{-res}}+\mathcal R_{\mathrm{cent}}},
\]

where

\[
\boxed{
\mathcal R_{v\text{-res}}
=
r_*
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v,n}
 v^{\beta_*-1}b_*^\circ(n)
 Q_{\xi,\tau}(c_h-a_hvn)
 W_{h,v,\tau}(n)
\frac{d\tau}{2\pi}
}
\]

and

\[
\boxed{
\mathcal R_{\mathrm{cent}}
=
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v,n}
 b_*^\circ(v)b_*^\circ(n)
 Q_{\xi,\tau}(c_h-a_hvn)
 W_{h,v,\tau}(n)
\frac{d\tau}{2\pi}.
}
\]

The first box is the **smallest explicit surviving unmatched exceptional residue functional**. The second is the fully centered fixed-target remainder. Their sum is the most economical exact surviving long functional.

G732's physical scale audit explains why the first box cannot currently be removed by reversing the contour argument in `v`: `log V=O_A(ell^4)` is subpower, so a global synchronized contour width `O(1/sqrt L)` or even `O(log L/sqrt L)` yields `V^{-Delta}=1-o(1)`, not a fixed logarithmic saving. Thus retaining `R_{v-res}` is necessary, not merely cautious.

## 11. Principal source-projector convention

I searched the precursor definitions through G639/G660/G692/G709/G716/G734. They repeatedly call `xi` a primitive real or primitive real quadratic source/base projector label, but I did not find an explicit frozen definition stating `q_xi>1` or otherwise excluding the conductor-1 principal character from the source-projector family.

Terminology alone is insufficient for a hostile proof: some authors use “quadratic” to mean order exactly two (excluding principal), while “real character” naturally includes the primitive principal character modulo 1. Therefore the safe mathematical conclusion is exactly G785's:

- all outer-only short/long deletions above are certified for `q_xi>1`;
- a possible `xi=1` branch must remain explicitly retained until the H4 projector definition itself rules it out.

If `xi=1` is admitted, the progression expansion has a principal `theta=1` component, so the reflected prime projector can carry the ordinary zeta prime pole at `s=1`; DH does not delete that component. G785 therefore did not overclaim here.

## 12. Attempted failure modes and outcomes

1. **Wrong projector residue sign / shift:** no; direct Laurent expansion gives exactly G785's `c_tau`.
2. **Subtraction only at transform level, not coefficients:** no; zeta model gives exact coefficientwise subtraction.
3. **Imprimitive lift creates another pole:** no; finite Euler factors are nonzero for `Re(s)>0`.
4. **Progression character cancels source conductor:** no for `q_xi>1`, by `(A,c_h)=1` plus coherence.
5. **Progression twist accidentally equals `chi_*`:** no; the complementary dangerous factor `d` is absent from `A`.
6. **Orthogonality costs a factor `A`:** no; `1/phi(A)` cancels the character count.
7. **DH theorem used outside its `q,T` range:** no for sufficiently large `N`; small bounded common moduli are harmless/finitely checkable, while the maintained asymptotic conductor box is within the hypotheses.
8. **Old Route278 `tau` reused as Mellin height:** no; G609 gives an independent truncation.
9. **Mellin derivative blow-up after pole-model multiplication:** no; normalized derivatives cost only fixed powers of `L` on legal cells.
10. **`v`-residue can be removed by the same argument:** no; G732's subpower `V` scale forbids the required logarithmic gain.
11. **Möbius sign reused after positivity:** no; deletions are done fixed in the restored variable and the remaining family is then paid absolutely.
12. **Principal source projector silently excluded:** not established; G785 correctly retains it.

## 13. Final audit decision

The hostile duplicate did not find a mathematical defect requiring repair.

The one useful sharpening is representational: for the nonprincipal outer-only long branch, the exact survivor is best written as

\[
\mathcal U_{\mathrm{out,long}}
=
\int \sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v,n} b_*(v)b_*^\circ(n)
Q_{\xi,\tau}(c_h-a_hvn)W_{h,v,\tau}(n)
\frac{d\tau}{2\pi},
\]

which is identically G785's `v`-residue plus fully centered remainder. This is a clarification, not a repair of the mathematics.

**Verdict: PASS.**

H4 remains OPEN. Binary Goldbach remains OPEN.
