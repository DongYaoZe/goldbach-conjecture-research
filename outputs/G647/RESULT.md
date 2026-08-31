# G647 RESULT — direct H4 integrated four-Mobius affine mean-square attack

Date: 2026-08-31  
Durable child: `goldbach-g647-260831`  
Logical session: `s_a48326dd738907b584a64ebe`

## Verdict

**INDEPENDENT PASS OF ROUTE294'S INTEGRATED `h_tau(1)` COMPONENT, FOLLOWED BY A SHARPENED NEGATIVE / NEW THEOREM INTERFACE. NO WHOLE-H4 CLOSURE.**

G647 independently rederived the candidate Route294 integrated projector identity and confirms its main component claim: on the balanced hard H4 Type-II cell, the pointwise face `h_tau(1)=1` integrates to the physical divisor state `E=1`, which is outside the compact support `E~E0>>1`. Hence the full-line face is exactly zero, and the punctured middle-band face is arbitrary-log negligible after the already hostile-certified central/tail Fourier deletions.

The surviving object is then derived exactly, with the repaired Route287 target-gcd anatomy retained. In particular **G647 does not use G629/G612's formerly claimed low-`d/e` bare-Mobius BV deletion**: Route287/G619 shows that the true descendant contains the arithmetic mask

\[
\boxed{(n_2,c)=1,}
\]

so only the unconditional hard localization `de=Y^{o(1)}` is used here.

For each fixed hard target-gcd state `(d,e)` and fixed descended `k=k_2`, the affine fiber is

\[
E_t=E_*+at,
\qquad
n_t=n_*-kt,
\qquad
kE_t+an_t=c_2,
\]

of length

\[
T\asymp \frac{Y}{dK}.
\]

After tau-Plancherel, before spending the remaining signs, the exact off-diagonal arithmetic factor is

\[
\boxed{
\mu(E_t)\mu(E_{t+r})\mu(n_t)\mu(n_{t+r}).
}
\tag{647.1}
\]

It satisfies the simultaneous affine/determinant identities

\[
E_{t+r}-E_t=ar,
\qquad
n_{t+r}-n_t=-kr,
\]

\[
\boxed{E_tn_{t+r}-E_{t+r}n_t=-c_2r.}
\tag{647.2}
\]

The natural mean-square scale is

\[
\frac{Y^2}{d^2eK},
\]

while the diagonal is only `Y/(de)`. Unlike the older Route090/G169 four-Mobius moment, G647 does **not** need a whole factor `T` improvement: an arbitrary fixed negative power of `log N` relative to the natural mean-square scale would be sufficient after reserving fixed spare logarithms for target-state and localizer restoration.

No currently audited source-legal theorem gives that estimate for this fixed-target linked geometry. MRT averaged Elliott, Tao--Teravainen higher Gowers uniformity, Tao--Teravainen's current two-point natural correlation theorem, and Guo v3 each fail for a precise theorem-interface reason recorded below.

A useful new reduction is obtained by reversing the order of summation. Fix one endpoint `E` and a nonzero shift `r`, and put

\[
E'=E+ar.
\]

Since `(a,E)=1`, the equation forces `k` into one unique residue class

\[
k\equiv \kappa:=c_2\bar E\pmod a.
\]

Because `E'\equiv E (mod a)`, the same class works for the shifted endpoint. Write

\[
k=\kappa+aj,
\]

\[
q_E=\frac{c_2-\kappa E}{a},
\qquad
q_{E'}=\frac{c_2-\kappa E'}{a}.
\]

Then the two `n`-side Mobius factors become the literal two-point affine correlation

\[
\boxed{
\mu(q_E-Ej)\mu(q_{E'}-E'j),
}
\tag{647.3}
\]

with exact affine determinant

\[
\boxed{E'q_E-Eq_{E'}=c_2r.}
\tag{647.4}
\]

This is the cleanest theorem near-match produced by G647. The remaining obstruction is no longer vague “four-Mobius Chowla”; it may equivalently be viewed as a **fixed-target average of growing-coefficient two-Mobius affine correlations**, coupled to the two outer endpoint signs and the physical Fourier-overlap kernel.

No H4 component beyond Route294's face deletion is claimed closed. **Goldbach remains OPEN.**

---

## 1. Route294 independently verified

Use the physical Fourier normalization

\[
\widehat F_m(\tau)=\frac1{2\pi}\int_{\mathbb R}F_m(z)e^{-i\tau z}\,dz,
\qquad
F_m(z)=\int_{\mathbb R}\widehat F_m(\tau)e^{i\tau z}\,d\tau.
\]

For

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,
\qquad
\Lambda_\tau(a)=\Lambda(a)a^{i\tau},
\]

\[
h_\tau(b)=b^{i\tau}\sum_{r|b}\mu(r)r^{-2i\tau},
\]

one has termwise

\[
(\Lambda_\tau*h_\tau)(m)
=
\sum_{ab=m}\Lambda(a)\sum_{r|b}\mu(r)
\left(\frac{m}{r^2}\right)^{i\tau}.
\]

Fourier inversion therefore gives

\[
\int_{\mathbb R}\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)d\tau
=
\sum_{ab=m}\Lambda(a)\sum_{r|b}\mu(r)
F_m\!\left(\log\frac{m}{r^2}\right).
\]

Reindexing by `r|m` and using the exact elementary identity

\[
\sum_{a|q}\Lambda(a)=\log q
\]

yields

\[
\boxed{
\int_{\mathbb R}\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)d\tau
=
\sum_{r|m}\mu(r)\log\frac mr
F_m\!\left(\log\frac{m}{r^2}\right).
}
\tag{647.5}
\]

This is a direct proof, independent of G629's checker.

### The `h_tau(1)` face

Pointwise, `h_tau(1)=1`, so the corresponding face is `Lambda(m)m^{i tau}`. Its full physical integral is

\[
\Lambda(m)F_m(\log m).
\]

In product/ratio coordinates

\[
m=kE,
\qquad
z=\log(k/E),
\]

the value `z=log m` is exactly

\[
E=1,\qquad k=m.
\]

The balanced hard Type-II cell has compact support

\[
E\asymp E_0,
\qquad
E_0>Y^{1/2}(\log N)^{-B}\to\infty,
\]

so

\[
F_m(\log m)=0
\]

for all sufficiently large targets in that cell. Thus the full-line integrated face vanishes **exactly**.

For the punctured band

\[
L^{-J}\le|\tau|\le L^D,
\qquad L=\log N,
\]

the band integral equals minus the removed central and far-tail pieces. The hostile-certified Route278 mixed-seminorm ledger, applied directly to this simpler prime face, makes those pieces `O_A(XY L^{-A})` after choosing fixed `J,D` with sufficient spare logarithms. No Mobius sign is spent.

**Classification:** `proved_lemma`; Route294's component claim receives an independent PASS.

---

## 2. Route287 repair retained: no bare-Mobius `d/e` deletion

On a nonzero H4 tuple

\[
kE+an=c,\qquad(a,c)=1,
\]

Route287's hostile-certified exact descent is

\[
d=(E,c),\qquad e=(k,c/d),
\]

\[
E=dE_1,\quad k=ek_2,\quad n=de n_2,\quad c=de c_2,
\]

\[
\boxed{k_2E_1+an_2=c_2.}
\tag{647.6}
\]

The exact sign/phase is

\[
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
\tag{647.7}
\]

The relevant primitive selectors include

\[
(a,E_1)=(E_1,c)=(n_2,c)=1,
\]

as well as the Route287 coprimality masks on `k_2,c_2,de`.

The fixed-power one-count deletion

\[
de\ge Y^\eta
\]

is unconditional for each fixed `eta>0`, so the genuine hard frontier may be treated in the nested sense

\[
\boxed{de=Y^{o(1)}.}
\tag{647.8}
\]

G647 deliberately does **not** impose the old `d/e` Type-I gate from G612/G629. G619 showed that applying the printed bare-Mobius BV theorem after dropping `1_(n_2,c)=1` is not legal. Nothing in the integrated Route294 proof requires that gate.

---

## 3. Exact punctured tau mean square

Fix a hard `(d,e)` state and write `k=k_2`. On one smooth descended cell all solutions of (647.6) are

\[
E_t=E_*+at,
\qquad
n_t=n_*-kt,
\]

on an interval of length

\[
\boxed{T\asymp \frac{Y}{dK}.}
\tag{647.9}
\]

The original physical product and variable part of the ratio are

\[
m_t=de\,kE_t,
\qquad
z_t=\log(k/E_t).
\]

The fixed phase `(e/d)^{i tau}` has modulus one and cancels in the mean square. Define, suppressing only source-legal smooth/log weights and retaining every arithmetic selector,

\[
A_{d,e,k}(\tau)
=
\sum_t
\mu(E_t)\mu(n_t)
\widehat F_{m_t}(\tau)e^{i\tau z_t}W_{d,e,k,t}.
\tag{647.10}
\]

The positive square has spent the single outer sign `mu(e)`; it is not reused later.

For the physical punctured interval `I_tau`, expand

\[
\mathcal M_{d,e}
:=
\sum_{k\asymp K/e}
\int_{I_\tau}|A_{d,e,k}(\tau)|^2d\tau.
\]

Writing the second endpoint as `t+r`,

\[
\boxed{
\mathcal M_{d,e}
=
\sum_{k}\sum_{t,r}
\mu(E_t)\mu(E_{t+r})
\mu(n_t)\mu(n_{t+r})
\mathcal K^{d,e}_{k,t,r},
}
\tag{647.11}
\]

where the exact punctured Fourier-overlap kernel is

\[
\mathcal K^{d,e}_{k,t,r}
=
W_{t}\overline{W_{t+r}}
\int_{I_\tau}
\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_{t+r}}(\tau)}
 e^{i\tau(z_t-z_{t+r})}d\tau,
\tag{647.12}
\]

with both endpoints required to satisfy all squarefree, target-coprime, support and one-count masks.

On the full line, Parseval turns the tau integral exactly into the physical overlap

\[
\frac1{2\pi}\int
F_{m_t}(x)
\overline{F_{m_{t+r}}(x-(z_t-z_{t+r}))}\,dx.
\tag{647.13}
\]

The central and far tau bands can be restored with an arbitrary-log error at the **trivial mean-square scale** by the inherited mixed-seminorm bounds. Thus puncturing does not manufacture a free correlation saving; it changes the kernel by a controllably tiny amount.

---

## 4. Linked four-Mobius determinant geometry

The endpoint equations are

\[
kE_t+an_t=c_2,
\qquad
kE_{t+r}+an_{t+r}=c_2.
\]

Hence

\[
E_{t+r}-E_t=ar,
\qquad
n_{t+r}-n_t=-kr.
\tag{647.14}
\]

Eliminating `k,a` gives the fixed-target determinant

\[
\boxed{
E_tn_{t+r}-E_{t+r}n_t=-c_2r.
}
\tag{647.15}
\]

So the off-diagonal is a highly constrained four-entry determinant family, not four independent Mobius shifts. It carries simultaneously:

\[
(E_t,E_{t+r})=(E_*+at,E_*+a(t+r)),
\]

\[
(n_t,n_{t+r})=(n_*-kt,n_*-k(t+r)),
\]

with the same scalar `r` driving the two pairs at the linked speeds `(a,-k)`.

This is the exact arithmetic object exposed by tau-Plancherel.

---

## 5. Exact normalization and the arbitrary-log target

There are `K/e` values of `k` and `T` points in one fiber. Therefore the trivial square scale is

\[
\boxed{
\frac Ke T^2
=
\frac{Y^2}{d^2eK}.
}
\tag{647.16}
\]

The exact `r=0` diagonal is only

\[
\boxed{
\frac Ke T
=
\frac{Y}{de}.
}
\tag{647.17}
\]

The ratio of trivial scale to diagonal is `T`, which is macroscopic on the hard balanced core. The required estimate does **not** need to reach diagonal order.

A sufficient uniform theorem is: for every requested `A>0`, with fixed spare constant `C` depending only on the already certified localizer/state ledger,

\[
\boxed{
\mathcal M_{d,e}
\ll_A
\frac{Y^2}{d^2eK}L^{-2A-C}
}
\tag{647.18}
\]

for every hard state (647.8), with all exact selectors retained.

Indeed Cauchy over `k` gives the physical state contribution

\[
\ll
\left(\frac Ke\right)^{1/2}
\mathcal M_{d,e}^{1/2}
\ll
\frac{Y}{de}L^{-A-C/2}.
\]

Target-state restoration can be charged harmonically, not by the uncontrolled divisor count:

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le
\left(\sum_{r|c}\frac1r\right)^2
\ll (1+\log c)^2.
\tag{647.19}
\]

Thus fixed spare logarithms suffice to restore all `(d,e)` states. This is why an **arbitrary-log relative saving** in (647.18) is genuinely enough.

This normalization is materially easier than the old Route090/G169 demand for essentially one whole lattice-length factor.

---

## 6. New two-point affine reparametrization

Fix `E=E_t` and `r!=0`; set

\[
E'=E+ar.
\]

From Route287, `(a,E)=1`. The first endpoint equation gives one and only one residue

\[
\boxed{k\equiv\kappa:=c_2\bar E\pmod a.}
\tag{647.20}
\]

Since `E' congruent E (mod a)`, the same `k` residue is valid for the shifted endpoint. Put

\[
k=\kappa+aj.
\]

Define

\[
q_E=\frac{c_2-\kappa E}{a},
\qquad
q_{E'}=\frac{c_2-\kappa E'}{a}.
\]

Then exactly

\[
n=q_E-Ej,
\qquad
n'=q_{E'}-E'j,
\tag{647.21}
\]

and

\[
\boxed{E'q_E-Eq_{E'}=c_2r.}
\tag{647.22}
\]

Thus the two `n`-side signs form a genuine two-Mobius affine correlation with nonzero determinant when `r!=0`. The `j`-length is approximately

\[
K/(ae)
\]

on a full physical `k` cell.

This is a sharper theorem interface than simply saying “four-point Chowla”: one can seek a theorem averaging these growing-coefficient two-point correlations over the physical `(E,r)` family while retaining the endpoint weight `mu(E)mu(E')` and the Fourier overlap.

---

## 7. Why current correlation theorems still do not attach

### 7.1 MRT averaged Elliott

Direct primary source: Matomaki--Radziwill--Tao, *An averaged form of Chowla's conjecture*, Theorem `elliott-thm`.

The theorem permits affine coefficients `a_j<=A` but its right side carries an explicit factor `A^2`, and it averages independent additive shifts `h_j` over a box. It does not provide a pointwise affine correlation theorem for a prescribed pair of growing linear forms.

There are two possible mappings, both failing:

1. In the original `(t,r)` coordinates the four forms are
   \[
   E_*+at,\ E_*+a(t+r),\ n_*-kt,\ n_*-k(t+r).
   \]
   One scalar `r` drives two linked shifts of sizes `ar` and `kr`. MRT's positive sum over independent shift variables gives no density factor when restricted to this linked line; moreover the physical additive shifts may exceed the `t`-length when `a` or `k` grows.
2. In the two-point representation (647.21), the affine coefficients are `E,E'`, of macroscopic H4 size. Taking `A>=max(E,E')` pays `A^2`, which is polynomial rather than logarithmic and overwhelms the desired arbitrary-log gain.

Pair-compressing the two endpoint signs to

\[
F_k(t)=\mu(E_*+at)\mu(n_*-kt)
\]

makes (647.11) an autocorrelation of `F_k`, but `F_k` is not multiplicative, so the multiplicative slot required by the theorem disappears.

**Verdict:** no source-legal G647 saving.

### 7.2 Tao--Teravainen quantitative Gowers uniformity

Primary source: Tao--Teravainen, *Quantitative bounds for Gowers uniformity of the Mobius and von Mangoldt functions*, arXiv:2107.02158.

Their higher-order Mobius uniformity is only doubly logarithmic,

\[
\|\mu\|_{U^k[N]}\ll (\log\log N)^{-c}
\]

for fixed `k>=2`. More decisively, the quantitative linear-equations theorem assumes the affine forms have pairwise linearly independent linear parts with fixed coefficient complexity.

The G647 forms in variables `(t,r)` have linear parts

\[
(a,0),\quad(a,a),\quad(-k,0),\quad(-k,-k).
\]

The first and third are proportional, and the second and fourth are proportional. Hence the printed finite-complexity hypothesis fails literally. The coefficients also grow with the H4 cell. No arbitrary-log four-Mobius estimate follows.

### 7.3 Tao--Teravainen current two-point natural theorem

Primary source: Tao--Teravainen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739v2.

The printed correlation theorem treats **two** 1-bounded multiplicative functions, small progression modulus and additive shifts `O(L^c)`, and natural averages only outside a common exceptional set of dyadic scales. Its displayed affine Liouville consequence has coefficients/intercepts bounded by a small power of `log N`.

G647 has growing coefficients `E,E'` in (647.21), an exact fixed Goldbach target, and a four-sign endpoint weight before reparametrization. A prescribed adversarial target cannot be assumed to avoid the theorem's exceptional scale set. No literal specialization yields (647.18).

### 7.4 Guo v3

Primary current source: Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3.

The current v3 is substantially stronger than old polylog-only descriptions: it gives sparse-exception results through stretched-log shifts, all fixed moments on sufficiently long shift windows, an arbitrary 1-bounded second sequence, and polynomial-window moment estimates. However the displayed correlation theorems are **harmonically weighted two-point shift theorems**.

For G647, pair compression again produces the nonmultiplicative sequence `F_k(t)`. If instead one chooses one individual Mobius factor as the distinguished multiplicative slot, the remaining product of three endpoint factors depends on the same shift `r`; it cannot serve as one fixed arbitrary sequence `b` across the shift averaging. The large dilations `a,k,E,E'` and the ordinary physical Fourier-overlap weight are also outside the literal theorem statement.

Thus Guo v3 has sufficient logarithmic *strength* in an imaginary perfect two-point match, but the actual coefficient/shift geometry does not match.

**Verdict:** no source-legal G647 saving.

---

## 8. Generic Fourier/large-sieve and dispersion no-go

The ratio frequencies satisfy on one smooth fiber

\[
|z_{t+r}-z_t|\asymp |r|/T.
\]

A continuous large sieve therefore has natural scale

\[
(T+L^D)\sum_t|b_t|^2\asymp T\sum_t|b_t|^2,
\]

because `T>>L^D` on the hard core. With unit-size coefficients this is `T^2`, exactly the unsaved square scale. The physical `m`-dependent Fourier kernels do not enlarge the frequency spacing.

Likewise, a positive Cauchy/dispersion step that erases either endpoint Mobius pair cannot subsequently reuse that pair's sign. The resulting large-sieve/Parseval norm returns the critical scale unless a new arithmetic estimate for the remaining pair sequence is inserted.

So the missing input is arithmetic, not an unexploited generic tau orthogonality.

---

## 9. Minimal successor theorem

G647 leaves two equivalent practical theorem targets.

### Integrated four-Mobius form

Prove (647.18) with the exact kernel (647.12), uniformly for all nested hard target-gcd states `de=Y^{o(1)}`, all exact target-coprime masks, and the fixed adversarial `c`.

### Growing-coefficient two-point form

Alternatively, prove enough average cancellation in

\[
\boxed{
\sum_j
\mu(q_E-Ej)\mu(q_{E'}-E'j)V_{E,E',r}(j),
\qquad
E'q_E-Eq_{E'}=c_2r,
}
\tag{647.23}
\]

when averaged over the exact physical `(E,r)` family, with `mu(E)mu(E')`, the Fourier-overlap kernel and all one-count selectors retained. The theorem must be uniform for coefficients `E,E'` of the actual H4 size, not merely fixed or polylogarithmic coefficients.

An arbitrary fixed negative power of `log N` relative to the natural aggregate scale is enough. No full Chowla conjecture is being requested.

---

## 10. Exact checker and provenance

`outputs/G647/checker.py` independently reports

```text
G647 integrated projector cases: 399, maxerr=1.776e-15
G647 linked affine/determinant cases: 21051
G647 unique-residue two-point reparametrizations: 21051
G647 exact mean-square scale cases: 126
G647 harmonic state-restoration cases: 698
G647 exact algebra/scale checks: PASS
```

The checks are diagnostic only; the displayed identities above have direct algebraic proofs.

Project inputs:

- Route287 SHA-256 `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`.
- Route294 SHA-256 `fd1b7d3dc8c66d5f5657c53649af486be6a3328f9da36aef144b442e0ef2f893`.
- Route278 SHA-256 `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`.
- G619 RESULT SHA-256 `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`.
- G629 RESULT SHA-256 `e7a0124c961d643b118e3a750a19b4ffc16b3ec90331c7e2f80b480ff243dafe` (read only after the Route294 identity had been independently reconstructed; used for comparison, with its superseded BV claim rejected under Route287).

Primary theorem sources directly audited:

- Matomaki--Radziwill--Tao author TeX SHA-256 `b2149e24446e3dc653bb646b25d44e2c7c955fd8b3ba1a9b720fa9166ca95c6e`.
- Tao--Teravainen arXiv:2107.02158 source archive SHA-256 `21ac9bdeb8785f61e4911d3c2156ab804d30bf39f08c043773e7945b67a93199`.
- Tao--Teravainen arXiv:2512.01739v2 source archive SHA-256 `d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7`.
- Guo arXiv:2608.23500v3 source archive SHA-256 `9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

---

## Bottom line

G647 independently confirms the only positive candidate component it was asked to verify:

\[
\boxed{
\text{actual tau integration removes the }h_\tau(1)\text{ hard-cell face.}
}
\]

After that removal, the surviving integrated packet is exactly a linked four-Mobius affine mean square with determinant `-c_2 r`. The new useful refinement is the unique-residue reparametrization (647.21)--(647.22), which exposes a genuine two-Mobius affine near-match but with physical, growing coefficients and a fixed adversarial determinant.

Current audited correlation and large-sieve theorems do not supply the required arbitrary-log saving. The target remains much weaker than generic four-point Chowla: only the exact physical average (647.18), or its growing-coefficient two-point reformulation (647.23), is needed.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
