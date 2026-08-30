# G507 RESULT — integrated U1 tiny-residual map and the true remaining band

Date: 2026-08-31
Durable child: `goldbach-g507-260830`
Logical session: `s_e4f24ad2844ddb9aefcf5cab`

## Executive verdict

G507 independently checks the theorem interfaces behind the three requested tiny-residual mechanisms and obtains a clean hierarchy.

Write
\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta,
\qquad
\frac9{16}<\beta<\frac7{12},
\]
and, on the **strict structural Route205/216 complement**,
\[
q=pr\asymp N^{1/2},
\qquad
r=N^{\rho+o(1)},
\qquad
0\le \rho\le\lambda,
\qquad
p=N^{1/2-\rho+o(1)}.
\]

The three mechanisms combine as follows.

1. **G486 fixed-residual Irving is the strongest explicit whole-core mechanism.** After an independent source-level reconstruction from Irving Lemmas 3.2/3.4, its strict deletion region is
   \[
   \boxed{
   \frac9{16}<\beta<\frac47,
   \qquad
   0\le\rho<\rho_{486}(\beta):=\frac{4-7\beta}{6}.
   }
   \tag{1}
   \]
2. **Route215 joint-Fourier is explicit but strictly redundant once G486 is admitted.** Its independently rechecked region is
   \[
   \boxed{
   \frac9{16}<\beta<\frac47,
   \qquad
   0\le\rho<\rho_{JF}(\beta):=\frac{4-7\beta}{8},
   }
   \tag{2}
   \]
   and throughout `beta<4/7`,
   \[
   \rho_{JF}(\beta)<\rho_{486}(\beta).
   \]
   Thus Route215 adds an independent mechanism but no new explicit point to the union.
3. **G489 tensor-CRT removes the positive power of residual-restoration cost, but Bourgain--Garaev Theorem 13 is non-effective in the exponent.** Its exact source-legal entropy condition is, for some fixed `epsilon_BG>0`,
   \[
   \boxed{
   \beta-3\rho>
   \left(\frac12+\epsilon_{BG}\right)
   \left(\frac12-\rho\right),
   }
   \tag{3}
   \]
   and its formal zero-margin entropy edge is
   \[
   \boxed{
   \rho_{ent}(\beta)=\frac{4\beta-1}{10}.
   }
   \tag{4}
   \]
   If the theorem supplies prime-field saving `p^{-eta}`, direct deletion of the balanced Type-III cell requires
   \[
   \boxed{
   \eta>\eta_{tensor}(\beta,\rho)
   :=\frac{16\beta-9}{24(1/2-\rho)}.
   }
   \tag{5}
   \]
   The published theorem states only `eta=eta(epsilon_BG,3)>0`; it gives no explicit value. Therefore G507 does **not** turn (3)--(5) into a numerical polygon.

Consequently the **explicit whole structural-core union** of the requested mechanisms is exactly (1). The smallest numerically named whole-core residual band left after those explicit mechanisms is
\[
\boxed{
\mathcal B_{explicit}(\beta)=
\begin{cases}
[\,(4-7\beta)/6,\;2\beta-1\,],
&9/16<\beta<4/7,\\[3pt]
[\,0,\;2\beta-1\,],
&4/7\le\beta<7/12.
\end{cases}
}
\tag{6}
\]
with equality surfaces retained as critical collars.

There is also a smaller band which is **provably inaccessible to the full-split G489 tensor mechanism by entropy alone**:
\[
\boxed{
\mathcal B_{ent}(\beta)
=
[\,\rho_{ent}(\beta),\lambda\,]
=
\left[\frac{4\beta-1}{10},\;2\beta-1\right].
}
\tag{7}
\]
Its exact width is
\[
\boxed{
\lambda-\rho_{ent}=\frac{16\beta-9}{10}.
}
\tag{8}
\]
At `beta -> 7/12`, this entropy-inaccessible top strip is
\[
\boxed{2/15\le\rho\le1/6}
\]
of width `1/30`.

The important whole-U1 guardrail is separate from all these polygons: **Route216 factorization transition collars are not parametrized by a structural residual exponent `rho` at all.** They may fail to contain a giant prime at the strict `nu` scale, so G486, Route215, Route213 and the G489 structural tensor map cannot silently absorb them. Those collars remain live in addition to (6).

The sharp pointwise next theorem target on the strict structural core is given in Section 8 below. Goldbach remains **OPEN**.

---

## 1. Route205/216 geometry independently checked

Route205 is now hostile-certified at the factorable-modulus component level. For
\[
Q=N^{1/2},\qquad P=N^\beta,
\]
its one-count selected factorization deletes physical squarefree moduli possessing a divisor of exponent
\[
\lambda<\theta<\nu.
\]

G507 independently checks the Route216 asymmetric-Vaughan integration used to turn this into a complete off-zero `B`-packet statement. With
\[
U=P^{2/5},\qquad V=P^{5/8},
\]
the four Vaughan pieces `A-B+C+D` satisfy:

- `A` is Type I and
  \[
  A\ll P+Q^{3/2}U;
  \]
  at `beta=7/12`, the second exponent is
  \[
  \frac34+\frac25\frac7{12}=\frac{59}{60}<1;
  \]
- `C` is empty on `n~P` because
  \[
  UV=P^{2/5+5/8}=P^{41/40}>2P
  \]
  for large `P`;
- `D` is empty because `V=o(P)`;
- the remaining `B` representations `n=d ell k~P` can be grouped into one coefficient
  \[
  \eta_n
  =\sum_{d\ell k=n}\mu(d)\Lambda(\ell)c(k),
  \]
  with
  \[
  |\eta_n|\le N^{o(1)}.
  \]

Thus Route205 applies to the complete grouped `B` packet on every fixed-margin factorable physical-modulus family; the balanced Type-III cell is not the only cell being controlled there.

The strict complement theorem is also exact. Since
\[
2\lambda<\nu,
\qquad 2\nu>1/2,
\]
a squarefree `q~N^{1/2}` with no divisor exponent in `(lambda,nu)` has exactly one prime factor `p` at exponent at least `nu`, and its complementary cofactor satisfies `rho<=lambda`. Hence
\[
q=pr
\]
is the correct structural core.

### Fixed-margin transition warning

For a theorem margin `xi>0`, Route205 actually deletes only selected divisors in
\[
\lambda+\xi\le\theta\le\nu-\xi.
\]
Moduli whose only interior divisors lie in the two endpoint collars
\[
(\lambda,\lambda+\xi)
\cup
(\nu-\xi,\nu)
\]
need not have the strict giant-prime structure. Therefore the actual Route216 survivor is
\[
\boxed{
\text{structural giant-prime x tiny-cofactor core}
\ \cup\
\text{factorization transition collars}.
}
\tag{9}
\]
Every `(beta,rho)` statement below concerns only the first term in (9).

---

## 2. Independent source audit of the G486 fixed-residual insertion

Primary source checked directly: A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, especially Lemmas 3.2 and 3.4 and the proof of the fixed-numerator theorem.

Irving Lemma 3.2 states for fixed integer `a>0`, arbitrary `L,M,Q>=1`, and bounded Type-II arrays,
\[
\sum_{q\sim Q}|W_{a,q}|
\ll
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon.
\tag{10}
\]
There is no final `L,M<=Q` hypothesis. Irving Lemma 3.4 gives, with literal unit coefficient on the long Type-I variable,
\[
\sum_{q\sim Q}|W_{a,q}|
\ll
(LM+Q^{3/2}L)(aQ)^\epsilon.
\tag{11}
\]
The Vaughan architecture permits `U<=x^{1/3}`.

On the Route205 structural core, fix one residual `r=N^rho`, put
\[
Q_I=N^\beta,
\qquad
x=N^{1/2-\rho},
\]
and use the fixed material numerator `A=-Nh` after the Route205 reciprocity orientation.

### Type II

Write the giant prime variable as `p=lm`, orient `L>=sqrt x`, and absorb the fixed cofactor into the smaller factor: `m'=rm`. Applying (10) gives
\[
T_{II}(L)
\ll
r^{1/2}Q_Ix^{1/2}L^{1/2}
+r^{3/2}Q_I^{1/2}x^{3/2}L^{-1/4}.
\]
Hence over the Vaughan Type-II interval,
\[
T_{II}
\ll
r^{1/2}Q_IxU^{-1/2}
+r^{3/2}Q_I^{1/2}x^{11/8}.
\tag{12}
\]

### Type I

Put the cofactor into the short coefficient-bearing variable instead. The long variable remains literal coefficient `1`, so (11) is source-legal:
\[
T_I\ll rx+rQ_I^{3/2}U.
\tag{13}
\]

Balance the first terms of (12) and (13):
\[
U=r^{-1/3}Q_I^{-1/3}x^{2/3}.
\tag{14}
\]
This is admissible on the claimed region. `U>=1` requires
\[
\rho\le\frac{1-\beta}{3},
\]
and
\[
\frac{4-7\beta}{6}<\frac{1-\beta}{3}
\]
throughout the present strip. The condition `U<=x^{1/3}` is automatic here because `x<=rQ_I` at power scale.

Thus one fixed residual satisfies
\[
\sum_{n\sim N^\beta}|S_n^{(r)}|
\ll N^{o(1)}
\left(
r^{2/3}Q_I^{7/6}x^{2/3}
+r^{3/2}Q_I^{1/2}x^{11/8}
+rx
\right).
\tag{15}
\]
Restoring the one residual dyadic family absolutely contributes `R=N^rho`. The three exponents are
\[
J_1=\frac76\beta+\frac13+\rho,
\]
\[
J_2=\frac\beta2+\frac{11}{16}+\frac98\rho,
\]
\[
J_3=\frac12+\rho.
\tag{16}
\]
The first threshold is
\[
\rho<\frac{4-7\beta}{6},
\]
whereas the second is
\[
\rho<\frac{5-8\beta}{18}.
\]
Their difference is
\[
\frac{4-7\beta}{6}-\frac{5-8\beta}{18}
=\frac{7-13\beta}{18}<0,
\]
so `J1` is genuinely binding in the entire target strip.

The conductor is harmless: after cofactor insertion the denominator in (10) has scale
\[
r x Q_I=N^{1/2+\beta},
\]
while the complete material range has `|Nh|<=N^{1/2+beta+o(1)}`. Proper prime powers, smooth weights, numerator gcd factorization, divisor-bounded Vaughan coefficients and the `H^{-1}` versus `H` material-frequency restoration are all subcritical on strict cells.

**G507 verdict on the G486 interface: PASS as a source-legal literature-dependent attachment.** This is not a blind duplicate, so parent hostile-promotion bookkeeping remains a separate action.

---

## 3. Independent Route215 mapping and why it is redundant

The underlying no-residue-split joint-product-Fourier transform is already hostile-certified by G501. G507 independently checks its insertion into the Route205 core.

For fixed residual `r`, exact reciprocity gives the cofactor form required by the Route214 transform. The transformed Type-II branches and the original Type-I branch, after restoring the residual family, have exponents
\[
E_A
=\beta+\frac12+\frac32\rho-\frac u2,
\]
\[
E_B
=\frac\beta2+\frac{11}{16}+\frac58\rho,
\]
\[
E_I
=\frac32\beta+u+\rho,
\tag{17}
\]
where `U=N^u` is the Vaughan cutoff.

Balancing `E_A=E_I` gives
\[
u_* = \frac{1-\beta+\rho}{3}
\]
and common exponent
\[
\frac76\beta+\frac13+\frac43\rho.
\]
Therefore the strict saving condition is
\[
7\beta+8\rho<4,
\]
i.e. (2). The Vaughan cap is legal on that region because
\[
\rho<\frac{4-7\beta}{8}\le\frac{2\beta-1}{4}.
\]

The Type-I coprimality subtlety is the same one repaired in G501: expand
\[
1_{(m,r)=1}=\sum_{d\mid(r,m)}\mu(d),
\]
write `m=dm'`, and apply Irving Lemma 3.4 with literal unit coefficient in `m'`; the divisor cost is `N^{o(1)}`.

Since
\[
\frac{4-7\beta}{8}<\frac{4-7\beta}{6}
\]
for every strict `beta<4/7`, Route215 contributes no additional explicit `(beta,rho)` point beyond G486.

**G507 verdict on the Route215 U1 application: PASS at the exponent/source-interface level, but explicitly redundant in the union.**

---

## 4. Independent tensor-CRT check

G489 starts from the balanced Type-III hard cell
\[
d,\ell,k\asymp T=N^{\beta/3}
\]
inside the residual-free U1 decomposition. For a physical structural modulus
\[
q=pr,
\]
CRT gives exactly
\[
e_{pr}(K\overline{d\ell k})
=
e_p(K\bar r\,\overline{d\ell k})
 e_r(K\bar p\,\overline{d\ell k}).
\tag{18}
\]

Split all three inverse variables modulo the **full** residual:
\[
d=a+rx,
\qquad
\ell=b+ry,
\qquad
k=c+rz.
\]
On one unit residue triple `(a,b,c)`, the `r`-phase in (18) is constant. The `p`-phase becomes a three-inverse prime-field sum on translated intervals of lengths approximately
\[
T/r.
\]
The exact residue-block volume restoration is
\[
\sum_{a,b,c}
|I_a|\,|I_b|\,|I_c|
=
\left(\sum_a|I_a|\right)
\left(\sum_b|I_b|\right)
\left(\sum_c|I_c|\right)
=T^3,
\tag{19}
\]
up to harmless endpoint partitioning. There is **no positive power of `r` restoration cost**.

The relevant primary theorem is Bourgain--Garaev Theorem 13. It states for arbitrary bounded unary coefficients on intervals `I_1,...,I_n` modulo a prime `p` that
\[
|I_1|\cdots|I_n|>p^{1/2+\epsilon}
\]
implies relative saving `p^{-delta}` for some
\[
\delta=\delta(\epsilon,n)>0.
\]
The exponent is not numerically specified.

For `n=3`, (19) gives the source condition (3). Solving it at fixed `epsilon_BG` gives
\[
\rho<
\frac{4\beta-1-2\epsilon_{BG}}{10-4\epsilon_{BG}},
\tag{20}
\]
and the zero-margin edge is (4).

The direct Route200 Type-III deficit is
\[
\Delta_{200}=\frac{16\beta-9}{24}.
\]
Since `p=N^{1/2-rho}`, a `p^{-eta}` theorem deletes the cell only when (5) holds.

Thus the exact tensor set which may be asserted without inventing constants is
\[
\boxed{
\mathcal T_{BG}
=
\left\{
(\beta,\rho):
\begin{array}{l}
9/16<\beta<7/12,\ 0\le\rho\le\lambda,\\
\exists\epsilon_{BG}>0:\ (3)\text{ holds},\\
\delta_{BG}(\epsilon_{BG},3)>
\eta_{tensor}(\beta,\rho)
\end{array}
\right\}.
}
\tag{21}
\]
This is an exact theorem-interface description, not a numerical polygon.

For any fixed `rho_0<1/8`, one may choose a fixed positive entropy margin at `beta=9/16`; Bourgain--Garaev then gives some fixed `delta_0>0`, while the required threshold in (5) tends to zero as `beta downarrow 9/16`. Therefore a **non-effective** post-wall neighborhood exists for each such fixed residual cell. G507 records this qualitative consequence but does not assign a numerical endpoint to it.

### Component-vs-whole guardrail

The tensor argument uses the retained three-factor Type-III geometry and arbitrary unary coefficient interface. It is a genuine improvement for that balanced hard component. It is not, by itself, a theorem for an arbitrary grouped `eta_n` in the complete Route216 `B` packet. Accordingly G507 does not use `\mathcal T_BG` to erase the numerically named whole-U1 band (6).

---

## 5. Exact union and ordering of all frontiers

Define
\[
\rho_{486}=\frac{4-7\beta}{6},
\qquad
\rho_{JF}=\frac{4-7\beta}{8},
\]
\[
\rho_\times=\frac{3-4\beta}{6},
\qquad
\rho_{ent}=\frac{4\beta-1}{10},
\qquad
\lambda=2\beta-1.
\tag{22}
\]

For every strict
\[
9/16<\beta<4/7,
\]
one has the exact ordering
\[
\boxed{
0<\rho_{JF}<\rho_{486}<\rho_\times<\rho_{ent}<\lambda.
}
\tag{23}
\]
For
\[
4/7\le\beta<7/12,
\]
the two explicit ceilings are nonpositive and
\[
\boxed{
0<\rho_\times<\rho_{ent}<\lambda.
}
\tag{24}
\]

Hence:

- **whole structural core, explicit numerical union:** precisely G486, equation (1);
- **balanced Type-III component union:** G486 plus the non-effective set `T_BG` in (21); Route215 is contained in G486;
- **whole-U1 fixed-margin survivor:** the structural whole-core band (6) plus the independent Route216 transition collars (9).

The width of the explicit whole-core residual band is
\[
\boxed{
\operatorname{width}\mathcal B_{explicit}
=
\begin{cases}
(19\beta-10)/6,&9/16<\beta<4/7,\\[3pt]
2\beta-1,&4/7\le\beta<7/12.
\end{cases}
}
\tag{25}
\]
At the lower wall its limiting width is `11/96`; at the hostile top it tends to `1/6`.

The full-split tensor entropy failure alone leaves the unavoidable top strip (7), whose width is (8); at the hostile top this width is only `1/30`.

---

## 6. Why Bourgain--Garaev cannot be promoted to an explicit polygon

This point is logically important.

Theorem 13 gives
\[
\delta=\delta(\epsilon,n)>0
\]
existentially. Its proof chooses high moments depending on `epsilon` and invokes intermediate power-saving parameters without printing a closed numerical lower bound usable here. G507 independently checked the primary statement and proof interface; there is no source-licensed numerical `delta` to substitute into (5).

Therefore statements such as
\[
\rho<c_1+c_2\beta
\]
obtained by guessing a value for `delta` would be fictitious. The only legitimate numerical tensor frontier currently available is the entropy **necessary/source-legality** edge (4), not a deletion edge.

---

## 7. The Route213 deficit on the uncovered core

On every strict structural residual cell Route213 has restored exponents
\[
E_1=\beta+\frac14+\frac\rho2,
\qquad
E_2=\frac\beta2+\frac34-\frac\rho4.
\]
The first is already subcritical and the second has exact excess
\[
\boxed{
E_2-1=\frac{\lambda-\rho}{4}.
}
\tag{26}
\]

Thus if a new theorem improves **only the hard branch** by a physical giant-prime factor `p^{-sigma}`, with
\[
p=N^{1/2-\rho},
\]
the exact pointwise requirement is
\[
\boxed{
\sigma>\sigma_{213}(\beta,\rho)
:=
\frac{\lambda-\rho}{4(1/2-\rho)}.
}
\tag{27}
\]
Equivalently, an actual signed residual gain `R^{-eta}` requires
\[
\boxed{
\eta>
rac{\lambda-\rho}{4\rho}
}
\qquad(\rho>0).
\tag{28}
\]

Both are exact conversions of (26); no probabilistic sign heuristic is used.

---

## 8. Sharp mechanism-aware next theorem target

For the **balanced Type-III** component there are two possible ways to pay the missing power:

1. direct tensor-CRT / prime-field theorem, requiring (5);
2. a theorem inserted into Route213's hard branch, requiring (27).

The two required prime exponents are equal exactly when
\[
\boxed{
\rho=\rho_\times(\beta)=\frac{3-4\beta}{6}.
}
\tag{29}
\]
Indeed
\[
\eta_{tensor}<\sigma_{213}
\quad\text{for }\rho<\rho_\times,
\]
and
\[
\sigma_{213}<\eta_{tensor}
\quad\text{for }\rho>\rho_\times.
\]
Moreover
\[
\rho_\times<\rho_{ent},
\qquad
\rho_{ent}-\rho_\times=\frac{16\beta-9}{15}>0,
\]
so the crossover occurs safely inside the formal tensor entropy range.

Therefore the **sharp pointwise mechanism-aware target** is
\[
\boxed{
\sigma_{next}(\beta,\rho)=
\begin{cases}
\displaystyle
\frac{16\beta-9}{24(1/2-\rho)},
&\rho<\rho_\times,
\\[9pt]
\displaystyle
\frac{2\beta-1-\rho}{4(1/2-\rho)},
&\rho\ge\rho_\times,
\end{cases}
}
\tag{30}
\]
with the first line requiring a literal explicit tensor/prime-field theorem and the second a literal Route213 hard-branch refinement. Existing Bourgain--Garaev gives only an unspecified positive exponent, so the first line is a target, not an already quantified theorem.

The maximum of the lower envelope (30) occurs exactly at the crossover. It is
\[
\boxed{
\sigma_\times(\beta)
=
\frac{16\beta-9}{16\beta}
=1-\frac{9}{16\beta}.
}
\tag{31}
\]
Thus a very clean two-interface successor program is:

- prove an explicit tensor-CRT prime-field saving at least `p^{-sigma_x-epsilon}` on the low-residual side;
- prove a Route213 joint prime x residual saving at least `p^{-sigma_x-epsilon}` on the high-residual side.

This would close the entire strict structural core, independently of G486/Route215, while still leaving the factorization transition collars as a separate problem.

At the hostile top
\[
\beta\to\frac7{12},
\qquad
\rho_\times\to\frac19,
\qquad
\rho_{ent}\to\frac2{15},
\qquad
\lambda\to\frac16,
\]
and
\[
\boxed{
\sigma_\times\to\frac1{28}.
}
\tag{32}
\]
So the structural-core successor target at the very top is only a `p^{-1/28-epsilon}` gain, split at `rho=1/9` between the two mechanisms.

The portion where full tensor splitting is impossible even at zero entropy margin is smaller still. At the entropy edge the Route213 requirement is
\[
\boxed{
\sigma_{213}(\beta,\rho_{ent})
=
\frac{16\beta-9}{8(3-2\beta)}.
}
\tag{33}
\]
At the hostile top this is
\[
\boxed{1/44},
\]
corresponding to only
\[
\boxed{N^{-1/120}}
\]
of missing power at `rho=2/15`. The required gain then decreases monotonically to zero as `rho` rises to `lambda=1/6`.

This is the sharpest numerical localization G507 can make without inventing a Bourgain--Garaev exponent.

---

## 9. Uniform whole-core target if one refuses the tensor split

For comparison, suppose one insists on using only a Route213-style `p^{-sigma}` improvement across the entire numerically uncovered whole-core band (6). Since `sigma_213` decreases with `rho`, the worst point is its lower endpoint.

For `9/16<beta<4/7`, the lower endpoint is `rho_486`, yielding
\[
\boxed{
\sigma>
\frac{19\beta-10}{4(7\beta-1)}.
}
\tag{34}
\]
For `4/7<=beta<7/12`, the lower endpoint is `rho=0`, yielding
\[
\boxed{
\sigma>\beta-\frac12.
}
\tag{35}
\]
At the hostile top this crude one-interface requirement is `p^{-1/12-epsilon}`, substantially stronger than the mechanism-aware minimax `p^{-1/28-epsilon}` in (32).

---

## 10. Fixed target, signs, zero/principal and family ledger

The integration above does not average the Goldbach target.

- `N` is fixed throughout.
- On the structural squarefree modulus core, `mu(pr)=-mu(r)` is exact. G486/Route215 estimates are coefficient-blind and therefore do not claim a Möbius gain; future Route213 targets may retain it before Cauchy.
- Route205's physical modulus selector is one-count, so no divisor multiplicity is inserted.
- The Route125 zero mode is removed globally before physical modulus factorization; none of the tiny-residual mechanisms is used to re-delete a sectorwise zero mode.
- Material frequencies are restored with the inherited Poisson `H^{-1}` normalization; no target or frequency average is invented.
- Numerator gcd descents cost only divisor/subpower families at fixed target.
- Proper prime powers remain fixed-power below the target on every claimed explicit G486/Route215 cell.
- Smooth dyadic/tensor/Abel separations cost `N^{o(1)}` only on fixed strict margins.
- Equality at `rho=rho_486`, `beta=4/7`, `rho=lambda`, Route205 factorization endpoints, `beta=9/16`, and `beta=7/12` is never promoted by continuity.

---

## 11. Classification

### Independently checked and usable inside G507

- Route205/216 strict structural geometry and the necessity of retaining transition collars;
- Irving Lemma 3.2/3.4 source interface used by G486;
- the G486 positive-cofactor exponent ledger and exact window (1);
- the hostile-certified Route214/G501 joint-Fourier transform and the Route215 U1 exponent mapping (2);
- exact CRT full-residual split and no-positive-power restoration identity of G489;
- Bourgain--Garaev Theorem 13's arbitrary-coefficient interval interface, entropy hypothesis, and existential-only saving;
- formulas (22)--(35), including all exact orderings and crossover identities.

### Explicit current positive region

Within the strict structural grouped U1 core, the strongest explicit source-legal component found among the requested mechanisms is G486's window (1). Route215 is a strict subset.

### Qualitative/non-effective component

G489 supplies the exact non-effective set (21) on the balanced Type-III component. It may erode a large part of the post-wall band near `beta=9/16`, but no numerical edge may be claimed from the printed source.

### Still open

1. the explicit whole-core band (6), except for any non-effective balanced-TypeIII cells furnished by (21);
2. in particular the tensor-entropy-inaccessible top band (7);
3. every Route216 factorization transition collar;
4. equality and moving theorem-margin collars;
5. the other H5 survivor sectors;
6. binary Goldbach.

---

## 12. Parent-safe reusable statement

> **G507 integrated U1 tiny-residual map.** On the strict Route205/216 structural complement
> \[
> q=pr,\qquad 9/16<\beta<7/12,\qquad0\le\rho\le2\beta-1,
> \]
> an independent Irving-source reconstruction validates the G486 fixed-residual attachment on
> \[
> 9/16<\beta<4/7,\qquad0\le\rho<(4-7\beta)/6.
> \]
> The independently rechecked Route215 joint-Fourier U1 region
> \[
> \rho<(4-7\beta)/8
> \]
> is strictly contained in it. Full-residual tensor CRT removes all polynomial `r` restoration on the balanced Type-III cell and maps Bourgain--Garaev Theorem 13 to entropy condition (3) and saving threshold (5), but the source saving exponent is existential and cannot be converted into an explicit polygon. The numerically named whole-core survivor is therefore (6), while the full-split tensor mechanism is structurally impossible on the top strip (7). The optimal pointwise successor threshold is (30), crossing at `rho=(3-4beta)/6`; its minimax prime exponent is `(16beta-9)/(16beta)`, tending to `1/28` at `beta=7/12`. Route216 factorization transition collars remain separate and untouched.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
