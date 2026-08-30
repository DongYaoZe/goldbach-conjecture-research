# G379 RESULT — integrated H5 anatomy after auditing the G366 lower-prime collar

**Verdict:** G366's stated **primitive squarefree smooth lower-prime collar survives direct primary-source and exponent checking**, and it creates a genuine new deletion inside the reduced nonfactorable H5 anatomy. It does **not** delete the whole lower-prime component or any whole `M` strip. Nonprimitive descent, G366-unrestored squarepart/gcd layers, and the canonical all-small core retain explicit survivors. **Goldbach remains OPEN.**

Work at the square-root modulus scale

\[
A\asymp N^{1/2},\qquad M=N^\beta,
\]

with all theorem inequalities understood with fixed positive margin.

## 1. What is already complete before using G366

There are two different kinds of complete deletion and they must not be conflated with peeled-prime component estimates.

### Whole transformed smooth box
Route135 hostile-certifies the complete Route125 smooth box strictly inside the Bettin--Chandee polygon. At `A~N^(1/2)`,

\[
\boxed{\beta<10/19}
\]

is already completely deleted, including the zero mode and all nonzero material frequencies.

### Reduced factorable modulus anatomy
Maynard Route138 controls the centered discrepancy on a deterministically selected reduced factorable modulus anatomy; Route142 directly kills the principal term on **every** reduced modulus subfamily in the fixed-power H5 geometry. Hence at `alpha=1/2`, throughout Maynard's fixed-margin source range

\[
\boxed{2/5+3\varepsilon_M<\beta<3/5-3\varepsilon_M,}
\]

the selected reduced factorable anatomy is **completely deleted**. Route141's dual SW orientation adds no beta range at `alpha=1/2`.

Therefore G366 is genuinely relevant only on the **reduced nonfactorable, nonzero, lower-prime** side. This distinction is essential: G350 proves the nonfactorable complement has positive density/theorem-scale mass and cannot be thrown away.

## 2. G366's key source interface survives direct checking

The primary paper is Fouvry--Shparlinski, *A ternary quadratic form over primes* (2011), cached as

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`, SHA-256

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

Direct inspection of the primary PDF shows:

- **Lemma 2.4, printed p.295:** the second reciprocal variable carries an arbitrary complex coefficient sequence and the estimate depends on it only through `||beta||_infinity`;
- **Corollary 2.6 / Lemma 2.7:** the same arbitrary-coefficient interface persists in the q-average/direct reciprocal estimates;
- **Theorem 3.3, printed p.301:** for `1<=x<=Q^(3/2)`,
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
  \ll_\varepsilon
  (Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon;
  \]
- **proof of Theorem 3.3, printed pp.302--303:** Vaughan's bilinear pieces retain only divisor-bounded nonprime coefficients (`|beta_m|<=tau(m)` in the source proof).

Thus G366's decisive maneuver is source-compatible: the signed residual need not be linearly restored before applying the FS/Vaughan reciprocal machinery. In particular the grouped coefficient

\[
\gamma_t=\sum_{rm=t}\kappa(r)\beta_m
\]

is admissible because

\[
|\gamma_t|\le d_4(t)N^{o(1)}.
\]

## 3. Certified primitive G366 collar

For the primitive squarefree lower-prime cell write

\[
RP=Q^{1+h},\qquad P=Q^\sigma,
\qquad R=Q^{1+h-\sigma}.
\]

The reopened Vaughan ledger admits a split when

\[
\boxed{0<h<1/12,\qquad 7h<\sigma<1-3h.}
\]

At `Q=N^(1/2)`, `M=N^beta`, `P=N^tau`, this is

\[
\boxed{
1/2<\beta<13/24,
\qquad
L_\beta<\tau<U_\beta,
}
\tag{G379.1}
\]

where

\[
L_\beta:=7\beta-7/2,
\qquad
U_\beta:=2-3\beta.
\]

**Classification:** the smooth/separated primitive squarefree theorem stated by G366 survives G379's source and exponent audit.

It is still a component theorem.

## 4. Exact overlap with old Baker / black-box FS

Baker's primary Theorem 2 has the literal prime range

\[
Q^{1/2}\le P\le 2Q.
\]

After restoring the primitive residual family, its two exponents are

\[
E_{B,1}=\beta+11/20-\tau/5,
\qquad
E_{B,2}=\beta+1/2-\tau/12.
\]

Hence the primitive Baker-saving threshold is

\[
\boxed{
B_\beta:=
\max\left(1/4,5\beta-9/4,12\beta-6\right).
}
\tag{G379.2}
\]

On `10/19<beta<13/24`,

\[
B_\beta=
\begin{cases}
5\beta-9/4,&\beta<15/28,\\
12\beta-6,&\beta>15/28.
\end{cases}
\]

The old black-box FS lower-prime threshold is

\[
F_\beta=\max(5\beta/2-7/8,6\beta-11/4),
\]

and exact checking gives

\[
\boxed{F_\beta\ge B_\beta}
\]

throughout the live strip. Therefore black-box FS contributes no primitive lower-prime cells beyond Baker there; FS remains valuable for the separately certified `P>=Q` Route143 component.

The two decisive crossings are

\[
\boxed{U_\beta=B_\beta\iff\beta=17/32,}
\qquad
\boxed{L_\beta=1/4\iff\beta=15/28.}
\tag{G379.3}
\]

## 5. Disjoint primitive squarefree lower-prime partition

The exact prime peel on squarefree `u>1` is

\[
\kappa(u)
=-\frac{2}{\log u}
\sum_{p\mid u}\kappa(u/p)\log p.
\tag{G379.4}
\]

Thus the correct disjoint bookkeeping object is the **tagged pair `(u,p)`**. A fixed `u` occurs once for each prime divisor, with only `N^{o(1)}` multiplicity; controlling some tags is not the same as deleting the original u-fiber.

Now restrict to the reduced nonfactorable, primitive squarefree root with `tau<1/2`.

### `10/19<beta<17/32`
Here

\[
L_\beta<B_\beta<U_\beta<1/2.
\]

The open-limit partition is:

| prime exponent | status |
|---|---|
| `tau<=L_beta` | **deep-small survivor** |
| `L_beta<tau<=B_beta` | **new G366-only deletion** |
| `B_beta<tau<U_beta` | **G366 / Baker overlap** |
| `U_beta<=tau<1/2` | **old Baker-only deletion** |
| `tau>=1/2` | **old Route143 upper/giant component** |

The Baker equality `tau=B_beta` has no Baker power margin, but for `beta<17/32` it lies strictly inside the G366 collar and is therefore covered by G366. The genuine G366 boundaries `tau=L_beta,U_beta` are not promoted.

### `beta=17/32`

\[
U_\beta=B_\beta=13/32.
\]

The open overlap disappears. G366 fills `L_beta<tau<U_beta`; Baker starts only above the meeting line.

### `17/32<beta<13/24`
Here

\[
L_\beta<U_\beta<B_\beta<1/2.
\]

The partition becomes:

| prime exponent | status |
|---|---|
| `tau<=L_beta` | **deep-small survivor** |
| `L_beta<tau<U_beta` | **new G366-only deletion** |
| `U_beta<=tau<=B_beta` | **middle survivor gap** |
| `B_beta<tau<1/2` | **old Baker-only deletion** |
| `tau>=1/2` | **old Route143 upper/giant component** |

So G366 gives a real lower-prime improvement, but the geometry develops a new explicit gap after `beta=17/32`.

Reference exact values:

```text
beta=10/19 : L=7/38, U=8/19, B=29/76
beta=17/32 : L=7/32, U=B=13/32
beta=15/28 : L=1/4, U=11/28, B=3/7
beta=13/24 : L=7/24, U=3/8, B=1/2
```

## 6. The all-small core is not deleted

Strict all-small means

\[
P^+(u)<Q^{1/2},
\qquad \tau<1/4
\]

for every peeled prime.

Because `L_beta=1/4` at `beta=15/28`, G366 does penetrate the **tagged** all-small range when

\[
10/19<\beta<15/28:
\qquad L_\beta<\tau<1/4.
\]

But this does not delete an all-small u-fiber. Indeed

\[
\beta/3=L_\beta
\iff
\beta=21/40<10/19.
\]

Therefore throughout the live H5 strip,

\[
\boxed{\beta/3<L_\beta.}
\tag{G379.5}
\]

Every strict all-small squarefree `u~N^beta` has at least three prime factors, hence its smallest prime satisfies

\[
\boxed{\tau_{\min}\le\beta/3<L_\beta.}
\tag{G379.6}
\]

Thus **every all-small u has at least one deep-small prime tag outside G366**. The G356/G370 exact recombination obstruction therefore survives intact as a whole: the canonical balanced selector-aware reciprocal core is not solved by G366.

This is stronger than merely saying “some all-small cells remain.”

## 7. Nonprimitive gcd descent creates a genuine gap

Let a phase gcd

\[
D=N^\lambda
\]

be removed from the root modulus, leaving

\[
q'=N^{1/2-\lambda}.
\]

Relative to `q'`, G366 sees

\[
h'=\frac\beta{1/2-\lambda}-1,
\qquad
\sigma'=\frac\tau{1/2-\lambda}.
\]

Its three inequalities become

\[
\boxed{
\lambda<d_G(\beta,\tau):=
\min\left(
\frac12-\frac{12}{13}\beta,
\frac{\tau-7\beta+7/2}{7},
\frac{2-3\beta-\tau}{4}
\right).
}
\tag{G379.7}
\]

So positive descent does **not** automatically improve G366; its normalized collar shrinks.

Descended Baker requires

\[
\lambda\ge1/2-2\tau,
\qquad
\lambda\le1/2-\tau
\]

and begins, after its two power conditions, at

\[
\boxed{
 d_B(\beta,\tau)=
\max\left(
0,1/2-2\tau,
\frac{10\beta-9/2-2\tau}{11},
\beta-1/2-\tau/12
\right).
}
\tag{G379.8}
\]

Route143 takes over once `P>=q'`, i.e.

\[
\lambda\ge1/2-\tau.
\]

There is an exact uncovered witness at

\[
\beta=10/19,\qquad \tau=1/4:
\]

\[
\boxed{
 d_G=5/532
 < d_B=5/209
 <1/4.
}
\tag{G379.9}
\]

Thus the interval between G366's descended ceiling and Baker's onset survives. This refutes any statement that G366 has already solved the full nonprimitive lower-prime component.

The phase-gcd divisor multiplicity is only `N^{o(1)}`; the obstruction is theorem range, not restoration count.

## 8. Squarepart / outer gcd / `u=1`

These layers must be separated.

### Existing Baker / Route143 layers
G353's Baker ledger has favorable signs in its squarepart/gcd exponents, and Route143 is already hostile-certified as the full post-descent upper-prime component. Their **own** legal regions therefore remain controlled with their restored arithmetic layers.

### New G366 collar
G366 itself explicitly proves only the primitive squarefree root collar. Its proof has not restored the polynomial squarepart family `v` or all `g,h,g1` layers, and direct FS source checking does not by itself supply this missing uniformity. Therefore **no new G366 deletion is claimed on nontrivial squarepart/outer-gcd lower-prime layers**.

### `u=1`
This prime-peel endpoint is separately harmless. The direct dimension exponent is

\[
E_{u=1}=\alpha+\beta/2-3\delta/2-\eta/2.
\]

At `alpha=1/2` it is at most

\[
1/2+\beta/2<1
\]

for every `beta<1`. Thus `u=1` is deleted throughout the present H5 collar, independently of G366.

## 9. Principal terms and factor-selection multiplicity

Two distinct selection mechanisms must be kept separate.

**Maynard factor selection.** Route138/G349 uses a deterministic physical-modulus factor selector. Maynard averages the complete selected factorable family, so there is no polynomial factor-restoration loss. Route142 then removes that reduced anatomy's principal term directly.

**Prime peel.** Equation (G379.4) sums over **all** primes dividing `u`; it is not a unique factor choice. There are only `N^{o(1)}` tags, but an uncontrolled tag cannot be erased. Equation (G379.6) shows every strict all-small u has such a tag.

**Principal mode.** Route135's zero mode is globally closed, but that global cancellation may not be borrowed sectorwise. Route142 gives the legal sectorwise statement on the reduced side:

- reduced factorable: centered Maynard discrepancy + Route142 principal = **complete anatomy deletion**;
- reduced nonfactorable: Route142 kills the principal, leaving centered/nonzero anatomy;
- nonreduced `(a,N)>1`: Route142 does not give a separate anatomy principal theorem. Those pieces may participate in the globally closed zero mode but cannot be individually marked deleted by this split.

G366 is a nonzero peeled-prime estimate and contributes no new principal cancellation.

## 10. End-to-end H5 map at `alpha=1/2`

With fixed margins:

1. **`beta<10/19`:** complete smooth box deleted by Route135.
2. **`10/19<beta<3/5`, reduced factorable modulus:** complete selected anatomy deleted by Route138+142; Route141 adds no beta range here.
3. **`10/19<beta<13/24`, reduced nonfactorable modulus:** principal deleted by Route142; `u=1` deleted; primitive squarefree nonzero tags partition exactly as in Section 5; nonprimitive and G366-unrestored squarepart layers retain explicit gaps; all-small core survives.
4. **`13/24<=beta<3/5`:** reduced factorable anatomy is still deleted, but G366/Route143 provide no fixed-margin whole prime-peel extension for the reduced nonfactorable centered discrepancy.
5. **Boundaries:** the whole-box/component lines `beta=10/19`, `13/24`, `3/5` and G366 lines `tau=L_beta,U_beta` remain transition collars unless another theorem applies. `tau=B_beta` is only a Baker equality: it is covered by G366 for `beta<17/32`, coincides with the G366 upper boundary at `17/32`, and is a survivor-gap boundary for `beta>17/32`.

This is the required distinction between a **peeled-prime component** and a **whole M-strip**. The strip `10/19<beta<13/24` is **not** closed.

## 11. Comparison with the named survivors

- **G350 nonfactorable complement:** still survives as centered discrepancy after its principal is removed; G366 deletes only a subset of its primitive tagged prime anatomy.
- **G356/G370 all-small core:** still survives as a whole. G379 proves every all-small u has a deep-small tag below G366.
- **G368:** its selector-aware joint four-linear target remains necessary; G366 does not supersede the conditional `beta<8/15` benchmark.
- **G369:** the selected-factor Maynard separability obstruction remains relevant to the canonical all-small split, even though the original physical-modulus factorable branch is already deleted.

## 12. Reproducible checker

`outputs/G379/checker.py` uses exact rational arithmetic and verifies:

- crossings `17/32`, `15/28`, `21/40`;
- Baker's piecewise threshold;
- `F_beta>=B_beta` for black-box FS versus Baker;
- `beta/3<L_beta` throughout the live strip;
- all listed endpoint values;
- the nonprimitive witness `5/532<5/209`.

It was run successfully and ends with:

```text
ALL ASSERTIONS PASSED
```

## Final classification

| Claim | G379 verdict |
|---|---|
| FS arbitrary residual coefficient slot used by G366 | **primary-source verified** |
| G366 primitive squarefree smooth collar | **survives independent source/exponent audit** |
| G366 gives genuinely new primitive lower-prime cells | **YES; Section 5** |
| black-box FS improves Baker on primitive lower-prime strip | **NO** |
| full primitive lower-prime component solved | **NO** |
| full nonprimitive lower-prime component solved | **NO; explicit descent gap** |
| G366 restores all squarepart/outer gcd layers | **NO / not certified** |
| `u=1` remains an H5 obstruction | **NO; separately negligible** |
| all-small canonical core solved | **NO; every u retains a deep-small tag** |
| reduced factorable physical-modulus anatomy solved in Maynard polygon | **YES, Route138+142** |
| reduced nonfactorable principal solved | **YES, Route142** |
| reduced nonfactorable centered discrepancy solved | **NO; only partial component deletion** |
| whole `10/19<beta<13/24` M-strip solved | **NO** |
| Goldbach conjecture | **OPEN** |

Full source/page details, hashes, and the complete family ledger are preserved in `outputs/G379/TRACE.md`.
