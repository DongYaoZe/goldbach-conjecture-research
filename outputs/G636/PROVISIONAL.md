# G636 BLIND PROVISIONAL — integrated h_tau(1) face is a boundary divisor atom, not a balanced Type-II face

Date: 2026-08-31
Blindness fence: written before reading `outputs/G629`, Route294, Route298, or syntheses derived from them.

## Provisional verdict

**PASS candidate for deletion of the integrated `h_tau(1)=1` face from every maintained balanced hard H4 Type-II factor cell, with an important interpretation repair. No whole-H4 claim. Goldbach remains OPEN.**

The pointwise identity

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,
\qquad h_\tau(1)=1,
\]
contains the literal pointwise face

\[
\Lambda_\tau(M)=\Lambda(M)M^{i\tau}.
\]

This face is indeed hard if `tau` is frozen. However the physical H4 object is not a pointwise `tau` value; it is the exact ratio-Fourier reconstruction of one physical factor cell. After that integration, the `h_tau(1)` face projects to one boundary divisor state only.

## 1. Exact physical Fourier convention

For the original physical factorization

\[
m=kE_{\rm phys},
\qquad z=\log(k/E_{\rm phys}),
\]
write the smooth cell weight as `F_m(z)` and use

\[
\widehat F_m(\tau)=\frac1{2\pi}\int_{\mathbb R}F_m(z)e^{-i\tau z}\,dz,
\qquad
F_m(z)=\int_{\mathbb R}\widehat F_m(\tau)e^{i\tau z}\,d\tau.
\]

Thus

\[
\mathcal P_{q,\mathrm{cell}}(m)
=\int_{\mathbb R}\widehat F_m(\tau)\mathcal P_q^{(\tau)}(m)\,d\tau.
\]

No `1/\tau` singularity occurs.

## 2. Insert the hostile-certified all-tau primitive collapse

On a heavy H4 row write

\[
q=ga,\qquad C=gc,\qquad m=C-qn=gM,\qquad (a,c)=1,
\]
with `g=(q,C)`. Route261 gives, on the nonzero surviving row,

\[
\mathcal P_q^{(\tau)}(gM)
=\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M)
\]
(up to the exact squarefree/coprimality indicators, which are retained).

In physical factors this is exactly the substitution

\[
E_{\rm phys}=gE',\qquad kE'=M.
\]

## 3. Integrate only the `h_tau(1)` face

The `b=1` term in

\[
\mathcal P_1^{(\tau)}(M)=\sum_{ab=M}\Lambda(a)a^{i\tau}h_\tau(b)
\]
is

\[
\Lambda(M)M^{i\tau}.
\]

After restoring the primitive-collapse phase, its full physical Fourier integral is

\[
\begin{aligned}
I_{h=1}(gM)
&=\mu(g)\Lambda(M)
\int_{\mathbb R}\widehat F_{gM}(\tau)
\left(\frac{M}{g}\right)^{i\tau}\,d\tau\\
&=\boxed{\mu(g)\Lambda(M)
F_{gM}\!\left(\log\frac{M}{g}\right)}.
\end{aligned}
\]

This is exact Fourier inversion, with no estimate.

Now solve the physical factor equations corresponding to this evaluation point:

\[
kE_{\rm phys}=gM,
\qquad
\frac{k}{E_{\rm phys}}=\frac{M}{g}.
\]

Multiplying gives `k^2=M^2`, hence `k=M`, and therefore

\[
\boxed{E_{\rm phys}=g.}
\]

Equivalently, after primitive collapse,

\[
\boxed{E'=1.}
\]

Therefore the integrated `h_tau(1)` face is precisely the original physical divisor boundary atom `E_phys=g=(q,C)`, not a generic prime face distributed through the balanced Type-II factor region.

## 4. Absence from maintained balanced hard Type-II cells

The maintained primitive H4 Type-II cells after Route278/287 have a dyadic primitive divisor scale

\[
E'\asymp E_0,
\qquad E_0>Y^{1/2}(\log N)^{-B}
\]
(on the strict hard side of the Type-I root-minus-log gate), with macroscopic `Y`.

For sufficiently large `N`, this compact dyadic support is disjoint from `E'=1`. Hence

\[
F_{gM}\!\left(\log\frac{M}{g}\right)=0
\]
identically on every maintained balanced hard Type-II cell.

Thus the **full** integrated `h_tau(1)` contribution of each such cell is exactly zero before any use of Möbius cancellation.

This does not contradict the pointwise tau-gauge no-go: pointwise in `tau`, the prime face is present and hard. The deletion uses the actual physical Fourier integral and the factor-cell support, precisely the information lost by a coefficient-uniform pointwise theorem.

## 5. Punctured-band restoration

Route278 discards the central and far Fourier regions and maintains only

\[
L^{-J}\le |\tau|\le L^D.
\]

For the `h_tau(1)` face one can bound the omitted pieces directly, without borrowing cancellation from other `h_tau` faces.

Central window:

\[
|\tau|\le L^{-J}.
\]
Since `|Lambda(M)|<=log M` and the legal mixed seminorm ledger gives `|Fhat|<=L^{C}`, the physical one-count restoration gives

\[
I_{h=1,\,central}=O_A(XYL^{-A})
\]
for `J` chosen with enough spare logarithms.

Far tail:

\[
|\tau|>L^D.
\]
Repeated integration by parts in the ratio variable gives

\[
|\widehat F_m(\tau)|\ll_R L^{C_R}(1+|\tau|)^{-R},
\]
so the same physical one-count and `Lambda(M)` bound give

\[
I_{h=1,\,tail}=O_A(XYL^{-A})
\]
for fixed sufficiently large `R,D`.

Because the full integrated hard-cell face is exactly zero,

\[
I_{h=1,\,punctured}
=-I_{h=1,\,central}-I_{h=1,\,tail}
=\boxed{O_A(XYL^{-A})}.
\]

Hence truncation to the punctured band converts exact full-integral absence into arbitrary-logarithmic negligibility, not into a new hard prime theorem.

## 6. Endpoint and support guardrails

The statement is support-sensitive. It applies to maintained balanced hard factor cells whose primitive divisor support excludes `E'=1`. It must not be promoted to every H4 factor cell.

If a boundary/Type-I cell contains `E'=1`, the evaluation need not vanish. In original variables that is exactly `E_phys=g`. Such cells belong to the small-divisor/boundary side, not the maintained balanced hard Type-II family.

No cancellation between different physical factor cells is used: the evaluation is cellwise.

## 7. Target-gcd descent

Route287 starts from the primitive row

\[
kE'+an=c
\]
and sets

\[
d=(E',c),\qquad e=(k,c/d).
\]

The integrated `h_tau(1)` state has `E'=1`, hence necessarily

\[
d=1.
\]
It therefore never enters a maintained hard state with `E'\asymp E_0\gg1`; subsequent `(d,e)` descent cannot resurrect it. In original variables the same statement is `E_phys=g` throughout.

The target-gcd descent is thus compatible with, but not needed to create, the deletion.

## 8. Classification

- exact Fourier evaluation of the `h_tau(1)` face: **proved lemma**;
- projection to original divisor `E_phys=g=(q,C)`: **proved lemma**;
- equivalent primitive divisor `E'=1`: **proved lemma**;
- full integrated face vanishes on every maintained balanced hard Type-II cell: **proved from compact support**;
- punctured-band face is arbitrary-log negligible after direct central/tail restoration: **proved component estimate using hostile-certified smooth one-count infrastructure**;
- pointwise prime face absent for each tau: **FALSE**;
- all H4 cells delete the face: **FALSE**;
- whole H4 / Goldbach: **OPEN**.

## Blind provisional bottom line

\[
\boxed{
\text{physical integration maps }h_\tau(1)=1
\text{ to }E_{\rm phys}=g\;(E'=1),
\text{ outside every maintained balanced hard Type-II cell.}
}
\]

Therefore the punctured hard Type-II theorem need not control this prime face separately; after exact full-integral support cancellation and restoration of the omitted Fourier windows, it contributes only `O_A(XY log^{-A}N)`.

No whole-H4 theorem follows. Goldbach remains OPEN.
