# G1054 RESULT — central-band factor-entropy decomposition

Date: 2026-09-03 (+08:00)
Durable logical session: `s_f95eff9dc3c923245d9e8bbe`

## Executive verdict

\[
\boxed{\textbf{PARTIAL POSITIVE DECOMPOSITION / SHARP CARTESIAN-SELECTOR OBSTRUCTION / NO M2 DELETION.}}
\]

For the maintained M2 central band
\[
\omega(r)=O(\log\log N),
\]
G1054 proves that the two costs explicitly named in the task — **factor-scale entropy** and **single-block divisor anti-concentration** — can be paid at fixed-polylogarithmic cost once one first compresses the prime factors into a fixed number of canonical macroscopic blocks.  In particular, the naive fear that `O(log log N)` prime factors automatically force an unpayable number of scale cells is false if the order of operations is chosen correctly.

The new obstruction is narrower and sharper:

> after canonical one-count compression, the physical conductor family on one block-scale cell is an arbitrary **joint selector**
> \[
> \Gamma\subset W\times A_1\times\cdots\times A_J,
> \]
> not the Cartesian product required by the current Bourgain–Garaev arbitrary-modulus multilinear theorem.  Dense coordinate projections and correct factor sizes do not rectangularize `Gamma`.  No theorem in the audited ancestry or current 2026 literature bounds the needed reciprocal product phase with an arbitrary selector of this kind at the physical varying-semiprime normalization.

There are also two independent quantitative walls which remain even if rectangularity is granted for free:

1. Bourgain–Garaev's general-modulus lemma gives only qualitative parameters `k(gamma)` and `tau(gamma)>0`; the printed statement does not imply the M2 block-volume relation.
2. A pointwise-in-`u=s p_1p_2` saving `u^{-tau}` must satisfy `tau>1/8` to open any M2 interval and `tau>1/7` to cover the whole hostile strip after the physical prime-pair restoration.  The source theorem states only `tau(gamma)>0`.

The bounded-factor-count and low-entropy exceptional families are not all negligible to arbitrary logarithmic precision either: frozen G986 supplies only one conductor-density logarithm for every fixed `omega`, while frozen G992 leaves an unproved nonsmooth low-entropy survivor `A q m'`.

Hence the requested global theorem

\[
\text{central band} = \text{theorem-legal factor blocks} \sqcup \text{fully negligible exception}
\]

is **not proved**.  The useful advance is an exact accounting theorem that removes scale entropy and ordinary anti-concentration from the list of mysterious losses and isolates **selector rectangularity + source exponent/restoration** as the live high-entropy obstruction.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen physical starting point

Work with one fixed sufficiently large adversarial even target `N`; there is no target average.  Put
\[
L=\log N,\qquad Q=N^{1/2},\qquad P=Q^\beta,\qquad H=Q^{2\beta-1},
\qquad \frac47<\beta<\frac7{12}.
\]

The positive inputs used here are frozen/hash-valid G986, G992, G993, G997 and G1046.  Their RESULT hashes were rechecked before use.

Frozen G997/G1046 reduce the maintained large-divisor survivor, for every prescribed fixed final logarithmic accuracy, to a central band of the form
\[
 d>C_*HP,\qquad v=r/d\le L^B,\qquad \omega(d)\le A\log L,
\tag{1054.1}
\]
with squarefree `r=vd`, `(v,d)=1`, where `A,B` are fixed once the requested restoration accuracy is fixed.  Thus
\[
\omega(r)=O(\log L)=O(\log\log N).
\tag{1054.2}
\]
The complementary factor `v` is only polylogarithmic.  For fixed `(s,v)` the coherent divisor is on scale
\[
 d\asymp X:=\frac{Q}{sv}=Q L^{O(1)}{}^{-1},
\tag{1054.3}
\]
so `log X ~ log Q ~ L`.

G1046 also confirms that the coherent divisor in this shell is the genuine post-Poisson incidence modulus and that no missing positive `d`-shell multiplicity invalidates the shell ledger.

**Classification:** frozen project input.

---

## 2. Exact one-count fixed-block compression

Fix an integer
\[
J\ge2
\]
independent of `N`, and put
\[
T=X^{1/(4J)}.
\tag{1054.4}
\]
Apply the canonical G992 factor-block algorithm to the squarefree coherent divisor `d`:

1. every prime factor `p>=T` is a singleton giant block;
2. order all remaining prime factors `<T` decreasingly;
3. greedily multiply them until the running product first reaches `T`, record that product as one small composite block, and restart;
4. leave the final unused product as a tail.

This algorithm is deterministic.  Therefore each physical `d` is represented **once**, never `J^{omega(d)}` times.  Every small composite block obeys
\[
T\le x<T^2,
\tag{1054.5}
\]
and the tail is `<T`.  All blocks are squarefree and pairwise coprime, and the physical sign factors before positivity:
\[
\mu(d)=\prod_B\mu(B).
\tag{1054.6}
\]

If at least `J` blocks are produced, retain the first `J` canonical blocks `x_1,...,x_J` and put all remaining factors into
\[
w:=d/(x_1\cdots x_J).
\tag{1054.7}
\]
Then
\[
d=w x_1\cdots x_J,
\qquad (x_i,x_j)=(x_i,w)=1,
\tag{1054.8}
\]
and every retained block satisfies
\[
x_i\ge X^{1/(4J)}.
\tag{1054.9}
\]
The map
\[
d\longmapsto (w,x_1,\ldots,x_J)
\tag{1054.10}
\]
is injective on the entropy-good family because the algorithm is canonical.

If fewer than `J` blocks are produced, G992 gives the exact low-entropy alternative discussed in Section 8 below.

**Classification:** frozen G992 exact lemma, transferred verbatim from `r` to the squarefree coherent divisor `d`; the transfer uses only the arithmetic factorization and (1054.3).

---

## 3. New scale-entropy ledger: block first, localize second

The central-band hypothesis allows as many as
\[
m:=\omega(d)\le A\log L
\tag{1054.11}
\]
prime atoms.  It is important **not** to localize all of those atoms first.

### 3.1 Atom-first localization is not a fixed-polylog ledger

There are `O(log X)=O(L)` ordinary dyadic size bins for one prime factor below `X`.  If one records the dyadic bin of each of `m` ordered prime factors, the crude cell count is at most
\[
(C L)^m.
\tag{1054.12}
\]
At the central-band ceiling `m=A log L`,
\[
(C L)^m
=
\exp\!\left(A(\log L)^2+O(\log L)\right)
=L^{A\log L+O(1)}.
\tag{1054.13}
\]
This is `N^{o(1)}`, but it is **not** `L^{C}` for any fixed `C`.  Consequently an atom-first proof cannot simply say that all prime-factor scales are restored by the existing fixed-polylog tensor/cell budget.

This is a ledger obstruction to that proof architecture, not a lower-bound theorem saying every physical family realizes all cells.

### 3.2 Fixed-block localization is theorem-budget legal

Now use the canonical compression of Section 2 first.  Localize `w,x_1,...,x_J` dyadically:
\[
w\asymp W,\qquad x_i\asymp R_i.
\tag{1054.14}
\]
There are at most
\[
O_J(L^{J+1})
\tag{1054.15}
\]
such scale cells.  Since `J` is fixed, this is an ordinary fixed positive power of `L`.  Moreover, on every nonempty cell,
\[
W R_1\cdots R_J\asymp_J X,
\tag{1054.16}
\]
because the tuple product is the physical divisor `d~X`.

Thus the scale entropy of the retained factor blocks is **fully payable** by a fixed-polylog restoration.  The order of operations is decisive:

\[
\boxed{
\text{canonical fixed-block compression}\ \longrightarrow\ \text{dyadic localization}
}
\tag{1054.17}
\]
is legal, whereas localizing all `O(log log N)` atoms first is not covered by the fixed-log ledger.

**Classification:** new exact counting/ledger lemma.

---

## 4. New sparse-projection deletion lemma

Fix one scale cell (1054.14).  Let
\[
\Gamma\subset [W,2W)\times[R_1,2R_1)\times\cdots\times[R_J,2R_J)
\tag{1054.18}
\]
be the set of canonical tuples actually arising from the physical conductor family in this cell.  Because (1054.10) is injective, `|Gamma|` is exactly the number of physical coherent divisors represented by the cell.

Let `A_i` be the projection of `Gamma` to its `i`th retained block coordinate.  Fix an arbitrary constant `D>0`.  Suppose for some `i`
\[
|A_i|\le R_i L^{-D}.
\tag{1054.19}
\]
Then, without using any independence,
\[
|\Gamma|
\le O_J(W)\,|A_i|\prod_{j\ne i}O_J(R_j)
\ll_J W R_1\cdots R_J L^{-D}.
\tag{1054.20}
\]
By (1054.16),
\[
\boxed{|\Gamma|\ll_J X L^{-D}.}
\tag{1054.21}
\]
Summing over all fixed-block dyadic cells therefore gives
\[
\boxed{
\#\{d\asymp X:\text{some retained block projection is }L^{-D}\text{-sparse}\}
\ll_J X L^{J+1-D}.
}
\tag{1054.22}
\]

The central-shell physical weight preserves this density exponent.  Indeed the frozen large-shell bound is proportional, at fixed `(s,v)`, to the number of `d~X` times `sqrt X`; using `P/sqrt H=sqrt Q` and `X=Q/(sv)` gives the same `Q^2` wall multiplied by the conductor-density factor, with absolutely summable `s,v` powers (and the already-declared fixed restoration budget).  Thus for any requested fixed `R`, choosing
\[
D>J+1+C_{\rm rest}+R+10
\tag{1054.23}
\]
makes the sparse-projection subfamily `O_R(Q^2L^{-R})` after every declared fixed legal restoration.

So a theorem-legal proof may discard, to arbitrary fixed logarithmic precision, every entropy-good cell whose **coordinate projection** is too sparse.

This is stronger and cleaner than demanding density by assumption: sparse coordinate support is itself a paid exceptional set.

**Classification:** new proved support-density lemma + frozen physical density-transfer ledger.

---

## 5. New dense-projection anti-concentration lemma

It remains to inspect cells in which every retained coordinate projection is dense:
\[
|A_i|\ge R_iL^{-D}\qquad(1\le i\le J).
\tag{1054.24}
\]

On the physical top reciprocal modulus
\[
u=s p_1p_2\asymp Q^{2\beta}L^{O(1)},
\tag{1054.25}
\]
while (1054.9) gives, uniformly through the hostile M2 strip,
\[
R_i\ge X^{1/(4J)}
=u^{1/(8\beta J)+o(1)}
\ge u^{3/(14J)+o(1)}.
\tag{1054.26}
\]
(The minimum `1/(8 beta J)` occurs at `beta=7/12` and equals `3/(14J)`.)

Choose fixed exponents
\[
0<\gamma<\gamma+\eta<\frac{3}{14J}.
\tag{1054.27}
\]
Then for sufficiently large `N`, (1054.24) and (1054.26) give
\[
|A_i|>u^{\gamma+\eta}.
\tag{1054.28}
\]

Let `q_1|u` with `q_1>u^epsilon`, where `epsilon>0` is fixed.  A single residue class modulo `q_1` meets the ambient interval `[R_i,2R_i)` in at most
\[
O(R_i/q_1+1)
\tag{1054.29}
\]
integers.  Hence
\[
\frac{\max_a|A_i\cap\{x\equiv a\pmod{q_1}\}|}{|A_i|}
\ll L^D\left(q_1^{-1}+R_i^{-1}\right).
\tag{1054.30}
\]
Because `q_1>u^epsilon`, `gamma<1`, and `R_i>u^{gamma+eta}`, both terms in (1054.30) are eventually `<=q_1^{-gamma}` after absorbing the fixed power `L^D`.  Thus
\[
\boxed{
\max_a|A_i\cap\{x\equiv a\pmod{q_1}\}|
\le q_1^{-\gamma}|A_i|
}
\tag{1054.31}
\]
for all sufficiently large `N` and all required large divisors `q_1|u`.

Inversion does not change these fiber cardinalities: on units modulo `u`, `x -> x^{-1}` is a bijection modulo every divisor of `u`.  Therefore the inverse block sets satisfy the same quotient anti-concentration condition.

Conclusion:

\[
\boxed{
\text{once a retained block projection is dense, ordinary BG divisor anti-concentration costs no new power of }L.
}
\tag{1054.32}
\]

**Classification:** new proved specialization of the elementary interval-fiber lemma already isolated by G993, now combined with the explicit G1054 sparse-projection deletion and uniform M2 block exponent.

---

## 6. The surviving combinatorial wall: one-count selector versus Cartesian product

After Sections 3–5, an entropy-good dense cell has all of the following:

- fixed `J` positive-power block scales;
- exact one-count canonical representation;
- pairwise coprimality and exact product `d=w x_1...x_J`;
- fixed-polylog scale restoration;
- dense coordinate projections `A_i`;
- the Bourgain–Garaev divisor anti-concentration inequality for every `A_i` and its inverse.

This still does **not** produce a legal input to Bourgain–Garaev Lemma 1.

The physical support is
\[
\Gamma\subset W\times A_1\times\cdots\times A_J,
\tag{1054.33}
\]
not
\[
W\times A_1\times\cdots\times A_J.
\tag{1054.34}
\]
The canonical greedy grouping, pairwise-coprimality conditions, exact product shell, and the remaining physical unit/localizer restrictions make membership in one block depend on the other block values.  The theorem in the primary source is an **unweighted Cartesian-set theorem**.  Its equivalent absolute-value form tolerates arbitrary one-variable bounded coefficients on outer blocks, but it does not accept an arbitrary joint `0/1` selector
\[
1_\Gamma(w,x_1,\ldots,x_J).
\tag{1054.35}
\]

A deterministic selector cannot be replaced by a free assignment of prime factors to labeled blocks: that would create `J^{omega(d)}` representations and destroy one-count.  Conversely, exact decomposition of a general selector into Cartesian rectangles can require a number of rectangles comparable with the selector support (a diagonal/perfect-matching support is the elementary model).  The anatomy `omega(d)=O(log L)` supplies no theorem bounding this rectangle/tensor complexity by `L^{O(1)}`.

Therefore the remaining factor-entropy problem is not “find positive-power scales” and not “prove the projections are anti-concentrated.”  It is:

\[
\boxed{
\textbf{prove a low-cost rectangularization theorem, or prove the reciprocal estimate directly for the one-count selector.}
}
\tag{1054.36}
\]

**Classification:** exact theorem-interface obstruction.  The perfect-matching example is a generic combinatorial witness showing that dense projections alone do not imply low rectangle complexity; G1054 does not claim that the physical selector is literally a perfect matching.

---

## 7. Literal current Bourgain–Garaev source still fails quantitatively

G1054 independently reread the primary source:

> J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arith. 164 (2014), 43–64, DOI 10.4064/aa164-1-4, arXiv:1309.1124.

Cached text SHA-256:

`f6b8e7ae4b6253b77f2c00a46d6f4f21cdba5f31ae4c27d93cd96beec3500270`.

The publisher record was rechecked on 2026-09-03; it lists the ordinary published article and free full text and exposes no correction/retraction notice.

Its Lemma 1 states: for every fixed `gamma>0`, there exist
\[
epsilon(\gamma)>0,\qquad tau(\gamma)>0,\qquad k(\gamma)\in\mathbb Z_{>0}
\tag{1054.37}
\]
such that `k(gamma)` Cartesian sets, each larger than `u^gamma` and satisfying the large-divisor fiber condition, give a relative `u^{-tau}` multilinear product-phase saving.

### 7.1 Block-count / volume wall

The conductor has relative size
\[
\rho:=\frac{\log d}{\log u}=\frac{1}{2\beta}+o(1),
\qquad \frac67<\rho<\frac78.
\tag{1054.38}
\]
If `k(gamma)` theorem blocks all have size at least `u^{gamma+eta}`, their product must fit inside the conductor scale, so necessarily
\[
k(\gamma)(\gamma+\eta)<\rho.
\tag{1054.39}
\]
Uniformly through M2 this requires
\[
\boxed{k(\gamma)(\gamma+\eta)<\frac67.}
\tag{1054.40}
\]
The printed theorem gives no quantitative relation between `k(gamma)` and `gamma`; in particular it does not imply (1054.40).  Choosing a larger canonical `J` does not resolve this logical circularity because the guaranteed block exponent in (1054.26) decreases like `1/J` while the source gives no control on how `k(gamma)` grows as `gamma` shrinks.

### 7.2 Physical pointwise-restoration wall

Even grant rectangularity, coefficients, block count, and anti-concentration for free.  If the theorem is applied for each fixed physical
\[
u=s p_1p_2
\]
and gives relative saving `u^{-tau}`, then restoring the two physical prime variables positively recreates the physical factor
\[
H=u^{1-\rho+o(1)}.
\tag{1054.41}
\]
The G993 ledger yields
\[
\mathcal B_{\rm pointwise}
\ll \frac{Q^2}{L}\,H u^{-\tau} L^{C_{\rm rest}}.
\tag{1054.42}
\]
Thus any nonempty M2 range needs
\[
\tau>\frac18,
\tag{1054.43}
\]
and the whole hostile strip needs
\[
\boxed{\tau>\frac17.}
\tag{1054.44}
\]
Bourgain–Garaev Lemma 1 only asserts `tau(gamma)>0`.

The same paper's explicit arbitrary-weight bilinear reciprocal theorem (Theorem 3) gives, on the balanced two-block M2 model, only
\[
u^{-(1-\rho)/8+o(1)},
\tag{1054.45}
\]
which is exactly one eighth of the exponent needed to pay (1054.41).

So even a successful G1054 rectangularization would not, by itself, attach to the published qualitative multilinear lemma strongly enough to close the physical shell.

**Classification:** primary-source theorem reading + frozen G993 physical ledger, independently rechecked.

---

## 8. The exceptional families are not all small

A successful global central-band theorem must also dispose of the conductors which do not enter the entropy-good dense-cell branch.

### 8.1 Fixed bounded factor count: only one conductor logarithm

Frozen/hash-valid G986 proves, for each fixed `K`,
\[
\mathcal B_{\omega(d)\le K}^{\rm clean\ physical}
\ll_K Q^2L^{-1+o(1)}.
\tag{1054.46}
\]
After the inherited separated localization budget this is only
\[
Q^2L^{C_{TM}-1+o(1)},
\tag{1054.47}
\]
and no frozen theorem certifies `C_TM<1`.

Thus low fixed factor count is a genuine support-density gain, but it is **not** an arbitrary-log-negligible exception that can simply be discarded for every requested restoration accuracy.  This already prevents the whole central band from being described as “many theorem blocks plus a negligible exception” unless a separate theorem handles bounded `omega`.

### 8.2 Low canonical block rank

Frozen G992 gives a sharper structural alternative when fewer than `J` canonical blocks exist.  There is a bounded giant-prime skeleton `A` such that
\[
d=A m,
\qquad A>X^{1/2+3/(4J)},
\qquad m<2X^{1/2-3/(4J)},
\qquad P^+(m)<X^{1/(4J)}.
\tag{1054.48}
\]
For `Y=exp((log X)^a)`, `0<a<1/2`:

- the completely `Y`-smooth conductor family is arbitrary-log negligible;
- the low-rank family with `Y`-smooth tail gains nearly one conductor logarithm;
- the remaining nonsmooth family has exact one-count form
  \[
  \boxed{d=A q m',}
  \tag{1054.49}
  \]
  with
  \[
  Y<q=P^+(m)<X^{1/(4J)},\qquad P^+(m')<q.
  \tag{1054.50}
  \]

No frozen theorem proves (1054.49) logarithmically sparse enough for complete physical deletion.  The central-band bound `omega(d)=O(log L)` does not remove it: many small prime factors can live in `m'` while `A` carries most of `log d`.

Consequently the low-entropy exception is itself a live arithmetic packet, not bookkeeping dust.

**Classification:** frozen G986/G992.

---

## 9. Current 2026 Kloosterman advances do not supply the missing interface

Because the task asks for a **current** multilinear reciprocal attachment if possible, G1054 checked the strongest nearby 2025–26 composite-modulus bilinear Kloosterman results directly.

### 9.1 Pascadi, published 21 August 2026

Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geom. Funct. Anal. (published online 21 Aug 2026, DOI 10.1007/s00039-026-00746-0; arXiv:2511.08445), proves power-saving Type-II bounds for
\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\tag{1054.51}
\]
with fixed composite modulus `c`; its main technical result exploits a factorization of the **modulus** `c=dd'e`.  The theorem is a bilinear form in complete Kloosterman sums and arbitrary one-variable coefficient sequences.

### 9.2 Blomer–Pascadi, July 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (27 Jul 2026), proves new bounds for
\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\tag{1054.52}
\]
for all moduli, with `c^{-1/32}` saving at square-root length.

### 9.3 Why neither is a literal G1054 attachment

The G1054 phase after additive reciprocity is a product of inverse **conductor-block variables** modulo the physical semiprime-like modulus `u=s p_1p_2`, schematically
\[
e_u\!\left(\xi\,\bar w\,\bar x_1\cdots\bar x_J\right),
\tag{1054.53}
\]
restricted by the joint selector `Gamma`.  It is not already a bilinear sum of complete Kloosterman sums `S(am,n;u)`.  Converting (1054.53) into (1054.51)/(1054.52) would require a new completion/Cauchy/Fourier step and a fresh one-count/sign/restoration audit; the current theorem statements do not perform that conversion and do not accept the arbitrary selector (1054.35).

Therefore neither 2026 theorem is promoted as a positive black-box factor-block estimate here.  They remain highly relevant to a possible **joint matrix theorem** successor, especially because the physical `u` is naturally close to a product of two similarly sized primes, but the attachment is not formal.

**Classification:** direct primary-source theorem-interface comparison; no unstated consequence imported.

---

## 10. Coefficient/sign chronology

The G1054 partition is inserted before conductor positivity.

- The map from `d` to its canonical block tuple is exact and one-count.
- Dyadic scale localization is a partition of that tuple family, not a duplicated factorization.
- Sparse-projection deletion uses only cardinality after the relevant local positive bound; it does not claim Mobius cancellation.
- On a squarefree tuple,
  \[
  \mu(d)=\mu(w)\prod_i\mu(x_i),
  \tag{1054.54}
  \]
  but no factor sign is used twice.
- Bourgain–Garaev Lemma 1 is not an arbitrary joint-weight theorem.  Its equivalent form can absorb one-variable bounded coefficients on outer blocks after the outer absolute value, but this does not absorb the joint selector `1_Gamma`.
- Any future completion turning the inverse-product phase into complete Kloosterman sums must be performed **before** a positive norm erases the conductor sign if that sign is intended to contribute.

No target average, no fake independent factor assignment, and no post-Parseval reuse of a spent phase occurs in G1054.

---

## 11. What G1054 actually proves

| Statement | Status |
|---|---|
| central survivor has `omega(r)=O(log log N)` and polylog complementary factor | frozen G997/G1046 |
| fixed-`J` canonical factorization is one-count | frozen G992 |
| every entropy-good retained block has fixed positive-power scale | frozen G992 + scale substitution |
| atom-first dyadic localization can cost `exp(O((log L)^2))` | **NEW exact ledger calculation** |
| fixed-block-first localization costs only `L^{O_J(1)}` | **NEW proved ledger lemma** |
| an `L^{-D}`-sparse retained projection gives conductor density `L^{J+1-D}` after all block-scale cells | **NEW proved lemma** |
| sparse-projection family can be made arbitrary-fixed-log negligible | **NEW proved physical consequence** |
| dense retained projections satisfy BG large-divisor anti-concentration | **NEW proved specialization** |
| inversion preserves that anti-concentration | exact algebra / G993 consistency |
| dense projections imply Cartesian product support | **NO** |
| canonical one-count selector has `L^{O(1)}` exact rectangle/tensor rank | **NOT PROVED** |
| BG source quantifies `k(gamma)` enough for M2 volume | **NO** |
| BG source quantifies `tau(gamma)>1/8` or `>1/7` | **NO** |
| bounded-`omega` exception is arbitrary-log negligible | **NO; one-log gain only** |
| G992 low-entropy nonsmooth `A q m'` survivor is deleted | **NO** |
| 2026 Pascadi/Blomer–Pascadi bilinear Kloosterman theorems literally accept the G1054 inverse-product selector | **NO** |
| whole M2 central band deleted | **NO** |
| binary Goldbach | **OPEN** |

---

## 12. Weakest sufficient successor theorem

The evidence now favors a **direct selector theorem** over another anatomy decomposition.

### Successor S1 — canonical-selector varying-semiprime reciprocal theorem

Prove a bound directly for the exact physical canonical tuple family, with the `p_1,p_2,h` variables still inside the operator before final positivity.  The theorem should accept:

1. a one-count selector
   \[
   \Gamma\subset W\times A_1\times\cdots\times A_J
   \]
   arising from the canonical factorization, rather than requiring a Cartesian product;
2. pairwise-coprime squarefree factor variables and the exact unit/target/lift masks;
3. arbitrary bounded one-variable outer coefficients and the physical remaining sign/localizer chronology;
4. the varying semiprime-like modulus `u=s p_1p_2` jointly with the physical prime pair;
5. dense positive-power coordinate projections satisfying (1054.31).

It must gain at least one fixed negative logarithm **after the complete physical normalization/restoration**, or equivalently produce a power saving before positivity without recreating the factor `H` from (1054.41).

This is weaker than demanding a full rectangularization theorem plus a new quantified Bourgain lemma because it estimates only the selector class actually produced by the physical conductor.

### Successor S2 — if one insists on black-box Bourgain–Garaev

A sufficient two-part package would be:

- **Rectangularization:** outside `O_R(Q^2L^{-R})` physical mass, decompose every dense canonical cell into at most `L^{C_R}` theorem-compatible Cartesian rectangles, preserving one-count and a legal final-block coefficient.
- **Quantified reciprocal theorem:** give explicit parameters satisfying both the M2 volume condition (1054.40) and either `tau>1-1/(2 beta)` pointwise (uniformly `>1/7`) or, preferably, a joint prime-pair estimate that never restores `H` positively.

Without one of S1/S2, more detailed factor-size anatomy does not cross the current theorem interface.

---

## 13. Parent-facing reusable statement

> **G1054 central-band factor-entropy theorem/audit.**  On the frozen G997/G1046 survivor `d>C_*HP`, `v<=L^B`, `omega(d)=O(log L)`, apply the frozen G992 canonical `J`-block algorithm at `T=X^(1/(4J))`, `X=Q/(sv)`.  This is exact one-count.  A crucial new entropy ledger shows that localizing all `O(log L)` prime atoms first can cost `(CL)^(A log L)=exp(O((log L)^2))`, not a fixed polylog, whereas compressing first to fixed `J` blocks and a residual `w` and only then dyadically localizing costs merely `O_J(L^(J+1))`.  On one such cell let `Gamma` be the exact tuple support and `A_i` its block projections.  If some `|A_i|<=R_iL^-D`, injectivity and `W prod R_i~X` give `|Gamma|<<X L^-D`; after all scale cells this is `X L^(J+1-D)`, so choosing `D` beyond the declared restoration makes every sparse-projection cell arbitrary-fixed-log negligible.  On every remaining dense cell, `R_i>=X^(1/(4J))>=u^(3/(14J)+o(1))` and the elementary interval-fiber bound gives the literal Bourgain–Garaev divisor anti-concentration condition for each block and its inverse.  Thus scale entropy and ordinary anti-concentration are not the surviving walls.  The unresolved support is a one-count joint selector `Gamma`, not the Cartesian product required by Bourgain–Garaev Lemma 1; dense marginals do not imply low rectangle/tensor complexity.  Even granting rectangularity, the source gives no quantitative `gamma -> k(gamma),tau(gamma)` relation: M2 needs `k(gamma)(gamma+eta)<6/7`, and a pointwise-in-`u=s p1p2` theorem needs `tau>1/8` for any interval and `tau>1/7` for the full strip after physical restoration.  Fixed-omega conductors still give only one density log (G986), and the low-rank nonsmooth `Aqm'` family from G992 is not deleted.  The Aug-2026 Pascadi and Jul-2026 Blomer–Pascadi advances are bilinear complete-Kloosterman theorems and do not literally accept the inverse-product selector.  The weakest clean successor is therefore a varying-semiprime **canonical-selector reciprocal/matrix theorem** acting jointly in the physical prime pair before positivity, or else a low-polylog rectangularization theorem plus a quantitatively strong reciprocal theorem.  M2 and Goldbach remain open.

---

## 14. Provenance

Frozen project RESULT hashes rechecked before positive use:

- G986: `6aa667726e660e526e0b575c84d3d49a1611d2c7133cfe0c3bf900d20c3bc7d1`
- G992: `ba3d09e7856d6f31340bf477c31126254d1f44231fea873711aebe0f08e67faa`
- G993: `bdbc5be6ba6df43e21742e633063f0a23b262a8be545bc2e79c05b9024631210`
- G997: `7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7`
- G1046: `81ecfca974ca90cfee4177e648a3f9be59da43582c44ce0ca51bc2f76dcd422d`

Primary/current literature checked:

1. J. Bourgain, M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arith. 164 (2014), 43–64, DOI `10.4064/aa164-1-4`, arXiv:1309.1124.  Cached extracted text SHA-256 `f6b8e7ae4b6253b77f2c00a46d6f4f21cdba5f31ae4c27d93cd96beec3500270`.  Lemma 1 and Theorem 3 were read directly.
2. Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geom. Funct. Anal., published online 21 Aug 2026, DOI `10.1007/s00039-026-00746-0`, arXiv:2511.08445.  Current publisher theorem interface and local source were checked.
3. Valentin Blomer, Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (27 Jul 2026).  Local `main.tex` SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`; headline bilinear theorem was read directly.

No external theorem beyond these source interfaces is silently imported.  No Lean/lake.  No push.  All G1054 writes are confined to `outputs/G1054`.
