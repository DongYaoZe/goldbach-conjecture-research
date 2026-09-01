# G850 RESULT 鈥?a fully repaired Bado Proposition 4.5

Date: 2026-09-01
Target: one adversarial sufficiently large fixed even integer `N` throughout.
Verdict: **REPAIRED PROPOSITION 4.5 CLOSED FROM THE STATED PRIMARY INPUTS; INDEPENDENT RE-AUDIT STILL REQUIRED BEFORE GLOBAL PROMOTION.**
Goldbach status: **OPEN**.

## 1. What is proved here

This note replaces the compressed proof of Proposition 4.5 in Idriss Olivier Bado's August-2026 preprint *Restricted almost-prime representations in the binary Goldbach problem* by a source-legal proof which explicitly repairs every defect isolated in the frozen G798--G804/G808--G809 ledger.

The repaired proof keeps the paper-used exponent region

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\{1/9,1-2\rho\}<s<\frac{19}{96},
\tag{1.1}
\]

and the anatomy-dependent level

\[
\ell D_\ell\le x^{\vartheta(s)-\eta_0},
\qquad
\vartheta(s)=
\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\},
\tag{1.2}
\]

for every fixed positive reserve `eta_0`, uniformly on compact subsets of (1.1). Here `x` is the local prime-product scale, after Bado's preliminary deletion,

\[
\frac{N}{(\log N)^K}\le x\asymp rq\le N.
\tag{1.3}
\]

Thus for every fixed source parameter `epsilon>0`,

\[
N<x^{1+\epsilon}
\tag{1.4}
\]

once `N` is sufficiently large. The Goldbach target may therefore be inserted as the growing residue `a=N` in Lichtman's Proposition 5.2, whose statement is uniform over `0<|a|<x^{1+epsilon}`. No target averaging is introduced anywhere.

The proposition proved below is the distribution-transfer statement needed for the one-Buchstab lower-sieve layer. It is deliberately stated in a form that exposes the physical support and all reductions that the source theorem interfaces require.

---

## 2. Corrected Proposition 4.5

Let `N` be a sufficiently large fixed even integer, let `x` satisfy (1.3), and let

\[
r\asymp x^\rho,
\qquad
q\asymp x^{1-\rho},
\qquad
\ell\asymp x^s,
\tag{2.1}
\]

with `(rho,s)` in a fixed compact subset of (1.1). Let

\[
P_N(z):=\prod_{\substack{p<z\\p\nmid N}}p.
\tag{2.2}
\]

Partition the Buchstab-prime range into multiplicative packets

\[
Y<\ell\le Y(1+\eta_B),
\qquad
\eta_B=(\log N)^{-B},
\tag{2.3}
\]

and, on one such packet, freeze the modified Iwaniec lower-sieve weight at the left endpoint `Y`. Thus its modulus `d` is supported on

\[
d\mid P_N(Y),
\qquad
P^+(d)<Y<\ell,
\qquad
(d,N)=1,
\tag{2.4}
\]

and the Buchstab prime itself is restricted by `ell not| N`. Let the remaining lower-sieve level obey

\[
D_Y\le x^{\vartheta(s)-s-\eta_0}.
\tag{2.5}
\]

For the arithmetic-progression discrepancy

\[
\Delta_m(r,q;N)
:=
\mathbf 1_{rq\equiv N\pmod m}
-
\frac{\mathbf 1_{(rq,m)=1}}{\varphi(m)},
\tag{2.6}
\]

and for every fixed `A>0`, the weighted prime-prime discrepancy on the packet satisfies

\[
\sum_{\substack{Y<\ell\le Y(1+\eta_B)\\ \ell\ {
m prime},\ \ell\nmid N}}
\
\sum_{\substack{d\le D_Y\\ d\mid P_N(Y)}}
\lambda^-_{Y,d}
\sum_{r,q}
\Lambda(r)\Lambda(q)\,
\Delta_{\ell d}(r,q;N)
\ll_A \frac{x}{(\log x)^A},
\tag{2.7}
\]

uniformly after imposing the finitely many physical parent-product, dyadic, rough-support and interval conditions inherited from the two prime variables. The implied constant is independent of the particular fixed target `N` selected inside the source theorem's displayed residue supremum.

The same conclusion holds after removing the von Mangoldt weights and restricting `r,q` to genuine primes; proper prime powers contribute `O_A(x(log x)^{-A})` after the arithmetic discrepancy structure is used.

Finally the original moving Buchstab cutoff may be restored at an additional error `O_A(x(log x)^{-A})`, with the exact upper-bound sign

\[
-S(\mathcal A_\ell,\ell)
=
-S(\mathcal A_\ell,Y)+E_{\ell,Y},
\qquad E_{\ell,Y}\ge0.
\tag{2.8}
\]

Consequently the paper-used level (1.2) is preserved; no shrinkage of the advertised `(rho,s)` region is required.

---

## 3. Primary theorem interfaces used positively

Only the following external inputs are used positively.

### 3.1 Lichtman Proposition 5.2

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1.

For `UV~x`, with both convolution coefficients 1-bounded, the short coefficient Siegel--Walfisz and supported on `z0`-rough integers, the proposition gives arbitrary logarithmic saving for three modulus factors `Q1,Q2,Q3` provided

\[
Q_1<Ux^{-\epsilon_L},
\tag{3.1}
\]

\[
U^2Q_2Q_3^2<x^{1-8\epsilon_L},
\tag{3.2}
\]

\[
|a|^\theta UQ_1Q_2^5Q_3^2<x^{2-15\epsilon_L},
\tag{3.3}
\]

\[
(UQ_3/Q_2)^{2\theta}UQ_1Q_2^5Q_3^2<x^{2-15\epsilon_L}.
\tag{3.4}
\]

The theorem itself takes `sup_{0<|a|<x^(1+epsilon_L)}`. We use `a=N` and `theta=7/32`.

### 3.2 Lichtman Proposition 3.2

For two rough variables `n1,n2`, a divisor-bounded coefficient on a grouped variable `m`,

\[
N_1,N_2\ge x^{3\epsilon_L},
\qquad
N_1N_2M\asymp x,
\tag{3.5}
\]

and

\[
Q\le (x/M)^{2/3-3\epsilon_L},
\tag{3.6}
\]

Lichtman gives arbitrary logarithmic saving uniformly over every nonzero residue `a`. The statement also explicitly permits one factor `log n1`.

### 3.3 Lichtman Lemmas 4.1, 4.2 and 4.3

- Lemma 4.1 is the Shiu-type divisor-function bound used to discard large divisor-bounded coefficients in progressions.
- Lemma 4.2 separates finitely many coupled monomial inequalities into independent short intervals, uniformly in the residue.
- Lemma 4.3 says that divisor-value truncation preserves the Siegel--Walfisz property of an already rough Siegel--Walfisz short coefficient. It is **not** the tail-negligibility lemma.

The interval form needed below is also visible directly in the published primary source underlying Lichtman's double-divisor estimate: James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, Memoirs AMS 306 (2025), no. 1543, DOI `10.1090/memo/1543`. In Maynard's proof the separation lemma reduces the relevant estimate explicitly to arbitrary independent factor intervals before the divisor estimate is applied.

### 3.4 Modified Iwaniec weights

Lichtman's Section 6 uses modified Iwaniec upper/lower linear-sieve weights having the same sieve role as the standard weights and the required well-factorability. We use this factorability only after the Buchstab cutoff has been frozen, so the coefficient arrays are fixed on each packet.

No use is made of Lichtman's Proposition 6.6 as a black box. Its displayed implied constant depends on a fixed residue; it would not by itself justify substituting the growing Goldbach target `N`. The proof below reconstructs the two necessary branches from Propositions 5.2 and 3.2.

---

## 4. Margin hierarchy and the repaired lower Type-II endpoint

Fix first the compact distance `delta_0>0` from the walls in (1.1) and the requested final level reserve `eta_0>0`. Then choose two independent small parameters

\[
0<\epsilon_L\ll \eta_{HB}\ll \min\{\delta_0,\eta_0,1\}
\tag{4.1}
\]

subject to the explicit conditions

\[
4\epsilon_L\le\eta_{HB},
\tag{4.2}
\]

\[
(1-10\eta_{HB})\left(\frac23-3\epsilon_L\right)>rac{153}{256},
\tag{4.3}
\]

and

\[
18\epsilon_L<\frac1{32}.
\tag{4.4}
\]

These conditions are simultaneously feasible because

\[
\frac23-\frac{153}{256}=rac{53}{768}>0.
\tag{4.5}
\]

Use `eta_HB`, not `epsilon_L`, for the Heath--Brown factor classification:

- small: exponent `<eta_HB`;
- medium: exponent in `[eta_HB,1/3-eta_HB]`;
- large: exponent `>1/3-eta_HB`.

Give priority to the Type-II branch whenever a medium factor exists. This removes the false need for the two alternatives to be disjoint.

Suppose a medium factor has length

\[
U=x^\nu,
\qquad
\eta_{HB}\le\nu\le\frac13-\eta_{HB}.
\tag{4.6}
\]

Set

\[
\vartheta_*:=\vartheta(s)-20\epsilon_L
\tag{4.7}
\]

and factor the remaining lower-sieve level according to

\[
Q_1=x^{\nu-2\epsilon_L},
\qquad
Q_2\asymp \ell\asymp x^s,
\qquad
Q_3=x^{\vartheta_*-s-\nu+2\epsilon_L}.
\tag{4.8}
\]

The old defect was `Q1<1` when the same epsilon was used both as the medium threshold and the Lichtman margin. Here instead

\[
\nu-2\epsilon_L
\ge \eta_{HB}-2\epsilon_L
\ge 2\epsilon_L,
\tag{4.9}
\]

so `Q1>=x^(2 epsilon_L)>1`, while

\[
Q_1=x^{\nu-2\epsilon_L}<Ux^{-\epsilon_L}.
\tag{4.10}
\]

Thus the lower Type-II endpoint is genuinely repaired rather than renamed.

For `Q3`, the worst zero-margin point in the paper-used region is the top anatomy endpoint and the largest medium exponent:

\[
\vartheta(19/96)-19/96-1/3
=
\frac{19}{32}-\frac{19}{96}-\frac13
=
\frac1{16}.
\tag{4.11}
\]

Hence (4.4) gives

\[
\log_x Q_3
\ge \frac1{16}-18\epsilon_L
>\frac1{32},
\tag{4.12}
\]

so the third modulus factor is also nondegenerate.

---

## 5. Exact Type-II substitution into Lichtman Proposition 5.2

Let `theta=7/32`. Substituting (4.8) into (3.2)--(3.4) gives the following exponents.

For (3.2),

\[
2\nu+s+2(\vartheta_*-s-\nu+2\epsilon_L)
=2\vartheta_*-s+4\epsilon_L.
\tag{5.1}
\]

Since `vartheta(s)<=(1+s)/2`, this is at most

\[
1-(40-4)\epsilon_L
=1-36\epsilon_L
<1-8\epsilon_L.
\tag{5.2}
\]

For (3.3), using `N=x^(1+o(1))` in the residue factor,

\[
\theta+2\vartheta_*+3s+2\epsilon_L+o(1).
\tag{5.3}
\]

The principal inequality

\[
\theta+2\vartheta(s)+3s\le2
\tag{5.4}
\]

is exactly the facet

\[
\vartheta(s)\le \frac{57}{64}-\frac{3s}{2}.
\]

The reserve in (4.7) leaves `38 epsilon_L+o(1)`, comfortably more than the source's `15 epsilon_L` once `N` is large.

For (3.4), the spectral-ratio exponent is

\[
\nu+(\vartheta_*-s-\nu+2\epsilon_L)-s
=
\vartheta_*-2s+2\epsilon_L.
\tag{5.5}
\]

The principal exponent is therefore

\[
2\theta(\vartheta-2s)+2\vartheta+3s,
\tag{5.6}
\]

and the requirement that (5.6) be at most `2` is equivalent to

\[
(1+\theta)\vartheta
\le
1-\left(\frac32-2\theta\right)s,
\tag{5.7}
\]

namely

\[
\vartheta(s)\le\frac{32-34s}{39}.
\tag{5.8}
\]

The negative reserve from replacing `vartheta` by `vartheta_*` is

\[
40(1+\theta)\epsilon_L,
\]

while the positive bookkeeping term introduced in (5.5) is only `(4 theta+2)epsilon_L`; at `theta=7/32` the net margin is much larger than `15 epsilon_L`.

Thus all four hypotheses of Proposition 5.2 are satisfied with strict room. The three nontrivial principal facets are exactly the three branches of (1.2). No new exponent inequality appears in the repaired proof.

---

## 6. Coupled parent ranges are separated before regrouping

A double `k=3` Heath--Brown expansion produces at most twelve factor variables. The conditions that one subset multiply back into the original `r` interval, another subset into the original `q` interval, together with the local `rq` interval and any ordering/end-point restrictions, are finitely many monomial inequalities.

Apply Lichtman Lemma 4.2 **before** choosing the Type-II or two-large grouping. For any desired final saving `A`, it reduces the discrepancy, up to `O_A(x(log x)^(-A))`, to a polylogarithmic multiple of sums in which every factor variable lies in an independent short interval. The lemma is explicitly uniform in the progression residue. Maynard's published proof of the underlying double-divisor estimate likewise performs this reduction to arbitrary factor intervals before invoking the divisor estimate.

Two consequences are important.

1. Regrouping factors into `U,V` or `M,N1,N2` no longer hides a coupled parent-prime condition inside a coefficient depending on another source variable.
2. The endpoint-restricted sums needed for partial summation of Heath--Brown logarithms are legal members of the same separated family. The polylogarithmic number of intervals is absorbed by increasing the arbitrary source saving exponent.

This repairs the G799 coupled-range interface without changing (1.1) or (1.2).

---

## 7. Two Heath--Brown logarithms: complete removal lemma

Each `k=3` Heath--Brown expansion of one von Mangoldt weight contains one distinguished logarithm. Expanding both `Lambda(r)` and `Lambda(q)` therefore gives **two** logarithmic factors in a generic box. The repaired proof handles all placements as follows.

### Lemma 7.1 鈥?two-log reduction

After the separation in Section 6, every double-Heath--Brown box can be reduced at a cost `(log x)^O(1)` to a source-legal box having:

- in the Type-II branch, no logarithm on the isolated short coefficient and only a polylogarithmic enlargement of the grouped long coefficient;
- in the two-large branch, at most one logarithm on a large variable, exactly as permitted by Lichtman Proposition 3.2, while every logarithm lying in the small grouped coefficient is absorbed by a global polylogarithmic normalization.

#### Proof in the Type-II branch

The isolated medium variable is a single Heath--Brown factor.

- If it is not the distinguished `n_1` carrying its parent expansion's logarithm, then the short coefficient is already `1` or `mu` (with inherited rough support). Both distinguished logarithms, if present, lie in the grouped long coefficient. Since each is at most `log x`, this changes a divisor-bounded envelope only by `(log x)^2`.
- If the isolated medium variable is a distinguished logarithmic factor, remove that logarithm by one-dimensional Abel summation on its already-separated interval. For a generic partial sum `S(t)`,
  \[
  \sum_{u\in I}(\log u)c_u
  =
  (\log t)S(t)\big|_{\partial I}
  -\int_I\frac{S(t)}{t}\,dt.
  \tag{7.1}
  \]
  The endpoint restrictions are among the independent interval restrictions supplied by Section 6. Hence an arbitrary-log source bound for all such `S(t)` loses only another fixed power of `log x`.

After this operation the isolated short coefficient is `1` or `mu`, rough and Siegel--Walfisz. The other Heath--Brown logarithm, if any, remains inside the long coefficient, where no Siegel--Walfisz hypothesis is required.

#### Proof in the two-large branch

In the no-medium branch the two large variables are `n`-type Heath--Brown factors; the M枚bius-bearing `m_i` factors are restricted to the parent cube-root scale and cannot be these large variables.

- If both large variables carry the two distinguished logarithms, retain one of them and remove the other by (7.1). Proposition 3.2 explicitly permits the retained `log n_1`.
- If at most one large variable carries a logarithm, retain it if desired.
- Any logarithm whose variable is inside the small grouped product `M` contributes only a global factor `<=log x` to its divisor-bounded coefficient. Divide by `log x` (or `(log x)^2` if both are grouped there), apply Proposition 3.2 to the normalized divisor-bounded coefficient, and request a correspondingly larger source saving exponent.

Thus every possible placement of the two original logarithms has been reduced to a literal source interface. No logarithmic sign is used after an absolute discrepancy norm; the operation is purely coefficient normalization/partial summation. `QED`.

---

## 8. Divisor-tail truncation in Type II

After grouping all non-isolated Heath--Brown variables, the long coefficient has a divisor-type bound

\[
|\beta_v|\le (\log x)^2\tau(v)^C,
\tag{8.1}
\]

where the two logarithms have already been treated as in Section 7. Proposition 5.2 requires a 1-bounded long coefficient.

Choose a large fixed `T=T(A,C)` and discard the set

\[
|\beta_v|>(\log x)^T.
\tag{8.2}
\]

In Type II,

\[
V\asymp x/U\ge x^{2/3+\eta_{HB}},
\tag{8.3}
\]

whereas the total modulus obeys

\[
\ell d\le x^{\vartheta(s)-\eta_0}\le x^{153/256-\eta_0}.
\tag{8.4}
\]

The fixed zero-order gap

\[
\frac23-rac{153}{256}=rac{53}{768}
\tag{8.5}
\]

ensures, after the hierarchy is chosen, that the `v` interval is longer than the modulus by `x^c` for some fixed `c>0`. Thus Lichtman Lemma 4.1 applies to the divisor-function majorant in each relevant progression. Summing the bounded/well-factorable modulus factors and the short variable costs only fixed logarithmic powers. Taking `T` sufficiently large makes the discarded tail `O_A(x(log x)^(-A))`.

On the retained set divide `beta_v` by `(log x)^T`; it is now 1-bounded, and the removed global factor is absorbed by asking Proposition 5.2 for `A+T+O(1)` instead of `A`.

If a divisor-value cutoff is also placed on the short rough Siegel--Walfisz coefficient, Lichtman Lemma 4.3 is used **only** to preserve that Siegel--Walfisz property. The tail estimate itself is Lemma 4.1, exactly as in Lichtman's own proof. This is the required correction to Bado's original Lemma-4.3 citation.

---

## 9. The no-medium branch and Proposition 3.2

Assume now that no factor exponent lies in `[eta_HB,1/3-eta_HB]`.

Each parent prime expansion has at most six factor variables. It cannot consist entirely of small variables, because its product is a fixed positive power of `x` while `6 eta_HB` was chosen much smaller than the compact parent exponent. It cannot contain two large variables: their product would exceed

\[
x^{2/3-2\eta_{HB}},
\]

which is larger than either parent prime scale throughout the compact range `rho<1/2`, `1-rho<29/50` once `eta_HB` is small.

Hence there is exactly one large factor from the `r` expansion and one from the `q` expansion. Call them `n1,n2`. All remaining at most ten factors are small, so

\[
M\le x^{10\eta_{HB}}.
\tag{9.1}
\]

Moreover both large variables are `n`-type factors and carry no arbitrary M枚bius coefficients. After the log reduction in Section 7, the source shape is exactly Lichtman Proposition 3.2: a divisor-bounded coefficient on `m`, two rough large variables, and at most one allowed `log n1`.

The source size condition `N1,N2>=x^(3 epsilon_L)` is automatic from `N_i>x^(1/3-eta_HB)`. For the modulus condition, (4.3) gives

\[
(x/M)^{2/3-3\epsilon_L}
\ge
x^{(1-10\eta_{HB})(2/3-3\epsilon_L)}
>
 x^{153/256}.
\tag{9.2}
\]

On the other hand

\[
\ell d\le x^{\vartheta(s)-\eta_0}\le x^{153/256-\eta_0}.
\tag{9.3}
\]

so Proposition 3.2 applies with fixed power room.

Its outer modulus sum is unweighted. This does not create a multiplicity loss: every prime factor of `d` is `<Y<ell`, hence `ell` is the unique largest prime factor of `ell d`, and the map

\[
(\ell,d)\mapsto \ell d
\tag{9.4}
\]

is injective on the physical support. Since the modified sieve coefficient is 1-bounded after its well-factorable decomposition, the weighted sum is dominated by the source's absolute-discrepancy modulus sum.

This closes the complementary branch. There is no third terminal cell.

---

## 10. Physical coprimality is inherited, not manufactured

The source propositions require modulus factors coprime to the residue. The correct reason is the physical Goldbach sieve support, not the statement that a non-coprime congruence has no solutions.

From (2.2)--(2.4),

\[
(d,N)=1,
\qquad
(\ell,N)=1,
\qquad
(\ell d,N)=1
\tag{10.1}
\]

before any discrepancy is formed. Well-factorable convolution preserves this support factor by factor. Therefore every `Q_i` in Proposition 5.2 and every modulus in Proposition 3.2 is automatically coprime to the fixed residue `N`.

No expected `1/phi(m)` term is deleted after the fact. This is a zero-cost support repair.

---

## 11. Moving-cutoff freezing with the correct sign

Let `Y<ell<=Y(1+eta_B)`. Buchstab gives the exact nonnegative difference

\[
S(\mathcal A_\ell,Y)-S(\mathcal A_\ell,\ell)
=
\sum_{Y\le p<\ell}S(\mathcal A_{\ell p},p)
=:E_{\ell,Y}\ge0.
\tag{11.1}
\]

The original proof invoked an upper sieve for the doubly conditioned sequence. It is unnecessary.

By positivity, discard the residual sifting condition. In a fixed prime-pair box, the condition defining `A_{ell p}` forces the product into one residue class modulo `ell p`, so elementary counting gives

\[
\#\mathcal A_{\ell p}
\ll \frac{x}{\ell p}+1.
\tag{11.2}
\]

Summing over one packet costs

\[
\ll \eta_B^2x+\eta_B^2Y^2,
\tag{11.3}
\]

and `O(eta_B^{-1})` packets cover a fixed dyadic `ell` range. Hence

\[
E_{\rm freeze}
\ll \eta_Bx+\eta_BY^2.
\tag{11.4}
\]

The two von Mangoldt weights introduce at most `(log x)^2`, which is harmless after choosing `B` after the desired final `A`. Since

\[
Y\le x^{19/96+o(1)},
\qquad
Y^2\le x^{19/48+o(1)}=o(x(\log x)^{-A})
\tag{11.5}
\]

for every fixed `A`, the total weighted freezing error is `O_A(x(log x)^(-A))`.

The sign must be retained. Because the Buchstab layer is globally subtracted,

\[
-S(\mathcal A_\ell,\ell)
=
-S(\mathcal A_\ell,Y)+E_{\ell,Y}.
\tag{11.6}
\]

Thus freezing contributes a **positive error** to the upper-bound chronology. We bound it and keep it; we never silently drop it.

After freezing, the lower-sieve coefficient is fixed on the packet, so the well-factorable arrays used in Sections 5 and 9 are independent of the running prime `ell` except for the permitted `Q2` prime-indicator coefficient.

---

## 12. Proper-prime-power removal for the actual discrepancy

The distribution estimate was formulated with `Lambda(r)Lambda(q)`. Two-dimensional partial summation inserts `1/log r` and `1/log q`; on genuine primes the weight becomes exactly `1`. It remains to remove proper prime powers.

The generic statement for an arbitrary bounded kernel is false because it can lose the outer modulus sum. Here the kernel is (2.6), and that arithmetic structure supplies the missing control.

For fixed `u,v` with `uv!=N`, the congruence part contributes only when

\[
\ell d\mid uv-N.
\tag{12.1}
\]

Since `ell` is the unique largest prime factor on the support, the number/absolute weight of contributing pairs `(ell,d)` is at most a divisor-function factor `x^{o(1)}`. The expected part is bounded by

\[
\sum_{\ell}\frac1{\varphi(\ell)}
\sum_{d\le D_Y}\frac{|\lambda^-_{Y,d}|}{\varphi(d)}
\le (\log x)^{O(1)}.
\tag{12.2}
\]

The number of proper prime powers in a dyadic interval of scale `R` is `O(R^(1/2)log R)`. Hence all terms with at least one proper prime power are

\[
\ll
(R^{1/2}Q+RQ^{1/2})x^{o(1)}.
\tag{12.3}
\]

In the region (1.1), both prime scales are fixed positive powers of `x`, so (12.3) is power-saving relative to `RQ` and therefore smaller than `RQ(log x)^(-A)` for every fixed `A`.

The equality `uv=N` is excluded at the sequence-definition level: it would correspond to the nonexistent physical prime complement `N-uv=0` and is not hidden inside the divisor argument.

Thus the `Lambda Lambda` transfer converts to the required unweighted prime-prime transfer with no main-term or exponent change.

---

## 13. Sign, M枚bius and one-count firewall

The repaired proof preserves the chronology required by the project protocol.

1. The physical Buchstab identity is formed before positivity; its exposed layers are nonnegative counts.
2. The modified lower-sieve weight remains signed algebraically. It is not replaced by its absolute value in the main term.
3. The two exact Heath--Brown identities carry their standard combinatorial coefficients and M枚bius signs into each discrepancy box.
4. Only when a box has become an **error discrepancy** do Propositions 5.2/3.2 or an absolute-value estimate erase those internal signs.
5. No erased Heath--Brown/M枚bius sign is later reused to obtain a favorable main contribution.
6. No spectral root number or `kappa` sign crosses the Lichtman theorem boundary into Bado's physical main term. Such signs, if present in the proof machinery of the imported distribution theorem, are already internal to its absolute discrepancy conclusion.
7. The map `(ell,d)->ell d` is one-to-one on the frozen physical support, so there is no hidden modulus multiplicity.

This proposition therefore does not create a second copy of a physical representation and does not resurrect a sign after positivity.

---

## 14. Restoration of all boxes and the advertised range

The double `k=3` Heath--Brown expansion has only a fixed number of terms and at most twelve factor variables. Dyadic decomposition, Lemma 4.2 interval separation, packet freezing, tail truncation and at most one Abel summation per box cost only `(log x)^C` for a fixed `C`.

Both source distribution propositions give an arbitrary logarithmic saving exponent. Therefore request `A+C+100` at the source level and restore all boxes. The final discrepancy is then

\[
O_A\left(\frac{x}{(\log x)^A}\right).
\tag{14.1}
\]

The hierarchy was chosen after fixing a compact subset and the final reserve `eta_0`, so the total deliberate power loss `20 epsilon_L+O(eta_HB)` can be made smaller than `eta_0`. Consequently the total modulus reaches

\[
\ell D_\ell\le x^{\vartheta(s)-\eta_0}
\tag{14.2}
\]

throughout every compact subset of the open region (1.1). This is the standard meaning of the advertised open exponent range; it is not a retreat to a smaller numerical theorem.

For the paper's rational parameter

\[
a=\frac{221}{125},
\qquad
\tau(a)=\frac{96}{221},
\]

one has the fixed margin

\[
\frac{96}{221}-\frac{21}{50}
=
\frac{159}{11050}>0.
\tag{14.3}
\]

Thus the repaired Proposition 4.5 does not force any deterioration of the advertised `1.768` exponent route.

---

## 15. What this result does and does not promote

### Established here from stated inputs

- the lower-Type-II endpoint is repaired by a genuine two-parameter margin hierarchy;
- the Type-II exponent substitution satisfies all four hypotheses of Lichtman Proposition 5.2 with explicit reserve;
- the no-medium complement is exhausted by the two-large branch and satisfies Proposition 3.2 with the fixed `53/768` reserve;
- both Heath--Brown logarithms are handled for every placement;
- divisor-bounded long coefficients are legally truncated using Lemma 4.1, not misattributed to Lemma 4.3;
- coupled parent-prime conditions are separated by the primary interval-separation lemma before regrouping;
- modulus coprimality with the adversarial target comes from physical sieve support from the outset;
- moving-cutoff freezing is proved by elementary congruence counting, with its positive upper-bound error retained;
- proper-prime-power removal is repaired for the actual AP discrepancy rather than a false arbitrary-kernel abstraction;
- the advertised paper-used exponent region and `vartheta(s)` are preserved.

### Not established here

G850 is a repair/construction of Proposition 4.5. It is not an independent re-proof of every external Lichtman/Maynard theorem, not a new audit of Runbo Li's lower bound, not a new numerical audit of Bado's final integral, and not an independent hostile verification of this newly assembled repaired proof. The latter should be assigned to a fresh child before any global theorem is promoted.

The frozen G803/G804 ledger already shows that the numerical coefficient comparison is compatible **conditional on** a valid repaired transfer, but G850 does not by itself convert that larger chain into a verified theorem.

Accordingly:

\[
\boxed{\text{Repaired Proposition 4.5: closed from the stated literature inputs.}}
\]

but

\[
\boxed{\text{Bado's global }(1+1.768)\text{ claim remains candidate pending independent re-audit.}}
\]

and

\[
\boxed{\text{Binary Goldbach remains OPEN.}}
\]
