# G543 RESULT — independent primary-source audit of the two-split MPSSh attachment

Date: 2026-08-31

## Verdict

**PASS.** The asymmetric two-split MPSSh mechanism survives independent primary-source and interface audit **without changing the claimed strict line**

\[
\boxed{68\beta+30\rho<39.}
\]

This is a hostile confirmation of the G526 balanced Type-III component strengthening. It remains a **component theorem only**; it does not delete the whole grouped U1 packet, transition/equality collars, or prove Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

The only correction found is provenance in G543's own pre-unblind source memo: MPSSh's Cilleruelo--Garaev discussion concerns shifted reciprocals `z^{-1}+a`, whereas the actual two-split theorem sets are inverses of translated intervals `(I+c)^{-1}`. G526 already used the correct stronger source, Ayyad--Cochrane--Zheng (ACZ). After direct ACZ inspection, the target inequality is unchanged.

---

## 1. Blind/source-first protocol

Before reading G526 or Route229/234, G543 independently inspected the primary MPSSh theorem and interval-energy literature and froze

`outputs/G543/SOURCE_PROVISIONAL.md`

read-only with SHA-256

`d98330c5127367df1621e8c7b9ea8223937125b452baec1347fb6fe3efe5ea51`.

Only after that freeze were G526 and Routes229/234 opened.

The final comparison therefore qualifies as an independent hostile replay rather than a paraphrase of G526.

---

## 2. Exact MPSSh theorem interface

Primary source:

S. Macourt, G. Petridis, I. D. Shkredov, I. E. Shparlinski,
*Bounds of Trilinear and Trinomial Exponential Sums*, arXiv:2003.03493 / 2020.

Child-owned primary TeX SHA-256:

`f8538608572f63747b9a7216638d491f65ab8728119381abf9bdc70a2ff58fa0`.

For arbitrary sets

\[
\mathcal X,\mathcal Y,\mathcal Z\subseteq\mathbb F_p
\]

and arbitrary complex unary weights bounded by one, MPSSh Theorem 6.1 gives, under

\[
Y\le p^{1/2},
\]

\[
\boxed{
S(\mathcal X,\mathcal Y,\mathcal Z)
\lesssim
p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}
E^\times(\mathcal Z)^{1/8}.
}
\tag{1}
\]

The paper defines `\lesssim` as a `p^{o(1)}` loss.

Hostile checks:

- there is **no** hidden `X>=Y>=Z` hypothesis in this theorem;
- the energy-bearing role is `Z`;
- the only displayed size restriction in the unary theorem is `Y<=sqrt(p)`;
- the theorem accepts arbitrary sets, so inverse translated intervals and a nonzero dilation of one set are legal;
- bounded unary complex weights are exactly the class required after residue restriction and normalization of the physical Type-III coefficients.

The more general pair-weight `T` part of Theorem 6.1 is not needed for the main two-split polygon.

---

## 3. Correct primary interval-energy input

Primary source:

A. Ayyad, T. Cochrane, Z. Zheng,
*The congruence x1 x2 = x3 x4 (mod p), the equation x1 x2 = x3 x4 and mean values of character sums*.

Child-owned PDF SHA-256:

`a208233520373a89b64ae6c8f93b29276a284eaa8fb3e529ea6093374d72ea6a`.

The image-only PDF was visually checked. ACZ Theorem 1 treats boxes of **arbitrary size and position**, provided they avoid the coordinate planes modulo `p`, and gives

\[
|\mathcal B\cap V|
=
\frac{|\mathcal B|}{p}
+O\!\left(|\mathcal B|^{1/2}\log^2p\right)
\]

for the congruence

\[
x_1x_2\equiv x_3x_4\pmod p.
\]

For four copies of an interval `I` of length `L`,

\[
\boxed{
E^\times(I)
\ll
\frac{L^4}{p}+L^2\log^2p.
}
\tag{2}
\]

For unit sets inversion preserves energy exactly:

\[
\boxed{E^\times(I^{-1})=E^\times(I).}
\tag{3}
\]

Therefore, for the actual two-split sets `(I+c)^{-1}`,

\[
\boxed{E^\times((I+c)^{-1})\ll L^{2+o(1)}}
\tag{4}
\]

whenever

\[
\boxed{L^2<p}
\tag{5}
\]

with fixed power room.

A modular wrap costs at most a constant number of interval pieces. Primitive support removes the possible zero point before inversion.

This source is stronger and more directly matched to the actual G526 geometry than the Cilleruelo--Garaev shifted-reciprocal estimate first noted in the provisional memo.

---

## 4. Exact two-split CRT geometry

On the inherited balanced Type-III component,

\[
q=pr\asymp N^{1/2},
\qquad
p=N^{1/2-\rho+o(1)}\text{ prime},
\qquad
r=N^{\rho+o(1)},
\]

\[
\frac9{16}<\beta<\frac7{12},
\qquad
0\le\rho\le2\beta-1,
\qquad
 d,\ell,k\asymp T=N^{\beta/3}.
\]

On primitive support,

\[
e_{pr}(K\overline{d\ell k})
=
e_p(K\overline r\,\overline{d\ell k})
 e_r(K\overline p\,\overline{d\ell k}).
\]

Split exactly two variables modulo `r`:

\[
d=a+rx,
\qquad
\ell=b+ry,
\]

leaving `k` unsplit.

The residual phase becomes

\[
\boxed{e_r(C_{a,b}\overline k),}
\tag{6}
\]

a bounded unary coefficient in `k`.

Modulo the giant prime, with

\[
c_a=a\overline r,
\qquad
c_b=b\overline r,
\]

the phase is

\[
\boxed{
e_p\!\left(
A\,(x+c_a)^{-1}(y+c_b)^{-1}k^{-1}
\right),
}
\tag{7}
\]

where `A` is fixed on the packet.

If `A!=0 mod p`, absorb it by dilating the long theorem set. MPSSh permits arbitrary sets, so this preserves cardinality and unary coefficients.

The theorem-facing lengths are therefore

\[
\boxed{(X,Y,Z)=(T,T/r,T/r).}
\tag{8}
\]

Exactly two splits are minimal for the unary theorem:

- zero splits leave a three-variable residual coefficient;
- one split leaves a pairwise residual coefficient;
- two splits make it unary;
- the third split would only make it constant and is analytically unnecessary.

---

## 5. Long/short assignment is legal throughout the claimed cells

Put

\[
L=T/r=N^{\beta/3-\rho+o(1)}.
\]

Choose

\[
\boxed{X=T,\quad Y=L,\quad Z=L.}
\tag{9}
\]

This is the optimal unary assignment:

- the long set sits in `X`, which has no displayed square-root restriction;
- short `Y` satisfies MPSSh's `Y<=sqrt(p)`;
- short `Z` carries the ACZ energy.

The MPSSh size condition becomes

\[
\frac\beta3-\rho
\le
\frac14-\frac\rho2.
\tag{10}
\]

The ACZ condition becomes

\[
\frac{2\beta}{3}-\rho<\frac12.
\tag{11}
\]

On the actual polygon `beta<39/68`, `rho>=0`, both have fixed power room. At the beta intercept and `rho=0` the exponent margins are respectively

\[
\boxed{1/17}
\qquad\text{and}\qquad
\boxed{2/17}.
\]

Also `r<T` has fixed room; at the old wall with the largest new residual `rho=1/40`, the margin is

\[
\boxed{13/80}.
\]

No hidden source-length edge cuts the claimed polygon.

---

## 6. Exact residue-class restoration and the `r^(23/52)` factor

For one residue pair `(a,b)`, let its two short quotient lengths be `L_a,L_b`. From (1)--(4),

\[
|S_{a,b}|
\ll
p^{1/4}
T^{3/4}
L_a^{21/26}
L_b^{3/4}
N^{o(1)}.
\tag{12}
\]

Restore the complete residue-pair family using the actual lengths. Since

\[
\sum_aL_a\ll T,
\qquad
\sum_bL_b\ll T,
\]

concavity gives

\[
\sum_aL_a^{21/26}
\ll r^{5/26}T^{21/26},
\]

\[
\sum_bL_b^{3/4}
\ll r^{1/4}T^{3/4}.
\]

Hence

\[
\boxed{
|\mathcal B_{2\rm split}|
\ll
p^{1/4}T^{30/13}r^{23/52}N^{o(1)}.
}
\tag{13}
\]

The exact residual restoration exponent is

\[
\boxed{\frac5{26}+\frac14=\frac{23}{52}.}
\]

Relative to the original Type-III volume `T^3`, (13) gives

\[
\boxed{
p^{1/4}T^{-9/13}r^{23/52}N^{o(1)}.
}
\tag{14}
\]

Substitute

\[
p=N^{1/2-\rho},
\qquad
T=N^{\beta/3},
\qquad
r=N^\rho.
\]

The relative exponent is

\[
\boxed{
\frac18-\frac{3\beta}{13}+\frac{5\rho}{26}.
}
\tag{15}
\]

The hostile-certified Route200 deficit is

\[
\Delta_{200}(\beta)=\frac{16\beta-9}{24}.
\]

Adding it to (15) gives

\[
\boxed{
\frac{-39+68\beta+30\rho}{156}.
}
\tag{16}
\]

Therefore the exact strict deletion condition is

\[
\boxed{68\beta+30\rho<39.}
\tag{17}
\]

No numerical repair is required.

---

## 7. Comparison with the hostile-certified three-split line

The effective unary MPSSh powers sum to

\[
30/13.
\]

Three residual splits restore

\[
r^{3-30/13}=r^{9/13}.
\]

Two splits restore only

\[
r^{23/52}.
\]

Thus two-split gains exactly

\[
\boxed{r^{1/4}}
\]

relative to three-split.

After the Route200 normalization this lowers the rho coefficient by

\[
156\cdot\frac14=39,
\]

so

\[
\boxed{68\beta+69\rho<39}
\]

becomes

\[
\boxed{68\beta+30\rho<39}.
\]

The beta intercept remains

\[
\boxed{39/68},
\]

while at `beta=9/16` the residual ceiling improves from

\[
\boxed{1/92}
\qquad\text{to}\qquad
\boxed{1/40}.
\]

The physical ceiling `rho<=2beta-1` intersects the two-split line at `beta=69/128<9/16`, so throughout the actual post-wall strip the MPSSh line itself is the active residual restriction.

---

## 8. Zero/principal, nonunit and exceptional-numerator sectors

### Zero/principal

The MPSSh attachment is for the inherited **nonzero material-frequency** balanced Type-III component. The `h=0`/principal term is not reclassified or hidden inside the theorem; it remains under the earlier Route125/135 bookkeeping.

### Nonunits

Primitive support

\[
(d\ell k,pr)=1
\]

removes nonunit denominator classes before inversion. They are not restored by an absolute `r`-family bound.

### Exceptional numerator

For nonzero material frequency the prime-field numerator is proportional to `Nh`. The material frequency range is shorter than the giant prime, so `p|h` is impossible. Hence numerator zero modulo `p` forces

\[
p\mid N.
\]

A fixed adversarial target has only `O(1)` such giant prime divisors. Absolute restoration is at most

\[
N^{\beta+\rho+o(1)}.
\]

On the active two-split polygon its worst exponent is

\[
\boxed{47/80<1},
\]

so it is power-negligible. No exceptional sector restores a positive residual power capable of destroying (17).

---

## 9. Strict fixed margin is necessary

MPSSh contributes `p^{o(1)}`; ACZ contributes logarithms; `Lambda` normalization, smooth partitions and tensor decompositions contribute further logarithmic/subpower losses.

Therefore the theorem is valid on compact cells satisfying

\[
\boxed{39-68\beta-30\rho>c>0}
\]

for a fixed `c`. Equality is not certified. An `N`-dependent vanishing-margin approach to the boundary is also not claimed.

---

## 10. Exact PowerShell verification

G543 used no Python for the mathematical audit. The exact rational guardrail is

`outputs/G543/check_g543.ps1`

with SHA-256

`0aa934b74136d839440ff3b8334aabb685bda73b1042a5de27325febed91dec3`.

It prints

`G543 POWERSHELL CHECK PASS`

and verifies the theorem exponents, `r^(23/52)`, both deletion lines, wall ceilings, source-size margins, exceptional-sector bound and the G526 witness

\[
(\beta,\rho)=\left(\frac{113}{200},\frac1{200}\right)
\]

with net fixed exponent surplus

\[
\boxed{43/15600}.
\]

---

## 11. Final classification

| Item | G543 verdict |
|---|---|
| MPSSh Theorem 6.1 unary weight class | **PASS / primary-source verified** |
| hidden `X>=Y>=Z` condition | **NO** |
| optimal roles `(T,T/r,T/r)` | **PASS** |
| numerator dilation | **PASS** |
| inversion / arbitrary set legality | **PASS** |
| actual inverse-translated interval energy source | **ACZ; primary-source verified** |
| clean energy condition | **`(T/r)^2<p`, automatic with fixed margin** |
| two residue-family restoration | **`r^(23/52)`, PASS** |
| subpower/log losses | **absorbed only under strict fixed margin** |
| zero/principal sector | **separate inherited bookkeeping; no hidden claim** |
| nonunits | **excluded by primitive support** |
| exceptional numerator | **power-negligible; no positive residual obstruction** |
| three-split comparison | **`68 beta+69 rho<39`, independently consistent** |
| two-split target | **`68 beta+30 rho<39`, PASS unchanged** |
| whole U1 / Goldbach | **OPEN** |

## Infrastructure completion note

G543's packet explicitly forbids Git, Python and the Python LWS CLI while those tools are under repair. A pre-packet bind attempt failed with `unknown child dispatch`; after the packet was read no such commands were used. The mathematical artifacts are complete, but **LWS registry child-complete is deferred** exactly as the task packet permits. The Local Shell logical session/Goal plan is completed separately.
