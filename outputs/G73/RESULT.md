# G73 RESULT — fine partition does not beat the F4 root-endpoint energy barrier after recombination

Date: 2026-08-29  
Durable child: `goldbach-g73-260829`  
Logical session: `s_9e7b0b650bd73c174ae1125b`

Status: **proved no-go for the proposed fine-localization + ordinary quadratic/square-function architecture; no Goldbach proof**.

## Executive verdict

For the balanced F4 root endpoint

\[
x=P^4,\qquad q=pr\asymp P^2=\sqrt x,\qquad p,r\asymp P,
\]

polylogarithmically shortening the four quarter-scale factor intervals **does** make each individual 2-variable product coefficient nearly injective. The sharp transition is

\[
\boxed{H\asymp P/\log P.}
\]

However, this does **not** produce a net logarithmic saving after the cells are recombined. The reason is exact and structural:

\[
\boxed{\text{the missing }\log P\text{ reappears as positive cross-cell same-product energy.}}
\]

Those equal-product representations have the same Dirichlet-character phase, survive subtraction of the principal character, and in fact survive restriction to primitive characters modulo the balanced semiprime `q=pr`. Consequently a square-function estimate that treats the fine product cells as orthogonal needs a constant at least `>> log P`; the hoped-for `1/log P` gain is exactly cancelled.

Mellin/Fourier transforms of the artificial cell location do not change this conclusion: the actual F4 coefficient is the zero-frequency recombination, and the zero mode contains the cross-cell energy. Pre-Cauchy Hölder merely moves the same multiplicative diagonal into fourth moments. Iwaniec's endpoint crop is a total-product vanishing factor and cannot be synthesized for free from cell localization.

Thus **no proof-level logarithmic improvement over the existing Route026/027/043 endpoint budget is obtained by fine partitioning alone**. Any successful continuation needs a genuinely new sign-sensitive pre-Cauchy dispersion theorem (or a different cross-layer/switching mechanism), not a sharper local `L^2` estimate.

Goldbach remains open.

---

## 1. Exact short-interval energy theorem

Let

\[
I=[P,P+H)\cap\mathbb Z,\qquad \delta=H/P,
\]

and define

\[
E(I)=\#\{(a,b,c,d)\in I^4:ab=cd\}.
\]

Write `a=gr`, `c=gs`, `(r,s)=1`. From `rb=sd` one obtains `b=st`, `d=rt`. Hence, if

\[
L_I(r,s)=\#\{t:tr,ts\in I\},
\]

then exactly

\[
\boxed{E(I)=\sum_{(r,s)=1}L_I(r,s)^2.}
\tag{1}
\]

Also `sum L_I=H^2`. The only coprime case `r=s` is `(1,1)`, with `L=H`, so

\[
\boxed{
E(I)=2H^2-H+
2\sum_{r<s\atop(r,s)=1}L_I(r,s)(L_I(r,s)-1).
}
\tag{2}
\]

The first term is the unavoidable ordered/permuted diagonal.

Put `s=r+k`. The real interval in which `t` must lie has length

\[
\ell(r,k)=\frac{Hr-Pk}{r(r+k)}.
\tag{3}
\]

It is positive only for `k<delta r`. If `L_I(r,r+k)>=2`, then necessarily `r\ll H`; since `k>=1`, necessarily `r>P/H`. Thus all genuine off-diagonal collisions lie in

\[
\frac PH<r\ll H.
\tag{4}
\]

From `L(L-1)\ll \ell^2` when `L>=2`, (3) gives

\[
E(I)-(2H^2-H)
\ll
\delta H^2\sum_{P/H<r\ll H}\frac1r
\ll
\frac{H^3}{P}\bigl(1+\log(H^2/P)\bigr).
\tag{5}
\]

Conversely, in the polylogarithmic regime

\[
H=\frac{P}{(\log P)^A},\qquad A\ge0\text{ fixed},
\tag{6}
\]

take dyadic `r`-blocks satisfying

\[
C(P/H)\log P\le r\le H/C
\]

and restrict `1<=k<delta r/4`. Then `ell(r,k)\gg H/r`; elementary Möbius inversion gives `\gg delta R^2` coprime pairs `(r,k)` in each block `[R,2R]`, and every such block contributes `\gg delta H^2`. There are `\asymp log P` blocks. Hence

\[
\boxed{
E(I)=2H^2-H+\Theta_A\!\left(\frac{H^3}{P}\log P\right)
}
\tag{7}
\]

for fixed polylogarithmic shortening.

Equivalently, at the scale relevant here,

\[
E(I)\asymp H^2\left(1+\delta\log P\right).
\tag{8}
\]

Therefore:

- if `delta log P <<1`, the pair is almost injective up to permutation;
- if `delta log P ~1`, the off-diagonal is comparable with the diagonal;
- if `delta log P >>1`, multiplicative collisions carry a growing logarithmic factor.

This identifies the optimal useful cell length:

\[
\boxed{H=P/\log P.}
\tag{9}
\]

Shorter cells do not improve the order below `H^2`, while they increase the cell count and smooth-derivative losses.

---

## 2. Global `tau_2` pair energy restores the logarithm

For the full dyadic interval `[P,2P)`, set

\[
R(u)=\sum_{ab=u}W_1(a/P)W_2(b/P)
\]

with fixed nonnegative smooth weights having a nontrivial plateau. The same coprime-ratio parametrization yields

\[
\boxed{\|R\|_2^2\asymp P^2\log P.}
\tag{10}
\]

If the first variable carries the F4 distinguished logarithm,

\[
R_{\log}(u)=\sum_{ab=u}(\log a)W_1(a/P)W_2(b/P),
\]

then `log a\asymp log P` throughout the cell and

\[
\boxed{\|R_{\log}\|_2^2\asymp P^2\log^3P.}
\tag{11}
\]

Now partition each factor into `J=P/H` nonnegative smooth cells.  Instead of assuming a uniform estimate for every pair of shifted cells, sum the cell-square diagonals first.  The quantity

\[
\sum_{i,j}\|R_{ij}\|_2^2
\]

counts only solutions `ab=cd` with `a,c` in the same first-factor cell and `b,d` in the same second-factor cell, hence

\[
|a-c|<H,\qquad |b-d|<H.
\]

Writing `a=gr,c=g(r+k),b=(r+k)t,d=rt`, these inequalities imply `gk,tk<H`.  Since all four variables are `\asymp P`, one has `g,t\asymp P/r`, so necessarily `k\ll (H/P)r`. Summing the resulting coprime-ratio bound gives

\[
\boxed{
\sum_{i,j}\|R_{ij}\|_2^2
\ll P^2\left(1+\frac HP\log P\right).
}
\tag{12}
\]

At the optimizer `H=P/logP`, this is `O(P^2)`.  With the F4 logarithm the same argument gives

\[
\boxed{
\sum_{i,j}\|R_{ij,\log}\|_2^2\ll P^2\log^2P.
}
\tag{13}
\]

This direct summed estimate is stronger for the present purpose and avoids any unproved extrapolation from a cell to another cell at a different multiplicative location.

But

\[
R=\sum_{i,j}R_{ij},
\]

and (10)--(11) say

\[
\left\|\sum_{i,j}R_{ij}\right\|_2^2\asymp P^2\log P,
\qquad
\left\|\sum_{i,j}R_{ij,\log}\right\|_2^2\asymp P^2\log^3P.
\tag{14}
\]

Since all these coefficients are nonnegative, the difference between (14) and (13) is a sum of nonnegative cross-cell inner products. Hence

\[
\boxed{\text{cross-cell correlations restore exactly one }\log P.}
\tag{15}
\]

There is no orthogonality to exploit at the level of the exact product coefficient.

The finite script `cell_recombination_probe.py` gives a direct diagnostic. At `P=1440,J=16`, the recombined energy is `3.3632 P^2`, the sum of within-pair-cell energies is only `1.1037 P^2`, and roughly 67% of the total is cross-cell correlation.

---

## 3. Primitive characters do not remove the cross-cell logarithm

The strongest possible objection to (15) is that exact product equality might disappear after the principal character or imprimitive conductors are removed. It does not.

Let `p,r\asymp P` be distinct primes and `q=pr`. In the original character sum, terms with a factor divisible by `p` or `r` vanish. Restricting the pair coefficient to units therefore loses only `O(1)` factor values from each length-`P` interval and does not change any of the asymptotic energy orders below. For a nonnegative coefficient `a_u` supported on `(u,q)=1`, put

\[
E_m(a)=\sum_{c\bmod m}\left|\sum_{u\equiv c\,(m)}a_u\right|^2.
\]

Because a primitive character modulo `pr` is the product of a nonprincipal character modulo `p` and a nonprincipal character modulo `r`, prime-modulus orthogonality gives the exact kernel identity

\[
\boxed{
\sum_{\chi\bmod q}^{*}
\left|\sum_u a_u\chi(u)\right|^2
=
\|a\|_1^2-(p-1)E_p(a)-(r-1)E_r(a)
+(p-1)(r-1)E_q(a).
}
\tag{16}
\]

For the full dyadic pair coefficient, `E_q(a)>=||a||_2^2`. Also a product residue modulo `p` or `r` has only `O(P)` representing pairs because both factor intervals have length `asymp P`. Hence

\[
E_p(a)+E_r(a)\ll P^3
\tag{17}
\]

unweighted, and

\[
E_p(a)+E_r(a)\ll P^3\log^2P
\tag{18}
\]

with one F4 logarithmic slot.

Combining (10)--(11) and (16)--(18),

\[
\boxed{
\frac1{\varphi(q)}\sum_{\chi\bmod q}^{*}|R(\chi)|^2
\gg P^2\log P,
}
\tag{19}
\]

and

\[
\boxed{
\frac1{\varphi(q)}\sum_{\chi\bmod q}^{*}|R_{\log}(\chi)|^2
\gg P^2\log^3P.
}
\tag{20}
\]

The lower-conductor corrections are smaller by a full logarithm.

For an optimal local pair-cell, its product-support width is `O(PH)<q`, so congruence modulo `q` within that cell is equality. Summing over all local pair-cells and using the direct bound (12)--(13), the corresponding normalized primitive moments total at most

\[
O(P^2)\quad\text{or}\quad O(P^2\log^2P).
\tag{21}
\]

Comparing (19)--(21) proves:

> **Primitive square-function obstruction.** Any inequality that attempts to bound the primitive-character moment of the recombined F4 pair by an `O(1)` multiple of the sum of the fine-cell primitive moments is false. The necessary constant is at least `\gg log P`.

This is the precise no-free-lunch certificate requested by G73.

`primitive_variance_probe.py` checks (16) exactly at `P=800`, `q=809*811`. The recombined normalized primitive moment is 2.1496 times the sum of local primitive moments (2.1455 with the F4 logarithm) already at this modest size. `character_variance_probe.py` independently shows that principal subtraction leaves about 80% of the coprime equality energy.

---

## 4. Semiprime-family log ledger

There are

\[
\asymp \frac{P^2}{\log^2P}
\tag{22}
\]

balanced semiprime moduli `q=pr\asymp P^2` with `p,r\asymp P`.

For the raw 2+2 character-Cauchy architecture, (19)--(20) imply the following natural positive quadratic scales over the semiprime family:

| pair | per-modulus normalized primitive moment | family moment |
|---|---:|---:|
| unweighted `tau_2` pair | `P^2 log P` | `P^4/log P` |
| F4 log-weighted pair | `P^2 log^3 P` | `P^4 log P` |

Therefore separate Cauchy on the two paired halves has raw scale

\[
\sqrt{(P^4/\log P)(P^4\log P)}=P^4=x.
\tag{23}
\]

If the distinguished HB logarithm is divided out purely for comparison, the corresponding scale is `x/log P`. A fictional perfect cell square function would replace the global pair energy `P^2logP` by the local square total `P^2` on each half, improving (23) by exactly one factor `1/log P`.

Equation (15), strengthened to primitive characters by (16)--(21), shows that this fictional gain is unavailable.

The physical Route006 high-divisor layer has the additional coefficient

\[
-\mu(d)\log d,
\qquad d=pr\asymp P^2,
\tag{24}
\]

so `log d=Theta(log P)`. The stable F4 coefficient itself also contains its distinguished `log b_1`. These are costs, not savings. If a parent notation `omega_{p,r}` already contains (24), it must not be multiplied in twice; if it does not, it must be restored afterwards. In either normalization the conclusion is the same:

\[
\boxed{\text{fine partition contributes no net new }1/\log P\text{ to the exact parent budget.}}
\tag{25}
\]

Hence it cannot by itself establish the Route006/F4 safe target `o(x/log^2x)`.

---

## 5. Why taking even finer cells cannot help

There are `J=P/H` cells per quarter-scale variable, hence `J^4` four-variable cells and `J^2` cells in each paired coefficient.

- Four-cell triangle inequality costs `J^4`.
- Even a perfect `ell^2` combination costs `J^2`; since `J^2H^2=P^2`, this has no favorable dependence on `H` once local energy reaches its diagonal floor.
- Smooth localization on relative width `H/P=1/J` has fixed-order derivative losses `J^r`.

At `H=P/logP`, these derivative losses are fixed powers of `logP`; for shorter cells they only worsen. Therefore (9) is genuinely optimal for this strategy. No choice `H=P/log^A P` with `A>1` produces an extra saving after all cell counts are restored.

---

## 6. Mellin/Fourier integration does not create orthogonality at the required mode

A Fourier transform of the discrete cell labels or a Mellin transform of multiplicative cell locations is unitary: it redistributes the same square mass among artificial frequencies. The exact F4 coefficient is the zero-frequency sum of all cells.

If two different cells produce the same product `u`, their character factors are both `chi(u)`. The character therefore cannot see which cell representation produced `u`. The positive same-product cross terms in (15) accumulate precisely in the zero mode.

Consequently a frequency-average estimate cannot be specialized to the required zero mode without a new theorem. Such a theorem would have to prove cancellation **between the cross-cell coefficients themselves**, not merely use transform orthogonality.

The same point closes the natural Iwaniec-crop attempt. Iwaniec 2022 Theorem 4 gains `1/log Q` at `N=Q^2` only for

\[
a_n\left(1-\frac{\log n}{\log N}\right).
\]

This is a vanishing factor in the total product variable. Differentiating cell locations or integrating Mellin frequencies does not equal that crop. Recombining an uncropped localized `tau_2` pair returns the inverse-crop logarithmic loss identified in Route043.

---

## 7. Pre-Cauchy summation: where a genuine new theorem would have to enter

Before pairing, the primitive reduced-residue F4 character expression is schematically

\[
\frac1{\phi(q)}
\sum_{\chi\ne\chi_0}\overline{\chi(a)}
X_1(\chi)X_2(\chi)X_3(\chi)X_4(\chi),
\tag{26}
\]

with one `X_i` carrying the logarithm.

There are only three possibilities within the proposed architecture:

1. **Sum cells first.** This reconstructs the original `X_i`; 2+2 Cauchy then sees (10)--(11).
2. **Take absolute values first.** This pays the `J^4` partition count.
3. **Use Hölder/fourth moments first.** Opening the fourth moment reproduces the multiplicative relation `n_1n_2=n_3n_4`, i.e. the same energy diagonal.

Therefore changing the order of the standard positive inequalities does not beat the barrier.

The minimum genuinely new analytic ingredient for this fine-cell program is a **zero-mode, sign-sensitive pre-Cauchy dispersion estimate** that saves at least a factor `1/logP` relative to the separate positive quadratic norms after the cells have been recombined. For the full Route006 application it must then be strong enough, after reinstating the actual `omega_{p,r}`, distinguished logarithm, moving endpoint and reflected arithmetic coupling, to meet the parent `o(x/log^2x)` budget.

This is materially stronger than a local multiplicative-energy lemma. It is essentially a new balanced `2+2` joint-form theorem.

---

## 8. Separation of theorem interfaces

Three objects must not be conflated:

1. a bare primitive-residue localized F4 AP discrepancy;
2. the balanced semiprime-modulus weighted root-endpoint discrepancy of G62;
3. the actual Route006 fixed-target reflected/high-divisor functional, with its `mu(N-n)` / complementary-variable structure and outer logarithmic weight.

G73 proves a no-go for deriving (2), still less (3), merely from the near-injectivity of fine factor cells plus standard square-function/Cauchy recombination. It does not assert that a future specialized theorem for (1) cannot exist, and it does not transport any F4-only one-sided sign to Route010/014; Route042 already shows that such a bridge needs additional exact control of the other effective-factor layers.

---

## 9. Reproducibility files

All generated files are confined to `outputs/G73`:

- `TRACE.md` — chronological source/argument trace;
- `RESULT.md` — this self-contained result;
- `SOURCE_HASHES.txt` — SHA-256 provenance for core inputs;
- `energy_probe.py`, `energy_probe.txt` — exact short-interval energy diagnostics;
- `cell_recombination_probe.py`, `cell_recombination_probe.txt` — within-cell vs cross-cell energy;
- `character_variance_probe.py`, `character_variance_probe.txt` — nonprincipal-character orthogonality check;
- `primitive_variance_probe.py`, `primitive_variance_probe.txt` — exact primitive-character kernel check;
- `rect_cell_probe.py`, `rect_cell_probe.txt` — stress test for differently located pair-cells (diagnostic only).

The computation is diagnostic only; the no-go rests on identities (1), (14)--(16) and the asymptotic estimates above.

---

## 10. Classification

| Claim | G73 verdict |
|---|---|
| polylog-short factor cells can make one local product coefficient almost injective | **yes** |
| correct transition | **`H/P * log P ~ 1`** |
| optimal useful scale | **`H~P/logP`** |
| local short-interval energy | **`2H^2-H + Theta((H^3/P)logP)` in the fixed-polylog regime** |
| global dyadic pair energy | **`Theta(P^2logP)`** |
| F4 log-weighted global pair energy | **`Theta(P^2log^3P)`** |
| cross-cell products are orthogonal after recombination | **refuted** |
| principal-character subtraction removes the collision log | **refuted** |
| primitive-character restriction removes it | **refuted by exact kernel (16)** |
| an `O(1)` fine-cell primitive square function holds | **refuted; needs constant `>>logP`** |
| smaller `H` creates a net gain after partition count | **refuted** |
| Mellin/Fourier cell integration gives the required zero-mode saving for free | **refuted** |
| cell localization naturally produces Iwaniec's endpoint crop | **refuted** |
| ordinary pre-Cauchy Hölder avoids the multiplicative diagonal | **refuted** |
| fine partition alone improves the Route006 root-endpoint log budget | **no** |
| possible escape | **new sign-sensitive joint/pre-Cauchy balanced `2+2` dispersion, or different cross-layer switching** |
| Goldbach conjecture | **open** |

## Bottom line

The attractive local observation is real: at `H~P/logP`, each quarter-factor product cell is almost injective. The fatal step is recombination. Different cells contain many representations of the **same integer product**, and characters assign exactly the same phase to those representations. Their positive cross terms reconstruct the global `tau_2` energy `P^2logP`, including in the primitive balanced-semiprime family.

So the proposed “localize until injective, apply a square function, then recombine” strategy cannot supply the missing root-endpoint logarithm. A successful proof would need cancellation in the actual joint zero mode before separate quadratic norms — a genuinely new analytic theorem, not finer bookkeeping.
