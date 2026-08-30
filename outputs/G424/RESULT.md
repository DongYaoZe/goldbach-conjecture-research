# G424 RESULT - conditional H5 end-to-end integrator after Wave10 candidates

Date: 2026-08-30
Durable child: `goldbach-g424-260830`

## Verdict

**Integrator / survivor-map theorem note. Goldbach remains OPEN.**

This child does not create a new analytic estimate. It integrates the currently parent-certified H5 routes

- Route153 (direct Fouvry--Shparlinski signed residual),
- Route156 (numerator-gcd descent),
- Route158 (good-prime selector promotion),
- Route160 (squarepart extension),
- Route161 (selector x squarepart x descent compatibility),
- Route162 (primitive-squarefree survivor anatomy),
- Route169 (T0 first-crossing deletion through `beta<9/16`),
- Route170 (FS Lemma-2.7 one-medium deletion),

and overlays the still-unverified Wave10 positive candidates G402, G404, and G405 **conditionally**.

At the time of final integration, the assigned blind duplicates G415, G416, and G417 had **no RESULT.md available**. Therefore:

- G404 is not promoted;
- G402 is not promoted;
- G405 is not promoted.

Every statement depending on one of them is labeled conditional below.

The key end-to-end conclusions are:

1. On the **reduced primitive-squarefree root**, certified Routes169+170 already leave no structural survivor on fixed-margin cells for
   \[
   \boxed{10/19<\beta<7/13.}
   \]
2. **If G404 passes**, the remaining one-medium collar is deleted and this reduced primitive-squarefree closure extends exactly to
   \[
   \boxed{10/19<\beta<13/24}
   \]
   on fixed-margin cells. G404 does not touch the later U1 anatomy.
3. Conditional G405 makes the relation to the sharp T0 wall exact: the **lower U1 collar is born at the same `beta=9/16` wall where certified T0 deletion stops**; the upper U1 collar already exists before that wall and persists afterward.
4. M1/M2 are born only at
   \[
   \boxed{\beta>4/7,}
   \]
   but they are **not the only current survivors anywhere below `7/12`**. By then T0 has already returned (`beta>9/16`) and conditional G405 still leaves lower and upper U1 collars.
5. Conditional G402 gives a genuine **pure-tiny squarepart** first-crossing wedge with beta projection to `beta<3/4`, but it deletes only the pure-tiny no-good branch. It does not classify/delete all squarepart no-good anatomy and it does not remove original physical-modulus overlap.

All statements below are on a fixed adversarial even target `N`; no average over `N` is used.

---

## 1. Coordinates and the disjoint top-level anatomy

At the Route153/Route162 H5 root use
\[
Q=A=N^{1/2},\qquad M=N^\beta.
\]
On cube-free `kappa=mu*mu` support write uniquely
\[
m=u v^2,
\qquad u,v\text{ squarefree},\qquad (u,v)=1,
\]
and put
\[
V=N^\nu,\qquad U=N^\gamma,
\qquad \gamma=\beta-2\nu.
\]

The first disjoint split must be made **before** applying the reciprocal theorems:

### P. Reduced physical-modulus root
\[
\boxed{(q,m)=1.}
\]
This contains:

- P0: primitive squarefree face `nu=0` (`m=u` squarefree);
- Psq: nontrivial squarepart face `nu>0`.

### Ophys. Original physical-modulus overlap
\[
\boxed{(q,m)>1.}
\]
For squarepart cells this includes overlap through `u`, through `v`, or both.

**Ophys remains a separate H5 survivor/target throughout this note.** Route156 does not remove it. Route156 removes the different nonprimitivity
\[
(K_j,q)>1
\]
of the post-Poisson numerator by exact descent. These two gcd mechanisms must not be conflated.

All subsequent primitive/squarepart maps refer to P unless explicitly stated otherwise.

---

## 2. Primitive-squarefree notation

On `nu=0` define
\[
a=3\beta-\frac32,
\qquad b=\frac32-2\beta,
\qquad c=12\beta-6,
\qquad d=6\beta-\frac{11}{4},
\]
\[
\ell=2\beta-\frac34,
\qquad h=1-\beta,
\]
and for `beta>4/7`,
\[
m_-=2-3\beta,
\qquad m_+=4\beta-2.
\]

The relevant exact beta order is
\[
\boxed{
\frac{10}{19}<\frac{15}{28}<\frac7{13}<\frac{13}{24}
<\frac{11}{20}<\frac9{16}<\frac47<\frac7{12}.
}
\tag{424.1}
\]

Route162's survivor shapes are T0, one-medium/U1, and for `beta>4/7`, M1/M2. Route169 and Route170 then delete some of those shapes.

---

## 3. Certified-only primitive-squarefree survivor map

The following table uses **only parent-certified routes**. Equality lines and fixed-margin transition collars are not included in the deletion claim; they are restored in Section 9.

| beta strip | Route162 starting survivors | certified deletions | certified survivor after integration |
|---|---|---|---|
| `10/19 < beta < 15/28` | T0 only | Route169 deletes T0 | **none** |
| `15/28 < beta < 7/13` | T0 + one-medium `b<=tau<=c` | Route169 deletes T0; Route170 deletes the entire one-medium band | **none** |
| `7/13 < beta < 13/24` | T0 + one-medium `b<=tau<=c` | Route169 deletes T0; Route170 deletes `b<=tau<h` | **one-medium collar `h<=tau<=c`** |
| `13/24 < beta < 11/20` | T0 + U1 `b<=tau<=d` | Route169 deletes T0 | **U1 `b<=tau<=d`** |
| `11/20 < beta < 9/16` | T0 + U1 `b<=tau<=beta` | Route169 deletes T0 | **U1 `b<=tau<=beta`** |
| `9/16 < beta < 4/7` | T0 + U1 `b<=tau<=beta` | T0 is beyond Route169's sharp wall | **T0 + U1** |
| `4/7 < beta < 7/12` | T0 + U1 + M1 + M2 | no later certified whole-shape deletion beyond the inherited components | **T0 + U1 + M1 + M2** |

Thus the certified reduced primitive-squarefree H5 root is structurally empty on fixed-margin cells through
\[
\boxed{10/19<\beta<7/13.}
\tag{424.2}
\]
This is **not** a whole-H5 statement because Ophys, theorem collars, and squarepart cells are separate.

---

## 4. Exactly what closes if G404 passes

G404 starts from precisely the certified Route170 residual one-medium collar
\[
\frac7{13}<\beta<\frac{13}{24},
\qquad
h=1-\beta\le\tau\le c=12\beta-6.
\tag{424.3}
\]
It claims that keeping `kappa(r)` inside Baker's Heath--Brown Type-II block and absorbing the whole residual before Baker Lemmas 9--10 gives a uniform residual gain `R^{-11/48}` and deletes the entire collar.

At the primary-source level, Baker Lemmas 9--11 do have the two-variable reciprocal-energy architecture used by G404. However, G415 is the assigned blind hostile audit and had not returned at integration time. Therefore G404 remains conditional.

### Conditional consequence if G404 is hostile-certified

Then the third line of the certified table becomes empty:
\[
\boxed{
7/13<\beta<13/24:\quad \text{no reduced primitive-squarefree survivor.}
}
\tag{424.4}
\]
Combining (424.2) and (424.4), the reduced primitive-squarefree root would be closed on every compact fixed-margin cell in
\[
\boxed{
10/19<\beta<13/24.
}
\tag{424.5}
\]

This is the **only new beta strip closed by G404**. It does not delete:

- the later U1 bands beginning at `13/24`;
- T0 beyond `9/16`;
- M1/M2;
- squarepart no-good anatomy;
- Ophys;
- theorem-boundary collars.

At `beta=7/13` the Route170 upper line and the residual collar meet (`h=c`); at `beta=13/24` G404 reaches its critical upper face. Both remain boundary/collar targets without a separate margin theorem.

---

## 5. Conditional G405 overlay: U1 lower/upper collars and the T0 wall

G405 independently attaches Fouvry--Shparlinski Lemma 2.7 to the later Route162 U1 anatomy. Its raw strict window is
\[
\boxed{
\ell=2\beta-\frac34<\tau<h=1-\beta.
}
\tag{424.6}
\]
G417, the assigned blind duplicate, had not returned, so all G405 consequences remain conditional.

If G405 passes, the later primitive-squarefree map refines as follows.

### `13/24 < beta < 11/20`
Starting U1 is `b<=tau<=d`. Conditional G405 deletes `b<=tau<h`, leaving
\[
\boxed{h\le\tau\le d.}
\tag{424.7}
\]
Only an **upper U1 collar** survives.

### `11/20 < beta < 9/16`
Starting U1 is `b<=tau<=beta`. Conditional G405 leaves
\[
\boxed{h\le\tau\le\beta.}
\tag{424.8}
\]
Again only the upper collar survives. Certified T0 is still deleted in this range.

### `9/16 < beta < 7/12`
Now
\[
\boxed{b<\ell<h<\beta.}
\]
Conditional G405 leaves two collars:
\[
\boxed{b\le\tau\le\ell}
\tag{424.9L}
\]
and
\[
\boxed{h\le\tau\le\beta.}
\tag{424.9U}
\]

The lower collar width is
\[
\ell-b=4\beta-\frac94,
\tag{424.10}
\]
which is zero exactly at
\[
\boxed{\beta=9/16.}
\]

This gives the exact relation requested in G424:

- the **upper U1 collar is already present before `9/16`**;
- the **lower U1 collar is born exactly at `9/16`**;
- **the same `9/16` is the sharp certified T0 first-crossing wall** from Route169;
- therefore immediately above `9/16`, the primitive-squarefree obstruction simultaneously contains T0 plus both U1 collars (conditional on G405's central deletion).

At the top endpoint
\[
\ell=h\iff\beta=7/12,
\]
so the conditional central U1 deletion window collapses and the lower/upper collars meet.

G405 also proves only an **analytic squarepart Lemma-2.7 attachment**
\[
2\beta-2\nu-\frac34<\tau<1-\beta,
\tag{424.11}
\]
not a squarepart survivor classification. It may not be turned into a squarepart whole-anatomy deletion until the actual `(beta,nu)` no-good set is intersected with it.

---

## 6. M1/M2: when they appear, and why they are not yet the only survivors

For
\[
\boxed{4/7<\beta<7/12}
\tag{424.12}
\]
Route162's direct-FS good intervals separate. The bad-prime pieces are
\[
T=[0,a],\qquad M=[m_-,m_+],\qquad U=[b,\beta],
\]
with
\[
a<m_-<m_+<b<\beta.
\]

The two middle shapes are:

### M1
Exactly one middle prime
\[
u=pr,\qquad m_-\lesssim\log_Np\lesssim m_+,
\]
with tiny-supported residual satisfying
\[
\boxed{m_-\lesssim\log_Nr\lesssim m_+.}
\tag{424.13}
\]

### M2
Exactly two middle primes
\[
u=p_1p_2r,\qquad p_1,p_2\in M,
\]
with tiny-supported residual
\[
\boxed{\log_Nr\le7\beta-4<a.}
\tag{424.14}
\]

They are born at `beta=4/7` as distinct structural shapes.

However, **there is no beta strip below `7/12` in which current results make M1/M2 the only survivors.** At `beta=4/7` we are already past the sharp T0 wall `9/16`, and conditional G405 still leaves both lower and upper U1 collars. Therefore on
\[
4/7<\beta<7/12
\]
the strongest current conditional primitive-squarefree map is
\[
\boxed{
T0\;\cup\;U1_{\rm lower}\;\cup\;U1_{\rm upper}\;\cup\;M1\;\cup\;M2.
}
\tag{424.15}
\]

Only **if future theorems separately delete T0 and both U1 collars** would M1/M2 become the only listed primitive-squarefree structural survivors in this strip. No current certified or Wave10 candidate result establishes that situation.

---

## 7. Squarepart survivor map on the reduced root

Now take `nu>0` and
\[
\gamma=\beta-2\nu>0.
\]
Route160/161 are certified, but their theorem-good set is `(beta,nu)` dependent. One may not substitute `gamma` into the primitive Route162 list.

### 7.1 Certified selected-good deletion

The certified Route160 two-orientation good-prime windows are
\[
W_1=
\left(
\max\!\left(0,\gamma-\frac12,3\beta-2\nu-\frac32\right),
\min\!\left(\frac12,\gamma,2-3\beta+2\nu\right)
\right),
\tag{424.16}
\]
\[
W_2=
\left(
\max\!\left(0,\gamma-\frac12,4\beta-4\nu-2\right),
\min\!\left(\frac12,\gamma,\frac32-2\beta\right)
\right).
\tag{424.17}
\]
Fix the good set on the physical `(beta,nu)` block before numerator descent. Route161 then certifies:

> every squarefree kernel `u` containing at least one prime in `W_1 union W_2` is deleted as a whole `u`-fiber after restoring the full squarepart family and arbitrary numerator descent.

Thus the nontrivial squarepart survivors have **every** prime factor outside the certified good union.

### 7.2 Certified large-squarepart trivial collar

Absolute family counting gives the reduced-root scale
\[
N^{1/2+\beta-\nu+o(1)}.
\]
Hence the strict large-squarepart region
\[
\boxed{\nu>\beta-\frac12}
\tag{424.18}
\]
is power-saving by direct counting. The equality line
\[
\nu=\beta-\frac12
\tag{424.19}
\]
is critical and is retained as a collar.

The degenerate kernel `u=1` (`m=v^2`) has size
\[
N^{1/2+\beta/2+o(1)},
\]
so it is power-saving for every fixed `beta<1`.

### 7.3 Nontrivial squarepart no-good region

The hard reduced squarepart sector is therefore
\[
\boxed{0\le\nu<\beta-\frac12}
\tag{424.20}
\]
with a no-good kernel (all prime factors outside (424.16)--(424.17)). Route161 alone does not give a finite T0/U1/M1/M2 classification here.

---

## 8. Conditional G402 pure-tiny squarepart wedge

G402 attacks only the **pure tiny branch** of (424.20). Its true physical tiny cap is
\[
\boxed{
a_*(\beta,\nu)=
\min\!\left(
3\beta-2\nu-\frac32,
4\beta-4\nu-2
\right).
}
\tag{424.21}
\]
The branch is
\[
P^+(u)\le N^{a_*+o(1)}.
\]

G402 claims an exact first-crossing deletion in the strict region
\[
0\le\nu<\beta-\frac12
\tag{424.22}
\]
and
\[
\boxed{
\nu>L_{402}(\beta),
}
\tag{424.23}
\]
where
\[
L_{402}(\beta)=
\begin{cases}
2\beta-\dfrac98,
& \dfrac12<\beta\le\dfrac7{12},\\[2mm]
\dfrac{11\beta-6}{10},
& \dfrac7{12}\le\beta\le\dfrac9{14},\\[2mm]
\dfrac{5\beta-3}{2},
& \dfrac9{14}\le\beta\le\dfrac{13}{20},\\[2mm]
\dfrac{20\beta-11}{16},
& \dfrac{13}{20}\le\beta<\dfrac34.
\end{cases}
\tag{424.24}
\]
G416, the assigned blind audit, had not returned; therefore this remains conditional.

### Through `beta<7/12`

For
\[
10/19<\beta<9/16,
\]
we have `L_402(beta)<0`, so every nontrivial `nu>=0` pure-tiny squarepart cell in (424.20) lies inside the candidate first-crossing wedge. The squarefree face `nu=0` is already certified independently by Route169.

At
\[
\boxed{\beta=9/16}
\]
we have
\[
L_{402}=0.
\]
Thus the squarefree face becomes critical exactly at the T0 sharp wall, while every fixed positive `nu` still has room.

For
\[
9/16<\beta<7/12,
\]
the conditional pure-tiny squarepart deletion is
\[
\boxed{
2\beta-\frac98<\nu<\beta-\frac12.
}
\tag{424.25}
\]
At the `7/12` limit this is
\[
\frac1{24}<\nu<\frac1{12}.
\]
So positive squarepart can conditionally reopen pure-tiny deletion beyond the squarefree T0 wall.

### Projected pure-tiny cells beyond `7/12`

The legally claimed G402 projection continues, still only conditionally and still only for the pure-tiny branch:

\[
\boxed{
7/12<\beta<9/14:
\quad \frac{11\beta-6}{10}<\nu<\beta-\frac12,
}
\tag{424.26}
\]
\[
\boxed{
9/14<\beta<13/20:
\quad \frac{5\beta-3}{2}<\nu<\beta-\frac12,
}
\tag{424.27}
\]
\[
\boxed{
13/20<\beta<3/4:
\quad \frac{20\beta-11}{16}<\nu<\beta-\frac12.
}
\tag{424.28}
\]
At `beta=3/4`, the lower and upper bounds both equal `1/4`, so no fixed-margin first-crossing cell remains.

**No whole-H5 or whole-squarepart statement is implied by (424.25)--(424.28).** Non-tiny no-good squarepart kernels remain outside G402.

---

## 9. Boundary and collar restoration

Every analytic theorem used here is a strict fixed-margin theorem. Therefore the integration retains a separate boundary bucket `Bdy` rather than silently assigning equality lines to a neighboring deletion.

At minimum `Bdy` contains:

### Primitive beta/anatomy walls
\[
\frac{10}{19},\ \frac{15}{28},\ \frac7{13},\ \frac{13}{24},\
\frac{11}{20},\ \frac9{16},\ \frac47,\ \frac7{12}.
\tag{424.29}
\]
Some are anatomy-transition values rather than a single external theorem equality, but unless an adjacent theorem is explicitly certified with positive room across the line, G424 keeps the transition collar.

### Primitive tau theorem lines
The equality surfaces generated by
\[
a,b,c,d,\ell,h,m_-,m_+
\tag{424.30}
\]
and the underlying Route153/160 FS window endpoints remain collars. In particular:

- `tau=h` is the strict FS Lemma-2.7 upper line;
- `tau=ell` is its lower line;
- at `beta=9/16`, `b=ell`;
- at `beta=7/12`, `ell=h`.

### Squarepart walls
\[
\nu=\beta-\frac12,
\tag{424.31}
\]
all Route160 window equalities, the conditional G402 equality
\[
\nu=L_{402}(\beta),
\tag{424.32}
\]
and the internal G402 projection breakpoints
\[
\frac7{12},\ \frac9{14},\ \frac{13}{20},\ \frac34
\tag{424.33}
\]
are retained.

Operationally, a theorem claim applies to a compact dyadic cell a fixed positive distance from the relevant equality surfaces. The union of the small transition neighborhoods is not discarded.

---

## 10. Smallest honest H5 targets after Wave10

There are two honest target lists, depending on whether one counts unverified Wave10 candidates as assumptions.

### 10.1 Certified-only targets

On the reduced root the first primitive target is
\[
\boxed{
7/13<\beta<13/24,
\qquad h\le\tau\le c,
}
\tag{424.34}
\]
the Route170 one-medium collar.

Beyond it:

- later U1 bands;
- T0 beyond `9/16`;
- M1/M2 beyond `4/7`;
- squarepart no-good kernels;
- Ophys;
- Bdy.

### 10.2 Conditional target list if all three positive Wave10 candidates pass

Assume future hostile audits certify G402, G404, and G405 exactly as stated. Then the smallest remaining analytic/anatomy targets become:

1. **T0 beyond the sharp squarefree wall**
   \[
   9/16<\beta<7/12,
   \qquad P^+(u)\le N^{a+o(1)}.
   \]
   Route169 proves that the current bilinear first-crossing architecture is sharp at `9/16`; a genuinely new multilinear input is required for the squarefree T0 examples with three near-equal tiny primes.

2. **Upper U1 collar**
   \[
   \begin{cases}
   13/24<\beta<11/20,& h\le\tau\le d,\\
   11/20<\beta<7/12,& h\le\tau\le\beta.
   \end{cases}
   \tag{424.35}
   \]
   This includes `r=1` for `tau=beta`; residual-only cancellation cannot close it uniformly.

3. **Lower U1 collar**
   \[
   \boxed{
   9/16<\beta<7/12,
   \qquad b\le\tau\le\ell.
   }
   \tag{424.36}
   \]
   It is born exactly at the T0 wall.

4. **M1/M2** on
   \[
   4/7<\beta<7/12,
   \]
   with the exact shapes (424.13)--(424.14).

5. **Squarepart no-good complement**: all non-tiny no-good squarepart kernels in (424.20), plus the pure-tiny cells outside the conditional G402 wedge. G405's squarepart analytic window is not yet an anatomy map.

6. **Ophys**: original physical-modulus overlap `(q,m)>1`, disjoint from numerator descent and still present across the strips above.

7. **Bdy**: all fixed theorem/anatomy transition collars in Section 9.

This is the smallest honest H5 target set produced by the current Wave10 positives. It is much smaller than the original undifferentiated H5 exterior, but it is not empty and does not imply Goldbach.

---

## 11. Primary-source and certification ledger

### Fouvry--Shparlinski 2011
Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314.

Primary cached text/PDF was independently inspected. Relevant interfaces:

- Lemma 2.4, p.295, and Corollary 2.6, pp.295--296: arbitrary inner coefficients / asymmetric reciprocal double sums used by Routes153/160/169/G402;
- Lemma 2.7, p.296: the `LM^{1/2}+q^{1/4}L^{1/2}M` estimate used by Route170/G405.

The certified parent routes already contain independent hostile/source audits of the exact Route125 smooth-weight and variable-cutoff interface.

### Baker 2012
Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351--372.

Primary cached text was independently inspected. Relevant G404 interfaces:

- Lemma 9, p.363: Type-II reciprocal energy for `M,N<=q` and primitive numerator;
- Lemma 10, p.363: average bound for `J_K(q)`;
- Lemma 11, p.363: Hölder combination over `q`;
- the subsequent proof of Theorem 2 gives the Type-I/Type-II decomposition used by G404.

This primary-source match makes G404 a plausible theorem-interface candidate, but **does not replace its missing blind hostile audit G415**.

### Candidate status

- G402: positive candidate, G416 unavailable -> **conditional**.
- G404: positive candidate, G415 unavailable -> **conditional**.
- G405: positive candidate, G417 unavailable -> **conditional**.

No result from any missing blind duplicate was inferred.

---

## 12. Exact reproducibility

`outputs/G424/h5_map_check.py` uses exact rational arithmetic and verifies:

- the ordered beta breakpoints (424.1);
- the G404 closure strip `7/13<beta<13/24`;
- the U1 identities `b=ell` at `9/16`, `ell=h` at `7/12`, `d=beta` at `11/20`;
- the high-beta ordering `a<m_-<m_+<b<beta`;
- the Route162 M1/M2 exclusion inequalities;
- continuity of the G402 piecewise lower boundary;
- `L_402(9/16)=0`;
- nonempty G402 wedge exactly below `beta=3/4` at the final projection;
- the fact that M1/M2 are born at `4/7` while T0/U1 are still live.

Final checker output begins:

```text
G424 H5 map exact checks: PASS
beta breakpoints: 10/19, 15/28, 7/13, 13/24, 11/20, 9/16, 4/7, 7/12
G404 new closure strip: 7/13 < beta < 13/24
T0 sharp wall: 9/16
M1/M2 birth: 4/7 (but T0 and U1 collars still survive)
G402 pure-tiny projection: beta < 3/4, with squarefree face only beta < 9/16
```

The checker verifies algebra and interval logic only; it is not a proof of Goldbach or of the unverified candidate estimates.

---

## Classification

| Claim | G424 status |
|---|---|
| certified reduced primitive root empty for `10/19<beta<7/13` | **certified integration of Routes162/169/170** |
| G404 closes `7/13<beta<13/24` | **conditional on G404 hostile certification** |
| if G404 passes, reduced primitive root closes through `beta<13/24` | **conditional** |
| G405 central later-U1 deletion | **conditional on G417 / parent promotion** |
| lower U1 collar born exactly at T0 wall `beta=9/16` | **exact geometry conditional on G405 attachment** |
| upper U1 collar exists before and after `9/16` | **exact geometry conditional on G405 attachment** |
| M1/M2 are currently the only survivors somewhere below `7/12` | **false** |
| M1/M2 first appear at `beta=4/7` | **certified Route162 geometry** |
| G402 pure-tiny squarepart wedge projects to `beta<3/4` | **conditional on G416 / parent promotion** |
| squarepart non-tiny no-good anatomy is deleted | **false / open** |
| Route156 removes original `(q,m)>1` overlap | **false** |
| physical-modulus overlap is retained as separate target | **yes** |
| equality/theorem collars are deleted | **no; explicitly retained** |
| whole H5 is closed | **NO** |
| Goldbach conjecture | **OPEN** |

## Goldbach

**OPEN.** G424 is an end-to-end conditional survivor-map integrator. It identifies narrower theorem targets and exact closure consequences of pending Wave10 candidates; it does not prove whole-H5 closure or Goldbach.
