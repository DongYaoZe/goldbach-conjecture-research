# G784 RESULT — H4 matched long exceptional actual-conductor contour theorem

Date: 2026-09-01  
Durable logical session: `s_ac07348adf592721281bd458`

## Verdict

**POSITIVE ROWWISE ACTUAL-CONDUCTOR EXTRACTION THEOREM + SHARPER CONDUCTOR/LENGTH CORRIDOR. H4 and Goldbach remain OPEN.**

G784 keeps the hostile-certified matched exceptional branch of G732 and uses the **actual primitive exceptional conductor** `q_*`, not the global synchronization cutoff `T_{N,A}`, in the third `v`-contour analysis. The main new input is the current explicit Deuring--Heilbronn theorem of Benli--Goel--Twiss--Zaman applied at modulus `q_*` to the same exceptional zero `beta_*`.

Write

\[
L:=\log N,\qquad \ell:=\log L,\qquad \delta_*:=1-\beta_*.
\]

For a fixed Mellin height `H=L^D` define

\[
D_*:=10\log q_*+\log(2H)+107.
\tag{784.1}
\]

The inherited H4 exceptional depth and conductor ceiling imply

\[
\delta_*D_*\ll_A L^{-23/100},
\tag{784.2}
\]

so, for sufficiently large `N`, the actual-conductor Deuring--Heilbronn theorem gives a zero-free strip for **all other zeros of the same** `L(s,\chi_*)` of width

\[
\eta_*:=
\frac{\log\!\bigl(1/(16\delta_*D_*)\bigr)}{D_*}
\gg_A \frac{\ell}{D_*}.
\tag{784.3}
\]

A contour cannot spend all of this width blindly: convexity bounds for `L(s,chi_*)` and the target-coprime Euler factor become expensive if one moves too far left. The source-safe rowwise displacement is instead

\[
\boxed{
\Delta_*:=c_0\min\!\left\{\frac1\ell,\frac{\ell}{D_*}\right\}
}
\tag{784.4}
\]

with a sufficiently small absolute `c_0>0` (after fixing the project constants). Then `20\Delta_*<\eta_*` for all sufficiently large `N`, and the whole rectangle used below contains no zero of `L(s,chi_*)` except `beta_*`.

For every **Mellin-admissible physical long row** `J=J_{h,\lambda,\tau}` supported on `v\asymp V` whose fixed-order smooth Mellin seminorms are bounded by a fixed power of `L`, one obtains

\[
\boxed{
\begin{aligned}
&\sum_{\substack{v\ge1\\(v,C)=1}}
\mu(v)\chi_*(v)J(v)\\
&\quad=
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}
\int_0^\infty J(v)v^{\beta_*-1}\,dv
+O_A\!\left(\mathcal S_J V^{\beta_*}L^{-A}\right),
\end{aligned}}
\tag{784.5}
\]

provided

\[
\boxed{
\log V\ge C_{A,D,B_J}\bigl(\ell^2+\log q_*\bigr).
}
\tag{784.6}
\]

Here

\[
G_C(s)=\prod_{p\mid C}(1-\chi_*(p)p^{-s})^{-1}
\]

is exactly G732's corrected target-coprime factor, `\mathcal S_J` is the natural row size in the Mellin seminorm hypothesis, and `B_J` is the fixed polylogarithmic seminorm exponent. Equation (784.5) is a genuine localized third-pole theorem on this corridor, not merely a global Dirichlet-series residue template.

Thus the fixed-log **remainder is deleted after extracting the corrected residue** whenever the physical long row satisfies (784.6). The residue itself is generally **not deleted**: `G_C(beta_*)>0`, `1/L'(beta_*,chi_*)\ll1`, and no exact sign cancellation of the matched residue is available.

Since every physical long block satisfies only

\[
\log V=O_A(\ell^4),
\tag{784.7}
\]

the strongest possible consequence of this architecture is the new order-of-magnitude conductor frontier

\[
\boxed{
\log q_*=O_A(\ell^4)
}
\tag{784.8}
\]

for sufficiently long rows. This improves G732's ordinary actual-conductor Landau--Page design frontier `log q_*=O_A(ell^3)` by one power of `ell`, but does not cover the full synchronized range `log q_*\ll L^{1/2}`.

A second useful scalar repair is also proved: uniformly for the material physical frequency `|tau|\le L^{D_\tau}`,

\[
\boxed{
|L'(\beta_*-2i\tau,\chi_*)|\le L^{O_{D_\tau}(1)}.
}
\tag{784.9}
\]

Together with G732's `1/L'(beta_*,chi_*)\ll1`, the derivative ratio in the matched double/triple residue costs only a fixed power of `L`; it is not a new super-polynomial obstruction on the rowwise corridor.

No target averaging is used. No physical Möbius, `kappa`, root-number, parity, or one-count sign is discarded and then reused.

---

## 1. Certified matched-long starting point

G784 uses frozen/hash-validated G732 and its hostile-certified G716 ancestry. On a matched physical term

\[
\xi=\eta=\chi_*,\qquad
r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}.
\tag{784.10}
\]

With

\[
u=hv,\qquad
g_h=ht_h,\qquad
t_h=(B,C/h),\qquad
a_h=B/t_h,\qquad
c_h=C/(ht_h),
\]

the exact physical sign identity is

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{784.11}
\]

There is no independent `mu(h)` sign left to spend.

After the projector and long-`n` exceptional residues are legally extracted, the moving third direction is the explicit physical `v` sum with coefficient

\[
\mu(v)\chi_*(v),\qquad (v,C)=1,
\]

while the literal endpoint, dyadic/factor/ratio localizers, `h`, and physical `tau` dependence remain inside a row weight `J_{h,lambda,tau}(v)`.

The completed bare Dirichlet series is exactly

\[
F_C(s)=\sum_{(v,C)=1}\frac{\mu(v)\chi_*(v)}{v^s}
=\frac{G_C(s)}{L(s,\chi_*)},
\tag{784.12}
\]

and, because `beta_*` is simple,

\[
\boxed{
\operatorname*{Res}_{s=\beta_*}F_C(s)
=\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}.
}
\tag{784.13}
\]

G732 also proves `G_C(beta_*)>0` and, from the primary Tao--Teräväinen local Siegel-zero argument,

\[
\frac1{L'(\beta_*,\chi_*)}\ll1.
\tag{784.14}
\]

**Classification:** frozen exact/project-certified input plus primary-source dependent scalar bound.

---

## 2. Why the actual conductor changes the zero geometry

Route357/G732 give, for fixed requested precision,

\[
q_*\le T_{N,A},\qquad
\log T_{N,A}=L^{1/2}+O_A(\ell^4),
\tag{784.15}
\]

and

\[
\delta_*\ll_A L^{-73/100}.
\tag{784.16}
\]

The primary Ford--Maynard--Tao Landau--Page lemma also gives for the exceptional conductor at the synchronized cutoff

\[
q_*\gg_A \frac{L}{\ell^2},
\tag{784.17}
\]

so `q_*>400000` for sufficiently large `N`.

Fix a **Mellin contour height**

\[
H=L^D,
\tag{784.18}
\]

where `D` is a fixed constant chosen later from the desired remainder accuracy and the row seminorm order. This Mellin height `H` is not the physical H4 frequency `tau`.

Set `D_*` by (784.1). From (784.15),

\[
D_*=O_A(L^{1/2}),
\]

hence (784.16) gives

\[
\delta_*D_*\ll_A L^{-23/100}.
\tag{784.19}
\]

In particular

\[
\beta_*>1-\frac1{10\log q_*}
\]

for large `N`.

Now apply Benli--Goel--Twiss--Zaman Corollary 1.1 at the **actual modulus `q_*`**, with vertical parameter `2H`. Since the primitive `chi_*` is itself a character modulo `q_*`, `beta_*` is a zero of their product `mathscr L_{q_*}`. Every other zero of `L(s,chi_*)` is an “other zero” of that product. Therefore every such zero with real part greater than `1/2` and height at most `2H` obeys

\[
\Re\rho<1-\eta_*,
\]

where (up to replacing `H` by `2H` inside harmless constants)

\[
\eta_*
=
\frac{\log(1/(16\delta_*D_*))}{D_*}.
\tag{784.20}
\]

By (784.19), for sufficiently large `N`,

\[
\log\frac1{16\delta_*D_*}
\ge c_A\ell,
\]

so

\[
\boxed{
\eta_*\gg_A\frac{\ell}{D_*}.
}
\tag{784.21}
\]

This is the key actual-conductor gain. G735 used Deuring--Heilbronn after embedding two labels in a global common modulus. G784 instead applies it to the **single exceptional L-function itself**, so the denominator is governed rowwise by `log q_*+log H`.

**Classification:** literature-dependent proved consequence of the current primary v3 source plus frozen H4 scales.

---

## 3. The usable displacement is smaller than the raw DH width

It would be incorrect to set the contour displacement equal to all of `eta_*`. Two analytic costs must remain at most fixed powers of `L`:

1. the target-coprime Euler correction `G_C(s)`;
2. upper bounds for `L(s,chi_*)` used to turn zero-freeness into a reciprocal bound.

Choose

\[
\Delta_*:=c_0\min\left\{\ell^{-1},\ell/D_*\right\}
\tag{784.22}
\]

with `c_0>0` sufficiently small. By (784.21), after shrinking `c_0` once,

\[
20\Delta_*<\eta_*.
\tag{784.23}
\]

The factor `ell/D_*` is not cosmetic: it guarantees

\[
\Delta_*\log(q_*H)\ll_D\ell,
\tag{784.24}
\]

which is exactly what keeps the convexity/Phragmen--Lindelof cost polynomial in `L`. The cap `1/ell` keeps the finite Euler factor under control uniformly in the fixed target `C`.

This is the source-safe correction to the naive idea “spend the whole Deuring--Heilbronn strip.”

**Classification:** proved theorem-design lemma.

---

## 4. Uniform target-coprime Euler-factor bound in the shifted strip

Let

\[
\sigma\ge1-20\Delta_*.
\]

Because `20Delta_* <= c/ell`, write `epsilon=1-sigma <= c/ell` with a sufficiently small fixed `c`. For every `p|C`,

\[
|1-\chi_*(p)p^{-s}|^{-1}
\le(1-p^{-\sigma})^{-1}.
\]

The H4 target parameter satisfies `C<=N`. Split prime divisors of `C` at `p=L^2`.

### Small target primes

For `p<=L^2`,

\[
p^{-\sigma}=p^{-1+\epsilon}
\le e^{2c}p^{-1}.
\]

Taking `c` small enough makes the local logarithm bounded by a constant multiple of `1/p`. For G784 no prime-number-theorem input is needed: the crude harmonic bound over all integers gives

\[
\sum_{\substack{p|C\\p\le L^2}}
-\log(1-p^{-\sigma})
\ll \sum_{n\le L^2}\frac1n
=O(\ell).
\tag{784.25}
\]

### Large target primes

There are at most

\[
\frac{\log C}{2\log L}\le\frac{L}{2\ell}
\]

prime divisors `p>L^2`, while

\[
p^{-\sigma}\le (L^2)^{-1+\epsilon}\ll L^{-2}.
\]

Thus their total logarithmic contribution is `o(1)`.

Consequently, uniformly in the fixed adversarial target,

\[
\boxed{
|G_C(s)|\le L^{O(1)}
\qquad
(\Re s\ge1-20\Delta_*).
}
\tag{784.26}
\]

In particular the corrected residue factor itself satisfies

\[
0<G_C(\beta_*)\le L^{O(1)}.
\tag{784.27}
\]

No target averaging enters this argument.

**Classification:** proved elementary lemma.

---

## 5. Reciprocal `L` bound on the actual-conductor contour

Define the exceptional zero removed function

\[
M_*(s):=\frac{L(s,\chi_*)}{s-\beta_*},
\tag{784.28}
\]

with the removable value `M_*(beta_*)=L'(beta_*,chi_*)`. The exceptional zero is simple, so this value is nonzero.

By (784.23) and the actual-conductor Deuring--Heilbronn theorem, `M_*` has no zeros in the rectangle

\[
\Re s\ge1-20\Delta_*,
\qquad |\Im s|\le 2H,
\tag{784.29}
\]

that is relevant to the deformation.

### 5.1 Polynomial upper bound

Benli--Goel--Twiss--Zaman's primary Phragmen--Lindelof lemma for primitive characters bounds `L(s,chi_*)` between the critical line and `1+eta`. Take their auxiliary `eta` to be comparable to `1/log(2q_*H)`. In the strip (784.29), its logarithmic cost is

\[
O\!\left(\Delta_*\log(q_*H)+\log\log(q_*H)
ight)
=O_D(\ell)
\]

by (784.24). Therefore

\[
|L(s,\chi_*)|\le L^{B_0(D)}
\tag{784.30}
\]

through a slightly enlarged rectangle. Cauchy's estimate on disks of radius comparable to `Delta_*`, together with

\[
\Delta_*^{-1}\ll_A L^{1/2},
\tag{784.31}
\]

then gives

\[
|M_*(s)|\le L^{B_1(D)}
\tag{784.32}
\]

in the inner rectangle.

### 5.2 One right-hand lower anchor

For each fixed `|t|<=H`, take

\[
s_R=1+4\Delta_*+it.
\]

Absolute convergence of `1/L` for `Re(s)>1` gives

\[
\frac1{|L(s_R,\chi_*)|}
\le\zeta(1+4\Delta_*)
\ll 1+\Delta_*^{-1}.
\tag{784.33}
\]

Also `|s_R-beta_*|<=H+2`. Hence

\[
\frac1{|M_*(s_R)|}
=\frac{|s_R-\beta_*|}{|L(s_R,\chi_*)|}
\le L^{B_2(D)}.
\tag{784.34}
\]

### 5.3 Transport the lower bound across the zero-free disk

For each `t`, choose a disk of radius a fixed multiple of `Delta_*` lying inside (784.29) and containing both `s_R` and

\[
s_L=1-\Delta_*+it.
\]

Because `M_*` is zero-free there, an analytic branch of `g=log M_*` exists. The upper bound (784.32) says `Re g<=B_1 ell`; the anchor (784.34) says `Re g(s_R)>=-B_2 ell`. Apply the Harnack/Borel--Caratheodory inequality to the nonnegative harmonic function `B_1 ell-Re g` on that fixed-ratio disk. The ratio of radii is absolute, so

\[
\Re g(s_L)\ge-B_3(D)\ell.
\]

Thus

\[
\frac1{|M_*(1-\Delta_*+it)|}
\le L^{B_3(D)}.
\tag{784.35}
\]

Finally, (784.16), (784.21), and (784.22) give

\[
\delta_*=o(\Delta_*),
\tag{784.36}
\]

so the distance from the shifted line to `beta_*` is at least `Delta_*/2` for large `N`. Combining (784.28), (784.31), and (784.35),

\[
\boxed{
\frac1{|L(1-\Delta_*+it,\chi_*)|}
\le L^{B_4(D)}
\qquad(|t|\le H).
}
\tag{784.37}
\]

This is the needed rowwise reciprocal bound. It is **not** imported as a nonexistent H4 theorem; it is proved from the primary actual-conductor zero repulsion, the primary primitive-character upper bound, Euler-product anchoring to the right of `1`, and elementary complex analysis.

**Classification:** proved analytic lemma, literature-dependent only through the explicitly named primary zero-repulsion and upper-bound inputs.

---

## 6. Localized Mellin theorem

Let `J(v)` be supported on `[V,2V]`, with `V>=2`. For an integer `K>=2`, define a row size `mathcal S_J` so that uniformly for the required derivatives

\[
\int_0^\infty
|(v\partial_v)^jJ(v)|\,dv
\le \mathcal S_J V L^{B_J},
\qquad 0\le j\le K,
\tag{784.38}
\]

where `B_J` is fixed. This is the precise “Mellin-admissible” hypothesis. Repeated integration by parts gives, in the strip used below,

\[
|\widehat J(\sigma+it)|
\ll_{K}\mathcal S_J L^{B_J}V^{\sigma}(1+|t|)^{-K},
\tag{784.39}
\]

where

\[
\widehat J(s)=\int_0^\infty J(v)v^{s-1}\,dv.
\]

Start Mellin inversion on

\[
\sigma_0=1+1/\log V.
\]

On this line (784.12) is absolutely convergent, and

\[
\sum_{(v,C)=1}\mu(v)\chi_*(v)J(v)
=
\frac1{2\pi i}
\int_{(\sigma_0)}
\frac{G_C(s)}{L(s,\chi_*)}\widehat J(s)\,ds.
\tag{784.40}
\]

Truncate at height `H=L^D` and deform the rectangle to

\[
\sigma_1=1-\Delta_*.
\]

By (784.23), the only crossed pole is `beta_*`; its residue is exactly

\[
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}\widehat J(\beta_*).
\tag{784.41}
\]

The left vertical integral is bounded using (784.26), (784.37), and (784.39):

\[
\ll
\mathcal S_J V^{1-\Delta_*}L^{B_5(D,B_J)}.
\tag{784.42}
\]

Since `delta_*=o(Delta_*)`,

\[
V^{1-\Delta_*}
\le V^{\beta_*}\exp\!\left(-\frac12\Delta_*\log V\right).
\tag{784.43}
\]

On the initial vertical tails and horizontal pieces, repeated Mellin integration by parts gives `H^{-K}`. Taking `K,D` as fixed sufficiently large constants depending on the requested `A` and `B_J` makes all these pieces

\[
O_A(\mathcal S_J V^{\beta_*}L^{-A}).
\tag{784.44}
\]

Therefore it suffices that

\[
\Delta_*\log V\ge C_{A,D,B_J}\ell.
\tag{784.45}
\]

From (784.22),

\[
\frac{\ell}{\Delta_*}
\ll_A
\max\{\ell^2,D_*\},
\]

and `log H=D ell` is absorbed by `ell^2`. Thus the clean sufficient row corridor is precisely

\[
\boxed{
\log V\ge C_{A,D,B_J}(\ell^2+\log q_*).
}
\tag{784.46}
\]

Substitution into (784.40)--(784.44) proves (784.5).

**Classification:** `proved_lemma` for the stated smooth localized row class.

---

## 7. Attachment to the literal H4 matched row

G732 already identified the post-double-residue long object as a literal `h,v,lambda,tau` row, not a freely completed Euler product. G784 does not undo that guardrail.

For fixed `(h,lambda,tau)`, define `J_{h,lambda,tau}(v)` to be the complete remaining `v` weight after the `x` integration in G732, including the positive affine endpoint, dyadic/factor/ratio localizers, and one-count coefficient. Then (784.5) applies **rowwise** whenever that physical cell has the seminorm property (784.38) uniformly.

The inherited smooth long-cell framework is designed to provide such fixed-polylog Mellin seminorms after ordinary subdivision. However, G784 does **not** claim that a hard unsmoothed breakpoint may be ignored: if a particular physical cell has a non-smooth moving endpoint, it must first be split/localized so that (784.38) is genuinely verified. The theorem is not permission to replace an arbitrary finite physical block by its global Euler product.

After applying (784.5), the main term is the corrected G732 third residue, with no missing target-coprime factor:

\[
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}
\int J_{h,\lambda,\tau}(v)v^{\beta_*-1}\,dv.
\tag{784.47}
\]

Multiplying this by G732's already extracted projector/`n` factors gives exactly the corrected triple-residue integrand, including `G_C(beta_*)`.

**Classification:** proved rowwise attachment under an explicit seminorm interface; no unproved whole-aggregate promotion.

---

## 8. New bound for the shifted numerator `L'(beta_*-2i tau,chi_*)`

G732 correctly warned that `1/L'(beta_*,chi_*)\ll1` alone does not control the shifted numerator

\[
L'(\beta_*-2i\tau,\chi_*).
\]

For the material H4 range `|tau|<=L^{D_tau}`, this scalar can nevertheless be bounded by a fixed power of `L`.

Let

\[
X_\tau:=3q_*(2+|\tau|),
\qquad r:=c/\log X_\tau
\]

with small fixed `c`. On the circle of radius `r` around `beta_*-2i tau`, the primitive-character Phragmen--Lindelof bound from the Benli source has exponent cost

\[
O(r\log X_\tau+\delta_*\log X_\tau+\log\log X_\tau)=O_A(\ell),
\]

because `delta_* log q_*=o(1)` at the synchronized H4 scale. Hence

\[
|L(s,\chi_*)|\le L^{O_{D_\tau}(1)}
\]

on that circle. Cauchy's derivative estimate gives

\[
|L'(\beta_*-2i\tau,\chi_*)|
\ll r^{-1}L^{O_{D_\tau}(1)}
=L^{O_{D_\tau}(1)}.
\tag{784.48}
\]

Combining with (784.14),

\[
\left|
\frac{L'(\beta_*-2i\tau,\chi_*)}
{L'(\beta_*,\chi_*)^m}
\right|
\le L^{O_{D_\tau,m}(1)}
\qquad(m=2,3).
\tag{784.49}
\]

Thus this scalar does not destroy an arbitrary fixed logarithmic saving if the contour parameters are chosen with enough slack.

**Classification:** proved analytic scalar lemma from a directly read primary upper-bound theorem plus G732's primary derivative lower bound.

---

## 9. Conductor corridor and what is actually removed

The proved sufficient condition (784.46) has a transparent form:

\[
\boxed{
V\ge \exp(C_A\ell^2)\,q_*^{C_A}
}
\tag{784.50}
\]

with constants also depending on the fixed row seminorm budget and chosen Mellin height exponent.

Therefore:

- **low/medium actual conductor + genuinely long physical `v` row:** the corrected exceptional third residue is rigorously extractable and the remaining third-contour error is `L^{-A}`;
- **row too short:** keep the finite/localized exceptional `v` sum explicit; no continuous third-residue shortcut is justified;
- **actual conductor too large relative to `V`:** this contour architecture gives no fixed-log remainder;
- **inside the corridor, the residue is not deleted.** `G_C(beta_*)>0`, the reciprocal derivative is bounded rather than zero, and the inherited sign ledger provides no universal annihilation.

At the largest physical length `log V=O_A(ell^4)`, (784.46) permits at best

\[
\log q_*\le c_A\ell^4
\]

for the rows with enough length. This is a strict improvement over the G732 standard-width design threshold `O_A(ell^3)`, because Deuring--Heilbronn supplies an additional factor `ell` in the usable actual-conductor zero separation before convexity costs are imposed.

But the synchronized family still allows

\[
\log q_*\asymp L^{1/2},
\]

far outside this corridor. Therefore no uniform matched-long theorem over every H4 exceptional state is proved.

---

## 10. Why this does not solve H4

Three obstructions remain after G784.

1. **High actual conductor.** If `log q_*` greatly exceeds the physical `log V`, even the DH-enhanced rowwise contour cannot buy a fixed logarithm while keeping the reciprocal/convexity costs under control.
2. **Short/finitely localized `v`.** Such rows still have no third continuous pole theorem; G709's/G732's finite exceptional main remains explicit.
3. **Residue cancellation.** In the corridor, G784 extracts the corrected matched triple residue; it does not show that the resulting signed `h,lambda,tau` aggregate is small. The residue is a real surviving main functional.

Thus G784 advances the theorem wall from

> “no certified actual-conductor third contour”

to

> “certified third contour on every smooth row satisfying `log V >= C_A((loglog N)^2+log q_*)`; high-conductor and short-row residues remain.”

That is meaningful structural progress, not a proof of binary Goldbach.

---

## 11. Primary-source ledger

Primary sources read directly and cached under `outputs/G784/sources`:

1. **Benli--Goel--Twiss--Zaman**, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, current arXiv `2410.06082v3` source archive downloaded 2026-09-01.  
   Archive SHA-256: `F619F61AD7A9EC4F21CEE3EE462E17646C48994740B2B089EB5CACAFD9E83E0C`.  
   Extracted `main-arxiv-v3.tex` SHA-256: `01059A1A6BAADF97F740F2DFDF5651B4ADD5A796F35C38AC7484EBDAD4B4012F`.  
   Used positively for Corollary 1.1 with exact constants `10,1,107,1/16` and for the primitive-character Phragmen--Lindelof/convexity bound.
2. **Tao--Teräväinen**, cached `sieve.tex`, SHA-256 `C5D099FA00638E27E4AD3AD6702EE328322E36E5BE392539953BD447E99B2D93`.  
   Used for the local Siegel-zero estimate `1/L'(beta_*,chi_*)<<1` already certified by G732.
3. **Ford--Maynard--Tao**, cached Landau--Page text, SHA-256 `91CB1390B7C85026C973D27BF1CA890029E0C9D3B94EA05565F6295069398803`.  
   Used for the synchronized exceptional-conductor lower bound and standard uniqueness background.

Frozen/hash-validated project evidence checked directly:

- G732 RESULT SHA-256 `21AB2B62A68B8891E43F697C8119D390AF3631E4F0F7952ECE7AABCC64D34258`;
- G735 RESULT SHA-256 `706AA72EA527BB782D3DF9E5C417A4D11BD38AD5561BBA56612D608EC4499832`;
- hostile G716 RESULT SHA-256 `C6F9858CD531ADFE7C9A28BB8800CA581E83F5E3CE00A88F0DBCFEF98E265371`;
- Route357 SHA-256 `830CFB331F0B9A01C9CDC85348E4B4928364E5B431C805BC9CBCBAF15EFA27E0`;
- Route278 SHA-256 `38E4D89BEA102DA4ED496C7A4A9B89406EE570A193298C2A1EB09937998B312A`.

No withdrawn/corrected result is used positively.

---

## 12. Claim-status ledger

| Claim | G784 status |
|---|---|
| corrected third factor `G_C(s)/L(s,chi_*)` | frozen G732 exact input |
| corrected residue `G_C(beta_*)/L'(beta_*,chi_*)` | frozen G732 exact input |
| physical sign `mu(hv)mu(g_h)=mu(v)mu(t_h)` | hostile/frozen exact input |
| `1/L'(beta_*,chi_*)<<1` | primary-source dependent certified input |
| actual-`q_*` DH zero repulsion for all other zeros of same `L` | **PROVED application of current primary source** |
| usable width `Delta_* ~ min(1/ell,ell/D_*)` | **PROVED** |
| `G_C(s)<=L^{O(1)}` on usable strip | **PROVED** |
| `1/L(1-Delta_*+it,chi_*)<=L^{O(1)}` to height `H=L^D` | **PROVED** |
| rowwise localized Mellin extraction with fixed-log remainder | **PROVED under explicit smooth seminorm hypothesis** |
| sufficient corridor `log V >= C_A(ell^2+log q_*)` | **PROVED** |
| maximum-length frontier `log q_*=O_A(ell^4)` | **PROVED scale consequence / only where rows are long enough** |
| shifted numerator `L'(beta_*-2itau,chi_*)` is fixed-polylog on material `tau` | **PROVED** |
| corrected matched residue vanishes | **NO** |
| every physical long row automatically satisfies the seminorm interface without subdivision | **NOT CLAIMED** |
| high-conductor matched long branch deleted | **NO / OPEN** |
| short exceptional branch deleted | **NO / OPEN** |
| whole matched long aggregate after residue extraction | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Bottom line

G784 supplies the missing **rowwise actual-conductor contour theorem** on a nontrivial conductor/length corridor. The point is not merely to replace `T_{N,A}` by `q_*` in a Landau--Page formula. The exceptional zero itself repels every other zero of its own `L`-function, and after simultaneously capping the shift to control the target Euler product and convexity growth, one may take

\[
\Delta_*\asymp
\min\left\{\frac1{\log\log N},
\frac{\log\log N}{\log q_*+\log H}\right\}.
\]

This yields a genuine fixed-log third-residue extraction whenever

\[
\boxed{
\log V\ge C_A\left((\log\log N)^2+\log q_*\right).
}
\]

The extracted main is exactly G732's corrected

\[
\boxed{
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}
}
\]

residue, with the literal physical row weight retained. At maximum physical `V`, the architecture can reach `log q_*=O_A((loglog N)^4)`, improving the previous `O_A((loglog N)^3)` standard-width design frontier. It still misses the much larger synchronized conductor range and does not cancel the residue.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
