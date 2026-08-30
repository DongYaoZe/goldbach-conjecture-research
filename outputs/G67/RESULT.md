# G67 RESULT — clean independent attack on the long-Lambda survivor

Date: 2026-08-29

Status: **[NO-GO VERIFIED for the proposed second Vaughan/Heath--Brown closure with the cited published inputs]**.

Goldbach's conjecture remains open.

## 1. Bottom line

The relative-open bare-AP survivor from G63 is real and is **not** removed by applying a second Vaughan/Heath--Brown decomposition to the distinguished `Lambda` slot.

A convenient surviving box is

\[
\boxed{
0.175<a,b_1<0.185,\qquad
0.315<b_2,b_3<0.325,\qquad
a+b_1+b_2+b_3=1,
}
\tag{B}
\]

with `a` the distinguished `Lambda` scale.  Its center is `(0.18,0.18,0.32,0.32)`.

The decisive obstruction is elementary but structural.  Apply a Heath--Brown identity of any fixed order `K>=2` to a local variable `m~x^a`.  In the `j`-th term choose all cutoff Möbius variables equal to `1`, choose all non-distinguished unit variables equal to `1`, and let the distinguished logarithmic variable carry the full integer `m`.  This produces

\[
(-1)^{j-1}\binom Kj\log m.
\]

Hence the sum of these boundary cells over `j` is

\[
\sum_{j=1}^K(-1)^{j-1}\binom Kj\log m=\log m.
\tag{U}
\]

(The Maynard/Lichtman TeX displays have the known global-sign/index typo; the standard corrected normalization is used here, as independently coefficient-checked in G61.  With the displayed global sign instead, the coefficient is `-1`; the no-go only needs it to be nonzero.)

Thus the second decomposition contains an unavoidable **logarithmic four-factor backbone**

\[
L*H*H*H,
\qquad L(n)=\log n,\ H=1_{n>1},
\]

on exactly the same exponent geometry `(a,b1,b2,b3)` as the old `F_4` layer.  This is not a negligible zero-dimensional artifact: the unit variables are fixed, but the log variable still ranges through the full interval `m~x^a`, so the component has the original macroscopic length.

Moreover, for a prime `m=p~x^a`, all HB cutoff variables are forced to be `1` for fixed `K>=2` and large `x` because `p >> (x^a)^{1/K}`; all other placements give `log 1=0`.  Hence on the prime support the boundary path is exactly `log p=Lambda(p)`.  Prime structure therefore does **not** force a useful small or medium factor; it forces the opposite.

The remaining nested HB sectors sum to `Lambda-L`.  Using exact cross-`j` cancellation between them and the backbone to recover the prime-supported coefficient is therefore precisely a reconstruction of `Lambda`.  At the stable-tail level this returns the already-known `Lambda*H^3` problem; before compression the backbone itself is the original `F_4` geometry.  No non-circular published Type I/II/III deletion was found.

## 2. Exhaustive nested-HB classification

Write a local order-`K` HB cell as

\[
m=u_1\cdots u_j v_1\cdots v_j,
\qquad u_i\le 2(x^a)^{1/K},
\]

with weights `mu(u_1)...mu(u_j) log v_1`.  After dyadic localization write

\[
\rho_i=\log_x U_i,\qquad \sigma_i=\log_x V_i,
\qquad 0\le \rho_i\le a/K+o(1),\qquad
\sum_i(\rho_i+\sigma_i)=a.
\]

For every `j=1,...,K`, all cells fall into the following exhaustive alternatives.

1. **Unit/log boundary `U`.**  Every `u_i=1`, every `v_i=1` except `v_1=m`.  Across `j` this is exactly (U), leaving the four-factor `L H H H` box (B).  It survives all cited direct AP interfaces below.
2. **At least one nonunit nested factor.**  Some such cells may indeed become easier:
   - a suitable factor/subproduct can fall into a legal Type-I/II window;
   - a factor can expose an eligible medium prime for Route033/Bettin--Chandee;
   - a small factor can sometimes be absorbed into an arbitrary residual.
   These are genuine partial gains, but they do not touch case 1.
3. **No legal published window.**  If the nonunit factors miss the required windows/factorizations, the cell remains untreated.  This class includes all-gap sectors in addition to case 1.

This partition is independent of how large fixed `K` is.  Raising `K` only makes the cutoff factors smaller; it never deletes the unit/log boundary.

The same obstruction appears in a Vaughan identity.  For a prime above the Vaughan cutoffs, all divisor variables in the short pieces collapse to `1`, leaving the logarithmic boundary term.  Taking cutoffs up to the prime scale would cease to be a useful decomposition.  Thus replacing HB by Vaughan does not avoid the no-go.

## 3. Explicit epsilon-stable geometry

Take, for definiteness, `epsilon=10^-4`.  In the balanced-root Lichtman MainProp audit the only useful exponent windows are

\[
(\epsilon,1/32-15\epsilon)=(0.0001,0.02975),
\]

and

\[
(1/4+\epsilon,9/32-15\epsilon)=(0.2501,0.27975).
\]

For (B), every nonempty proper subset of the four backbone exponents lies in one of

\[
(0.175,0.185),\ (0.315,0.325),\ (0.350,0.370),\
(0.490,0.510),\ (0.630,0.650),\ (0.665,0.695),\ (0.805,0.835),
\]

so none meets either MainProp window.  The margins are fixed powers, not endpoint `o(1)` effects.

The task-local script `nested_geometry_audit.py` verifies the binomial coefficient identity for `K=1,2,5,9,26,40`, enumerates all proper-subset intervals, and checks the above epsilon windows exactly enough for this purpose.

## 4. Published Type I/II/III theorem audit

The following tests are deliberately generous: when a coefficient-class restriction can only make an application harder, I first grant the most favorable geometry and still test the source inequality.

| Published mechanism | Exact relevant source restriction | G67 nested-HB verdict |
|---|---|---|
| Maynard `prpstn:Triple` | At `QR=x^{1/2}` with separated balanced `Q=R=x^{1/4}` and `delta=0`, the arbitrary residual satisfies `M < min(R/log^C x, Q^{1/2}/log^C x)=x^{1/8}/log^C x`. | **Fails for every nested decomposition of (B).** Triple displays only three independent smooth/unit variables. If all three outer `H` macros are displayed, the whole Lambda/HB macro of exponent `a>0.175` remains. If a nested factor is displayed instead, at least the outer `b1>0.175` macro remains. Either way residual `>x^{0.175}`, separated from `x^{1/8}` by a fixed power. Grouping several independent variables into one displayed slot creates divisor multiplicity and is not the literal Triple coefficient class. |
| Maynard individual `DoubleDivisor`; Lichtman `proposition:DoubleDivisor` | Two displayed unit/unweighted divisor variables; at a root modulus the residual exponent ceiling is `1/4-o(1)`. | **Fails uniformly.** Even displaying the two largest `0.32` variables leaves residual exponent `>1-0.325-0.325=0.350`. Nested splitting of the `a` macro cannot lower this. |
| Lichtman `lemma:Fundamental` / direct Type I | Requires a genuinely long individual unweighted rough variable beyond the root-modulus scale (with theorem epsilon). | **Fails on the backbone.** Largest individual exponent is `<0.325`, far below `1/2+epsilon`. Grouping variables is not the theorem's single unit rough slot. |
| Lichtman `proposition:MainProp` | At balanced prime modulus factors the six assignments leave only the low/high windows shown in §3, plus 1-bounded/Siegel--Walfisz/rough coefficient conditions. | **Fails even after over-granting coefficient admissibility.** No proper backbone subproduct enters either exponent window. Nested nonunit cells can sometimes enter a window, but case `U` never does. |
| Maynard `prpstn:MainProp` Type II | `QR=x^{1/2+delta}` and `R <= x^{1/10-3delta}/log^C x`, with a positive lower scale for `R`; balanced modulus primes are each `x^{1/4+o(1)}`. | **Modulus obstruction before sequence geometry.** Taking a balanced prime as `R` violates the `1/10` ceiling; taking `R=1` violates the lower condition. Decomposing Lambda creates sequence factors, not new modulus factors. |
| Maynard `SecondProp` | Needs a genuine small third modulus factor in its three-factor modulus anatomy. | **Fails at a two-prime balanced modulus.** Second HB does not manufacture a modulus factor. |
| Maynard `Zhang` | `Q1^7 Q2^12 < x^{4-10epsilon}`. | **Fails.** For separated balanced `Q1=Q2=x^{1/4+o(1)}`, the left exponent is `19/4>4`; bundling does not repair the root interval. Sequence splitting is irrelevant. |
| Maynard `ExtendedTypeII` | In the closure geometry `Q2<x^{1/16-...}` and a strict `Q3` interval around `x^{1/10}`; the lemma itself assumes positive `delta`. | **Fails all balanced two-prime assignments.** A `1/4` prime cannot be `Q2`; with `Q2=1` the zero-slack `Q3` interval collapses; nested sequence factors do not alter this. |
| Route033 / Bettin--Chandee medium-prime cell | Requires an eligible extracted medium prime and the repaired post-dispersion normalization. | **Can delete selected nested cells, not the backbone/all-gap sector.** The unit/log backbone has no extracted medium prime. G58's four-factor all-gap bound remains only `x/log^{8/5-o(1)}` after the two explicit logs, short of the required `o(x/log^2 x)` local target. |

Therefore no cited Type I/II/III theorem covers all nested cases, and a fixed relative-open sector survives with full epsilon margin.

## 5. ABL and modern Kloosterman inputs: residue/normalization audit

### 5.1 Assing--Blomer--Li `PrimeAp`

ABL's prime-AP theorem is a theorem for a prime variable itself, with

\[
Q\le X^{1/2+\delta},\qquad a_1\le X^{1+\delta},\qquad a_2\le X^\delta,
\]

and residue `a1 * inverse(a2) (mod q)`, with only polylogarithmic auxiliary `c,d`.

Fixing the three outer factors in the G67 backbone makes the prime/log slot have local size `X=x^a`, `a<0.185`, while the balanced Goldbach AP modulus is of global size `x^{1/2+o(1)}`.  This is far outside a prime-variable square-root AP theorem.  Moreover the natural fixed representation of the residue uses the product of the three outer variables in the denominator; that denominator has power size, not `X^delta`.  Replacing it by a reduced residue representative would make the numerator depend on the modulus, whereas ABL requires fixed `a1,a2` through its modulus average.  Thus `PrimeAp` is not a legal direct insertion.

### 5.2 ABL `thm-dr`, Bettin--Chandee, Pascadi 2025/26, Blomer--Pascadi 2026

These are estimates for already-transformed Kloosterman or spectral forms, not the original centered four-factor AP discrepancy.

- ABL `thm-dr` is a specific quintilinear Kloosterman-fraction sum with smooth `(c,d,...)`, coprimalities, an arbitrary coefficient `b_{n,r,s}`, and explicit `a^{2theta}`/spectral losses.
- Bettin--Chandee bounds a trilinear Kloosterman-fraction form `sum alpha_m beta_n nu_a e(theta a inverse(m)/n)` with its own `l2` normalization.
- Pascadi v2 Theorem 7.1 is a fixed-composite-modulus bilinear Kloosterman theorem requiring a factorization `c=dd'e`; Corollary 7.9 adds a short modulus average and retains explicit `C^2/q` normalization.
- Blomer--Pascadi gives fixed-modulus bilinear Kloosterman improvements (including the balanced square-root regime) and a large-sieve application whose proof still carries the outer Kuznetsov/modulus normalization.

A second HB decomposition changes the **sequence coefficient anatomy** but does not by itself produce the Kloosterman phase, the required modulus factorization, or the outer normalization.  To use these theorems one must first redo the dispersion/Kuznetsov transport.  Following the already-published Maynard/Lichtman/ABL transports leaves exactly the modulus obstructions in §4.  G59's independent audit found the same obstruction from the opposite direction: a fixed-`c` saving cannot be inserted after the fact while discarding the pre-Cauchy outer scale.

Accordingly, I found no legal direct route from any nested G67 cell—especially the unit/log backbone—to these 2025--26 bilinear Kloosterman theorems.  This is an interface/normalization no-go, not a claim that a new dispersion argument using them is impossible.

## 6. Why the second decomposition is circular at the survivor

The first stable-tail compression gave

\[
\sum_{s\ge4}(-1)^{s-1}F_s=-\Lambda*H^3.
\]

Now decompose the distinguished `Lambda` again.  The boundary cells give `L`, so schematically

\[
\Lambda=L+(\Lambda-L).
\]

Hence

\[
-\Lambda*H^3=-L*H^3-(\Lambda-L)*H^3.
\]

The first term is exactly the original four-effective-factor logarithmic geometry.  If the second term is combined with it by exact HB cancellation, the result is again `-Lambda*H^3`.  Thus the two apparent exits are:

1. estimate `L*H^3` separately — this is the old `F_4` survivor and is not covered by the cited theorems; or
2. cancel it against the other nested sectors — this reconstructs the long `Lambda` coefficient and returns to the G63 survivor.

This is the requested clean no-go: the second decomposition does not force a new theorem-covered geometry without circular reconstruction.

## 7. Bare AP versus actual Route006

The no-go above is already present in the **bare centered AP** problem, before any reflected Goldbach coefficient is inserted.

The actual Route006 triangular functional is strictly harder.  It contains, at the moving endpoint `Y_k=N-alpha k`,

\[
\mu(N-n)\log\frac{k}{N-n},
\qquad n=m h_1h_2h_3,
\]

and then the signed outer `mu(k)` sum.  This coefficient is coupled to the **total product**; it is not an independent residual coefficient accepted by Maynard Triple or the other direct AP propositions.

The pointwise stable-tail algebra survives this external total-product weight if the cross-`s` compression is performed first, but independently localized factor cells do not inherit that collapse.  Therefore even a future theorem deleting the bare short/long Lambda cell would still need a separate transport to Route006 unless it explicitly permits the reflected `mu(N-n)` coupling and moving endpoint.

In particular, the G67 bare-AP no-go is not an artifact of Route006: it occurs earlier.  Route006 then adds another obstacle rather than removing one.

## 8. Weakest clean new input isolated by G67

For the **bare AP** survivor, the narrowest natural sufficient theorem I can isolate is a special extension of Maynard Triple in which the arbitrary residual is specifically a normalized von Mangoldt/logarithmic slot and may be as long as the box (B):

> **Long-Lambda balanced-root Triple extension (task-local form).**  Uniformly for `Q,R=x^{1/4+o(1)}` (in particular fixed polylog displacement), primitive residues `a_{q,r}`, 1-bounded modulus coefficients, `M=x^a` with `0.175<a<0.185`, and smooth unit slots `N_i=x^{b_i}` with `(b1,b2,b3)` as in (B), prove arbitrary logarithmic saving for the centered discrepancy of
> `Lambda(m) * 1(n1) * 1(n2) * 1(n3)`.

Equivalently, it is enough to extend the balanced-root `Triple` residual barrier from

\[
M<x^{1/8}/\log^C x
\]

through `M=x^{0.185-o(1)}` **for this special Lambda/log residual**, with the same uniform-residue modulus average.  No full general `tau_4` theorem is required to kill only G67.

For the **actual Route006** problem, the needed input is stronger: the same four-slot estimate (or a pre-Cauchy dispersion theorem implying it) must tolerate the coupled reflected factor

\[
\mu(N-mn_1n_2n_3)\log\frac{k}{N-mn_1n_2n_3}
\]

at the exact moving endpoint and survive the signed outer `k`-sum with its normalization.  A theorem only for the bare AP kernel would not by itself complete Route006.

## 9. Final classification

| Claim | G67 verdict |
|---|---|
| A second HB decomposition forces every long-Lambda cell into a published Type I/II/III range | **refuted** |
| Prime support forces a useful new small/medium factor | **refuted**; on primes the cutoff variables collapse to 1 |
| Every fixed HB order has a nonzero all-unit/log boundary | **verified** |
| Cross-`j` boundary coefficient | **exactly `1` in the standard corrected sign convention** |
| Boundary geometry | **`L*H^3`, i.e. the old four-factor `F_4` geometry** |
| Relative-open survivor | **verified**, box (B) |
| Maynard Triple closes it | **no**, residual `>x^.175` versus `<x^.125/log^C` |
| DoubleDivisor / Fundamental / Lichtman MainProp close it | **no**, fixed exponent margins |
| Maynard Main/Second/Zhang/ExtendedTypeII close it | **no**, balanced modulus anatomy fails before Lambda splitting matters |
| Route033/BC closes all nested cells | **no**, only medium-prime sectors; all-unit/all-gap remains |
| ABL `PrimeAp` directly handles the Lambda slot | **no**, wrong local modulus/residue-uniformity interface |
| Pascadi / Blomer--Pascadi fixed-modulus bilinear theorems directly close the AP survivor | **no legal direct insertion found; outer dispersion normalization is missing** |
| Cross-j cancellation can remove the backbone without reconstructing Lambda | **no; exact cancellation returns to Lambda** |
| Bare AP and actual Route006 are the same theorem interface | **no**; Route006 has an additional reflected coupled coefficient and moving endpoint |
| Goldbach conjecture | **open** |

## Reproducibility

Task-local files:

- `outputs/G67/nested_geometry_audit.py`
- `outputs/G67/nested_geometry_audit.txt`

No Lean/lake was run.  No push was performed.
