# G444 RESULT — Route115 endpoint-collar transfer at S=17/33 and T=9/17

## Verdict

**Positive endpoint-transfer lemma.**

The exact Route115/G239 packet normalization extends uniformly to the nominal equality/logarithmic transition collars
\[
\boxed{S=17/33\quad\text{or}\quad T=9/17}
\]
for fixed central smooth Route106 ordinary packets. No new reciprocal-prime theorem is needed.

More precisely, for fixed `K>0`, let
\[
C_i=N^{t_i}L^{\kappa_i},\qquad |\kappa_i|\le K,\qquad L=\log N,
\]
with
\[
17/33\le t_i\le9/17
\]
and at least one endpoint equality. Then every exact normalization used by Route115/G239 and Route185/G439 remains valid with only `N^{o(1)}` or fixed-logarithmic changes:

1. unique giant-prime / small-cofactor factorization;
2. primitive phase `e_q(A\overline{cp})` after nonprimitive cancellation;
3. material-frequency length and Poisson prefactor;
4. small-gcd/cofactor restoration and the two-orientation repair;
5. exceptional giant-prime disposal;
6. smooth/dyadic partition at the equality scale;
7. corrected zero mode with the surviving mixed `K11` term.

The certified adjacent parent routes use strict inequalities and do **not** already own these equality packets. Thus the collars are genuine normalization gaps, not already-counted cells. After assigning the threshold bins to the endpoint collar, the full ordinary-central envelope closes there as well:

- `S=17/33` is uniformly deleted already by direct Irving with a fixed power margin;
- `T=9/17` is uniformly deleted by the hostile-certified Route185/G439 fixed-cofactor hybrid;
- the corrected zero mode remains `o(N/log N)`.

Goldbach remains **OPEN**.

---

## Endpoint-transfer lemma

Let
\[
R=\exp((\log\log(3N))^3)
\]
and consider one fixed-share smooth largest-first Route106 ordinary central packet
\[
\mathcal A=
\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{p_i\ {m prime},\ p_im_i\asymp C_i}
\sum_{p_1m_1b+p_2m_2d=N}
(\log b)(\log d)W,
\]
where
\[
C_i=N^{t_i}L^{O(1)},
\qquad
17/33\le t_i\le9/17.
\]
Then all conclusions below hold uniformly on the closed exponent rectangle, including the two endpoint collars.

### 1. Exact giant-prime decomposition

Route106 proves that every macroscopic cutoff crossing `c>R^2` has a unique removable giant prime:
\[
c=P^+(c)m,\qquad m\le R.
\]
Since every endpoint packet has
\[
C_i=N^{t_i}L^{O(1)},\qquad t_i\ge17/33,
\]
one has `C_i/R^2 -> infinity` by a fixed power. Hence
\[
\boxed{c_i=p_im_i,\qquad p_i=P^+(c_i),\qquad m_i\le R}
\]
remains exact at equality. In particular
\[
p_i=N^{t_i+o(1)}>N^{1/2+1/66-o(1)}.
\]

### 2. Primitive reciprocal phase

For `p_1\ne p_2`,
\[
(c_1,c_2)=(m_1,m_2)=:g.
\]
Write
\[
m_1=ga,\qquad m_2=gc,\qquad n=N/g.
\]
No solution exists unless `g|N`. After division, Poisson in the `d` variable modulo
\[
q_1=p_1a
\]
produces
\[
e_{q_1}(nh\,\overline{p_2c}).
\]
Outside the giant-prime target exceptions, the only nonprimitive divisor is
\[
s_1=(nh,q_1)=(nh,a)\mid a\le R.
\]
Cancelling it gives
\[
q=q_1/s_1=p_1(a/s_1),
\qquad
A=nh/s_1,
\]
and therefore exactly
\[
\boxed{e_q(A\overline{cp_2})},
\qquad (A,q)=1.
\]
The symmetric Poisson orientation gives the analogous formula with the indices exchanged.

The G239 upper-range repair is unchanged. If `q_i'` are the two reduced moduli, then
\[
\boxed{
\frac{q_1'}{p_2}\frac{q_2'}{p_1}
=\frac{ac}{s_1s_2}\ge1.
}
\]
Thus one of the two orientations always gives the required modulus/prime comparability after the small nonprimitive gcd is known.

### 3. Material frequencies and prefactor

On fixed central additive shares,
\[
D_2=N^{1-t_2}L^{O(1)}.
\]
Before primitive phase reduction,
\[
H\asymp\frac{q_1}{D_2}
\asymp\frac{C_1C_2}{gN}\,N^{o(1)}.
\]
On the closed endpoint rectangle,
\[
\boxed{
N^{1/33-o(1)}\ll H\ll N^{1/17+o(1)}.
}
\]
Hence there is no new `H\asymp1` transition at either endpoint.

The Poisson prefactor is
\[
D_2/q_1=H^{-1},
\]
and the material frequency family has size `H N^{o(1)}`. Therefore the exact fixed-power ledger remains
\[
\boxed{(D_2/q_1)H=1.}
\]
Primitive cancellation by `s_1` occurs after Poisson and does not alter this frequency count.

### 4. Nonprimitive restoration

Every extra normalization variable satisfies
\[
g,s_i,a,c,m_i\le R=N^{o(1)}.
\]
The two-orientation partition, repeated small-data packets, smooth/dyadic partitions, residue splitting modulo the fixed cofactor, character expansion and transformed-modulus multiplicities therefore cost only
\[
R^{O(1)}L^{O(1)}=N^{o(1)}.
\]
No endpoint equality changes a modulus or length by a fixed power.

For direct Irving, after these distortions the literal source range is still uniform because
\[
\frac ST\ge\frac{289}{297}>\frac23,
\qquad S\le T,
\]
so `Q^(2/3)<=x<=Q^(3/2)` remains valid by a fixed exponent margin.

---

## Exceptional giant-prime audit

The three hostile G239 exceptional cases remain power-safe on the closed rectangle.

### Equal giant primes

If `p_1=p_2=p`, then `p|N`. Since
\[
p>N^{17/33-o(1)}>N^{1/2},
\]
there is at most one such prime. The remaining lattice contributes at most
\[
R^{O(1)}\frac NpL^{O(1)}
\le N^{16/33+o(1)},
\]
which is power-negligible relative to `N/L`.

### Giant prime dividing N off diagonal

If `p_1|N` and `p_1\ne p_2`, reduction modulo `p_1` forces `p_1|d`. But
\[
t_1+t_2\ge34/33>1,
\]
so
\[
d=N^{1-t_2+o(1)}<N^{t_1+o(1)}\asymp p_1.
\]
Hence no central solution exists for large `N`. The reflected case is identical.

### Giant prime dividing h

The material frequency exponent is `t_1+t_2-1`. Relative to `p_i`, its exponent is the opposite `t_j-1`, at most `-8/17`. Thus every nonzero material `h` is strictly smaller than either giant prime for large `N`.

---

## Corrected zero-mode transfer

The Route115/G240 zero theorem extends uniformly to the closed endpoint rectangle.

After prime harmonic summation, G240 has the exact coefficient
\[
\mathcal A_N(\lambda_1,\lambda_2)
=
\sum_{m_1,m_2\le R\atop(m_1,m_2)\mid N}
\frac{\mu(m_1)\mu(m_2)}{[m_1,m_2]}
\frac1{(\lambda_1+z_1)(\lambda_2+z_2)},
\]
with
\[
z_i=\log(R/m_i),
\qquad
\lambda_i=\log(C_i u_i/R).
\]
For endpoint logarithmic collars,
\[
\lambda_i=t_iL+o(L),
\qquad
B_i=(1-t_i)L+o(L),
\]
uniformly because
\[
17/33\le t_i\le9/17.
\]
Thus every denominator stays a fixed positive multiple of `L`.

The same Taylor expansion gives
\[
K_{00},K_{10},K_{01},K_{20},K_{02}=O_A(L^{-A}),
\]
while the mixed term survives:
\[
K_{11}=\mathfrak S(N)+O_A(L^{-A}).
\]
Therefore
\[
\boxed{
\mathcal A_N(\lambda_1,\lambda_2)
=
\frac{\mathfrak S(N)}{\lambda_1^2\lambda_2^2}
+o(L^{-4}).
}
\]
Consequently
\[
\boxed{
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),
\qquad I_N=O(L^{-2}),
}
\]
and hence
\[
\boxed{Z_0(N)=o(N/L)}.
\]

For a fixed normalized profile,
\[
I_N=\frac1{L^2}
\left(
\frac{(1-t_1)(1-t_2)}{t_1^2t_2^2}J_\Psi+o(1)
\right),
\]
and the coefficient remains finite at all endpoint corners. Thus the endpoint transfer does **not** revive a larger zero mode, and the mixed `K11` singular-series term is retained exactly as required.

---

## Partition ownership at equality

The equality cells were not already assigned by the certified neighboring route statements:

- Route088/094 has direct BC only for `t<17/33`;
- Route166 is likewise strict on the `<17/33` side;
- Route097 has only the open `t<9/17` factorable subsector and is not a complete-shell theorem;
- Route119/185 was promoted only for `S>17/33`, `T<9/17`;
- later bands around `9/17` are also stated with strict inequalities and do not certify this ordinary Route115 equality shell.

Therefore the equality collars are genuine unassigned partition layers.

A no-double-counting convention is straightforward. Insert a smooth partition of unity in `log C_i` and let the endpoint component own
\[
|\log C_i-t_*L|\le K\log L
\]
for `t_*=17/33` or `9/17`; the strict neighboring components own the complementary ranges. The endpoint-transfer estimate is uniform under any fixed smooth packet weight, so overlap weights can be bounded separately and still sum exactly to the original packet. With hard dyadic half-open bins, assign the unique threshold bin to the endpoint component.

No additional half-weight or zero-mode main appears from this convention.

---

## Quantitative closure of the collars

### Lower collar `S=17/33`

G439 verifies that direct Irving's middle exponent dominates on the closed rectangle:
\[
D_2=T+\frac9{10}S.
\]
At the hardest lower-collar point `T=9/17`,
\[
\boxed{
D_2=\frac{1857}{1870}<1,
\qquad 1-D_2=\frac{13}{1870}.
}
\]
Thus the entire lower equality collar has a uniform fixed-power saving after the transferred normalization.

### Upper collar `T=9/17`

The hostile-certified Route185/G439 fixed-cofactor hybrid gives
\[
J_1=\frac12T+\frac{11}{8}S,
\qquad
J_2=\frac76T+\frac23S.
\]
On the whole closed rectangle,
\[
J_1\le\frac{135}{136},
\qquad
J_2\le\frac{33}{34}.
\]
Hence every top-collar packet has at least the fixed reserve
\[
\boxed{1/136}
\]
before the already-audited `N^{o(1)}` restoration losses.

Combining these nonzero estimates with the transferred zero theorem gives
\[
\boxed{
\mathcal A(C_1,C_2;N)=o(N/\log N)
}
\]
uniformly on both nominal endpoint collars and their fixed logarithmic transition layers.

---

## Reusable statement

### Endpoint-collar transfer lemma

For fixed central smooth Route106 ordinary giant-boundary packets with
\[
C_i=N^{t_i}(\log N)^{O(1)},
\qquad
17/33\le t_i\le9/17,
\]
the exact Route115/G239 giant-prime packetization, primitive reciprocal phase, Poisson frequency/prefactor ledger, nonprimitive restoration, exceptional-prime treatment and corrected Route115/G240 zero-mode formula extend uniformly to the closed exponent rectangle. The only losses introduced by endpoint logarithmic collars are `N^{o(1)}`.

Consequently the existing G439 direct-Irving estimate closes `S=17/33`, and the hostile-certified Route185/G439 fixed-cofactor hybrid closes `T=9/17`. The equality packets are not already assigned by any certified adjacent strict route, so they should be owned by an explicit endpoint partition component.

This closes the previously unpromoted Route115 endpoint collars as a normalization matter; it does not create any new reciprocal-sum theorem.

---

## Source ledger

No new external theorem is introduced by G444.

Primary statements independently checked:

- Baker 2012, Theorem 2 and proof equation (3.1): `Q^(1/2)<=x<=2Q`, complete modulus average, smooth interval version.
- Irving, Theorem 1.1: `Q^(2/3)<=x<=Q^(3/2)`.
- Irving, Lemma 3.2: fixed-numerator Type-II modulus average with conductor factor.
- Irving, Lemma 3.4: Type-I modulus average with `max_(a,q)=1` and `beta_m=1`.

The endpoint closure itself is literature-dependent only through the already hostile/source-certified Route185/G439 estimates. The transfer lemma is proved from exact Route106/G239 algebra plus the already-certified Route100/G240 zero-mode kernel.

## Goldbach

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
