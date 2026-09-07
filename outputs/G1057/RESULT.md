# G1057 RESULT — global common-space signed-level Plancherel obstruction and reciprocal-row equivalence

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g1057-260901`  
Logical session: `s_49158e57fd0e0e549e750155`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT GLOBAL COMMON-SPACE THEOREM; NO FIXED-LOG BRANCH-S CANCELLATION PROVED.}}
\]

G1057 tests the most literal version of branch S: keep the outer `mu(D)` and the complete physical level packet linear, lift all active levels to one common space, and postpone positivity until after the signed level sum.

The main new result is an exact obstruction stronger than the older “positive per-level Parseval loses the sign” warning:

> **Even one single global common-space Parseval, performed only after all levels have been added with their physical signs, is exactly sign-blind.**

For a finite active large-shell level family `D in \mathcal D`, let

\[
M=\operatorname{lcm}_{D\in\mathcal D}D,
\]

and lift

\[
A_D(x)=\sum_{h,p_1}a_D(h)b_{1,D}(p_1)
 e_D(c_Dh\overline{p_1}x)
\]

from `Z/DZ` to `Z/MZ` by pullback.  G991's exact cross-level collision argument globalizes: the lifted Fourier supports belonging to two distinct levels are disjoint, while on one level the inherited large-shell injectivity makes `(h,p_1)` unique.  Hence for **arbitrary complex level coefficients** `z_D`, not merely Möbius signs,

\[
\boxed{
\sum_{x\bmod M}
\left|\sum_{D\in\mathcal D}z_D A_D(x\bmod D)\right|^2
=
M\sum_{D\in\mathcal D}|z_D|^2E_D,
}
\tag{1057.1}
\]

where

\[
E_D=\sum_{h,p_1}|a_D(h)b_{1,D}(p_1)|^2.
\]

Therefore replacing `z_D` by `mu(D)z_D` leaves (1057.1) unchanged.  This remains true after any unitary change of basis in the common space.  So **no theorem whose only new step is a linear common-space transform followed by a positive complete-space Hilbert norm can extract any Möbius saving at all.**

The physical second-prime restriction is exactly where the non-diagonal arithmetic re-enters.  For a physical `p_2`, restrict to the active levels with `(p_2,D)=1`, form their lcm `M_{p_2}`, and write `x_{p_2}=\overline{p_2}\pmod{M_{p_2}}`.  Then the signed physical value is a point sample of the same globally orthogonal lift:

\[
F(p_2)
=
\sum_{D}\mu(D)\rho_D b_{2,D}(p_2)
A_D(\overline{p_2}).
\tag{1057.2}
\]

The complete Haar part of the corresponding Gram is diagonal by (1057.1); every distinct-level interaction is therefore the centered restricted-sampling discrepancy isolated by frozen G991.  G991 already deletes the diagonal and all pairs with `[D_1,D_2]\le P^2L^C` by fixed powers.  Thus changing common spaces or Fourier bases cannot bypass the unique hard object

\[
\boxed{
\mathcal C^{hard}_{s,v}
=
\sum_{\substack{D_1\ne D_2\\[D_1,D_2]>P^2L^C}}
\mu(D_1)\mu(D_2)
\rho_{D_1}\overline{\rho_{D_2}}
\mathcal D(D_1,D_2).
}
\tag{1057.3}
\]

Additive reciprocity identifies the same physical point-sampling matrix row by row with the G988 scalar reciprocal coordinate.  With

\[
u=sv p_1p_2,
\]

the exact identity is

\[
\boxed{
 e_D(Nh\overline u)
 =e\!\left(\frac{Nh}{Du}\right)
  e_u(-Nh\overline D).
}
\tag{1057.4}
\]

Thus after fully freezing `(h,p_1,p_2)`, the `D`-row is a Möbius reciprocal sum of the kind treated by Korolev's Theorem 1 and by frozen G988.  G1057 independently checked the primary theorem: for fixed `0<epsilon<1/2`, arbitrary sufficiently large **integer** modulus `q`, `q^{1/2+epsilon}\ll x\le q`, and multiplicative `|f|\le1`, Korolev gives the scalar `log log q/log q` saving.  The M2/polylog-`sv` source length still satisfies the theorem range with a fixed-power margin.

However, that scalar theorem is quantitatively in the wrong norm.  Even granting it uniformly for every legal frozen physical coordinate, positive restoration of `h,p_1,p_2` gives, on the clean prime-indicator ledger,

\[
\mathcal T^{scalar}_{s,v}
\ll
XH\left(\frac P{\log P}\right)^2
\frac{\log\log N}{L},
\qquad
X\asymp\frac Q{sv},
\tag{1057.5}
\]

whereas the branch-S critical signed-level scale from G991 is

\[
\mathcal T^{crit}_{s,v}
\asymp
\frac{P\sqrt H}{\log P}X^{3/2}.
\tag{1057.6}
\]

Their ratio is

\[
\boxed{
\frac{\mathcal T^{scalar}_{s,v}}{\mathcal T^{crit}_{s,v}}
\asymp
H\sqrt{sv}\,\frac{\log\log N}{L^2}
}
\tag{1057.7}
\]

up to fixed legal localizer factors.  Since

\[
H=Q^{2\beta-1},
\qquad
\frac17<2\beta-1<\frac16,
\]

and `sv` is only polylogarithmic, (1057.7) diverges by a fixed power of `Q`.  Hence G988's scalar saving is polynomially weaker than the already-known critical branch-S norm after physical synthesis.  Interpolating the scalar estimate with the common-space/Parseval estimate cannot produce a negative logarithm: the better endpoint is simply the existing critical Parseval bound.

This gives the sharp branch-S diagnosis:

\[
\boxed{
\begin{array}{l}
\text{complete common-space geometry: exactly orthogonal, hence sign-blind;}\\
\text{physical restricted sampling: contains all cross-level sign information;}\\
\text{scalar reciprocity: has a log saving, but loses the coherent physical norm by a power }H.
\end{array}}
\tag{1057.8}
\]

The weakest sufficient successor remains a **physical signed square-function theorem**, not another scalar reciprocal theorem and not another common-space unitary transform.  One convenient formulation is

\[
\boxed{
\sum_{p_2}
\left|
\sum_{D\asymp X}^{sf}
\mu(D)\rho_D b_{2,D}(p_2)A_D(\overline{p_2})
\right|^2
\ll
X\left(\sum_{D\asymp X}DE_D\right)L^{-2A-C_{rest}}
}
\tag{1057.S}
\]

for some fixed `A>0` large enough to pay the declared restoration budget.  By frozen G991, it is enough to prove (1057.S) only through the distinct super-prime-square-lcm centered covariance (1057.3); diagonal and small-lcm pieces are already fixed-power negligible.  By (1057.4), the same theorem may equivalently be presented as a vector/physical Möbius-reciprocal square-function estimate, but it must retain the coherent `h,p_1,p_2` packet instead of applying Korolev coordinatewise.

No frozen project theorem or audited current literature theorem used here proves (1057.S).

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and provenance

G1057 is not STRICT BLIND.

Positive frozen project inputs checked read-only/hash-valid at the gate:

```text
65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87  outputs/G991/RESULT.md
71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537  outputs/G988/RESULT.md
```

Supporting frozen inputs used only for chronology/normalization comparison are G868, G872, G876 and G926, as already frozen and cited inside G991/G988.

During G1057, `outputs/G1048/RESULT.md` appeared with read-time SHA-256

```text
dee48741f879efdacdafc2437e3b3235a74171b8666a081daf42d4b6f81f70cd
```

but had no `RESULT.sha256` sidecar at the time it was inspected.  It was therefore treated as **provisional comparison only** and is not used positively.  The G1057 common-space theorem and scalar/vector scale calculation had already been derived independently before that read.

The task and protocol hashes are

```text
7263bb79ac8de2af4cebcfe36997e6d5871ad8b3bcf350557c849aa418466942  tasks/G1057.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

The target `N` is one fixed adversarial sufficiently large even integer throughout.  No target averaging is introduced.  The physical Möbius/kappa/root-number/Buchstab chronology is not reused after positivity.

---

## 2. Frozen branch-S packet

Fix one legal polylogarithmic `(s,v)` collar state.  Put

\[
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
P^2=QH,
\qquad
\frac47<\beta<\frac7{12},
\qquad
X\asymp Q/(sv).
\tag{1057.9}
\]

Frozen G991 gives, on the large branch,

\[
A_D(x)
=\sum_{h\asymp H}a_D(h)
\sum_{p_1\asymp P}b_{1,D}(p_1)
 e_D(c_Dh\overline{p_1}x),
\tag{1057.10}
\]

where

\[
c_D\equiv N\overline{sv}\pmod D
\tag{1057.11}
\]

and the populated support retains

\[
(Nsvhp_1p_2,D)=1.
\tag{1057.12}
\]

The physical level packet is

\[
S_D
=\sum_{p_2\asymp P}b_{2,D}(p_2)A_D(\overline{p_2}),
\tag{1057.13}
\]

and the signed family is

\[
\mathcal T_{s,v}
=\sum_{D\asymp X}^{sf}\mu(D)\rho_DS_D.
\tag{1057.14}
\]

No modulus triangle or positive level norm has yet been taken in (1057.14).

---

## 3. New exact theorem: all large levels occupy disjoint Fourier support in one common space

Take any finite active level set `mathcal D` from the large shell and define

\[
M=\operatorname{lcm}_{D\in\mathcal D}D.
\tag{1057.15}
\]

Because the exact support has `(Nsv,D)=1` for every active `D`, also `(Nsv,M)=1`.  Choose one common

\[
c\equiv N\overline{sv}\pmod M.
\tag{1057.16}
\]

For `D|M`, pull `A_D` to `Z/MZ` by

\[
(\iota_DA_D)(x):=A_D(x\bmod D).
\tag{1057.17}
\]

A frequency `(h,p_1)` of this lift is

\[
\omega_D(h,p_1)
=\frac MD\,c\,h\overline{p_1}\pmod M.
\tag{1057.18}
\]

Suppose two lifted frequencies collide:

\[
\omega_{D_1}(h_1,p_1)
\equiv
\omega_{D_2}(h_2,p_1')
\pmod M.
\tag{1057.19}
\]

Let `L_{12}=[D_1,D_2]`.  Since both sides of (1057.19) are divisible by `M/L_{12}`, division reduces the collision modulo `L_{12}` to exactly the G991 common-lcm resonance relation.  Writing

\[
(D_1,D_2)=g,
\qquad D_1=ga,
\qquad D_2=gb,
\]

G991's unit-mask argument reduces modulo `a` and `b` and forces

\[
a=b=1,
\qquad D_1=D_2.
\tag{1057.20}
\]

On one level, the frozen large-shell injectivity then forces

\[
(h_1,p_1)=(h_2,p_1').
\tag{1057.21}
\]

Therefore the sets of frequencies in (1057.18) are pairwise disjoint across levels and collision-free inside each populated level.

Complete Fourier orthogonality on `Z/MZ` now gives, for arbitrary complex `z_D`,

\[
\begin{aligned}
\sum_{x\bmod M}
\left|\sum_D z_D\iota_DA_D(x)\right|^2
&=M\sum_D|z_D|^2
\sum_{h,p_1}|a_D(h)b_{1,D}(p_1)|^2\\
&=M\sum_D|z_D|^2E_D.
\end{aligned}
\]

This proves (1057.1).

### Consequence 3.1 — common-space sign gauge without a direct sum

Take `z_D=mu(D)rho_D`.  Since squarefree active levels have `|mu(D)|=1`,

\[
\left\|\sum_D\mu(D)\rho_D\iota_DA_D\right\|_2
=
\left\|\sum_D\rho_D\iota_DA_D\right\|_2.
\tag{1057.22}
\]

Thus the sign blindness is not an artifact of putting levels into an external Hilbert direct sum.  It already holds inside one common finite group because exact level orthogonality diagonalizes the family automatically.

If `U` is any unitary operator on `ell^2(Z/MZ)`, then

\[
\left\|U\sum_D\mu(D)\rho_D\iota_DA_D\right\|_2^2
=M\sum_D|\rho_D|^2E_D.
\tag{1057.23}
\]

So no unitary/common-space Fourier, character, or orthogonal basis change followed by a positive Hilbert norm can create a `mu(D)` gain.

**Classification:** new proved exact theorem.

---

## 4. Physical sampling is the sole source of non-diagonal level interaction

For one physical second prime `p_2`, let

\[
\mathcal D(p_2)=\{D\in\mathcal D:(p_2,D)=1\text{ and all inherited masks hold}\},
\]

and put

\[
M_{p_2}=\operatorname{lcm}_{D\in\mathcal D(p_2)}D.
\]

Then `p_2` is a unit modulo `M_{p_2}`, so the common sample

\[
x_{p_2}=\overline{p_2}\pmod{M_{p_2}}
\tag{1057.24}
\]

is well-defined and

\[
A_D(\overline{p_2}\bmod D)
=(\iota_DA_D)(x_{p_2}).
\tag{1057.25}
\]

Hence (1057.2) is literally a restricted point-sampling functional of the orthogonal common-space family.

Squaring only after the legal common `p_2` Cauchy gives

\[
\mathcal E_{s,v}
=\sum_{p_2}|F(p_2)|^2
=\sum_{D_1,D_2}
\mu(D_1)\mu(D_2)
\rho_{D_1}\overline{\rho_{D_2}}
\mathcal K(D_1,D_2).
\tag{1057.26}
\]

For each pair, decompose the physical inverse-prime sampling measure into complete density plus a centered discrepancy.  By the exact level orthogonality proved above (equivalently frozen G991), the complete term is zero whenever `D_1 != D_2`.  Therefore

\[
D_1\ne D_2
\quad\Longrightarrow\quad
\mathcal K(D_1,D_2)=\mathcal D(D_1,D_2).
\tag{1057.27}
\]

This proves that **all** cross-level sign interaction lies in the physical restriction operator.  The complete transform contains none of it.

Frozen G991 further proves:

- the whole diagonal is smaller than the coefficient-blind critical energy by `X^{-1}`;
- all distinct pairs with `[D_1,D_2]\le P^2L^C` are fixed-power negligible.

Thus at fixed logarithmic precision, branch S has exactly one remaining arithmetic quadratic form: (1057.3).

**Classification:** exact consequence of the new common-space theorem plus frozen G991 component bounds.

---

## 5. Exact reciprocal-row representation

Fix a supported physical tuple `(h,p_1,p_2)` and put

\[
u=sv p_1p_2.
\tag{1057.28}
\]

Because `(D,u)=1`, additive reciprocity gives

\[
\frac{\overline u}{D}+\frac{\overline D}{u}
\equiv\frac1{Du}\pmod1,
\]

hence (1057.4).

Therefore each fully expanded row of the physical sampling matrix can be written

\[
R_{h,p_1,p_2}
=
\sum_{D\asymp X}^{sf}
\mu(D)\rho_DW_D(h,p_1,p_2)
 e_{u}(-Nh\overline D),
\tag{1057.29}
\]

where `W_D` contains the exact Archimedean factor

\[
e\!\left(\frac{Nh}{Du}\right)
\tag{1057.30}
\]

and the already-present legal localizer/mask data.  The physical vector is then synthesized as

\[
F(p_2)=\sum_{h,p_1}R_{h,p_1,p_2}
\tag{1057.31}
\]

with the literal inherited coefficients included in `R`.

Thus branch S and the G988 reciprocal coordinate are not competing phases: they are two views of the same matrix.  Branch S asks for a square-function estimate after coherent physical synthesis; G988 controls one scalar row after freezing that synthesis.

**Classification:** exact algebra.

---

## 6. Primary-source audit of the scalar theorem

Primary source independently checked:

M. A. Korolev, *Kloosterman sums with multiplicative coefficients*, Izvestiya: Mathematics **82** (2018), no. 4, 647–661; DOI `10.1070/IM8633`; arXiv `1610.09171`.

Vendored primary-source hash:

```text
7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5  outputs/G988/sources/korolev_1610.09171.tex
```

Theorem 1 states that for any fixed `0<epsilon<1/2`, sufficiently large integer `q`, any multiplicative `f` with `|f(n)|<=1`, and

\[
q^{1/2+\epsilon}\ll x\le q,
\]

one has

\[
|S_q(x;f)|
\le
562x\frac{\log\log q}{\epsilon\log q}.
\tag{1057.32}
\]

The modulus is an arbitrary integer, not necessarily prime.

For the legal polylogarithmic collar,

\[
q=u=svP^2,
\qquad
x=X=Q/(sv).
\]

Taking `epsilon=1/4`,

\[
\frac{X}{u^{3/4}}
\asymp
Q^{1-3\beta/2}(sv)^{-7/4}.
\tag{1057.33}
\]

At the two M2 endpoints the `Q` exponent equals `1/7` and `1/8`; hence the theorem has a fixed-power source-length margin throughout the strict strip, modulo only polylogarithmic `sv`.

Current-record audit on 2026-09-01: the arXiv record and MathNet/Izvestiya publication record remain live; a targeted search found no correction, corrigendum, retraction, or withdrawal for this article.  MathNet records the received manuscript and its 20 March 2017 revised version preceding the 2018 publication.

The coefficient qualification from G988 remains important: the theorem applies directly to the normalized scalar reciprocal row with its legal smooth one-variable `D` weight, not to an arbitrary extra nonsmooth `D` coefficient.  The no-go below is stronger because it grants the scalar estimate uniformly whenever needed.

**Classification:** primary-source literature + exact exponent matching.

---

## 7. Scalar/vector norm gap is polynomial, not logarithmic

Let

\[
\lambda_N:=\frac{\log\log N}{L}.
\tag{1057.34}
\]

Grant the G988/Korolev scalar row estimate

\[
|R_{h,p_1,p_2}|\ll X\lambda_N
\tag{1057.35}
\]

uniformly over every legal normalized frozen coordinate.  This is deliberately optimistic: it ignores any extra restoration loss.

For bounded prime-indicator localizers,

\[
\|a\|_1\ll H,
\qquad
\|b_i\|_1\ll \frac P{\log P}.
\tag{1057.36}
\]

Restoring the physical rows by positivity therefore gives

\[
|\mathcal T_{s,v}|_{scalar}
\ll
X\lambda_N\,
H\left(\frac P{\log P}\right)^2,
\]

which is (1057.5).

The coefficient-blind branch-S critical scale from G991 is (1057.6).  Dividing gives

\[
\frac{|\mathcal T|_{scalar}}{|\mathcal T|_{crit}}
\ll
\frac{P\sqrt H}{\sqrt X}
\frac{\lambda_N}{\log P}.
\tag{1057.37}
\]

Since

\[
P^2=QH,
\qquad
X\asymp Q/(sv),
\]

we have exactly at scale level

\[
\frac{P\sqrt H}{\sqrt X}
\asymp H\sqrt{sv},
\tag{1057.38}
\]

and because `log P asymp L`, (1057.7) follows.

No fixed power of `1/L` can compensate `H=Q^eta`, `eta>1/7`.  Hence the scalar estimate is not a second good endpoint to interpolate with the branch-S Parseval bound; it is asymptotically much weaker after the coherent physical variables are restored.

Equivalently, at energy level the generic scalar-coordinate restoration carries a factor of order

\[
sv\,H^2L^{-O(1)}
\tag{1057.39}
\]

relative to the G991 critical energy.  This is the square of the linear `H`-scale mismatch and confirms that a coordinatewise fixed-log theorem cannot imply (1057.S).

This is an architecture no-go, not a lower bound asserting that the actual physical vector must be large.  A new theorem could still exploit correlations among the rows; G988's scalar statement simply contains no information about those correlations.

**Classification:** new proved scale obstruction.

---

## 8. Weakest sufficient successor theorem

Define the exact physical signed square function

\[
\mathcal E_{s,v}
:=
\sum_{p_2}
\left|
\sum_D\mu(D)\rho_Db_{2,D}(p_2)A_D(\overline{p_2})
\right|^2.
\tag{1057.40}
\]

A sufficient theorem for a linear fixed logarithmic saving `L^{-A}` is

\[
\boxed{
\mathcal E_{s,v}
\ll
X\left(\sum_DDE_D\right)L^{-2A-C_{rest}}.
}
\tag{1057.41}
\]

After the legal `p_2` Cauchy, its square root gives the required linear `L^{-A}` gain, with `C_rest` paying the fixed restoration budget.

By frozen G991, (1057.41) is logarithmically equivalent to proving only the hard centered covariance (1057.3), because every other pair family is fixed-power smaller.  By exact reciprocity, (1057.41) is also equivalent to a theorem on the actual vector of reciprocal rows (1057.29) after coherent `h,p_1` synthesis.

This is strictly weaker than demanding a generic Hilbert-valued Korolev theorem for arbitrary vectors or arbitrary level coefficients.  Only the literal physical vector family and its inherited one-count/mask/weight chronology need be controlled.

No theorem established in G1057 proves (1057.41).

---

## 9. Diagnostics

`outputs/G1057/CHECKER.py` is standard-library only.  It verifies diagnostically:

1. three squarefree levels `77,83,91` lifted to `M=83083` have zero complete cross-level Gram up to floating error;
2. the complete common-space norm is identical for level signs `(1,1,1)` and the actual Möbius signs `(1,-1,1)`;
3. additive reciprocity agrees term by term for the physical tuples;
4. off-diagonal complete density is zero while physical inverse-prime sampling is represented by the centered discrepancy;
5. the M2 exponent identities `eta in [1/7,1/6]` and Korolev `epsilon=1/4` source-length margins `Q^(1/7)` to `Q^(1/8)`.

Finite computation is diagnostic only; the promoted statements have direct proofs above.

---

## 10. Claim ledger

| Statement | G1057 status |
|---|---|
| G991 exact distinct-level complete orthogonality | **frozen proved input** |
| G988 scalar arbitrary-composite reciprocal log theorem | **frozen + independently primary-source checked** |
| all active large levels admit one common-lcm linear lift | **proved exact** |
| lifted Fourier supports are pairwise disjoint across distinct levels | **NEW PROVED EXACT THEOREM** |
| one global Parseval after the signed `D` sum can exploit `mu(D)` | **NO — exact sign blindness (1057.1)** |
| any unitary common-space basis change can exploit `mu(D)` via a positive norm | **NO — norm invariant (1057.23)** |
| physical `p_2` restriction is the unique source of off-diagonal level covariance | **PROVED exact reduction** |
| branch-S physical matrix row equals a Möbius reciprocal row after additive reciprocity | **PROVED exact** |
| Korolev scalar source range survives polylogarithmic `s,v` | **YES; fixed-power margin** |
| coordinatewise scalar fixed-log saving restores to the branch-S critical norm | **NO; polynomial `H` wall** |
| common-space Parseval + scalar Korolev interpolation yields a negative log | **NO from these inputs; scalar endpoint is asymptotically worse** |
| weakest successor | **physical signed square-function / hard centered covariance theorem (1057.41)** |
| requested direct signed-level logarithmic theorem | **NOT PROVED** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

## Parent-facing conclusion

G1057 closes a tempting loophole in the signed-level strategy.

It is not enough to say that *per-level* positivity kills `mu(D)`.  Even if every level is first lifted linearly into one common finite group, the signed family is summed there, and only then one performs a single global Parseval, the exact G991 resonance geometry makes the level frequency supports disjoint.  Consequently the complete common-space norm is exactly

\[
M\sum_D|\rho_D|^2E_D
\]

and is unchanged by every level sign.  A different common-space unitary transform cannot change this.

The Möbius information becomes real only because the physical second primes sample a sparse set of inverse residues instead of Haar measure.  That restriction is exactly G991's centered cross-level discrepancy.  Additive reciprocity rewrites the very same sampling matrix rowwise into G988/Korolev scalar reciprocal sums, but the scalar theorem controls the wrong norm: restoring the coherent physical variables costs a fixed power `H`, so its `1/log` saving is polynomially weaker than the existing branch-S critical estimate.

Therefore branch S has been reduced to a single genuinely new theorem class: a fixed-log saving for the **actual physical signed square function**, equivalently the super-lcm centered covariance, before any positivity erases the cross-level arithmetic.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
