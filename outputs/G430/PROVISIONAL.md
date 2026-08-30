# G430 PROVISIONAL — blind hostile derivation of Route166 high-exit prefix stability

Date: 2026-08-30
Durable child: `goldbach-g430-260830`
Logical session: `s_bdd90f0613d6267a2f871a6a`
Status at freeze: **BLIND PROVISIONAL POSITIVE.**  The fixed-rank low-prime prefix is stable on every strict Route166 cell; it does not enlarge the Route166 polygon.  Goldbach remains OPEN.

## Blindness fence

This file is written **before** reading G411, G413, Route176, G425, G426, or any output derived from them.  The blind-stage project inputs were only Routes166/167 and G410/G412, together with the cited primary Bettin--Chandee, ABL and Drappeau sources.  No comparison with the forbidden sibling/integrator line has yet been made.

## 1. Local system and seven-way prime-membership decomposition

Fix one recursion depth `j` and one squarefree prefix
\[
c\mid L,\qquad \omega(c)=j,\qquad P^+(c)\le R,
\]
in the high-exit equation
\[
\boxed{dpb+sL=N},\qquad s>R.
\]
After paired Cauchy take two copies `d_1,p_1,s_1` and `d_2,p_2,s_2`.  On the unequal-reflected-prime off-zero family `s_1\ne s_2`, decompose the squarefree low factors prime-by-prime according to membership in `(c,d_1,d_2)`:
\[
\begin{aligned}
u&=(c,d_1,d_2),\\
v_1&=(c,d_1)/u,\qquad v_2=(c,d_2)/u,\\
c&=u v_1v_2 c_0,\\
(d_1,d_2)&=u q,\\
d_1&=u v_1 q\delta_1,\qquad d_2=u v_2q\delta_2.
\end{aligned}
\tag{P1}
\]
The seven factors
\[
u,v_1,v_2,c_0,q,\delta_1,\delta_2
\]
are pairwise coprime: they correspond respectively to prime-membership patterns `111,110,101,100,011,010,001`.  For fixed `c`, there are at most `4^j` overlap patterns, because each prefix prime has four possible memberships in `(d_1,d_2)`.

The original congruence system is
\[
L\equiv0\pmod c,\qquad
Ls_i\equiv N\pmod{d_ip_i}\quad(i=1,2).
\tag{P2}
\]
Compatibility with the prefix requires
\[
uv_1\mid N,\qquad uv_2\mid N.
\tag{P3}
\]
Since the factors in (P1) are pairwise coprime, (P3) is equivalent to `uv_1v_2|N`.  Put
\[
N_*:=\frac{N}{uv_1v_2}.
\tag{P4}
\]
Writing `L=cm` and cancelling the factors `uv_1v_2` gives the **exact reduced pair**
\[
\boxed{
 c_0m s_1\equiv N_*\pmod{q\delta_1p_1},\qquad
 c_0m s_2\equiv N_*\pmod{q\delta_2p_2}.
}
\tag{P5}
\]
Thus every overlap part of the prefix has disappeared into the target and effective low divisors.  The only surviving selector factor is `c_0`, which is coprime to both effective Route166 moduli.

The remaining common/noncoprime modulus is therefore exactly
\[
\boxed{
q=\left(\frac{d_1}{(c,d_1)},\frac{d_2}{(c,d_2)}\right)
 =\frac{(d_1,d_2)}{(c,d_1,d_2)}.
}
\tag{P6}
\]
The residual compatibility condition is
\[
\boxed{q\mid N_*(s_1-s_2).}
\tag{P7}
\]
Together with (P3), this is equivalent to the original conditions
\[
(c,d_i)\mid N\quad(i=1,2),\qquad (d_1,d_2)\mid N(s_1-s_2).
\]

## 2. Exact Poisson modulus and CRT phase

Write
\[
a:=\delta_1p_1,\qquad b:=\delta_2p_2,
\qquad W:=qab=q\delta_1\delta_2p_1p_2.
\tag{P8}
\]
On the same nondegenerate Route166 subfamily on which its displayed `p_1p_2` modulus is used, the complete `L`-lattice modulus is
\[
\boxed{
M_c=\operatorname{lcm}(c,d_1,d_2)p_1p_2=cW.
}
\tag{P9}
\]
The part of the prefix already present in `d_1d_2` does **not** enlarge the Poisson modulus.  Relative to the unprefixed Route166 modulus, the enlargement factor is only
\[
\boxed{
c_0=\frac{c}{(c,[d_1,d_2])}.}
\tag{P10}
\]
Equivalently, after putting `z=c_0m`, the two congruences in (P5) become the ordinary Route166 pair
\[
z s_i\equiv N_*\pmod{q\delta_ip_i},
\tag{P11}
\]
but with the extra lattice condition `c_0|z`.

Define the exact unequal-`s` determinant
\[
\boxed{
\Delta_c:=\frac{N_*(s_1-s_2)}q.
}
\tag{P12}
\]
By (P7) this is an integer, and because `s_1\ne s_2` it is nonzero.  Hence the prefix creates **no new determinant-zero family**.

Let `rho` be the unique compatible class modulo `M_c`.  A direct generalized-CRT calculation gives
\[
\boxed{
\frac{\rho}{M_c}
\equiv
\frac{N_*}{c_0Ws_1}
+
\Delta_c
\frac{\overline{c_0\delta_1p_1s_2}}
{s_1\delta_2p_2}
-
N_*\frac{\overline{Ws_1}}{c_0}
\pmod1.
}
\tag{P13}
\]
All bars in the second and third terms are taken modulo their displayed denominators.  Formula (P13) reduces exactly to Route166 when `c_0=1`.

The three terms have distinct roles:

1. `N_*/(c_0Ws_1)` is a **flatter** perturbation than the Route166 term `N/(Ws_1)`.
2. The middle term is the same nonzero Bettin--Chandee reciprocal phase as Route166, with only the fixed prefix multiplier `c_0` inserted in the inverse-base variable.
3. The last term is a pure unit-group periodic factor modulo the fixed subpower integer `c_0`.

`outputs/G430/g430_crt_checker.py` verifies (P1)--(P13) in 4,000 deterministic finite cases, including the original three-modulus system, the exact full modulus, compatibility, nonzero determinant, and the squarefree-prefix implication used below.

## 3. The periodic term is separable before Bettin--Chandee

For fixed `h`, the last term in the Poisson exponential is
\[
F_h(t):=e_{c_0}(-hN_*\bar t),\qquad t=Ws_1\in(\mathbb Z/c_0\mathbb Z)^*.
\tag{P14}
\]
Expand it in multiplicative characters modulo `c_0`:
\[
F_h(t)=\sum_{\chi\bmod c_0}\widehat F_h(\chi)\chi(t).
\tag{P15}
\]
With normalized Fourier coefficients, Parseval gives
\[
\sum_\chi |\widehat F_h(\chi)|^2=1,
\qquad
\boxed{
\sum_\chi |\widehat F_h(\chi)|\le\varphi(c_0)^{1/2}\le c_0^{1/2}.
}
\tag{P16}
\]
Because
\[
\chi(Ws_1)=
\chi(q)\chi(\delta_1)\chi(\delta_2)
\chi(p_1)\chi(p_2)\chi(s_1),
\]
all character factors separate into one-variable coefficient twists of absolute value at most one.  The `h`-dependent scalar `\widehat F_h(\chi)` is absorbed into the arbitrary amplitude coefficient.  Thus the low periodic term does **not** couple the giant variables after this exact finite Fourier expansion.

## 4. Exact theorem-facing input and prefix cost

The primary theorem used by the certified Route166 reciprocal step is compatible with the following Bettin--Chandee statement.

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769 / Adv. Math. 328 (2018), Theorem 1 (`thm:boundTri`, source Eq. (1.2)) bounds
\[
\mathcal B(M,N,A)=
\sum_{a\sim A,m\sim M,n\sim N\atop(m,n)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\frac{\bar m}{n}\right)
\]
for arbitrary dyadic complex coefficients and every fixed nonzero integer `vartheta` by
\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\tag{P17}
\]
Its following Remark (`ptrmk`) permits a `C^1` flat perturbation with derivatives of size `X/(x^2y)` and `X/(xy^2)`, replacing the conductor by `1+(|vartheta|A+X)/(MN)`.

For the prefix form:

- the determinant (P12) is nonzero on the off-zero family;
- the effective inverse-base and denominator remain coprime because `q` has been extracted, `c_0` is disjoint from the effective low factors, and `s_i>R` is disjoint from every prefix/low divisor; the inherited Route166 giant/reflected-prime separation handles the prime factors;
- multiplying the inverse-base by fixed `c_0` merely gives a sparse dyadic coefficient sequence, which is permitted because BC coefficients are arbitrary;
- the Poisson frequency range is enlarged by at most `c_0`, since the full lattice modulus is enlarged by exactly `c_0`; hence the BC amplitude length is enlarged by at most `c_0`;
- the conductor ratio in (P17) is unchanged when the amplitude and inverse-base lengths are both scaled by `c_0`;
- the new smooth flat term is smaller than its Route166 analogue;
- the nonsmooth low term has already been removed by (P15).

A direct monotonicity ledger from (P17) gives a safe fixed-prefix envelope.  If both the amplitude length `A` and one inverse-base length `M` are stretched by `c_0`, then the first geometric BC term grows by at most
\[
c_0^{7/10+1/4}=c_0^{19/20},
\]
and the second by at most
\[
c_0^{3/4+1/4}=c_0.
\]
The generic amplitude `L^2` norm costs at most `c_0^{1/2}` and (P16) costs another `c_0^{1/2}`.  Therefore
\[
\boxed{
\text{all new BC cost for one overlap cell}\ \le c_0^2
}
\tag{P18}
\]
is a valid common envelope.  The checker verifies the rational exponent inequalities behind (P18).

For comparison/normalization, Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, arXiv:1504.05549, Theorem 2.1, explicitly allows congruence conditions `c≡c_0`, `d≡d_0 (mod q)` on the smooth Kloosterman variables and pays an explicit `q^{3/2}` outside its `K(C,D,N,R,S)` norm.  ABL, *Uniform Titchmarsh divisor problems*, local source `assing_blomer_li_2005.13915.tex`, Theorem `thm-dr`, extends this with an unrestricted extra phase integer `a`; its exact displayed estimate has the same explicit `q^{3/2}` factor and the theorem hypothesis `(c_0d_0,q)=1`.  Thus an ABL/Drappeau common-modulus implementation is also polynomial in the fixed low prefix.  The proof above uses the sharper direct BC character separation (P15), so no unrecorded common-modulus loss is needed.

## 5. Complete prefix-family restoration: no unpriced `N^{o(1)}`

On a macroscopic high-exit support, the grouped recursion coefficient has the absolute majorant
\[
B_j(c)=
\frac{j!\prod_{r\mid c}\log r}
{\log^j(Y_0/R^j)}
\ll_j
\frac{j!\prod_{r\mid c}\log r}{(\log N)^j}.
\tag{P19}
\]
Elementary symmetric-sum bounds and Chebyshev partial summation give, for fixed `j`,
\[
\boxed{
\sum_c\frac{B_j(c)}c
\ll_j\left(\frac{\log R}{\log N}\right)^j,
}
\tag{P20}
\]
\[
\boxed{
\sum_c\frac{B_j(c)}{\sqrt c}
\ll_j\left(\frac{\sqrt R}{\log N}\right)^j,
}
\tag{P21}
\]
and, using the safe BC envelope (P18),
\[
\boxed{
\sum_c B_j(c)c^2
\ll_j\left(\frac{R^3}{\log N}\right)^j.
}
\tag{P22}
\]
Indeed these follow from
\[
\sum_{r\le R,\ r\ {
m prime}}\frac{\log r}{r}\ll\log R,
\quad
\sum_{r\le R}\frac{\log r}{\sqrt r}\ll\sqrt R,
\quad
\sum_{r\le R}r^2\log r\ll R^3.
\]

Thus the off-zero restoration is explicit.  If a strict Route166 cell has fixed power reserve `N^{-eta}` after all its original families are restored, then (P22) and the `4^j` overlap patterns cost at most
\[
4^jR^{3j}(\log N)^{-j}.
\]
Since
\[
\frac{3j(\log\log(3N))^3}{\log N}\longrightarrow0,
\]
for sufficiently large `N`
\[
4^jR^{3j}(\log N)^{-j}\le N^{\eta/2}.
\tag{P23}
\]
Hence at least half of the fixed Route166 power reserve remains.  This is the precise replacement for the informal phrase “the prefix is `N^{o(1)}`.”

The quotient target also causes no boundary drift: from (P4),
\[
0\le\log(N/N_*)\le j\log R,
\]
so `log N_*/log N -> 1` with the explicit error `j(log log(3N))^3/log N`.  Every fixed compact margin in the Route166 polygon therefore survives for sufficiently large `N`.

## 6. Principal term and zero mode

### Principal term

For one copy let `e=(c,d)`.  Compatibility requires `e|N`; after `L=cm` and division, the free Möbius progression has effective modulus
\[
\boxed{d/e=d/(c,d).}
\]
For squarefree `d`, a fixed effective modulus has at most `2^j` preimages, because the omitted factor is a divisor of the fixed `j`-prime prefix.  The induced squarefree coprimality `(m,c)=1` is expanded over at most another `2^j` divisors of `c`.  Consequently the same aggregate all-residue Möbius--BV input used in Route166 still sees the complete effective modulus family `<=R`, with only a fixed `4^j` multiplicity.  The long lattice gains `1/c`, and (P20) restores the complete prefix family.  No factor `R^j` is introduced after BV.

### Zero Poisson mode

In a fixed overlap cell, the unprefixed Route166 low lcm is multiplied by exactly `c_0`, because
\[
[c,d_1,d_2]=c_0[d_1,d_2].
\tag{P24}
\]
Thus every compatible Route166 zero-mode density is multiplied by the **same** factor `1/c_0`.  Equivalently the complete `L`-lattice has density
\[
\boxed{
\frac1{M_c}=
\frac1{c q\delta_1\delta_2p_1p_2}.
}
\tag{P25}
\]
The four centered zero-frequency densities therefore retain the exact Route166 cancellation; the prefix does not leave a new zero-mode main term.  If (P3)/(P7) fails, the simultaneous lattice is empty, so there is no hidden incompatible zero mode.

## 7. Endpoint diagonal, including the literal `S asymp R` block

Freeze `c` before Cauchy.  On `s_1=s_2`, the simultaneous long-variable class has low modulus `[c,d_1,d_2]`.  Writing `d_i=a_ie_i` with `a_i=(c,d_i)|c`, one has
\[
[c,d_1,d_2]=c[e_1,e_2].
\]
There are at most `2^j` choices for each `a_i`, and
\[
\sum_{e_1,e_2\le R}\frac1{[e_1,e_2]}
\le
\sum_{g\le R}\frac1g
\left(\sum_{u\le R/g}\frac1u\right)^2
\ll(\log R)^3.
\]
Hence
\[
\boxed{
\sum_{d_1,d_2\le R}\frac1{[c,d_1,d_2]}
\ll_j\frac{(\log R)^3}{c}.
}
\tag{P26}
\]
The native long support is shorter by `1/c`; combining its square-root gain with the square-root of (P26) gives the fixed-prefix analogue of the Route166 endpoint bound
\[
\boxed{
D_{\rm diag}(c)
\ll_j B_j(c)
\left(
\frac{N}{c\sqrt S}(\log N)^C(\log R)^{3/2}
+R\sqrt{\frac Nc}(\log N)^C
\right).
}
\tag{P27}
\]
After (P20)--(P21), and pointwise `S>R`, the first term contains `R^{-1/2}` and is smaller than `N(\log N)^{-A}` for every fixed `A`, because
\[
\tfrac12(\log\log(3N))^3-A\log\log N\to+\infty.
\]
The second term is bounded by
\[
\sqrt N\,R^{1+j/2}(\log N)^{C-j}.
\]
For fixed `j`, eventually `(1+j/2)(log log(3N))^3 <= (1/4) log N`, so this is `<=N^{3/4}(log N)^C`, hence also `O_A(N(log N)^{-A})` for every fixed `A`.

Therefore the literal first support block
\[
\boxed{R<s\le2R}
\]
remains endpoint-safe; no assumption `S/R -> infinity` is introduced by the prefix.

## 8. Squarefree repair `s not| L`

Because every prime divisor of `c` is `<=R` while the exit prime satisfies `s>R`,
\[
\boxed{(s,c)=1.}
\tag{P28}
\]
Hence the exact bad set `s|L` has the bijection
\[
L=sL_1,\qquad c\mid L_1,
\]
and the equation becomes
\[
\boxed{dpb+s^2L_1=N,\qquad c\mid L_1.}
\tag{P29}
\]
Thus the Route166 `s^2` secondary component inherits **the identical prefix selector** and no new gcd with the prefix.  The same overlap/Poisson analysis above applies to that secondary component.

For the absolute second-level remainder, every long-variable interval count at scale `X` is replaced after `c|L_1` by at most `X/c+1`.  The main length contribution therefore upgrades the Route166 `O(NR/S^2)` remainder to a prefix-restorable bound of shape
\[
\frac{NR}{S^2}\sum_c\frac{B_j(c)}c
\ll_j
\frac{NR}{S^2}
\left(\frac{\log R}{\log N}\right)^j.
\tag{P30}
\]
At the literal endpoint `S asymp R` this contains `1/R`, which beats every fixed logarithm.  The `+1` floor terms can be restored by the plain mass
\[
\sum_cB_j(c)\ll_j(R/\log N)^j.
\]
Before Cauchy there are at most the ambient `p,d,s` dyadic choices, so the crude floor envelope is
\[
P R S\,(R/\log N)^j(\log N)^{O(1)}.
\tag{P31}
\]
On the positive-power Route166 polygon, `P=N^{\alpha+o(1)}`, `S=N^{\nu+o(1)}` and `alpha+nu<8/15`; at the subpower endpoint `nu=0` and `alpha<17/33` with fixed margin.  Thus (P31) is a fixed power below `N` after the explicit `R^{j+1}` factor is absorbed, and is arbitrary-log negligible.  This closes the squarefree-prefix bookkeeping without using the old insufficient `NR/S` correction.

## 9. Blind provisional theorem / residual map

**Provisional theorem.**  For every fixed recursion depth `j`, the high-exit branch
\[
dpb+sL=N,\qquad c\mid L,\qquad
\omega(c)=j,\ P^+(c)\le R,\ s>R
\]
preserves the complete Route166 principal, zero-mode, endpoint diagonal and nonzero reciprocal estimates on every fixed compact subset of the strict Route166 theorem region.  The full prefix family is restored by the explicit ledgers (P20)--(P23), not by an unpriced `N^{o(1)}` assertion.  The squarefree repair `s\nmid L` is stable through (P28)--(P31).

Consequently, **if this blind derivation survives unblinding**, the Route167 finite-depth recursion has no new high-exit theorem interface inside Route166's already certified region.  Combining this high-exit stability with the separately allowed G410/G412 all-low terminal leaves only the pre-existing Route166 exterior:
\[
33\alpha+36\nu\ge17
\quad\text{or}\quad
\alpha+\nu\ge8/15
\]
for fixed positive-power exits, together with the unrelated global obstructions already outside Route166.  The Route166 polygon itself is not enlarged.

Goldbach remains **OPEN**.

## Blind-stage source hashes

- `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3` — `00_RESEARCH_PROTOCOL.md`
- `4BBEE5EA9343DA3264AE2BDBD2158552D8FB9B5DD2BAEDFE25385154DDEDFD62` — `tasks/G430.md`
- `A80F4758C6315BE6C2CBFAD2C2EC60D64F3FB0275656C61FF6290330F995E778` — Route166
- `820D3DD93E18838C68C57CA942469D0CFE58A5C74E3417C9BF82BF400595DBAC` — Route167
- `BFD4EA48FBA8A08663F5E66CE05B83E420E09BB79FDB8D16B6AB02ADCDA8C305` — G410 RESULT
- `586EFECDC4EADD2D96FC43C9AC79EB0D15281A2DBDDD42321C3320680F3F9F4B` — G410 TRACE
- `56A166BAFB0052B78D3067DF6315A0CD82825068967AC5B5AB7C31343E6B6756` — G412 RESULT
- `934335AE251F7675867B8F13B7D315BFB0CA81AA29911EFCE58486BA5701C1E7` — G412 TRACE
- `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F` — local ABL primary TeX
- `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22` — local Bettin--Chandee primary source archive
- `445D0F81502D48708F03AF451E7E293A788F2BA3ED468A00808AE8AAEEAF1FA7` — blind CRT checker

Drappeau primary source additionally checked from arXiv:1504.05549 / author PDF, Theorem 2.1 (the congruence-mod-`q` Kloosterman-sum theorem).
