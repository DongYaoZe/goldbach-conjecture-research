# G831 RESULT — hostile duplicate of G785 unmatched exceptional pole-centering deletion

Date: 2026-09-01
Durable session: `s_8c1871163537ddfa4acd4c3e`

## Verdict

\[
\boxed{\textbf{PASS}}
\]

I independently audited G785's coefficientwise pole subtraction, projector-only deletion, outer-only short/long reductions, Deuring--Heilbronn use, progression twists, contour heights, sign chronology, and principal source-projector convention. I found no mathematical defect requiring REPAIR or FAIL.

The useful sharpening is to write the surviving nonprincipal outer-only long branch in one exact combined form rather than only as two separately named pieces.

**H4 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Exact physical unmatched packet

For the target-sharing split

\[
u=hv,\qquad g_h=(Bh,C)=h t_h,
\qquad a_h=B/t_h,
\qquad c_h=C/(h t_h),
\]

the exact Möbius identity is

\[
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
\]

Thus no independent `mu(h)` sign survives.

A real mask descendant has moving primitive label

\[
\eta_d=\xi\psi_d,
\]

and the exact unmatched packet can be written

\[
\mathcal A_{\xi,d}
=
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v,n}
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi},
\tag{831.1}
\]

where `mathcal B` retains the exact physical target-sharing, local-mask, root/collar, and `mu(t_h)` factors. No sign is reused after an absolute-value restoration.

The hostile-certified primitive conductor classification is:

- **projector-only:** `xi=chi_*`, `eta_d != chi_*`;
- **outer-only:** `xi != chi_*`, `eta_d=chi_*`, and
  \[
  q_*=q_\xi d,
  \qquad(d,q_\xi)=1,
  \tag{831.2}
  \]
  with `d` the unique odd squarefree dangerous complementary conductor factor.

Imprimitive lifting only inserts finite Euler factors nonzero for `Re(s)>0`; it neither changes the primitive label nor creates a near-one pole.

---

## 2. Coefficientwise exceptional centering is exact

If

\[
D(s)=\sum_{m\ge1}a(m)m^{-s}
\]

has a simple pole at `s=s0` with residue `r`, then

\[
a^\circ(m)=a(m)-r m^{s_0-1}
\tag{831.3}
\]

has Dirichlet series

\[
D(s)-r\zeta(s-s_0+1),
\]

so the pole is removed coefficientwise, not merely formally at the transform level.

For the exceptional projector

\[
F_{*,\tau}(s)
=-\frac{L'(s-i\tau,\chi_*)}{L(s+i\tau,\chi_*)},
\]

the pole is at

\[
s_\tau=\beta_*-i\tau
\]

with exact residue

\[
\boxed{
c_\tau
=-\frac{L'(\beta_*-2i\tau,\chi_*)}
        {L'(\beta_*,\chi_*)}.
}
\tag{831.4}
\]

Hence

\[
\boxed{
Q_{*,\tau}^\circ(m)
=Q_{\chi_*,\tau}(m)-c_\tau m^{\beta_*-i\tau-1}.
}
\tag{831.5}
\]

At `tau=0`, `c_0=-1`, so

\[
Q_{*,0}^\circ(m)=\chi_*(m)\Lambda(m)+m^{\beta_*-1}.
\tag{831.6}
\]

For the moving exceptional sequence

\[
b_*(n)=\mu(n)\chi_*(n),
\qquad
\sum b_*(n)n^{-s}=1/L(s,\chi_*),
\]

put

\[
\boxed{
r_*=\frac1{L'(\beta_*,\chi_*)},
\qquad
b_*^\circ(n)=b_*(n)-r_*n^{\beta_*-1}.
}
\tag{831.7}
\]

Tao--Teräväinen's primary Siegel-zero argument gives

\[
r_*=O(1).
\tag{831.8}
\]

All these are exact coefficient identities before any positivity or contour estimate.

---

## 3. Deuring--Heilbronn and the independent contour height

Write

\[
L=\log N,\qquad \ell=\log\log N,
\qquad \delta_*=1-\beta_*\ll L^{-73/100}.
\]

The current Benli--Goel--Twiss--Zaman primary source is arXiv:2410.06082v3, revised 2026-01-08. Its Corollary 1.1 was checked directly: for `q>400000`, `T>=4`, a real zero `beta_1>1-1/(10 log q)` repels every other zero of the complete product over characters modulo `q` by the explicit constants

\[
c_1=10,\quad c_2=1,\quad c_3=107,\quad c_4=1/16.
\]

At the synchronized H4 conductor/height scale

\[
\log q+\log T=O_A(\sqrt L),
\]

this yields for every nonexceptional relevant zero

\[
1-\Re\rho\gg_A\frac{\log L}{\sqrt L}.
\tag{831.9}
\]

For a macroscopic variable `Z=N^{eta_0+o(1)}`, the resulting contour displacement gives

\[
Z^{-c\log L/\sqrt L}
=
\exp(-c'\sqrt L\log L),
\tag{831.10}
\]

which dominates the `exp(O_A(sqrt L))` reciprocal-`L` / numerator / finite-local-factor costs. Therefore it gives arbitrary fixed powers of `1/log N`.

G756 correctly warned that the Route278 ratio-Fourier `tau` cannot itself be reused as a new Mellin/Perron height. G609 supplies the needed repair *before* G785: the actual H4 cells have fixed-polylog mixed normalized seminorms in the physical product and ratio variables. Along

\[
M=c-an,\qquad M\asymp c,
\qquad aY/c\asymp1,
\]

multiplication by either

\[
M^{\beta_*-i\tau-1}
\quad\text{or}\quad
n^{\beta_*-1}
\]

preserves fixed-polylog normalized derivative bounds on every legal material `tau` range. Repeated integration by parts therefore gives a genuinely independent truncation

\[
T_c=L^{D_c}
\tag{831.11}
\]

for arbitrary fixed `D_c` chosen from the requested logarithmic budget. Thus G785 does not commit the forbidden contour-height reuse.

---

## 4. Projector-only deletion — PASS

Assume

\[
\xi=\chi_*,\qquad \eta_d\ne\chi_*.
\]

Insert (831.5) into (831.1). For fixed legal `(h,v,tau)`, the explicit pole model

\[
c_\tau(c_h-a_hvn)^{\beta_*-i\tau-1}
\]

is a smooth macroscopic `n`-sum twisted by the nonexceptional moving character `eta_d`. The DH gap (831.9), at the independent height (831.11), gives arbitrary-log cancellation. Restoring `v` is paid absolutely by the existing physical one-count/subpower ledger, with no sign reuse.

Hence the projector singular model is deleted and the exact survivor is

\[
\boxed{
\mathcal U_{\rm proj}
=
\int
\sum_h \mathcal B_{\chi_*,d,h,\tau}
\sum_{v,n}
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{*,\tau}^\circ(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi}.
}
\tag{831.12}
\]

No audited theorem presently bounds this centered fixed-reflection correlation.

---

## 5. Outer-only progression twists — PASS for `q_xi>1`

Assume

\[
\xi\ne\chi_*,\qquad \eta_d=\chi_*.
\]

For fixed `v`, set

\[
A=a_hv,\qquad M=c_h-An.
\]

The physical row gives

\[
(A,c_h)=1,
\qquad
A\le Bu\le q_{\rm orig}\le Q_\partial,
\qquad
\log A=O_A(\ell^4).
\tag{831.13}
\]

Changing from `n` to the reflected variable `M` places `M` in one reduced progression modulo `A`; character orthogonality produces twists `xi theta`, `theta mod A`.

For every **nonprincipal source projector** `q_xi>1`, none of these twists can be principal or equal to `chi_*`:

1. coherence puts every odd prime divisor of `q_xi` on the target side `c_h`, while `(A,c_h)=1`, so `theta` cannot cancel that source conductor;
2. the complementary exceptional factor `d` is dangerous and is absent from `A`, so `xi theta` cannot acquire the missing factor needed to become `chi_*`;
3. the 2-primary coherent collar likewise prevents cancellation in the remaining cases.

The primitive conductors stay inside the synchronized `exp(O_A(sqrt L))` box. The `1/phi(A)` orthogonality factor cancels the number of characters, so there is no multiplicative `A` loss.

Therefore the reflected prime projector is uniformly nonexceptional after progression decomposition, exactly as required by G785.

---

## 6. Outer-only short branch — exact survivor

On a short `v` block, expand only the macroscopic moving variable:

\[
b_*(n)=r_*n^{\beta_*-1}+b_*^\circ(n).
\]

For `q_xi>1`, the first term is the progression problem of Section 5 and is arbitrary-log negligible. The exact survivor is

\[
\boxed{
\mathcal U_{\rm out,short}
=
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v\,\mathrm{short}}
\sum_n
b_*^\circ(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi}.
}
\tag{831.14}
\]

The short `v` block is a finite Dirichlet polynomial and has no independent third pole. The centered fixed-target correlation (831.14) remains open.

---

## 7. Outer-only long branch — exact surviving unmatched functional

This is the cleanest sharpening of G785.

Instead of immediately centering both moving variables, write

\[
b_*(v)b_*(n)
=b_*(v)\left(r_*n^{\beta_*-1}+b_*^\circ(n)\right).
\tag{831.15}
\]

For fixed `v`, the *entire* term containing the macroscopic `n`-pole model is the same progression problem from Section 5. It is arbitrary-log negligible uniformly in `v`; the subsequent `v` restoration is absolute and legal because the physical long block has only

\[
\log V=O_A(\ell^4).
\tag{831.16}
\]

Thus all terms containing the macroscopic `n` pole are removed at once. The exact surviving nonprincipal outer-only long functional is

\[
\boxed{
\mathcal U_{\rm out,long}
=
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v,n}
\underbrace{\mu(v)\chi_*(v)}_{b_*(v)}
\,b_*^\circ(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi},
\qquad q_\xi>1.
}
\tag{831.17}
\]

Equation (831.17) is the **exact combined surviving unmatched functional** requested by the task. It retains the original `v` Möbius sign explicitly.

If one now expands

\[
b_*(v)=r_*v^{\beta_*-1}+b_*^\circ(v),
\]

then (831.17) is identically

\[
\mathcal U_{\rm out,long}
=
\mathcal R_{v\text{-res}}+\mathcal R_{\rm cent},
\tag{831.18}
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
\tag{831.19}
\]

and

\[
\boxed{
\mathcal R_{\rm cent}
=
\int
\sum_h \mathcal B_{\xi,d,h,\tau}
\sum_{v,n}
 b_*^\circ(v)b_*^\circ(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi}.
}
\tag{831.20}
\]

The smallest explicitly exceptional survivor is therefore the `v`-residue coupled to the pole-centered macroscopic `n` sequence, (831.19). G732 shows why this term cannot currently be deleted by reversing the same contour argument in `v`: because (831.16) is subpower, the available zero-free displacement produces `V^{-Delta}=1-o(1)` rather than even one fixed power of `1/log N`.

So G785's retention of this term is necessary.

---

## 8. Principal source-projector convention — retain, do not guess

I traced the precursor projector language through G639/G660/G692/G709/G716/G734. The frozen derivation repeatedly uses “primitive real” or “primitive real quadratic” source/base projector label `xi`, but I did not find an explicit definition proving

\[
q_\xi>1.
\]

That terminology is not enough for a hostile proof: “quadratic” is not universally used with the same convention about the conductor-1 principal character.

Therefore G785's conservative treatment is correct:

- Sections 5--7 certify the outer-only deletion only for `q_xi>1`;
- any possible `xi=1` branch remains explicit until the H4 projector definition itself excludes it.

If `xi=1` is admitted, the progression expansion contains a principal component and the reflected prime projector can carry the ordinary zeta prime pole at `s=1`; DH cannot simply delete that component.

This is not a defect in G785: G785 explicitly retained it rather than silently assuming it away.

---

## 9. Hostile checklist

| Audit item | G831 verdict |
|---|---|
| projector pole location/residue | **PASS, exact** |
| moving `1/L` residue | **PASS, exact** |
| coefficientwise pole subtraction | **PASS, exact** |
| `1/L'(beta_*,chi_*)=O(1)` | **PASS, primary-source checked** |
| primitive vs imprimitive labels | **PASS** |
| projector-only singular model deletion | **PASS** |
| outer-only progression anti-principal lemma for `q_xi>1` | **PASS** |
| progression twists cannot equal `chi_*` | **PASS** |
| orthogonality creates an `A` loss | **NO** |
| BGZT DH hypotheses/constants | **PASS, current v3 checked** |
| new Mellin/Perron height independent of Route278 `tau` | **PASS via G609 seminorms** |
| pole-model multiplication preserves seminorm budget | **PASS** |
| Möbius sign reused after positivity | **NO** |
| short outer-only pole model deleted | **PASS for `q_xi>1`** |
| long outer-only all `n`-pole terms deleted | **PASS for `q_xi>1`** |
| long `v` residue also deleted | **NO; must survive** |
| principal `xi=1` proven absent | **NO; retain explicitly** |
| matched branches affected by this audit | **NO** |

---

## 10. Final parent-facing statement

G785 survives an independent hostile duplicate.

For every **nonprincipal** source projector in the one-sided exceptional sectors:

1. projector-only: subtract the exact projector pole model; that model is arbitrary-log negligible and the centered fixed-reflection functional (831.12) survives;
2. outer-only short: subtract the moving macroscopic `n` pole; that pole model is arbitrary-log negligible and (831.14) survives;
3. outer-only long: every term containing the macroscopic `n` pole is arbitrary-log negligible, and the exact combined survivor is (831.17), equivalently the `v`-residue (831.19) plus the fully centered remainder (831.20).

A possible conductor-1 source projector is **not** certified away by the present projector definition and must remain a separate ordinary-principal-pole branch.

No target averaging, sign reuse, hidden modulus factor, or contour-height conflation is needed for these deletions.

\[
\boxed{\textbf{G785 HOSTILE DUPLICATE: PASS.}}
\]

\[
\boxed{\text{H4 remains OPEN. Goldbach remains OPEN.}}
\]

## Provenance

Frozen/project artifacts read directly include G785, G734, G735, G756, G716, G609, and G732. Primary sources read directly include:

- Benli--Goel--Twiss--Zaman, arXiv:2410.06082v3, current v3 revised 2026-01-08;
- Ford--Maynard--Tao, arXiv:1511.04468;
- Klurman--Mangerel--Teräväinen, arXiv:1909.12280v5, Proc. London Math. Soc. 127(2) (2023);
- Tao--Teräväinen, arXiv:2107.02158v4, related JEMS DOI `10.4171/JEMS/1404`.

No Lean/lake was run. No push was performed. All G831 writes are under `outputs/G831/`.
