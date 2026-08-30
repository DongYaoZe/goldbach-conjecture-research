# PARENT_ROUTE_150 — Wave-6 exact H5 peeled-prime map

Date: 2026-08-30
Status: **CURRENT MAIN-THREAD MAP; certified vs candidate regions separated. Goldbach OPEN.**

Work at the root scale
\[
A=Q=N^{1/2},\qquad M=N^\beta,\qquad P=N^\tau,
\]
inside the primitive squarefree Route139 prime peel, unless explicitly stated otherwise. Every boundary below is used with fixed positive margin.

## A. Hostile-certified baseline

### A1. Complete BC interior
Route135 deletes the entire transformed smooth box for
\[
\beta<10/19.
\]

### A2. Certified joint lower-prime component (Route148 = G366 + G378)
For
\[
1/2<\beta<13/24,
\]
Route148 deletes
\[
\boxed{7\beta-7/2<\tau<2-3\beta.}
\]

### A3. Certified Baker component
In the Baker prime-length window `1/4<=tau<=1/2`, the primitive component saves for
\[
\tau>B(\beta):=\max\{1/4,\ 5\beta-9/4,\ 12\beta-6\}.
\]
The two nontrivial Baker thresholds cross at
\[
\beta=15/28.
\]

### A4. Certified giant/upper prime component
Route143 deletes the full `P>=Q` peeled-prime component for
\[
10/19<\beta<13/24.
\]

### A5. Exact certified crossovers in the Baker window
The Route148 upper boundary meets the first Baker threshold at
\[
2-3\beta=5\beta-9/4
\iff
\boxed{\beta=17/32}.
\]
The Route148 lower boundary reaches the bottom Baker scale at
\[
7\beta-7/2=1/4
\iff
\boxed{\beta=15/28}.
\]
Therefore:

- for
  \[
  \boxed{10/19<\beta<17/32,}
  \]
  Route148 and Baker overlap, and **every primitive squarefree Baker-window component**
  \[
  1/4\le\tau\le1/2
  \]
  is deleted (plus Route148 also reaches below `tau=1/4` down to `7beta-7/2`);

- for
  \[
  \boxed{17/32<\beta<15/28,}
  \]
  the surviving Baker-window gap is
  \[
  \boxed{2-3\beta\le\tau\le5\beta-9/4};
  \]
  the bottom `tau=1/4` is still covered by Route148;

- for
  \[
  \boxed{15/28<\beta<13/24,}
  \]
  two primitive Baker-window collars remain:
  \[
  \boxed{1/4\le\tau\le7\beta-7/2}
  \]
  and
  \[
  \boxed{2-3\beta\le\tau\le12\beta-6}.
  \]
  Baker resumes above the second collar and Route143 handles `tau>=1/2`.

At `beta=13/24` the strict Route148/Route143 margins end; no endpoint theorem is claimed.

## B. Stronger direct FS candidate (Route149 = G377)

Parent primary-source/algebra checking confirms the literal FS Lemma-2.4 / Lemma-2.3 interface and the exponent arithmetic, but dedicated weight/interface hostile duplicates G380--G381 are pending.

Candidate windows:
\[
I_1(\beta)=(3\beta-3/2,\ 2-3\beta),
\]
\[
I_2(\beta)=(4\beta-2,\ 3/2-2\beta),
\]
nonempty for
\[
\beta<7/12.
\]
For `beta<4/7` they overlap, giving the continuous candidate strip
\[
\boxed{3\beta-3/2<\tau<3/2-2\beta.}
\]
At `beta=10/19` this is
\[
3/38<\tau<17/38,
\]
and at `beta=13/24`
\[
1/8<\tau<5/12.
\]

### B1. Candidate consequence below 15/28
Combining Route149 with certified Baker/Route143 would imply, for
\[
10/19<\beta<15/28,
\]
that every primitive squarefree peeled-prime component with
\[
\boxed{\tau>3\beta-3/2}
\]
is deleted. The only prime-scale collar would then be the very-small region
\[
\boxed{\tau\le3\beta-3/2.}
\]
This is stronger than Route148 and reaches far below the old `tau=1/4` all-small threshold.

### B2. Candidate consequence from 15/28 to 13/24
For
\[
15/28<\beta<13/24,
\]
the remaining primitive squarefree prime-scale collars would be
\[
\boxed{\tau\le3\beta-3/2}
\]
and
\[
\boxed{3/2-2\beta\le\tau\le12\beta-6}.
\]

### B3. Beyond 13/24
Route149 itself remains nonempty through `beta<7/12`, but the previous Baker/Route143 upper-prime closure no longer applies. For
\[
13/24<\beta<4/7,
\]
Route149 gives only the medium continuous component
\[
3\beta-3/2<\tau<3/2-2\beta.
\]
For
\[
4/7<\beta<7/12,
\]
it gives two separated components `I1` and `I2`, with a middle gap
\[
2-3\beta\le\tau\le4\beta-2.
\]
Upper/giant prime and additional anatomy remain open.

## C. Why component coverage is not yet anatomy deletion

The squarefree prime peel is the exact identity
\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\]
It sums over **every** prime divisor. Proving all dyadic p-components in a region is useful, but the presence of one theorem-good prime divisor does not automatically eliminate the same `u` if its other prime-divisor terms lie in an uncovered scale. Replacing the identity by a selected prime requires a selector `lambda_p(u)` whose coupling may destroy the FS inner-coefficient interface.

Hence Route149, even if hostile-certified, is initially promoted only as a **component theorem**. G385 is tasked with the component-to-anatomy selector problem; G386 attacks the resulting very-small-prime collar directly.

## D. Other H5 obligations unchanged

- reduced Maynard-factorable anatomy: centered discrepancy controlled by Routes138/141 and principal deleted by scope-corrected Route142;
- reduced nonfactorable centered discrepancy (G350 family): still live;
- all-small exact selector-coupled balanced core (G356/G368--G370): still live, though Route149 may delete many individual peeled-prime components inside it;
- nonprimitive phase, nonreduced gcd, squarepart, and `u=1` layers: still live; G383--G384 target these;
- zero mode remains closed by Route135/G323.

## E. Current child program

- G379: independent end-to-end integration of Route148, active and sibling-blind to G377/G378.
- G380: blind hostile duplicate of Route149.
- G381: hostile exact-weight theorem-interface audit of Route149.
- G382: independent exact exponent/anatomy integrator for Route149.
- G383: nonprimitive descent.
- G384: squarepart extension.
- G385: prime-selector / component-to-anatomy question.
- G386: very-small-prime smooth core.
- G387: two-residual balanced-factor FS/reciprocal attack.

**Goldbach remains OPEN.**
