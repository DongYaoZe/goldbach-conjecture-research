# G416 RESULT — blind hostile promotion audit of the squarepart × first-crossing pure-tiny wedge

Date: 2026-08-30
Durable child: `goldbach-g416-260830`

## Verdict

**HOSTILE AUDIT PASS on the reduced Route153/156/160/161 reciprocal root.**

G416 independently reproduced the G402 squarepart × first-crossing pure-tiny theorem **before reading G402 or Route172**, froze that independent verdict in `PROVISIONAL.md`, and only then unblinded the candidate. The independent derivation and G402 agree on:

- the exact squarepart-restored Fouvry--Shparlinski exponents;
- the two literal source-length windows;
- the physical pure-tiny no-good cap;
- the exact first-crossing interval-packing criterion;
- the full strict `(beta,nu)` wedge;
- the genuine maximal beta projection `beta<3/4`;
- no hidden second `V`, material-frequency, selector, or numerator-descent power loss;
- the separate status of original physical-modulus overlap;
- the `u=1` and large-squarepart transitions.

The frozen blind provisional SHA-256 is

`dcdc585b31ef85a90b15daa3d0047d38d6c082727ac7f60d7ff9453bb3ba05c6`.

After unblinding, a separate exact-rational hostile check verified G402's explicit threshold choices, factor endpoints, source lengths, and descent inequalities on 6,687 feasible rational cells with zero failures.

Accordingly, G402's **reduced-component pure-tiny/T0 squarepart wedge survives independent hostile duplication and is suitable for parent promotion**. This is not a whole no-good-squarepart theorem, not a whole H5 theorem, and not a Goldbach proof.

Goldbach remains **OPEN**.

---

## 1. Primary theorem interface independently rechecked

Primary source:

É. Fouvry and I. E. Shparlinski, *A ternary quadratic form over primes*, primary cached PDF SHA-256

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

Exact source items independently read before unblinding:

- Lemma 2.3, journal p.294;
- Lemma 2.4, journal p.295;
- Corollary 2.6, journal pp.295--296.

Lemma 2.4 treats
\[
S(a,q,\beta,L,M,(M_\ell))
=\sum_{\ell\le L,(\ell,q)=1}
\sum_{m\le M_\ell,(m,q)=1}
\beta_m e_q(a\bar\ell\bar m),
\]
where `(a,q)=1`, `1<=M_ell<=M`, the inner sequence `beta_m` is arbitrary with a sup-norm bound, and the literal source lengths satisfy
\[
L,M\le q.
\]
Corollary 2.6 gives
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S|
\ll \|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right),
\]
for `L,M<=Q`. Swapping the two reciprocal factor roles gives the second asymmetric orientation used below.

The already-certified Route169 first-crossing separabilization is used only as an exact selector/interface input; the squarepart geometry and interval packing were rederived independently in G416.

---

## 2. Cube-free squarepart algebra and the restored FS exponents

On `kappa=mu*mu` support,
\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^e)=0\quad(e\ge3).
\]
Thus every nonzero `m` is cube-free and uniquely
\[
\boxed{m=u v^2,}
\]
with `u,v` squarefree and `(u,v)=1`, and
\[
\boxed{\kappa(m)=\kappa(u).}
\]

Put
\[
M=N^\beta,\qquad V=N^\nu,\qquad U=N^\sigma,
\qquad \sigma:=\beta-2\nu.
\]
At the Route153 root `Q=N^{1/2}`, factor the squarefree kernel as
\[
u=de,
\qquad D=N^\lambda,
\qquad E=N^{\sigma-\lambda}.
\]

For fixed `v`, Corollary 2.6 gives in the first orientation
\[
Q^{5/4}D^{1/2}E^{3/4}+QDE^{3/4}.
\]
Restoring the **entire** `v~V` family contributes exactly `N^nu`, giving
\[
\boxed{
E_1=\frac58+\frac34\beta-\frac12\nu-\frac14\lambda,
\qquad
E_2=\frac12+\frac34\beta-\frac12\nu+\frac14\lambda.
}
\]
Swapping the reciprocal factors gives
\[
\boxed{
E_3=\frac58+\frac12\beta+\frac14\lambda,
\qquad
E_4=\frac12+\beta-\nu-\frac14\lambda.
}
\]
These are exactly the Route160 exponents, independently recovered from the primary FS bound. There is no second hidden `V` factor.

---

## 3. Literal two-orientation windows

Combining `E_i<1` with the literal primary-source restrictions
\[
D,E\le Q=N^{1/2}
\]
gives the exact Route160 windows
\[
\max\!\left(0,\sigma-\frac12,3\beta-2\nu-\frac32\right)
<\lambda<
\min\!\left(\frac12,\sigma,2-3\beta+2\nu\right),
\]
\[
\max\!\left(0,\sigma-\frac12,4\beta-4\nu-2\right)
<\lambda<
\min\!\left(\frac12,\sigma,\frac32-2\beta\right).
\]

In the genuinely nontrivial squarepart range
\[
\boxed{0\le\nu<\beta-\frac12,\qquad \frac12<\beta<\frac34,}
\]
all source max/min branches simplify exactly to
\[
\boxed{
W_1=(a_1,b_1)
=\left(3\beta-2\nu-\frac32,\ 2-3\beta+2\nu\right),
}
\]
\[
\boxed{
W_2=(a_2,b_2)
=\left(4\beta-4\nu-2,\ \frac32-2\beta\right).
}
\]
Both displayed lower endpoints are positive and both displayed upper endpoints are strictly below `1/2` and below `sigma`. Therefore every selected factor cell in `W1 union W2` has literal FS source lengths
\[
0<\lambda<\frac12,
\qquad
0<\sigma-\lambda<\frac12
\]
with fixed margin on compact subregions.

The windows have equal width
\[
\boxed{w=\frac72-6\beta+4\nu}
\]
and signed shift
\[
\boxed{h=\sigma-\frac12,}
\qquad
a_2-a_1=b_2-b_1=h.
\]
They are exact reflections under `lambda -> sigma-lambda`:
\[
a_2=\sigma-b_1,
\qquad
b_2=\sigma-a_1.
\]

---

## 4. True physical pure-tiny cap

Freeze the theorem-good set on the physical `(beta,nu)` block before any numerator descent. Its open-limit leftmost good exponent is
\[
\boxed{
a_*(\beta,\nu)=\min(a_1,a_2).
}
\]
Equivalently,
\[
\boxed{
a_*(\beta,\nu)=
\begin{cases}
3\beta-2\nu-\dfrac32,&\sigma\ge\dfrac12,\\[2mm]
4\beta-4\nu-2,&\sigma\le\dfrac12.
\end{cases}}
\]
Under `nu<beta-1/2`, `a_*>0`. The **pure-tiny** no-good branch is
\[
P^+(u)\le N^{a_*+o(1)},
\]
with the usual fixed theorem collar. This definition is deliberately narrower than the whole no-good anatomy: if the two good windows are separated, gap-prime and upper-complement fibers are not called pure-tiny here.

---

## 5. Exact first-crossing partition and interval packing

For squarefree `u`, choose a random ordering of its prime factors and stop at the first prefix product `d>Y`; put `e=u/d`. Averaging over all permutations yields the exact Route169 weight
\[
\lambda_Y(d,e)
=\frac{c_Y(d)}{s\binom{s+\omega(e)}s},
\qquad
s=\omega(d),
\]
\[
c_Y(d)=\#\{p\mid d:d/p\le Y<d\}.
\]
The weights form an exact partition of unity. Fixing `s` separates the first-crossing coefficient, and only `O(log N)` depths occur; there is no positive-power selector family loss.

If `Y=N^T` and the pure-tiny cap is `a_*`, every selected crossing exponent lies in
\[
\boxed{T<\lambda\le T+a_*+o(1).}
\]
Thus the geometric problem is exact: an interval of exponent length `a_*` must fit inside one connected component of the physical good set
\[
G_{\beta,\nu}=W_1\cup W_2.
\]

Since both windows have width `w` and relative displacement `h`, the maximal connected-component length is
\[
C(\beta,\nu)=
\begin{cases}
w+|h|,&|h|<w,\\
w,&|h|\ge w.
\end{cases}
\]
A fixed-margin placement exists iff
\[
\boxed{C(\beta,\nu)>a_*(\beta,\nu).}
\]
This criterion is both necessary and sufficient for this first-crossing architecture based on the current two Route160 windows.

A blind exact-rational checker verified that the criterion above is equivalent to the final piecewise region on 64,740 rational cells with zero mismatches.

---

## 6. Maximal strict `(beta,nu)` region

Solving the interval packing gives, equivalently to G402,
\[
\boxed{
0\le\nu<\beta-\frac12
}
\]
and
\[
\boxed{
\nu>
\begin{cases}
2\beta-\dfrac98,
& \dfrac12<\beta\le\dfrac7{12},\\[2mm]
\dfrac{11\beta-6}{10},
& \dfrac7{12}\le\beta\le\dfrac9{14},\\[2mm]
\dfrac{5\beta-3}{2},
& \dfrac9{14}\le\beta\le\dfrac{13}{20},\\[2mm]
\dfrac{20\beta-11}{16},
& \dfrac{13}{20}\le\beta<\dfrac34.
\end{cases}}
\]
All theorem inequalities are strict fixed-margin statements. For `beta<9/16`, the first lower bound is negative, so the physical boundary `nu=0` is allowed; at `beta=9/16`, `nu=0` is exactly the old no-margin wall and is excluded.

The blind provisional wrote the same first branch as two equivalent pieces (`nu>=0` below `9/16`, then `nu>2beta-9/8`); after unblinding this was confirmed to be only a notational difference from G402.

### Constructive thresholds

The following explicit choices work and were post-unblind hostile-checked:

- for `beta<7/12`,
  \[
  T=\frac34-\beta;
  \]
- for `7/12<beta<13/20`,
  \[
  T=1-\frac32\beta+\nu;
  \]
- for `13/20<beta<3/4`,
  \[
  T=\frac34-\beta.
  \]

Throughout the strict wedge these satisfy
\[
T>a_*,
\qquad T+a_*<\sigma,
\qquad T+a_*<\frac12,
\qquad \sigma-T<\frac12,
\]
so the selected crossing factor is genuinely composite and neither selected factor is a `1` or full-kernel endpoint.

A second exact-rational hostile checker verified these threshold/source/descent assertions on 6,687 feasible cells with zero failures.

---

## 7. Why the `beta<3/4` projection is genuine

The important optimization is that the first-crossing interval need **not** remain centered at `sigma/2`.

When the two FS windows overlap, a crossing interval may use their connected union. When they separate at larger `beta`, forcing a symmetric threshold would send part of the interval through the central no-good gap and would falsely create a wall near `beta=2/3`.

The correct large-beta move is to place the **entire** crossing interval inside one of the two disjoint FS windows; the complementary factor automatically lands in the reflected orientation.

In the final regime the exact wedge is
\[
\frac{20\beta-11}{16}<\nu<\beta-\frac12.
\]
Its width is
\[
\boxed{
\left(\beta-\frac12\right)-\frac{20\beta-11}{16}
=\frac{3-4\beta}{16}.
}
\]
Hence it is positive for every
\[
\boxed{\beta<\frac34}
\]
and collapses exactly at `beta=3/4`. Therefore the claimed beta projection is real:
\[
\boxed{\frac12<\beta<\frac34}
\]
for the geometric theorem, or
\[
\boxed{\frac{10}{19}<\beta<\frac34}
\]
when intersected with the actual post-BC H5 range.

No extension to or beyond `3/4` follows from the current two-window FS architecture.

---

## 8. Gcd/coprimality and family restoration

The exact first-crossing factorization is supported on `(d,e)=1`. Expand
\[
1_{(d,e)=1}=\sum_{c\mid d,e}\mu(c).
\]
For a fixed `c`, write `d=c\ell`, `e=cm`. Both FS source lengths shrink by `1/c`. In Corollary 2.6 this supplies factors
\[
c^{-5/4}
\quad\text{and}\quad
c^{-7/4}
\]
in the two terms, so the complete gcd family is absolutely summable.

For fixed squarepart `v`, one-variable restrictions such as `(e,v)=1` remain in the arbitrary inner coefficient. An outer fixed-`v` coprimality restriction can likewise be expanded over divisors of `v`; the outer source length decreases and the resulting divisor family is only `N^{o(1)}` with negative source powers. Thus no polynomial gcd/coprimality restoration loss is hidden in the reduced reciprocal component.

The squarepart itself contributes exactly one family factor `V=N^nu`, already paid in `E1--E4`.

---

## 9. Material-frequency and numerator-descent ledger

The Route125 material frequency length is controlled by the **total** `m` scale:
\[
\boxed{H\asymp N^{\beta-1/2+o(1)}}
\]
at the root, not by `U=N^(beta-2nu)`. The original Poisson prefactor cancels the `H` family at power scale. First-crossing and squarepart restoration do not create an additional frequency factor.

For an exact numerator gcd
\[
c=(K_j,q),\qquad q=cq',\qquad K_j=cK'_j,
\]
one has, on the reduced unit-support root,
\[
e_q(K_j\overline{dev^2})
=e_{q'}(K'_j\overline{dev^2}),
\qquad (K'_j,q')=1.
\]
Multiplication by the unit `\bar v^2` does not alter the numerator gcd. The theorem-good set and first-crossing threshold stay frozen on the physical `(beta,nu)` block; they are not redefined after descent.

The large-descent tail after restoring `V` is
\[
N^{\beta-\nu+\max(\lambda,\sigma-\lambda)+o(1)}.
\]
Its saving interval is
\[
2\beta-3\nu-1<\lambda<1-\beta+\nu.
\]
Direct algebra gives
\[
a_1,a_2>2\beta-3\nu-1,
\qquad
b_1,b_2<1-\beta+\nu
\]
throughout the nontrivial collar. Hence **every** selected Route160-good crossing cell is already inside the descent-tail saving range. Numerator descent does not shrink the wedge.

---

## 10. Physical modulus overlap and scope boundary

Original physical overlap
\[
(q,m)>1
\]
is not the same issue as numerator descent `(K_j,q)>1`.

Routes160/161 explicitly certify the present squarepart/selector theorem only on the reduced reciprocal component where the inverse variables and `v` are units modulo the physical modulus. G416 finds no hidden overlap loss **inside that component**. However unreduced original physical-modulus-overlap layers remain a separate anatomy and are not deleted by this theorem.

Therefore physical overlap does not shrink the stated **reduced-component** `beta<3/4` projection, but it prevents misreading that projection as a complete squarepart/H5 theorem.

Likewise, this first-crossing result deletes only the **pure-tiny** no-good kernel. Gap-prime, upper-complement, and other no-good squarepart anatomies remain distinct.

---

## 11. Large-squarepart and `u=1` transitions

For
\[
\boxed{\nu>\beta-\frac12,}
\]
absolute squarepart family counting gives
\[
\boxed{N^{1/2+\beta-\nu+o(1)}},
\]
which is fixed-power saving. The equality line `nu=beta-1/2` is critical for that crude count and simultaneously sends the open-limit pure-tiny cap to zero; it remains a transition collar rather than a blanket whole-anatomy theorem.

At
\[
\boxed{u=1,\qquad m=v^2,\qquad \nu=\beta/2,}
\]
there is no first crossing and `kappa(m)=1`. Direct counting gives
\[
\boxed{N^{1/2+\beta/2+o(1)}},
\]
power-saving for every fixed `beta<1`.

These transitions are separate from the first-crossing beta projection.

---

## 12. Quantitative form

There is no single fixed saving exponent uniform over the entire open wedge because the saving tends to zero at its boundary. On any compact subset with fixed distance from all window/packing/source/descent boundaries, the crossing interval can be placed with a fixed positive exponent margin `eta`. Since each binding FS exponent changes with slope `1/4` in the crossing-factor exponent, the resulting complete reduced-component contribution is
\[
\boxed{\ll N^{1-c\eta+o(1)}}
\]
for an absolute `c>0` (one may take a conservative `c=1/4` after defining `eta` as the minimum theorem-exponent margin). Hence it is `o(N/log N)` on every such compact strict subregion.

This includes the complete `v` family, material frequencies, first-crossing depths/cells, coprimality expansion, and arbitrary exact numerator descent already audited above.

---

## 13. Blind comparison with G402 / promotion decision

Only after `PROVISIONAL.md` was frozen did G416 read `outputs/G402/{RESULT,TRACE}.md` and Route172.

Comparison:

1. **FS exponents:** exact agreement.
2. **Simplified windows:** exact agreement.
3. **Pure-tiny cap:** exact agreement.
4. **Piecewise wedge:** exact agreement. G416's provisional split the first branch at `9/16`; this is algebraically equivalent to G402's single condition `nu>2beta-9/8` together with `nu>=0`.
5. **Beta projection:** exact agreement, `beta<3/4`.
6. **Explicit thresholds:** G402 supplied concrete threshold formulas; G416 post-unblind checked them independently and found no additional restriction.
7. **Source/factor endpoints:** no hidden `d=1`, `e=1`, or full-kernel endpoint appears in the strict region.
8. **Coprimality/frequency/descent:** agreement; no positive-power loss.
9. **Physical overlap:** both derivations keep it outside the reduced-component theorem.
10. **Scope:** both delete pure-tiny/T0 only, not every no-good squarepart fiber.

Route172 listed G402 as a `candidate_breakthrough` whose next gate was exactly a blind hostile duplicate. G416 supplies that gate and returns **PASS**.

### Promotion classification

- squarepart-restored FS exponents: **literature-dependent, independently rederived from primary FS**;
- exact window/cap/packing algebra: **proved_lemma**;
- first-crossing pure-tiny deletion on the stated reduced component: **hostile-duplicated positive theorem / suitable for parent promotion**;
- maximal beta projection of this architecture: **proved `beta<3/4`**;
- all no-good squarepart anatomy: **OPEN**;
- original physical-modulus overlap: **OPEN here / separate**;
- complete H5: **OPEN**;
- Goldbach conjecture: **OPEN**.

## Goldbach

**OPEN.** G416 certifies a substantial reduced H5 component wedge, not the binary Goldbach conjecture.
