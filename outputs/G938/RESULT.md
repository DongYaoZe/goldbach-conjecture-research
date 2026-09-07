# G938 RESULT — Möbius covariance on the M2 top collar: exact active-mode diagonalization and an anti-equidistribution barrier

Date: 2026-09-01 (+08:00)

## Verdict

\[
\boxed{\textbf{NEW EXACT COVARIANCE DIAGONALIZATION / NO ONE-LOG CLOSURE}}
\]

G938 attacks the literal remaining M2 top collar at the only stage where the physical incidence-modulus sign is still linear.  The task was to obtain one genuine negative logarithm if possible, not another critical positive estimate.

No such logarithm is proved.  Instead G938 proves a sharper structural obstruction and a more precise successor theorem.

On the hostile-certified active decomposition, for odd squarefree active modulus `x`, write

\[
\delta_p(M):=1_{p\mid M}-\frac1{p-1},
\qquad
\Delta_x(M):=\prod_{p\mid x}\delta_p(M).
\tag{0.1}
\]

Then, on a complete reduced-residue model with fixed units `N,C`, the different active modes are **exactly orthogonal**:

\[
\boxed{
\frac1{\phi([x,y])}
\sum_{r\bmod [x,y]}^{*}
\Delta_x(N-Cr)\Delta_y(N-Cr)
=
1_{x=y}\,\kappa(x),
}
\tag{0.2}
\]

where

\[
\boxed{
\kappa(x):=\prod_{p\mid x}\frac{p-2}{(p-1)^2}.
}
\tag{0.3}
\]

Combining (0.2) with the exact G789 active-subset expansion gives a complete-unit diagonalization of an arbitrary finite signed centered modulus family.  If

\[
C_D(M):=1_{D\mid M}-\frac1{\phi(D)}
\tag{0.4}
\]

and

\[
S(r):=\sum_{D\in\mathcal D}\mu(D)a_D C_D(N-Cr),
\tag{0.5}
\]

then, after writing `D=xy` with `x>1`, one has exactly

\[
S(r)
=
\sum_{x>1}\mu(x)\Delta_x(N-Cr)
\underbrace{
\sum_{y:(x,y)=1\atop xy\in\mathcal D}
\frac{\mu(y)a_{xy}}{\phi(y)}
}_{=:B_x},
\tag{0.6}
\]

and therefore on any common complete unit modulus,

\[
\boxed{
\mathbb E^{*}|S|^2
=
\sum_{x>1}\kappa(x)|B_x|^2.
}
\tag{0.7}
\]

This is the principal new exact theorem of G938.

Its consequence for the literal **full-active face `y=1`** is especially sharp:

\[
\boxed{
\mathbb E^{*}
\left|
\sum_{d}\mu(d)a_d\Delta_d(N-Cr)
\right|^2
=
\sum_d\kappa(d)|a_d|^2.
}
\tag{0.8}
\]

The exterior `mu(d)` has completely disappeared from the complete-density quadratic energy.  Thus a theorem saying only that the physical samples are close to uniformly distributed reduced residues cannot create the missing logarithm on this face: the uniform reference measure is already exactly the critical diagonal model.

More quantitatively, if a physical sampling measure is written as

\[
\nu=\nu_{\rm unif}+\nu^{\circ}
\tag{0.9}
\]

on a finite common unit model, then for the full-active signed packet

\[
\sum_r\nu(r)|S(r)|^2
=
D_0+E,
\tag{0.10}
\]

where

\[
D_0=M_0\sum_d\kappa(d)|a_d|^2
\tag{0.11}
\]

is the uniform diagonal scale and `E` is the centered sampling discrepancy.  To gain a factor `L^{-2\delta}` at the quadratic level one would need

\[
\boxed{
E\le -(1-L^{-2\delta})D_0.
}
\tag{0.12}
\]

A conventional small-discrepancy statement `|E|\ll L^{-\delta}D_0` instead gives `(1+o(1))D_0`; it cannot supply the desired gain.  Therefore a quadratic escape would require **systematic negative anti-correlation comparable in magnitude with the whole diagonal**, not ordinary equidistribution.

G938 also proves the whole-centered complete-unit pair covariance

\[
\boxed{
\mathbb E^{*}
C_d(N-Cr)C_e(N-Cr)
=
\frac1{\phi([d,e])}-\frac1{\phi(d)\phi(e)}
=
\frac{\phi((d,e))-1}{\phi(d)\phi(e)}.
}
\tag{0.13}
\]

Thus the complete-unit off-diagonal is a pure gcd-overlap kernel.  If

\[
d=ga,\qquad e=gb,\qquad (a,b)=1,\qquad (g,ab)=1,
\tag{0.14}
\]

on squarefree support, then

\[
\boxed{
\mu(d)\mu(e)=\mu(a)\mu(b).
}
\tag{0.15}
\]

The common gcd `g` itself carries **no Möbius sign at all** in the quadratic pair kernel.  Hence a gcd/shared-old style covariance theorem can gain from Möbius oscillation only through the coprime tails or through additional arithmetic dependence of the physical semiprime vectors; the shared overlap parameter by itself is not an oscillatory coordinate.

Finally, G938 proves that there is no purely pointwise central-divisor Möbius identity capable of giving a uniform logarithmic saving.  If `d=pq` is any odd squarefree product of two distinct primes and `M=d^2`, then the dyadic central shell `[d,2d)` contains exactly one squarefree composite divisor of `M`, namely `d`, and

\[
\sum_{D\mid M\atop d\le D<2d,\,D\ {
m sf,comp}}\mu(D)=\mu(d)=+1.
\tag{0.16}
\]

This is not a lower bound for the actual Goldbach physical family `M=N-jp_1p_2`; it is a rigorous no-go for any argument that hopes to extract the missing logarithm from the localized divisor Möbius identity **pointwise in an arbitrary integer `M`** without using the special physical averaging/coupling.

Putting these facts together with frozen G876/G927/G937 gives the sharpened conclusion:

- a positive per-level fourth-moment route is exhausted at its true diagonal floor;
- an orthogonal direct-sum level norm is sign-blind;
- complete-residue **equidistribution** of the coupled active packet is also sign-blind on the full-active face;
- pointwise localized divisor Möbius cancellation is false in general;
- therefore the clean remaining route is a genuinely **linear cross-level theorem before squaring**, or a much stronger indefinite covariance theorem whose negative off-diagonal cancels essentially the full diagonal.

A source-faithful sufficient theorem remains, schematically on the frozen G937 top packet,

\[
\boxed{
\sum_{d\asymp Q}^{\rm sf}
\mu(d)\,\rho_d
\sum_{k\asymp d/H}
W_d(k)
F_d^{\circ}(N\bar k)
\ll Q^2L^{-\delta}
}
\tag{0.17}
\]

for some fixed `delta>0` after the declared Route125/tensor/localizer restoration budget, uniformly for one fixed adversarial sufficiently large even `N`, with the exact legal descendant, lift, unit, one-count and external-sign chronology retained.  An equivalent full G789 active-collar theorem is acceptable, but it must gain the logarithm **before** the level family is converted to a positive norm.

No frozen project theorem and no theorem proved in G938 establishes (0.17).

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate

G938 uses only frozen/read-only/hash-valid sibling results positively.

Verified at the G938 gate:

```text
cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72  outputs/G740/RESULT.md
989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  outputs/G789/RESULT.md
6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c  outputs/G876/RESULT.md
a7f89ea04ec8343071527ff3a21eb520eaaf3837d3d4e6e2b6a75d53ee2704e3  outputs/G927/RESULT.md
efc76d90d4301907bad10ee35f80566e27b5dfaa0d4f641d985dbb7c45fde74f  outputs/G937/RESULT.md
```

At the same gate, G925, G929 and G931 were writable and lacked matching final sidecars.  They were read only as provisional comparison/planning material and are **not** used to prove any G938 statement.

No new external analytic theorem is used positively in G938.  The new promoted claims are exact finite CRT/Möbius identities and elementary consequences.  Frozen G740 contains its own already-audited literature dependency for a smooth conductor-only Mertens component; G938 does not re-import a new literature theorem from that source.

The target `N` is fixed and adversarial throughout.  No target average is used.

---

## 2. Maintained top-collar object and sign chronology

Frozen G789 gives the exact hostile-certified descendant state

\[
q=A t c v g w D,
\qquad
\Gamma=A v g,
\qquad
s=gw,
\qquad
j=\Gamma\ell,
\tag{2.1}
\]

with true incidence modulus `D` and exact centered factor

\[
\frac{\mu(A)\mu(t)\mu(v)\mu(w)}
{tc\,s\,\phi(v)\phi(w)}
\mu(D)
\left(
1_{D\mid N_A-vg\ell p_1p_2}-\frac1{\phi(D)}
\right).
\tag{2.2}
\]

The active-subset identity is

\[
\boxed{
\mu(D)C_D(M)
=
\sum_{xy=D\atop x>1}
\mu(x)\Delta_x(M)\frac{\mu(y)}{\phi(y)}.
}
\tag{2.3}
\]

The hard collar satisfies

\[
\Gamma x>JL^{-B},
\qquad
 tcwy\ll HL^B,
\tag{2.4}
\]

and contains the full-active face `y=1`.

Frozen G937 independently puts the literal top `v=1` packet into direct h-Poisson coordinates while keeping the physical `mu(d)` outside the short centered semiprime incidence.  Frozen G876 identifies the exact common physical cross-modulus matrix.  Frozen G927 proves that positive per-level fourth moments are exhausted at the true `P^2/L^2` diagonal floor once the Route125 `+L` factor is restored.

G938 uses none of the external Möbius signs after a positive norm.  Sections 3--7 below are exact algebra performed **before** any new positivity is invoked; Section 6 deliberately studies what happens if one subsequently compares with a complete positive quadratic average.

---

## 3. G938-A: complete-unit orthogonality of active modes

Let `x,y` be odd squarefree integers and put

\[
L_0=[x,y].
\]

Assume `(NC,L_0)=1`.  Average over the unit group `U_{L_0}`.

For one prime `p|L_0`, multiplication by `C` is a permutation of `U_p`, and exactly one unit residue `r` solves

\[
p\mid N-Cr.
\]

Therefore on `U_p`,

\[
\delta_p(N-Cr)
=
\begin{cases}
\dfrac{p-2}{p-1},&r\equiv N\bar C\pmod p,\\[6pt]
-\dfrac1{p-1},&\text{otherwise}.
\end{cases}
\tag{3.1}
\]

Its mean is exactly zero:

\[
\mathbb E_{U_p}\delta_p(N-Cr)=0,
\tag{3.2}
\]

and its mean square is

\[
\begin{aligned}
\mathbb E_{U_p}\delta_p(N-Cr)^2
&=
\frac1{p-1}
\left(
\frac{(p-2)^2}{(p-1)^2}
+(p-2)\frac1{(p-1)^2}
\right)\\
&=
\boxed{\frac{p-2}{(p-1)^2}}.
\end{aligned}
\tag{3.3}
\]

CRT makes the local coordinates independent under complete unit averaging.  If `x\ne y`, some prime belongs to their symmetric difference, and its local factor occurs to the first power; (3.2) kills the whole average.  If `x=y`, every local factor is squared and (3.3) multiplies.

This proves (0.2)--(0.3).

**Classification:** **NEW PROVED LEMMA**, exact CRT algebra.

---

## 4. G938-B: exact diagonalization of the signed active expansion

From G789 without the exterior `mu(D)`,

\[
C_D(M)
=
\sum_{xy=D\atop x>1}
\frac{\Delta_x(M)}{\phi(y)}.
\tag{4.1}
\]

For a finite squarefree family `D` and arbitrary coefficients `a_D`, multiply by `mu(D)=mu(x)mu(y)` and regroup by the active divisor `x`.  This gives (0.6) exactly.

Now choose any common squarefree multiple `L_*` of all moduli in the finite family and average over `U_{L_*}`.  The proof of Section 3 applies unchanged because each `Delta_x` depends only on the reduction modulo `x`.  Cross terms `x\ne x'` vanish, while the `x=x'` norm equals `kappa(x)`.  Hence

\[
\mathbb E_{U_{L_*}}|S|^2
=
\sum_{x>1}\kappa(x)|B_x|^2,
\]

which is (0.7).

The identity identifies exactly where the Möbius sign can still matter in the complete-unit quadratic model:

- the active sign `mu(x)` is squared away by orthogonality;
- only the passive-complement sum
  \[
  B_x=\sum_y\mu(y)a_{xy}/\phi(y)
  \]
  can retain cross-state Möbius interference.

On `y=1`, `B_x=a_x`, so no Möbius cancellation remains at all in the complete-unit quadratic energy.  This proves (0.8).

This does **not** say the physical linear form has no cancellation.  It says that replacing the physical sample by complete reduced-residue density and then taking a positive quadratic norm destroys precisely the cross-active sign that G938 is trying to exploit.

**Classification:** **NEW PROVED THEOREM**, exact finite algebra.

---

## 5. Whole-centered pair covariance and the gcd sign collapse

The active diagonalization has an equivalent direct formula before active expansion.

For odd squarefree `d,e`, let `L=[d,e]`.  Under `(NC,L)=1`,

\[
\mathbb E^*1_{d\mid N-Cr}=\frac1{\phi(d)},
\qquad
\mathbb E^*1_{e\mid N-Cr}=\frac1{\phi(e)}.
\tag{5.1}
\]

The two incidences hold simultaneously exactly when

\[
L\mid N-Cr,
\]

which occupies one reduced residue class modulo `L`.  Hence

\[
\mathbb E^*1_{d\mid N-Cr}1_{e\mid N-Cr}=\frac1{\phi(L)}.
\tag{5.2}
\]

Subtracting the principal means proves

\[
\mathbb E^* C_d C_e
=
\frac1{\phi(L)}-\frac1{\phi(d)\phi(e)}.
\tag{5.3}
\]

For squarefree `d,e`, with `g=(d,e)`,

\[
\phi([d,e])=\frac{\phi(d)\phi(e)}{\phi(g)},
\]

which yields (0.13).

Now write `d=ga`, `e=gb` with the coprimalities in (0.14).  Squarefreeness gives

\[
\mu(d)\mu(e)
=\mu(g)^2\mu(a)\mu(b)
=\mu(a)\mu(b).
\]

This proves (0.15).

Thus, in the natural complete-unit gcd covariance, the shared overlap coordinate `g` is positive and the Möbius oscillation is pushed entirely to the two coprime tails.  Any successful gcd-kernel theorem must use those tails or the special modulus dependence of the physical semiprime vectors; merely exposing the gcd overlap is not yet a logarithmic saving.

**Classification:** **NEW PROVED LEMMA**, elementary complete-unit probability + Möbius algebra.

---

## 6. G938-C: why ordinary equidistribution cannot be the missing quadratic theorem

This section is a theorem-interface consequence of Section 4, not an assumption that the actual physical samples are uniformly distributed.

Take a finite full-active family and a nonnegative sampling measure `nu` on a common unit group.  Write

\[
\nu(r)=\frac{M_0}{\phi(L_*)}+\nu^{\circ}(r),
\qquad
M_0:=\sum_r\nu(r),
\qquad
\sum_r\nu^{\circ}(r)=0.
\tag{6.1}
\]

Let

\[
S(r)=\sum_d\mu(d)a_d\Delta_d(N-Cr).
\]

Section 4 gives

\[
\frac1{\phi(L_*)}\sum_r^*|S(r)|^2
=\sum_d\kappa(d)|a_d|^2.
\tag{6.2}
\]

Therefore

\[
\sum_r\nu(r)|S(r)|^2
=
M_0\sum_d\kappa(d)|a_d|^2
+
\sum_r\nu^{\circ}(r)|S(r)|^2.
\tag{6.3}
\]

Set

\[
D_0=M_0\sum_d\kappa(d)|a_d|^2,
\qquad
E=\sum_r\nu^{\circ}(r)|S(r)|^2.
\]

If the goal is a quadratic gain

\[
D_0+E\le L^{-2\delta}D_0,
\]

then necessarily (0.12) holds:

\[
E\le -(1-L^{-2\delta})D_0.
\]

Thus a standard equidistribution theorem of the form

\[
|E|\le L^{-\delta}D_0
\]

is asymptotically in the wrong regime.  It proves the physical measure is close to the **critical** complete-density model; it does not make that model small.

This is the new anti-equidistribution barrier:

\[
\boxed{
\text{on the full-active face, a quadratic one-log theorem must produce near-diagonal-size negative correlation, not a small discrepancy from uniformity.}
}
\tag{6.4}
\]

The common modulus `L_*` is only a finite exact comparison device; G938 does not claim the physical variable fills a complete period of size `L_*`.  The conclusion is conditional on the architecture “replace the physical sample by a uniform main plus small discrepancy.”  It rules out that architecture as a source of the missing logarithm, not every possible cross-level theorem.

**Classification:** **NEW PROVED THEOREM-INTERFACE NO-GO**.

---

## 7. Pointwise central-divisor parity lock

One might instead avoid any quadratic average and hope that for every physical integer `M`, the localized divisor sum

\[
A_Q(M)=\sum_{d\asymp Q\atop d\mid M}^{\rm sf,comp}\mu(d)
\tag{7.1}
\]

is logarithmically small simply from Möbius cancellation among central divisors.

No theorem of that form can hold uniformly for arbitrary `M`.

Let `d=pq` with distinct odd primes `p,q` and put

\[
M=d^2=p^2q^2.
\]

The squarefree divisors of `M` are exactly

\[
1,p,q,pq=d.
\]

Among them the only squarefree composite divisor in `[d,2d)` is `d`.  Hence

\[
A_d(M)=\mu(d)=+1.
\]

This gives (0.16).

The construction is deliberately not advertised as a physical Goldbach counterexample: G938 does not prove that a value `N-jp_1p_2=d^2` occurs in the legal M2 box.  It proves only that **localized Möbius divisor cancellation cannot be a pointwise algebraic lemma independent of the physical semiprime family**.

**Classification:** **NEW PROVED NO-GO EXAMPLE**.

---

## 8. Relation to the frozen logarithmic frontier

### 8.1 G876

Frozen G876 proves that if levels remain orthogonal Hilbert blocks, `mu(d)` is a removable unitary block sign.  G938 adds a different statement: even after putting active moduli into a common complete unit residue model, the full-active `Delta_d` modes are exactly orthogonal, so the complete-density quadratic energy is again sign-blind.

The two no-go statements act at different stages:

- G876: orthogonal **level-space** vectorization is sign-blind;
- G938: complete-density **common-residue** quadraticization is sign-blind on `y=1`.

### 8.2 G927

Frozen G927 proves that the per-level positive fourth-moment route cannot beat the restored diagonal floor.  G938 shows that simply coupling levels and proving “good equidistribution” does not evade that floor either.  To beat it quadratically, the physical off-diagonal must be negative enough to cancel most of the diagonal.

### 8.3 G937

Frozen G937 identifies the direct top-shell linear object before positivity.  That coordinate survives all G938 no-go tests because it does **not** square the level family first.  It is therefore the preferred successor architecture.

### 8.4 G740

Frozen G740 already separates a smooth conductor-only principal mode from the genuinely hard target-dependent incidence.  G938 is consistent with that diagnosis: the new obstruction comes from the centered/hard active covariance, not from an unsummed smooth `mu/phi` baseline.

---

## 9. Sharp successor theorem

A useful successor must avoid all three exhausted architectures:

1. per-level positive fourth moment;
2. orthogonal direct-sum level norm;
3. uniform-main-plus-small-discrepancy quadraticization of the full-active common-residue packet.

The cleanest remaining target is therefore a **linear Möbius-semiprime cross-level covariance theorem**.

In the frozen G937 top `v=1` coordinate, after the common Poisson factor and already-certified outside normalizations are placed exactly, prove for some fixed `delta>0`

\[
\boxed{
\left|
\sum_{d\asymp Q}^{\rm sf}
\mu(d)\rho_d
\sum_{k}
W_d(k)F_d^{\circ}(N\bar k)
\right|
\ll
Q^2L^{-\delta}
}
\tag{9.1}
\]

uniformly for every legal fixed M2 cell and one fixed adversarial sufficiently large even `N`, with

- the actual `k` length `\asymp d/H`;
- the exact unit masks;
- the semiprime one-count;
- all legal descendant/lift coefficients;
- every still-live `kappa`/root-number/localizer phase;
- and the physical `mu(d)` retained linearly until the saving is obtained.

The exponent `delta` must be large enough, after the already-declared fixed restoration budget, to leave one genuine negative logarithm at the `Q^2` scale.

An alternative quadratic theorem is logically possible, but Section 6 shows what it must look like: its off-diagonal physical covariance must be **negative at essentially diagonal magnitude**.  A theorem merely bounding the sampling discrepancy by `o(diagonal)` is insufficient.

No theorem of either strength is proved in G938.

---

## 10. Finite diagnostics

`outputs/G938/CHECKER.py` uses exact Python `Fraction` arithmetic and reports:

```text
active_orthogonality_cases 1024 PASS
whole_centered_gcd_covariance_cases 625 PASS
active_aggregate_diagonalization PASS energy=30043/288000
gcd_sign_collapse PASS
central_composite_parity_lock PASS
G938_EXACT_DIAGNOSTICS_PASS
finite checks are diagnostic only
```

It checks only finite identities.  The infinite/project-scale conclusions in this RESULT are proved symbolically above or imported from frozen siblings.  No finite computation is used as proof of the Goldbach-scale estimate.

---

## 11. Claim ledger

| Claim | G938 status |
|---|---|
| hostile mask-aware active decomposition | **frozen G789 input** |
| exact common physical cross-modulus centered kernel | **frozen G876 input** |
| positive per-level fourth moment leaves a spare log | **NO / frozen G927 obstruction** |
| direct h-Poisson top state keeps `mu(d)` linear | **frozen G937 input** |
| complete-unit active covariance (0.2) | **NEW PROVED LEMMA** |
| active aggregate diagonalization (0.7) | **NEW PROVED THEOREM** |
| full-active complete-density quadratic energy uses `mu(d)` | **NO; signs disappear exactly** |
| whole-centered complete-unit gcd covariance (0.13) | **NEW PROVED LEMMA** |
| shared gcd carries Möbius sign in a pair kernel | **NO; sign collapses to coprime tails** |
| small discrepancy from uniformity yields the missing quadratic log | **NO; PROVED ARCHITECTURE NO-GO** |
| any quadratic route is impossible | **NOT CLAIMED** |
| pointwise localized divisor Möbius sum is uniformly log-small | **NO; explicit central-shell counterexample** |
| physical Goldbach samples realize that counterexample | **NOT CLAIMED** |
| linear signed cross-level theorem (9.1) | **OPEN SUCCESSOR THEOREM** |
| one negative logarithm on the full M2 top collar | **NOT PROVED** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Parent-facing reusable statement

> **G938 Möbius-covariance verdict.**  On the exact G789 active basis `Delta_x(M)=prod_{p|x}(1_{p|M}-1/(p-1))`, complete reduced-residue averaging diagonalizes the active moduli exactly: `E^* Delta_x Delta_y = 0` for `x!=y` and `prod_{p|x}(p-2)/(p-1)^2` for `x=y`.  Consequently an arbitrary signed centered modulus family `sum_D mu(D)a_D(1_{D|M}-1/phi(D))`, after the exact active split `D=xy`, has complete-unit energy `sum_x kappa(x)|sum_y mu(y)a_xy/phi(y)|^2`.  On the literal full-active face `y=1`, this becomes `sum_d kappa(d)|a_d|^2`: the cross-level `mu(d)` sign is completely invisible to the uniform quadratic energy.  The whole centered pair covariance is `1/phi([d,e])-1/(phi(d)phi(e))=(phi(gcd(d,e))-1)/(phi(d)phi(e))`; writing `d=ga,e=gb` shows `mu(d)mu(e)=mu(a)mu(b)`, so the shared gcd itself has no Möbius oscillation.  Therefore ordinary equidistribution cannot be the missing quadratic theorem: if the physical sampling measure is uniform plus a small discrepancy, the uniform part is already the critical diagonal and a log gain would require the discrepancy to be negative at almost the full diagonal magnitude.  Pointwise localized divisor Möbius cancellation is also unavailable in general (`M=d^2`, `d=pq`, has a one-term squarefree-composite central shell).  The clean remaining target is a genuinely linear cross-level Möbius-semiprime covariance theorem on the frozen G937 top packet before any level square/norm, or an equally strong indefinite covariance theorem with near-diagonal-size negative off-diagonal.  G938 proves no such logarithm.  M2 and binary Goldbach remain open.
