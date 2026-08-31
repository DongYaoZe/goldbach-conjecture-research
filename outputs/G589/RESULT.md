# G589 RESULT — independent full-coverage audit of G583 C0=8 and J=9

Date: 2026-08-31
Durable child: `goldbach-g589-260831`
Logical session: `s_0b47197321be322a5a3f4695`

## Executive verdict

**PASS WITH AN EXPLICIT ANCESTRY COVERAGE REPAIR AND A NECESSARY COMPONENT-SCOPE GUARDRAIL.**

G589 independently reconstructed the Route125/216/G527/G528 scope and durably recorded that reconstruction **before** opening G583. The initial independent concern was correct as a provenance statement: Route125/216/G527/G528 do not themselves state the numerical convention

\[
AB,MF\ge N/L^8,
\qquad L=\log N,
\]

and G528 explicitly left the transition logarithmic exponent only as some finite `C0`.

After unblinding G583 and reopening the earlier hostile-certified endpoint ancestry, however, the apparent full-coverage gap can be repaired **without a new analytic theorem**. Route117/G238 proves that for every fixed endpoint-saving exponent `A_ep>0`, the original two additive shares

\[
x=ab,\qquad y=N-ab
\]

may be restricted to

\[
x,y>N/L^{A_{ep}+4}
\]

with error `O_{A_ep}(N L^{-A_ep})`. Choose

\[
\boxed{A_{ep}=3.}
\]

Then the discarded endpoint part is `O(N/L^3)=o(N/L)` and the maintained physical shares satisfy

\[
x,y>N/L^7.
\tag{589.1}
\]

The Route125 logarithmic lift is exact on the surviving `y>1` part and writes `y=mf`. On G583's explicit factor-two partition, a cell with scales `A,B,M,F` has

\[
ab\le 4AB,\qquad mf\le 4MF.
\]

Therefore (589.1) implies, for `L>4`,

\[
\boxed{AB,MF>N/(4L^7)>N/L^8.}
\tag{589.2}
\]

Thus G583's numerical central convention is not merely an arbitrary subcomponent once Route117 is inserted at the correct earlier point: it covers every maintained additive-share cell of the **residual-free U1 transition packet being normalized**, up to an already-negligible global endpoint error.

With that repair, G589 independently certifies the numerical binding ledger

\[
\boxed{
\mathcal T_{\rm trans}(Z)
\ll
N Z^{-1/4}L^8+N^{1-c_\beta}
}
\tag{589.3}
\]

on every fixed compact beta substrip of

\[
\frac9{16}<\beta<\frac7{12},
\]

for the maintained Route125/216 transition/equality family and G583's concrete normalization. Hence the source-safe numerical transition constant is

\[
\boxed{C_{0,\mathrm{explicit}}=8.}
\tag{589.4}
\]

The prescribed-prime refinement is also arithmetically and physically sound **with its original scope retained**. If the residual cofactor is restricted to a deterministic one-count product of exactly `J` primes in **fixed prescribed positive-power dyadic windows**, then

\[
\boxed{
\mathcal T_J(Z)
\ll_J
N Z^{-1/4}L^{7-J}+N^{1-c_\beta}.
}
\tag{589.5}
\]

Consequently

\[
\boxed{J=9}
\]

is the smallest integer guaranteed by this direct prescribed-window ledger to give `o(N/L)` at `Z=1`: `J=9` gives `N L^{-2}`, while `J=8` gives only `O(N/L)`.

**Crucial guardrail:** this does **not** say that every residual with nine prime factors, nor every arbitrary squarefree residual, is deleted. The `L^{-J}` density is certified only when the `J` prime factors lie in fixed prescribed macroscopic windows with a deterministic one-count rule. Summing freely over all factor scales is a different family and may restore logarithmic/loglog mass. Thus `J=9` is a structural-component threshold, not a whole-transition-nucleus closure.

No whole Route216 survivor, whole U1, H5, or Goldbach closure follows. **Goldbach remains OPEN.**

---

## 1. Independence fence and scope reconstruction

Before reading `outputs/G583/RESULT.md` or `TRACE.md`, G589 read the protocol, Route125, Route216, G527 and G528 and wrote a durable pre-G583 checkpoint to `outputs/G589/TRACE.md`.

That blind reconstruction established:

1. Route125 works on logarithmically central/macroscopic lifted boxes but its parent record uses an unspecified fixed logarithmic share exponent.
2. Route216 deletes fixed-margin factorable residual-free U1 families and retains transition/equality collars; it does not state `AB,MF>=N/L^8`.
3. G527 proves the transition critical power `NZ^{-1/4}` and leaves a fixed polylogarithmic restoration overhead.
4. G528 source-audits the theorem interface and proves existence of a finite `C0`, but explicitly declines to assign a numerical value because the inherited smooth/grouped/frequency ledger was still `L^{O(1)}`.

Accordingly the numbers `8` and `9` had to be justified by new normalization content or a precise repair; they could not be inherited by fiat.

---

## 2. Full additive-share coverage: the missing explicit link

### 2.1 Route117 endpoint theorem

The hostile-corrected Route117 synthesis, based on G238/G242, exactly reassembles the pre-lift residual as

\[
\mathcal R(N)=\sum_{x+y=N,\ y>R}F_Q(x)\mu(y).
\]

For every fixed `A_ep>0`, it proves

\[
\boxed{
\mathcal R(N)
=
\sum_{\substack{x+y=N\\x,y>N/L^{A_{ep}+4}}}
F_Q(x)\mu(y)
+O_{A_{ep}}(N L^{-A_{ep}}).
}
\tag{589.6}
\]

This is a global endpoint deletion on the physical fixed-target object, before any later Route125 physical-modulus factorization.

Set `A_ep=3`. Then

\[
x,y>N/L^7,
\qquad
E_{\rm endpoint}=O(N/L^3)=o(N/L).
\tag{589.7}
\]

This choice deliberately leaves one spare logarithmic power relative to G583's desired scale-product floor.

### 2.2 Transfer through the exact Route125 lift

On the surviving `y>1` packet Route125 uses the exact logarithmic lift

\[
\mu(y)
=-\frac1{\log y}
\sum_{mf=y}(\mu*\mu)(m)\log f.
\tag{589.8}
\]

Thus the second additive share is exactly `y=mf`; the first remains `x=ab`. No approximation, target average, or sectorwise zero-mode argument is involved.

G583's concrete smooth partition has each variable supported within a factor two of its scale. Hence

\[
ab\le4AB,
\qquad
mf\le4MF.
\]

Combining with (589.7),

\[
AB>\frac{N}{4L^7},
\qquad
MF>\frac{N}{4L^7}.
\]

For `L>4`,

\[
\frac1{4L^7}>\frac1{L^8},
\]

which proves (589.2).

This is the precise full-coverage repair absent from G583's prose. Route135 confirms the correct ancestry order: tiny additive-share boxes are handled by the separately certified Route117 endpoint deletion, while Route125/135 concerns the remaining central/macroscopic lifted boxes.

### 2.3 What this coverage does and does not mean

The repair covers all maintained **additive-share cells** of the residual-free U1 transition/equality packet to which G583 applies. It does not turn the transition theorem into a theorem for:

- the giant-prime × tiny-cofactor structural core outside the transition family;
- beta endpoint slices not certified by the transition theorem;
- non-residual-free U1/H5 anatomies;
- arbitrary later survivor faces.

So “full coverage” here means full coverage of the maintained G527/G528 transition packet, not full Route216 or Goldbach coverage.

---

## 3. Independent audit of the numerical `C0=8` ledger

### 3.1 Explicit dyadic family count: `+4`

G583's `C^12` multiplicative partition is supported in `[1/2,2]`. For any positive integer variable bounded by `N`, the number of possible dyadic scales is at most

\[
D_N=\lceil\log_2N\rceil+3\le2L
\]

for sufficiently large `N`. The four lifted variables `a,b,m,f` therefore contribute at most

\[
D_N^4\le16L^4.
\]

Thus

\[
\boxed{B_{\rm dyad}=4.}
\tag{589.9}
\]

The asymmetric Vaughan `B` term is grouped at fixed product `n` **before** internal factor subdivision, so no polynomial or additional logarithmic `d,\ell,k` dyadic family is restored after Irving. The transition `Z`-dyads sum geometrically under `Z^{-1/4}` and cost `O(1)`.

### 3.2 Grouped Vaughan coefficient: `+5/2` in `L^2`

The naked complete grouped coefficient is

\[
B(n)=
\sum_{d\ell k=n\atop d\le U,\ \ell\le V}
\mu(d)\Lambda(\ell),
\qquad U=P^{2/5},\quad V=P^{5/8}.
\]

After G583 moves the coupled smooth/log-lift/reciprocity factors into direct Abel variation and treats the external gcd families separately, the remaining per-cell coefficient has

\[
|\eta_n|
\ll
\sum_{\ell\mid n}\Lambda(\ell)\tau(n/\ell)
\le
\tau(n)\sum_{\ell\mid n}\Lambda(\ell)
=	au(n)\log n.
\tag{589.10}
\]

The elementary prime-power inequality

\[
\tau(n)^2\le d_4(n)
\]

follows from

\[
(e+1)^2\le {e+3\choose3}
\]

for every prime-power exponent `e`. Also

\[
\sum_{n\le x}d_4(n)
=\#\{a b c d\le x\}
\le x(1+\log x)^3.
\]

Therefore

\[
\boxed{
\|\eta\|_2
\ll P^{1/2}L^{5/2}.
}
\tag{589.11}
\]

The binding coefficient cost is thus exactly `+5/2`, not the older robust `L^{4+B_eta}` fallback from G557.

### 3.3 Direct Abel separation: `0`

After extracting the one macroscopic Route125 lift logarithm, the normalized weight contains

\[
\frac{\log b\log f}{L\log(mf)}.
\]

By (589.2), throughout the surviving cells

\[
\log(mf)=L+O(\log L)
\]

and is bounded below by a positive constant multiple of `L`. Scale-normalized derivatives of this factor and of the fixed `C^12` cutoffs have absolute bounded variation. Repeated Abel summation therefore costs an `O(1)` Stieltjes mass rather than an unfrozen Mellin/tensor `L^{O(1)}` mass:

\[
\boxed{B_{\rm sep}=0.}
\tag{589.12}
\]

No replacement of `1/\log(mf)` by a constant is made.

### 3.4 Material frequencies and the `L^{-32}` tail: `0`

Let

\[
H=QP/N=N^{\beta-1/2}>1.
\]

With 12 derivatives the normalized Poisson coefficients satisfy

\[
|c_h|\ll (1+|h|/H)^{-12}.
\]

The three-variable reciprocity/Abel weight costs at most

\[
(1+|h|/H)^3.
\]

Thus the complete weighted family is summable after the inherited `H^{-1}` normalization:

\[
H^{-1}\sum_h
|c_h|(1+|h|/H)^3
\ll1.
\tag{589.13}
\]

For the chosen core `|h|\le HL^4`, the tail has integral exponent

\[
12-3-1=8,
\]

hence

\[
\boxed{
H^{-1}\sum_{|h|>HL^4}|c_h|(1+|h|/H)^3
\ll L^{-32}.
}
\tag{589.14}
\]

Even after the complete `L^8` binding restoration this leaves `L^{-24}`, comfortably `o(L^{-1})`. Therefore

\[
\boxed{B_{\rm freq}=0.}
\tag{589.15}
\]

is numerically safe.

### 3.5 Gcd/divisor restoration: `0` on the binding branch

Two distinct layers must not be conflated.

**Route125 outer gcd.** The corrected estimates retain powers such as `g^{-9/5}` or `g^{-15/8}`. Consequently

\[
\sum_{g\mid N}\frac{\tau(g)}{g^{9/5}}
\le
\prod_p(1+2p^{-9/5})<\infty,
\]

and similarly for `15/8`. This is an absolute convergent aggregation, not a hidden `\tau(N)` family.

**Irving numerator gcd.** Irving Lemma 3.2 directly removes the coprimality-to-numerator hypothesis by writing the fixed numerator as `a=uvc`. The hostile G527/G528 source audit identifies reciprocal powers on the critical support-removal branch (in particular `u^{-5/4}v^{-3/2}`), so the relevant divisor states are absolutely summable. Giant physical primes dividing the material numerator are a separately sparse fixed-power branch.

Thus

\[
\boxed{B_{\rm gcd}=0.}
\tag{589.16}
\]

on the power-exact branch.

---

## 4. Primary-source logarithms and exact arithmetic

G589 directly read:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 3.2 and proof.
2. É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), Lemma 2.1.

Fouvry--Shparlinski's literal incomplete Kloosterman bound contains the square-root term

\[
\boxed{
\tau(c)\tau((a,c))\log(2c)c^{1/2}.
}
\tag{589.17}
\]

In the transition critical branch, `c=r p_1p_2`. Away from the separately negligible giant-prime numerator divisors,

\[
\tau(c)\ll\tau(r),
\qquad
\tau((a,c))\ll\tau(r).
\]

This term enters before Irving's final square root, so after the root it contributes

\[
\tau(r)L^{1/2}.
\]

For unrestricted squarefree `r`,

\[
\sum_{r\asymp R}\tau(r)\ll RL,
\]

which gives the source cost

\[
\boxed{L^{3/2}=L^{1/2+1}.}
\tag{589.18}
\]

The giant-prime pair count contributes `L^{-1}` after the same square root, and the Route125 logarithmic lift contributes `L^{+1}`. These cancel at the binding logarithmic level.

Combining all terms gives exactly

\[
\underbrace{\frac12}_{\text{F-S log after root}}
+
\underbrace{1}_{\tau(r)\text{ first moment}}
+
\underbrace{\frac52}_{\eta\ L^2}
+
\underbrace{4}_{\text{four dyads}}
+
\underbrace{1}_{\text{Route125 lift}}
-
\underbrace{1}_{\text{giant-prime density}}
=
\boxed{8}.
\tag{589.19}
\]

Direct Abel, weighted material frequencies, transition `Z`-dyads and critical gcd states contribute zero additional logarithmic exponent. This independently verifies (589.3)--(589.4).

---

## 5. Prescribed `J`-prime residuals and why `J=9` is exact

G550's structural component fixes positive exponents

\[
\rho_1,\ldots,\rho_J>0,
\qquad
\rho_1+\cdots+\rho_J=\lambda,
\]

and a deterministic ordering/one-count rule, and requires

\[
r=s_1\cdots s_J
\]

with each `s_j` prime in a **prescribed positive-power dyadic window**. One polylogarithmic `Z` displacement may be absorbed into one chosen window.

Elementary prime upper bounds then give

\[
\boxed{
\#\mathcal R_J(Z)\ll_J R/L^J.
}
\tag{589.20}
\]

No cancellation is used. Moreover

\[
\tau(r)=2^J,
\]

which is a constant depending only on fixed `J`. Therefore the unrestricted `+1` from the first moment of `\tau(r)` disappears, while the physical residual family contributes `-J` logarithms.

Starting from (589.19), the direct prescribed-window exponent is

\[
8-1-J
=
\boxed{7-J}.
\tag{589.21}
\]

Hence at `Z=1`,

\[
J=8:\quad N L^{-1}
\]

is only a big-O boundary, while

\[
J=9:\quad N L^{-2}=o(N/L).
\]

Therefore

\[
\boxed{J_{\min}=9}
\tag{589.22}
\]

for the **fixed prescribed-window structural component**.

This is one logarithm sharper than mechanically applying the unrestricted `C0=8` rule `J>C0+1`, which would give `J>=10`, because the direct restricted-family calculation removes the unrestricted `\tau(r)` first-moment logarithm before charging the `L^{-J}` density.

### Non-covering warning

Equation (589.20) is not uniform over arbitrary factorizations into `J` primes with freely varying scales. If the prime-factor windows are allowed to range, summing over their scales restores logarithmic/loglog mass. G550 explicitly warns that fixed-`\Omega(r)` sets do not give one full `1/L` per unconstrained factor. Thus:

\[
\boxed{
J=9\text{ closes the prescribed-window component only.}
}
\tag{589.23}
\]

It does not close the unrestricted residual family.

---

## 6. Complete restoration ledger

For clarity, the audited physical restoration is:

| family / weight | binding log cost | G589 verdict |
|---|---:|---|
| F-S completion log after Irving root | `+1/2` | primary-source verified |
| unrestricted residual `tau(r)` first moment | `+1` | valid; absent for fixed prescribed-J residual |
| grouped complete Vaughan coefficient | `+5/2` in `L^2` | independently derived |
| Route125 `a,b,m,f` dyadic scales | `+4` | explicit `C^12` partition |
| Route125 log lift | `+1` | exact on surviving `mf>1` |
| giant-prime density after root | `-1` | inherited/source-audited transition geometry |
| direct Abel separation | `0` | bounded total variation |
| material `h` family | `0` | weighted `H^{-1}` moment; tail `L^-32` |
| transition `Z`-dyads | `0` | geometric `Z^-1/4` summation |
| internal Vaughan factor cells | `0` | grouped before subdivision |
| Route125 outer gcd | `0` | convergent reciprocal-power sum |
| Irving critical numerator gcd | `0` | convergent support-removal weights |
| one-count factor selector | `0` | deterministic |
| Route117 endpoint share deletion | separately `O(N/L^3)` | already `o(N/L)` |

There is no unaccounted positive logarithmic family in the maintained transition packet under this implementation.

---

## 7. Consequences and precise scope

### Proved / source-safe in G589

1. The G583 numerical arithmetic is correct.
2. The explicit `C^12`/Abel/frequency/gcd implementation gives the unrestricted transition exponent `C0=8`.
3. The apparent additive-share coverage gap in G583's prose is repaired by hostile-certified Route117 with `A_ep=3`, before the exact Route125 lift.
4. Thus `C0=8` applies to every maintained additive-share cell of the residual-free U1 transition/equality packet, on fixed compact beta substrips, not merely a hand-selected central subcell.
5. The material tail `L^{-32}` is more than sufficient after complete `L^8` restoration.
6. For a fixed prescribed positive-power `J`-prime residual-window component, the direct exponent is `7-J`, and `J=9` is the smallest integer yielding little-oh relative to `N/L`.

### Not proved

1. `J=9` does not cover arbitrary squarefree residual `r`.
2. It does not cover all nine-prime residuals with free factor scales.
3. `C0=8` by itself does not delete the exact `Z=1` unrestricted transition nucleus; it only numerically normalizes it.
4. No whole giant-prime × tiny-cofactor core theorem follows.
5. No beta endpoint theorem follows by continuity.
6. No whole U1/H5/Goldbach theorem is obtained.

For unrestricted residuals, (589.3) implies that if `Z=L^z`, the existing positive transition estimate is little-oh relative to `N/L` only when

\[
\frac z4>9,
\qquad\text{i.e.}\qquad
\boxed{z>36},
\tag{589.24}
\]

with strict margin. The bounded inner collar including `Z=1` remains the live unrestricted transition nucleus.

---

## 8. Primary/project provenance

Key source hashes read directly by G589:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G589.md`: `1493a454d8a327bed489ef6a8493b8e6bf245948942d77e68f05bd3927477dc8`
- G583 RESULT: `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`
- G557 RESULT: `609b082f485500efec97a84043afe0b09bbcb31d14c401f9174e3be84ba889c0`
- G550 RESULT: `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`
- G527 RESULT: `782b1549d5a37c38fe7fd8e9e8c186a3bc43cd4e6a8843bec8f2d9aa3159f0bd`
- G528 RESULT: `a078c748d909975763d8f56591c95529bc509b263b61acb506e20e97b6d315af`
- Route117 synthesis: `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`
- Route125 synthesis: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- Route135 synthesis: `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`
- Route216 synthesis: `ce567854620653a601a4de4d9ae4c29ce1d6c6e6d75131f5c4256b19bebb1794`
- Irving primary text: `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`
- Fouvry--Shparlinski primary text: `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`

The exact arithmetic and coverage inequalities are checked independently in `outputs/G589/checker.py`; finite checks are only diagnostics for algebra, not substitutes for the cited proofs.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
