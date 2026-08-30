# G382 RESULT — exact primitive H5 `(beta,tau)` integrator for Route149/G377

Date: 2026-08-30

Status: **EXACT COMPONENT-PARTITION LEMMA, literature-dependent on the cited BC/Baker/Fouvry--Shparlinski inputs. Goldbach remains OPEN.**

## 1. Scope and verdict

Work only at the primitive squarefree peeled-prime root

\[
A=Q=N^{1/2},\qquad M=N^\beta,\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\]

with exponent-level physical range

\[
0<\tau\le\beta.
\]

This result integrates exactly four mechanisms:

1. Route135 complete Bettin--Chandee smooth-box deletion;
2. Route149/G377 direct Fouvry--Shparlinski Lemma-2.4 signed-residual deletion;
3. corrected Route139/Baker prime-window deletion;
4. Route143 Fouvry--Shparlinski giant-prime deletion, keeping its exact `tau` dependence rather than only its beta-uniform corollary.

Every displayed theorem boundary below requires a fixed positive margin. Equality lines are transition collars unless another listed theorem covers them with its own fixed margin.

The exact beta breakpoints are

\[
\boxed{
\frac{10}{19}<\frac{15}{28}<\frac{13}{24}<\frac{11}{20}<\frac47<\frac7{12}.
}
\]

The new integrator conclusion is that Route149 reaches far below the old Baker/all-small threshold `tau=1/4`, and the exact primitive survivor map changes twice beyond `13/24`: first because Route143 retains a **partial** giant-prime window until `beta=11/20`, then because the two direct-FS intervals separate at `beta=4/7`.

This is a **tagged peeled-prime component map**, not a whole modulus-anatomy or whole `M`-strip deletion theorem.

## 2. Primary theorem interfaces independently checked

### Baker 2012

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2. Cached primary PDF SHA-256:

`2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.

The theorem states

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\qquad Q^{1/2}\le x\le2Q.
\]

Thus at `Q=N^(1/2)` the peeled-prime exponent must lie in the Baker window

\[
\boxed{\frac14\le\tau\le\frac12}.
\]

### Fouvry--Shparlinski 2011

E. Fouvry and I. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011). Cached primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Printed pp.294--296:

- Lemma 2.3:
  \[
  \sum_{q\sim Q}J_K(q)\ll(K^2Q+K^4)K^\varepsilon;
  \]
- Lemma 2.4 allows arbitrary complex coefficients in the inner reciprocal variable, controlled by `||gamma||_infty`, with `L,M<=q`;
- Corollary 2.6 is the published modulus-average branch used by G377.

Printed p.301, Theorem 3.3:

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
\qquad 1\le x\le Q^{3/2}.
\]

The direct Route149 windows automatically satisfy the Lemma-2.4 size conditions: in those windows `tau<1/2`, and from `tau>3beta-3/2` one gets

\[
\beta-\tau<\frac32-2\beta<\frac12
\qquad(\beta>1/2),
\]

so both `P,R<Q` with fixed margin.

For Route143, the physical bound `tau<=beta<7/12<3/4` automatically lies below the Theorem-3.3 ceiling `Q^(3/2)=N^(3/4)`.

## 3. Re-derivation of all four deletion regions

### 3.1 Complete BC

At `alpha=1/2` and `beta>1/2`, Route135 has

\[
E_1=\frac12+\frac{19}{20}\beta,
\qquad
E_2=\frac7{16}+\beta.
\]

The binding inequality is

\[
E_1<1\iff\boxed{\beta<10/19}.
\]

Hence below `10/19` the complete transformed smooth box is deleted; no `tau` partition is needed.

### 3.2 Direct FS Lemma-2.4 signed residual

Route149/G377 gives the two open windows

\[
I_1:
\boxed{3\beta-\frac32<\tau<2-3\beta},
\]

\[
I_2:
\boxed{4\beta-2<\tau<\frac32-2\beta}.
\]

Put

\[
L_1=3\beta-\frac32,\quad U_1=2-3\beta,\quad
L_2=4\beta-2,\quad U_2=\frac32-2\beta.
\]

For `beta>1/2`,

\[
L_1<L_2,\qquad U_1<U_2.
\]

They overlap iff

\[
U_1>L_2
\iff\boxed{\beta<4/7}.
\]

Therefore:

- `1/2<beta<4/7`: direct FS deletes the continuous interval
  \[
  \boxed{L_1<\tau<U_2};
  \]
- `4/7<beta<7/12`: it deletes the two separated intervals `I1` and `I2`;
- at `beta=7/12`, both intervals collapse:
  \[
  L_1=U_1=1/4,\qquad L_2=U_2=1/3.
  \]

### 3.3 Baker

The primitive Route139 fixed-`tau` exponents are

\[
E_{B,1}=\frac{11}{20}+\beta-\frac15\tau,
\qquad
E_{B,2}=\frac12+\beta-\frac1{12}\tau.
\]

Hence Baker requires

\[
\tau>B_1:=5\beta-\frac94,
\qquad
\tau>B_2:=12\beta-6,
\]

in addition to `1/4<tau<1/2`. The two thresholds cross at

\[
B_1=B_2
\iff\boxed{\beta=15/28},
\]

where both equal `3/7`. Thus

\[
B(\beta)=\max(B_1,B_2)=
\begin{cases}
5\beta-9/4,&\beta<15/28,\\
12\beta-6,&\beta>15/28.
\end{cases}
\]

The Baker window disappears when the binding threshold reaches `1/2`:

\[
12\beta-6=\frac12
\iff\boxed{\beta=13/24}.
\]

### 3.4 Route143 giant-prime, exact `tau` dependence

For `tau>=1/2`, retain the primitive residual exponent

\[
\rho=\beta-\tau.
\]

The two Route143/Theorem-3.3 powers are

\[
E_{G,1}=\frac{13}{20}+\frac35\tau+\rho
       =\beta+\frac{13}{20}-\frac25\tau,
\]

\[
E_{G,2}=\frac{13}{24}+\frac56\tau+\rho
       =\beta+\frac{13}{24}-\frac16\tau.
\]

Therefore giant-prime saving requires

\[
\tau>G_1:=\frac52\beta-\frac78,
\qquad
\tau>G_2:=6\beta-\frac{11}{4}.
\]

Again the branch crossover is

\[
G_1=G_2\iff\boxed{\beta=15/28}.
\]

For `beta>15/28`, `G2` binds. It reaches the giant-prime entrance `tau=1/2` at

\[
G_2=1/2\iff\boxed{\beta=13/24}.
\]

This is only the point where **every** `tau>=1/2` is covered. A partial giant window persists until

\[
G_2<\beta
\iff\boxed{\beta<11/20}.
\]

Thus the exact Route143 contribution beyond `13/24` is

\[
\boxed{
13/24<\beta<11/20,\qquad
6\beta-11/4<\tau\le\beta.
}
\]

This partial extension is missed if Route143 is replaced by only the beta-uniform statement `beta<13/24`.

## 4. Exact disjoint primitive `(beta,tau)` partition

The following assignment is disjoint: direct FS is given first ownership of its cells, Baker only of the remaining lower-prime cells, and Route143 of the giant cells. Survivor intervals are the exact complement at exponent level, with theorem-equality lines conservatively retained.

### Region A: `beta<10/19`

**BC:** every `0<tau<=beta` cell deleted.

No survivor in this primitive component.

### Region B: `10/19<beta<15/28`

Let `L1=3beta-3/2`, `U2=3/2-2beta`.

- survivor:
  \[
  \boxed{0<\tau\le L_1};
  \]
- direct FS:
  \[
  \boxed{L_1<\tau<U_2};
  \]
- Baker-only remainder:
  \[
  \boxed{U_2\le\tau<1/2};
  \]
  because here `B(beta)<U2`;
- Route143:
  \[
  \boxed{1/2\le\tau\le\beta}.
  \]

Hence the union deletes every tagged prime cell with

\[
\boxed{\tau>3\beta-3/2}.
\]

### Region C: `15/28<beta<13/24`

Here `B(beta)=12beta-6` and `U2<B(beta)<1/2`.

- very-small survivor:
  \[
  \boxed{0<\tau\le3\beta-3/2};
  \]
- direct FS:
  \[
  \boxed{3\beta-3/2<\tau<3/2-2\beta};
  \]
- medium survivor:
  \[
  \boxed{3/2-2\beta\le\tau\le12\beta-6};
  \]
- Baker:
  \[
  \boxed{12\beta-6<\tau<1/2};
  \]
- Route143:
  \[
  \boxed{1/2\le\tau\le\beta}.
  \]

The two survivor collars are therefore the very-small collar and the new medium gap.

### Region D: `13/24<beta<11/20`

Baker is gone. Direct FS is still continuous because `beta<4/7`. Route143 has only a partial giant window.

- very-small survivor:
  \[
  \boxed{0<\tau\le3\beta-3/2};
  \]
- direct FS:
  \[
  \boxed{3\beta-3/2<\tau<3/2-2\beta};
  \]
- medium/upper survivor:
  \[
  \boxed{3/2-2\beta\le\tau\le6\beta-11/4};
  \]
- Route143:
  \[
  \boxed{6\beta-11/4<\tau\le\beta}.
  \]

This exact collar is smaller than the one obtained by incorrectly declaring Route143 dead at `beta=13/24`.

### Region E: `11/20<beta<4/7`

Baker and Route143 have no saving cells. The two direct-FS branches still overlap.

- very-small survivor:
  \[
  \boxed{0<\tau\le3\beta-3/2};
  \]
- direct FS:
  \[
  \boxed{3\beta-3/2<\tau<3/2-2\beta};
  \]
- full upper survivor:
  \[
  \boxed{3/2-2\beta\le\tau\le\beta}.
  \]

### Region F: `4/7<beta<7/12`

The direct-FS branches separate.

- very-small survivor:
  \[
  \boxed{0<\tau\le3\beta-3/2};
  \]
- direct FS branch 1:
  \[
  \boxed{3\beta-3/2<\tau<2-3\beta};
  \]
- middle survivor:
  \[
  \boxed{2-3\beta\le\tau\le4\beta-2};
  \]
- direct FS branch 2:
  \[
  \boxed{4\beta-2<\tau<3/2-2\beta};
  \]
- upper survivor:
  \[
  \boxed{3/2-2\beta\le\tau\le\beta}.
  \]

At `beta=4/7`, the two direct-FS intervals meet only at the unproved equality point `tau=2/7`; at `beta=7/12`, both fixed-power intervals collapse.

## 5. Exact crossover checkpoints

All were re-derived with exact rational arithmetic:

\[
\beta=10/19:
\quad
L_1=3/38,\quad U_2=17/38,\quad B_1=29/76.
\]

\[
\beta=15/28:
\quad
U_2=B_1=B_2=3/7.
\]

\[
\beta=13/24:
\quad
L_1=1/8,\quad U_2=5/12,\quad B_2=G_2=1/2.
\]

\[
\beta=11/20:
\quad
L_1=3/20,\quad U_2=2/5,\quad G_2=\beta=11/20.
\]

\[
\beta=4/7:
\quad
U_1=L_2=2/7.
\]

\[
\beta=7/12:
\quad
L_1=U_1=1/4,\qquad L_2=U_2=1/3.
\]

`outputs/G382/checker.py` verifies these identities and the complete union/complement partition on exact rational grids. It ends with

```text
GRID_PARTITION_CHECK=PASS
ALL_ASSERTIONS_PASSED
```

## 6. Route149 really penetrates below the old `tau=1/4` all-small threshold

The first direct-FS branch contains `tau=1/4` iff

\[
3\beta-\frac32<\frac14<2-3\beta.
\]

Both inequalities are equivalent to

\[
\boxed{\beta<7/12}.
\]

Therefore every fixed-margin beta cell in the entire Route149 range has a nonempty deletion **below** `tau=1/4`.

At the old BC wall,

\[
\beta=10/19:\qquad
\boxed{3/38<\tau<1/4}
\]

is already part of the direct-FS deletion, so Route149 penetrates substantially deeper than the old Baker prime window.

The remaining universal tagged lower frontier is

\[
\boxed{\tau\le3\beta-3/2}.
\]

## 7. Tagged component versus whole modulus anatomy

For squarefree `u>1`, the exact prime peel is

\[
\boxed{
\kappa(u)
=-\frac{2}{\log u}
\sum_{p\mid u}\kappa(u/p)\log p.
}
\]

The bookkeeping object is therefore a tagged pair `(u,p)`. A single modulus `u` appears once for **every** prime divisor `p|u`.

Consequences:

1. The partition above deletes exactly the tagged prime-divisor cells lying in its certified `tau` regions.
2. Merely knowing that a modulus `u` has **one** controlled prime divisor does not delete that modulus: all its uncontrolled prime-divisor terms remain in the exact identity.
3. A specially restricted modulus sub-anatomy on which **every** prime divisor lies in certified cells can be deleted after summing its divisor-many (`N^{o(1)}`) tags.
4. The full primitive squarefree modulus anatomy is not deleted because the global tag partition contains explicit survivor cells, beginning with the very-small region `tau<=3beta-3/2`.

For strict all-small squarefree moduli, an additional elementary check is useful. Since `beta>1/2` and every prime has `tau<1/4`, there are at least three prime factors, so

\[
\tau_{\min}\le\beta/3.
\]

The equality

\[
\frac\beta3=3\beta-\frac32
\]

occurs at

\[
\boxed{\beta=9/16}.
\]

Hence for `beta>9/16`, every strict all-small modulus has at least one prime tag inside the unresolved very-small collar. For smaller beta this particular smallest-factor argument does not force an unresolved tag for every modulus, but the component map still does not justify deleting the entire all-small anatomy.

Thus Route149 component deletion must not be promoted to a whole `M`-strip statement.

## 8. Blind-protocol comparison with G379

The provisional partition above was written durably to `TRACE.md` **before** reading G379.

Afterward, `outputs/G379/RESULT.md` was inspected only as an independent comparison. G379 studies the separate G366 collar with lower line

\[
7\beta-7/2,
\]

not Route149's

\[
3\beta-3/2.
\]

Therefore G379's `17/32` crossover is not part of the requested Route149/G377 integrator and was not imported. The comparison caused no change to the G382 partition. It only independently confirms the tagged-prime-versus-modulus distinction.

For scale comparison:

- at `beta=10/19`, Route149 begins at `3/38`, while G366's line is `7/38`;
- at `beta=13/24`, Route149 begins at `1/8`, while G366's line is `7/24`.

## 9. Final classification

| Claim | G382 verdict |
|---|---|
| BC complete primitive box for `beta<10/19` | **hostile-certified imported theorem** |
| Route149/G377 direct signed-residual windows | **literature-dependent proved component input** |
| corrected Baker fixed-`tau` window | **hostile-certified imported component input; arithmetic re-derived** |
| Route143 exact giant-prime `tau` threshold | **primary-source compatible; exact exponent ledger re-derived** |
| six-beta-interval disjoint partition above | **proved_lemma from the imported inputs** |
| Route149 reaches below `tau=1/4` | **YES, for every fixed-margin `beta<7/12`** |
| Route143 has useful cells beyond `13/24` | **YES, partial giant window until `beta<11/20`** |
| whole primitive squarefree prime-peel anatomy deleted through `7/12` | **NO** |
| any whole H5 `M` strip beyond `10/19` deleted by these four mechanisms alone | **NO** |
| Goldbach conjecture | **OPEN** |

**Goldbach remains OPEN.**
