# G526 PROVISIONAL — blind two-split MPSSh optimization

Date: 2026-08-31  
Durable child: `goldbach-g526-260831`  
Logical session: `s_9bdc454700d38f802928e126`

**BLIND FREEZE VERSION.** This file was derived before reading G505's two-split discussion, G510, Route222 or Route227. It is to be frozen read-only before those materials are opened.

## Provisional verdict

On the inherited G489/Route200 giant-prime/tiny-residual balanced Type-III component

\[
q=pr\asymp N^{1/2},\qquad
p=N^{1/2-\rho+o(1)}\ \text{prime},\qquad
r=N^{\rho+o(1)},
\]
\[
9/16<\beta<7/12,\qquad
0\le \rho\le 2\beta-1,
\]
\[
d,\ell,k\asymp T=N^{\beta/3},
\]
**two residual residue-class splits are sufficient and minimal if the residual CRT phase is required to become an allowed unary coefficient for the MPSSh unary sum `S`.**

Using Macourt--Petridis--Shkredov--Shparlinski 2020, Theorem 6.1, with the asymmetric assignment

\[
X=T,\qquad Y=Z=L:=T/r,
\]
and the short translated-inverse interval energy

\[
E^\times(Z)\ll L^{2+o(1)},
\]
the complete two-split residue-pair family has the source-legal bound

\[
\boxed{
|\mathcal B_{2\mathrm{split}}|
\ll
p^{1/4}T^{30/13}r^{23/52}N^{o(1)}.
}
\tag{P.1}
\]

Relative to the original Type-III volume `T^3`, this is

\[
\boxed{
N^{\,1/8-3\beta/13+5\rho/26+o(1)}.
}
\tag{P.2}
\]

Combining only with the inherited direct Route200 deficit

\[
\Delta_{200}(\beta)=\frac{16\beta-9}{24}
\]
gives the explicit strict deletion polygon

\[
\boxed{68\beta+30\rho<39.}
\tag{P.3}
\]

Equivalently, with a fixed positive margin,

\[
\frac9{16}<\beta<\frac{39}{68}=0.573529\ldots,
\qquad
0\le\rho<\frac{39-68\beta}{30}.
\tag{P.4}
\]

The task-packet witness

\[
(\beta,\rho)=(113/200,1/200)
\]
is comfortably inside (P.3): its integer-normalized margin is `43/100`. A stronger simple witness is

\[
(\beta,\rho)=(57/100,1/500),
\]
with margin `9/50`.

The line (P.3) is the strongest bound I obtain from the literal MPSSh unary theorem after optimizing all three asymmetric assignments. The only competing assignment with the same diagonal exponent has an extra size restriction; the remaining assignment is strictly worse in `rho`. The large-energy branch when the long set is placed in the energy slot has no post-`9/16` overlap with its own required size regime.

Goldbach remains open.

---

## 1. Exact CRT geometry and why two splits are the unary minimum

On the primitive inherited Type-III support `(d\ell k,pr)=1`, CRT gives

\[
e_{pr}(K\overline{d\ell k})
=
e_p(K\overline r\,\overline{d\ell k})
 e_r(K\overline p\,\overline{d\ell k}).
\tag{P.5}
\]

Split two physical Type-III variables modulo the residual:

\[
d=a+rx,\qquad \ell=b+ry,
\tag{P.6}
\]
with reduced residues `a,b mod r`, leaving `k` unsplit.

For fixed `(a,b)`, the residual factor is

\[
 e_r(K\overline p\,\overline{abk})
 = e_r(C_{a,b}\overline k),
\tag{P.7}
\]
which depends only on `k`. It can therefore be multiplied into the existing unary `k`-coefficient without changing the MPSSh coefficient class.

Modulo the giant prime, write

\[
c_a=a\overline r,\qquad c_b=b\overline r\pmod p.
\]
Then

\[
d\equiv r(x+c_a),\qquad
\ell\equiv r(y+c_b)\pmod p,
\]
so the prime phase becomes exactly

\[
\boxed{
 e_p\!\left(
 K\overline r^{\,3}
 \overline{(x+c_a)(y+c_b)k}
 \right),
}
\tag{P.8}
\]
up to the harmless convention for the fixed unit numerator. Thus the theorem-facing sets are the inverse images of two translated quotient intervals of length `T/r` and one ordinary inverse interval of length `T`.

### Minimality

- **zero splits:** the residual phase depends jointly on `d,\ell,k`;
- **one split:** it still depends jointly on the two unsplit variables, hence is a pairwise coefficient rather than a unary one;
- **two splits:** it is a unary twist in the one remaining variable by (P.7);
- **three splits:** it becomes constant, but that extra split is unnecessary for the unary theorem and shortens one more variable.

Therefore exactly two splits are the minimum compatible with the unary `S` theorem.

The signed physical `\mu(q)` / inherited kappa/Vaughan signs are retained as scalar or unary coefficients. No cancellation credit is taken from them.

---

## 2. Literal MPSSh theorem used

Primary source inspected independently:

Simon Macourt, Giorgis Petridis, Ilya D. Shkredov, Igor E. Shparlinski, *Bounds of Trilinear and Trinomial Exponential Sums*, arXiv:2003.03493 (2020), Theorem 6.1 in the primary TeX.

Local G526 primary copy:

`outputs/G526/sources/mpssh_2003.03493.tex`

SHA-256:

`f8538608572f63747b9a7216638d491f65ab8728119381abf9bdc70a2ff58fa0`.

For arbitrary sets `X,Y,Z subset F_p` and arbitrary bounded unary complex weights, Theorem 6.1 states, provided only

\[
Y\le p^{1/2},
\]
that

\[
\boxed{
S(\mathcal X,\mathcal Y,\mathcal Z)
\lesssim
p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}
E^\times(\mathcal Z)^{1/8}.
}
\tag{P.9}
\]

The paper defines `A \lesssim B` as `A <= p^{o(1)}B`. The theorem itself does **not** impose `X>=Y>=Z`; the asymmetry is literal and may be optimized.

This matters: the unique long variable should be placed in the unrestricted `X` slot, not shortened merely to make all three sets equal.

---

## 3. Multiplicative energy of the short inverse sets

A translated quotient block modulo `p` is an ordinary interval `I` of length

\[
L\asymp T/r=N^{\beta/3-\rho},
\]
possibly split into at most two ordinary intervals if it wraps. Inversion is a bijection on `F_p^*` and preserves multiplicative energy:

\[
E^\times(I^{-1})=E^\times(I).
\]

Ayyad--Cochrane--Zheng 1996, Theorem 1, gives for a four-dimensional interval box away from coordinate zero

\[
\#\{x_1x_2\equiv x_3x_4\pmod p\}
=
\frac{|B|}{p}+O(\sqrt{|B|}\log^2 p).
\]

For four equal intervals of length `L`,

\[
E^\times(I)
\ll \frac{L^4}{p}+L^2\log^2p.
\tag{P.10}
\]

Here `L<p^{1/2}` with a uniform fixed-power margin, hence

\[
\boxed{E^\times(I^{-1})\ll L^{2+o(1)}.}
\tag{P.11}
\]

Primary author-hosted copy saved as

`outputs/G526/sources/ayyad_cochrane_zheng_1996.pdf`,

SHA-256

`A208233520373A89B64AE6C8F93B29276A284EAA8FB3E529EA6093374D72EA6A`.

The primitive packet contains no nonunit Type-III variable. A block crossing residue zero is removed/split before inversion; this costs no positive power.

---

## 4. Optimal asymmetric assignment

Let the three theorem-facing lengths be

\[
(T,L,L),\qquad L=T/r.
\]

### 4.1 Optimal assignment: long set in `X`

Choose

\[
X=T,\quad Y=L,\quad Z=L.
\]

Using (P.11), one fixed residue pair has size

\[
p^{1/4}
T^{3/4}
L_a^{21/26}
L_b^{3/4}
N^{o(1)}.
\tag{P.12}
\]

The source hypothesis `Y<=sqrt(p)` is automatic throughout the inherited box:

\[
\frac\beta3-\rho
\le \frac14-\frac\rho2
\iff
\frac{2\beta}{3}-\rho\le\frac12.
\tag{P.13}
\]

The hostile value on the left is at `rho=0,beta=7/12`, where it is `7/18<1/2`, leaving a fixed margin `1/9`.

The long interval itself is also shorter than `p` throughout the inherited residual ceiling. At `beta=7/12,rho=1/6`, its exponent is `7/36`, whereas `p` has exponent `1/3`.

### 4.2 Exact residue-pair restoration

Do not multiply a worst block by `r^2`. Sum the actual powers of the block lengths. Since

\[
\sum_a L_a\asymp T,
\qquad
\sum_b L_b\asymp T,
\]
concavity gives

\[
\sum_a L_a^{21/26}
\ll r^{5/26}T^{21/26},
\]
\[
\sum_b L_b^{3/4}
\ll r^{1/4}T^{3/4}.
\]

Therefore

\[
\sum_{a,b}|\mathcal B_{a,b}|
\ll
p^{1/4}
T^{3/4+21/26+3/4}
 r^{5/26+1/4}
 N^{o(1)},
\]
which is exactly (P.1), since

\[
\frac34+\frac{21}{26}+\frac34=\frac{30}{13},
\qquad
\frac5{26}+\frac14=\frac{23}{52}.
\]

The family restoration therefore costs only the concavity deficit of the **two actually split variables**.

### 4.3 Other permutations

**Long variable in `Y`.** This additionally requires `T<=sqrt(p)`. The two split variables then occupy `X,Z`, whose effective powers are both `3/4`. The relative exponent becomes

\[
1/8-3\beta/13+\rho/4,
\]
leading to

\[
68\beta+39\rho<39,
\]
strictly weaker than (P.3) for every positive `rho` and with an extra hypothesis.

**Long variable in `Z`.** If `T<=sqrt(p)`, the diagonal part of the interval energy gives the same `68 beta+30 rho<39` line, but again with an unnecessary extra size restriction. If `T>sqrt(p)`, the `T^4/p` energy term dominates and gives the formal deletion line

\[
108\beta+66\rho<65.
\tag{P.14}
\]

But the branch condition is

\[
\rho>\frac12-\frac{2\beta}{3}.
\]
Combining it with (P.14) is possible only for `beta<1/2`; hence this branch has **no overlap at all** with the post-`9/16` region.

Thus `X=long,Y=short,Z=short` is the source-optimal unary assignment on the inherited component.

---

## 5. Exact exponent propagation

Divide (P.1) by `T^3`:

\[
p^{1/4}T^{-9/13}r^{23/52}N^{o(1)}.
\]

With

\[
p=N^{1/2-\rho},\quad
T=N^{\beta/3},\quad
r=N^\rho,
\]
the exponent is

\[
\frac14\left(\frac12-\rho\right)
-\frac9{13}\frac\beta3
+\frac{23}{52}\rho
=
\boxed{
\frac18-\frac{3\beta}{13}+\frac{5\rho}{26}.
}
\tag{P.15}
\]

The inherited direct Route200 normalization loses

\[
\Delta_{200}=\frac{16\beta-9}{24}.
\]
Hence the net exponent is

\[
-\frac14+rac{17\beta}{39}+rac{5\rho}{26}.
\tag{P.16}
\]

Multiplication by `156` yields exactly

\[
-39+68\beta+30\rho.
\]

A theorem application with paper-level `p^{o(1)}` loss requires a strict fixed-positive exponent margin. Accordingly the usable condition is not equality at the polygon boundary but

\[
68\beta+30\rho\le39-\delta
\]
for some fixed `delta>0` on each compact cell.

The inherited physical residual ceiling `rho<=2beta-1` is looser than the new upper line throughout the nonempty post-wall two-split polygon, so it does not shrink (P.4).

---

## 6. Independent three-split comparison

The effective MPSSh powers in the favorable short-energy branch are

\[
3/4,\quad21/26,\quad3/4,
\]
whose sum is `30/13`.

If all three variables were unnecessarily split modulo `r`, restoring their actual residue-block volumes would cost

\[
r^{3-30/13}=r^{9/13}=r^{36/52}.
\]

With only two variables split in the optimal assignment, the cost is

\[
r^{23/52}.
\]

Thus the blind two-split optimization saves exactly

\[
\boxed{r^{1/4}}
\]
relative to full splitting. In the integer-normalized polygon this lowers the coefficient of `rho` by `39` while leaving the beta coefficient and right side unchanged.

This comparison is purely algebraic and was made without reading the blinded G505/G510 material.

---

## 7. One-split side architecture using MPSSh's pairwise-weight theorem

This is not the requested unary reduction, but it is a useful guardrail.

After only one residue split, the residual CRT phase depends jointly on the two unsplit variables. MPSSh Theorem 6.1 also contains a more general pairwise-weight sum `T`, so one may attach that theorem instead of forcing unary weights.

With lengths `(T,L,T)` and the favorable assignment `X=T,Y=L,Z=T`, its first term gives relative exponent

\[
\frac1{16}-\frac{11\beta}{104}-\frac{3\rho}{104},
\]
while it requires both `Y,Z<=sqrt(p)`, in particular

\[
\rho\le\frac12-\frac{2\beta}{3}.
\]
After Route200 restoration the first term requires

\[
350\beta-18\rho<195.
\tag{P.17}
\]

The second MPSSh `T` term gives relative `T^{-1/4}` and is automatically harmless throughout `beta<7/12` after adding `Delta200`.

The first-term condition and the mandatory `T<=sqrt(p)` condition have a post-wall overlap only for

\[
\beta<\frac{102}{181}=0.563535\ldots,
\]
a very thin high-`rho` wedge. It does not approach the two-split beta endpoint `39/68`. Therefore the pairwise one-split option is a real but weaker side component; it does not improve the main provisional polygon.

---

## 8. Fixed-target and component ledger

- **Fixed adversarial target:** `N` is never averaged.
- **Physical modulus:** only the inherited giant-prime/tiny-residual component `q=pr` is estimated here; this is not a theorem for the whole squarefree modulus family.
- **Signs:** `mu(q)` and inherited Vaughan/kappa signs are preserved. The MPSSh application takes an absolute bound and claims no cancellation from these outer signs.
- **Material frequency:** the theorem is applied per inherited nonzero Route200 material frequency. The Route125/Route200 Poisson/frequency normalization is already represented by `Delta200`; residue splitting creates no new frequency family.
- **Zero/principal component:** no claim is made that this theorem re-estimates `h=0` or previously separated principal terms.
- **Exceptional `p|K`:** as in the inherited G489 ledger, the material frequency is shorter than the giant prime, so `p|K=Nh` forces `p|N`; a fixed adversarial integer has only `O(1)` such giant prime factors, and absolute restoration is power-negligible.
- **Nonunits:** `(d ell k,pr)=1` is inherited. Nonunit residue classes are absent; inverse sets are defined only on units.
- **Prime powers:** the giant factor `p` is an actual prime in the inherited squarefree complement anatomy. No prime-power substitution is introduced.
- **Smooth/unary coefficients:** restricting a bounded unary coefficient to a residue class preserves its unary and bounded nature; the residual phase (P.7) is another modulus-one unary twist.
- **Family count:** two split variables generate `O(r^2)` residue pairs, but the proof restores actual block volumes by concavity, giving `r^(23/52)` rather than a crude `r^2` multiplier.
- **Strictness:** all polygon statements require fixed positive distance from source/target boundaries to absorb `p^{o(1)}` and dyadic/smooth losses.

---

## 9. Reproducibility

`outputs/G526/check_g526.py` uses exact rational arithmetic to verify:

- the MPSSh effective exponents;
- two-split residue restoration `23/52`;
- relative exponent (P.15);
- polygon `68 beta + 30 rho < 39`;
- formal endpoint `39/68`;
- witness margins;
- all asymmetric assignment comparisons;
- the one-split pairwise side theorem and its endpoint.

The checker prints `G526 CHECK PASS`.

## Provisional classification

| statement | blind provisional status |
|---|---|
| exactly two residual splits are sufficient for unary MPSSh `S` | **proved_lemma** |
| one split is sufficient for a unary residual coefficient | **refuted; residual phase is pairwise** |
| primary MPSSh Theorem 6.1 unary statement/hypotheses | **literature; read directly** |
| short inverse interval energy `L^(2+o(1))` | **literature-dependent proved application of ACZ** |
| optimal assignment `X=long,Y=short,Z=short` | **proved by permutation audit** |
| full two-split bound (P.1) | **proved from stated literature inputs** |
| explicit deletion polygon `68 beta+30 rho<39` | **proved from inherited Route200 normalization + MPSSh/ACZ** |
| one-split pairwise MPSSh side wedge | **proved but weaker / component-only** |
| whole Route200 obstruction deleted | **not claimed** |
| Goldbach conjecture | **open** |
