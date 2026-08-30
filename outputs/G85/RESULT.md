# G85 RESULT — pre-dyadic reciprocal pairing really relaxes the odd-parity target, but does not close the parity barrier

Date: 2026-08-29  
Durable child: `goldbach-g85-260829`  
Logical session: `s_39d356764eacf77e96776506`

**Status: proved structural lemmas + a strictly better proof architecture; no unconditional closure of the full odd or even survivor. Goldbach remains open.**

No Lean/lake command was run. No push was performed. This child wrote only under `outputs/G85/`.

## Executive verdict

The requested change of order is mathematically meaningful. If the complementary-factor involution

\[
(k,d)\longleftrightarrow(d,k)
\]

is performed on the physical mutual-high sector **before** the ordinary one-dimensional dyadic pigeonhole, then the odd-total-parity derivative loss is reduced from `Theta(log N)` to

\[
|\log(k/d)|\le 2L\log\log N+O_L(1)
\]

throughout the entire reciprocal root band. More importantly, the comparison scale is then the **global** Route006/010 counterexample deficit

\[
\asymp \frac N{\log N},
\]

not the already-pigeonholed single-block scale `N/log^2 N`. Therefore an estimate of schematic size

\[
\frac{N(\log\log N)^C}{\log^2 N}
\]

for the signed odd reciprocal packet would be more than enough globally. This is a genuine one-log relaxation of the theorem target. It explains why G84's fixed-width examples of size `cN/log^2N` do **not** refute the pre-dyadic G85 architecture: such a scale is still `o(N/log N)`.

However, the coefficient gain is not itself an aggregate theorem. The full odd sector contains unrestricted divisor/factor-scale multiplicity, and the exact fixed-`m` formula below shows that reciprocal pairing merely transports the derivative into truncated low-divisor Möbius sums. No checked current theorem gives the required fixed-target signed cross-diagonal estimate after all factor scales are recombined. Route026's `N/log^2 N` true-family-size ledger is an **ideal scaling certificate**, not an available theorem; G72/G73/G74/G76/G77/G81 explain why ordinary post-Cauchy large-sieve implementations do not supply it.

The even-total-parity sector is sharper still: reciprocal pairing leaves the full coefficient `+-log(kd)`. Its negative mutual contribution begins at `Omega(kd)=4`, with an even-even `2+2` factor split. There is a useful positive coupling to the already-audited Route035/G57 sector: for every **canonical quarter-shell** `Omega=4` tuple with smallest pair `p1 p2>alpha`, the *entire* Route006 high-divisor contribution of that tuple (all divisor orientations, not only `d=p1p2`) is still absolutely `o(N/log^2N)`, by the same nonnegative tuple count and the fact that a four-prime integer has at most 16 divisors. But noncanonical cross-paired `Omega=4` tuples and `Omega>=6` even-even survivors remain.

Finally, the low-complement boundary cannot be wished away. Recombining mutual and boundary terms at fixed `m` gives a clean low-divisor identity, but completing that rewrite is circular: it makes the high-divisor sum equal to minus the already-controlled low-divisor sum plus the prime detector, thereby reconstructing the Goldbach convolution. G80's canonical `Omega=3` boundary example remains a real `N/log^2N` physical subpacket; relative to the global `N/log N` budget this is not by itself fatal, but no theorem currently controls the complete centered low-boundary packet at the required global scale.

The strongest legal architecture is therefore:

1. keep Route010/014's **global** negative margin;
2. remove the complete unfiltered root mean, never a parity/factor-restricted mean;
3. transpose-pair the root physical sector in symmetric `(log k,log d)` packets;
4. delete only sectors with proved global bounds (including canonical quarter-shell `Omega=4`);
5. only then pigeonhole the residual packet family.

This modified packet family still has

\[
\frac{\log N}{2\log2}+O_L((\log\log N)^2)
\]

members, so the universal Route010 leading one-bad-packet constant `2e^gamma log 2` is unchanged. Route014's **global support margin** also survives, though its published post-pigeonhole denominator `J_q` must not be copied verbatim after changing the packet family; one must re-pigeonhole the new packets.

---

## 1. Exact symmetric physical packet before localization

Set as in Route006

\[
\alpha=\frac{\sqrt N}{(\log N)^L},
\qquad
K=\frac{N-1}{\alpha}.
\]

After the standard squarefree/noncoprime bookkeeping, the physical high-divisor term is

\[
P=-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk).
\tag{1.1}
\]

The mutual-high region is

\[
R=\{(k,d):\alpha<k<K,\ \alpha<d<K,\ kd<N\}.
\tag{1.2}
\]

It is exactly invariant under transpose. For any symmetric packet weight

\[
W(k,d)=W(d,k),
\]

supported in `R`, the two existing ordered Route006 terms may be combined *before any Cauchy inequality*:

\[
\boxed{
P_W=-\frac12\sum_{(k,d)\in R}
W(k,d)\mu^2(kd)\Lambda(N-kd)
\bigl(\mu(d)\log d+\mu(k)\log k\bigr).
}
\tag{1.3}
\]

The exact hyperbola `kd<N` and both root endpoints are transpose invariant. There is no diagonal contribution on nonzero squarefree support, because `mu^2(k^2)=0` for `k>1`.

A convenient smooth coordinate system is

\[
v=\log(kd),\qquad u=\log(k/d).
\]

Transpose fixes `v` and sends `u` to `-u`. Thus hyperbolic annuli in `v` and even cutoffs in `u` preserve the cancellation exactly. Ordinary clipped dyadic root boxes paired with their transposes are the discrete special case.

---

## 2. Odd/even parity split — exact and global on the mutual root band

On nonzero support `m=kd` is squarefree and `(k,d)=1`.

### Odd total parity

If `Omega(m)` is odd, then `mu(k)=-mu(d)`, and one unordered reciprocal pair has coefficient

\[
\boxed{
C_{\rm odd}(k,d)=\mu(d)\log(k/d).
}
\tag{2.1}
\]

Since both factors lie in `(alpha,K)`,

\[
\boxed{
|C_{\rm odd}(k,d)|
\le \log(K/\alpha)
=2L\log\log N+O_L(1).
}
\tag{2.2}
\]

In a common dyadic root interval it is at most `log 2`. Thus the physical derivative coefficient really loses one full `log N` at the pair level.

### Even total parity

If `Omega(m)` is even, then `mu(k)=mu(d)`, and

\[
\boxed{
C_{\rm even}(k,d)=-\mu(d)\log(kd)=-\mu(d)\log m.
}
\tag{2.3}
\]

Because `alpha^2<m<N`,

\[
\log m=\log N+O_L(\log\log N).
\]

No derivative saving occurs.

This is the exact parity boundary; it is not an artefact of dyadic boxes.

---

## 3. The genuinely new budget point: pair first, compare with `N/log N`

Route006's audited sufficient target is the global signed estimate

\[
\mathcal E_\triangle(N;\alpha)=o(N/\log N).
\tag{3.1}
\]

Route010 shows conversely that a sufficiently large counterexample forces global negative mass of size

\[
\mathcal E_\triangle(N;\alpha)
\le -(e^\gamma-o(1))\frac N{\log N}.
\tag{3.2}
\]

Only **after** this does the usual one-dimensional dyadic pigeonhole divide by about `log N/(2 log 2)` and create the `N/log^2 N` block scale.

Therefore G74's ideal balanced-semiprime ledger must be reinterpreted in the pre-dyadic order. If a signed transpose packet theorem gave the unweighted family-size scale

\[
\ll \frac{N(\log\log N)^C}{\log^2N},
\tag{3.3}
\]

then the odd log-ratio coefficient and any fixed polylogarithmic number of root packets would still give

\[
\boxed{o(N/\log N).}
\tag{3.4}
\]

This is sufficient to remove that global odd sector **before** localization.

The distinction with G84 is important. G84 proved that a fixed-width, sign-separated canonical odd subpacket can have size `cN/log^2N` for infinitely many even targets. That refutes a uniform `o(N/log^2N)` deletion of that subpacket. It does **not** refute (3.4), since

\[
N/\log^2N=o(N/\log N).
\]

What remains missing is not the budget but the theorem: no cited black box proves (3.3) for the complete signed all-factor-scale odd reciprocal family.

---

## 4. Why the coefficient saving is not yet a global theorem

The dangerous operation is to replace (2.1) by its absolute value and then sum every divisor factorization independently. A squarefree `m` can have many reciprocal divisor pairs, and unrestricted factor-scale aggregation can spend logarithmic (or larger subpolynomial) multiplicity. G70 already warned that a local one-log gain need not survive global factor-scale recombination.

There is an exact way to see where the derivative went.

For squarefree composite `m>alpha^2`, define

\[
A_\alpha(m)=\sum_{\substack{a\mid m\\a\le\alpha}}\mu(a),
\qquad
B_\alpha(m)=\sum_{\substack{a\mid m\\a\le\alpha}}\mu(a)\log a.
\tag{4.1}
\]

Let

\[
H_\alpha(m)
=-\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d
\]

be the full high-divisor coefficient; let `O_alpha` be the part whose complementary divisor `k=m/d` is `<=alpha`, and `M_alpha` the mutual-high part. Since for composite squarefree `m`

\[
\sum_{d\mid m}\mu(d)\log d=0,
\]

one gets the exact identities

\[
\boxed{H_\alpha(m)=B_\alpha(m),}
\tag{4.2}
\]

\[
\boxed{
O_\alpha(m)=\mu(m)\bigl(B_\alpha(m)-\log m\,A_\alpha(m)\bigr),
}
\tag{4.3}
\]

and

\[
\boxed{
M_\alpha(m)
=(1-\mu(m))B_\alpha(m)+\mu(m)\log m\,A_\alpha(m).
}
\tag{4.4}
\]

The condition `m>alpha^2` is essential in (4.3): it ensures every `a<=alpha` has complementary divisor `m/a>alpha`. A first diagnostic run without this hypothesis failed and exposed exactly this missing condition; after correction, the identities passed 4424 exhaustive squarefree test cases in the task-local probe.

For odd `mu(m)=-1`,

\[
M_\alpha(m)=2B_\alpha(m)-\log m\,A_\alpha(m),
\tag{4.5}
\]

which is the sum of all log-ratio reciprocal pairs. For even `mu(m)=+1`,

\[
M_\alpha(m)=\log m\,A_\alpha(m).
\tag{4.6}
\]

Equations (4.5)--(4.6) do **not** give a new estimate. They show that transpose cancellation transports the derivative into a truncated divisor-lattice quantity. Proving the needed average cancellation of these quantities against `Lambda(N-m)` is still a fixed-target parity-sensitive problem.

---

## 5. Full low-divisor recombination is a circular escape

Equation (4.2) superficially looks attractive because every divisor in `B_alpha` is `<=alpha`, inside the Bombieri--Vinogradov range after the usual squarefree expansion. But this is exactly where one can accidentally reconstruct the original prime detector.

Route006's low-divisor piece is

\[
S_1(\alpha)
=\sum_{m<N}\Lambda(N-m)\mu^2(m)
\sum_{\substack{a\mid m\\a\le\alpha}}\mu(a)\log(1/a)
=-\sum_{m<N}\Lambda(N-m)\mu^2(m)B_\alpha(m).
\tag{5.1}
\]

For squarefree composite `m`, (4.2) says the high-divisor physical coefficient is `+B_alpha(m)`, so `S_1` and `S_2` cancel at fixed composite `m`. At prime `m`, their completed divisor sum is `Lambda(m)`. Consequently restoring all shells gives exactly

\[
S_1(\alpha)+S_2(\alpha)
=\sum_{n<N}\Lambda(n)\Lambda(N-n)
\]

up to the already-recorded prime-power bookkeeping.

This is directly visible in the Huang--Li primary TeX and is the same prime-detector circularity diagnosed abstractly in Route052. Thus

> “pair everything, rewrite the whole high tail with low divisors, then apply BV”

is **not** a proof. It estimates `S_1` while the missing term is precisely the Goldbach convolution needed to recover `S_2`.

---

## 6. Centering: the legal order is global mean first, physical pairing second

The centered Route006 kernel contains

\[
1_{k\mid m}-\frac1{\varphi(k)}.
\]

Only the physical divisor term has a complementary divisor and hence a pointwise transpose. There is no parity-restricted or factor-cell transpose for the mean term.

The needed aggregate mean estimate is nevertheless legal in the mutual root range. Huang--Li Lemma 1, checked directly in the local primary source, assumes

\[
\log N\ll\log R
\]

and gives the two `mu(d)/phi(d)` initial-sum estimates with error `exp(-c sqrt(log R))`. Every nonempty root block has

\[
H=N^{1/2}(\log N)^{O_L(1)},
\]

so the hypothesis holds. Summing the `O_L(loglog N)` root blocks leaves

\[
M_{\rm root}=O_A(N/\log^A N)
\]

for every fixed `A`.

Hence the valid order is:

1. subtract the **whole unfiltered root mean**;
2. transpose-pair the root physical sum;
3. only then split odd/even parity or factor geometry.

Assigning a separate centered mean to “odd”, “even”, “canonical `Omega=3`”, or one side of the diagonal is not justified.

---

## 7. A witness-preserving packet decomposition

The pre-dyadic approach need not abandon Route010's localization logic.

Keep ordinary one-dimensional dyadic `k` blocks for

\[
k\le\alpha.
\]

Their number is

\[
J_{\rm low}
=\log_2\alpha+O(1)
=\frac{\log N}{2\log2}-\frac{L}{\log2}\log\log N+O_L(1).
\tag{7.1}
\]

For the root interval `(alpha,K)`, there are only

\[
J_{\rm root}
=\frac{2L}{\log2}\log\log N+O_L(1)
\tag{7.2}
\]

clipped dyadic intervals. Replace the `J_root` one-dimensional root blocks by symmetric transpose packets `(I_i x I_j) union (I_j x I_i)`. There are

\[
\frac{J_{\rm root}(J_{\rm root}+1)}2
=O_L((\log\log N)^2)
\tag{7.3}
\]

such packets. The complete root mean is one separately negligible aggregate.

Thus the total packet count is

\[
\boxed{
J_{\rm new}
=\frac{\log N}{2\log2}+O_L((\log\log N)^2).
}
\tag{7.4}
\]

Suppose a set of root sectors has first been proved globally `o(N/log N)` and deleted. Route010's global counterexample mass (3.2) still leaves

\[
-(e^\gamma-o(1))N/\log N
\]

across the residual packets. Pigeonhole then gives one residual packet of size at most

\[
\boxed{
-(2e^\gamma\log2-o(1))\frac N{\log^2N}.
}
\tag{7.5}
\]

So the leading universal Route010 witness constant is preserved even though the root geometry was redesigned.

For Route014, the correct invariant object is first its **global support margin**

\[
F(N)\ge(e^\gamma-o(1))
\left(\frac{\log y}{q^2}+\frac1y\right),
\qquad y=\min(q^2,\log N).
\tag{7.6}
\]

That margin can likewise be re-pigeonholed over the new residual packets. But Route014's published post-localization formula with the old denominator `J_q` is tied to the old one-dimensional block family; it must not be copied unchanged after transpose merging. The support improvement survives, the exact denominator must be recomputed.

---

## 8. Even parity: exact sign structure and the first negative survivor

For even `Omega(m)`, an unordered mutual pair contributes

\[
-\mu(d)\log m.
\]

Since `mu(d)=(-1)^{Omega(d)}`, the sign is negative exactly when `Omega(d)` is even. Because `Omega(k)` has the same parity, the negative mutual sector is precisely the **even-even** factor split.

Consequences:

- `Omega(m)=2`: the only nontrivial mutual split is `1+1`, hence its coefficient is positive. There is no negative even-parity mutual obstruction here.
- `Omega(m)=4`: the negative split is `2+2`; `1+3` is positive. This is the first negative even survivor.
- `Omega(m)=6`: negative splits include `2+4` and `4+2`; `1+5` and `3+3` are positive.
- higher even `Omega` continue the same parity rule.

Thus it is mathematically correct to try to couple the first dangerous even sector to Route035/G57.

---

## 9. New corollary from G57: the whole canonical quarter-shell `Omega=4` high tail is negligible

G57 proves, for ordered

\[
m=p_1p_2p_3p_4<N,
\qquad p_1<p_2<p_3<p_4,
\qquad p_1p_2>\alpha,
\tag{9.1}
\]

that all four primes are confined to quarter-size polylogarithmic shells and that the canonical orientation `d=p1p2`, `k=p3p4` contributes

\[
\ll_L
\frac{N(\log\log N)^5}{\log^3N}
+N^{3/4+o(1)}+N^{1/2+o(1)}.
\tag{9.2}
\]

The proof first obtains a nonnegative two-linear-form upper bound for the underlying four-prime tuple with `Lambda(N-m)` and only afterwards restores the Route006 divisor logarithm. The same tuple has at most

\[
\tau(m)=16
\]

divisors, and for every high divisor

\[
|\mu(d)\log d|\le\log N.
\]

Therefore summing **all** high-divisor orientations of every tuple satisfying (9.1) changes the upper bound by only an absolute factor. Hence

\[
\boxed{
\sum_{\substack{m=p_1p_2p_3p_4<N\\p_1<\cdots<p_4\\p_1p_2>\alpha}}
\Lambda(N-m)
\left|\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d\right|
=o(N/\log^2N),
}
\tag{9.3}
\]

with the same prime-power/shared-factor contaminations remaining power-negligible as in G57.

This is slightly stronger than merely deleting one `2+2` orientation: for the canonical quarter-shell tuple support, both mutual and low-complement high-divisor orientations are harmless in aggregate.

It does **not** solve all `Omega=4`. For example a factor-size pattern near exponents

\[
(0.10,0.20,0.30,0.40)
\]

can have the cross pairs `p1 p4` and `p2 p3` both at square-root scale while the smallest pair `p1 p2` is far below `alpha`. Such an unbalanced `2+2` mutual pair is outside the quarter-shell implication `p1p2>alpha`. Nor does (9.3) control `Omega>=6` even-even splits.

---

## 10. The low-complement boundary remains an independent survivor

If `k<=alpha<d`, the transpose term is absent. In the canonical `Omega=3` geometry of G80, the boundary coefficient recombines to the sign-definite `-log p3`, and G80/G84 give a PNT averaging construction with

\[
P_{\rm low}^{(\Omega=3)}(N)
\le -c\frac N{\log^2N}
\]

for infinitely many even `N`.

This refutes a uniform all-even statement that the isolated physical boundary is `o(N/log^2N)`. But the G85 ordering changes the interpretation: `N/log^2N` is below the global Route010 margin by one logarithm, so this countersequence alone does **not** refute a possible global `o(N/log N)` bound for a suitably recombined boundary family.

No such complete theorem is presently available. In particular:

- G80's fixed factor-box upper bounds do not automatically survive summation over all internal factor scales;
- the low-`k` centered mean is not removable factorwise;
- the `k=1` centered discrepancy is an extreme warning: its mean exactly equals its progression, while its physical high-divisor contribution by itself can be large.

Therefore the low boundary must remain attached to the centered residual until a genuinely global theorem controls it.

---

## 11. Why current large-sieve interfaces still do not close the odd target

The pre-dyadic budget improvement is real but should not be confused with a theorem already in the literature.

- Route026's `N/log^2N` true-family-size semiprime estimate is explicitly an **idealized** quadratic-family ledger.
- Route027 shows a generic quadratic constant cannot manufacture an extra logarithm beyond family size.
- G72/G73 show that fine-cell recombination or primitive-character square functions applied after Cauchy pay the off-diagonal/pair-energy logarithm back.
- G74 shows a dense `k`-modulus large sieve neutralizes the visible Möbius phase before an inequality and does not exploit the hidden semiprime family for free.
- G76/G77/G81 find no checked theorem whose coefficients/endpoints match the reflected, factor-coupled fixed-target form strongly enough.
- ABL and Maynard's verified distribution theorems have powerful average-modulus/product structure, but their coefficient and interval hypotheses do not directly imply the required all-factor-scale signed transpose estimate.

So the appropriate new analytic target is not “prove each odd dyadic block little-o”. It is:

> **Global odd reciprocal packet target.** After removing the whole unfiltered root mean, prove that the signed mutual-high odd-parity physical sum, retained in transpose-symmetric packets and with the exact moving hyperbola, is `o(N/log N)` uniformly in the fixed even target.

A stronger but natural sufficient form is `N(loglog N)^C/log^2N`. This is strictly weaker than the per-block little-o target that G84 refuted for fixed-width sign-separated subpackets.

---

## 12. Parent-facing classification

| Claim | G85 verdict |
|---|---|
| Symmetrize the physical mutual root sector before Cauchy/localization | **proved exact** |
| Exact moving endpoint or hyperbola destroys transpose symmetry | **no**; both are symmetric on `alpha<k,d<K` |
| Odd total parity changes derivative to `mu(d) log(k/d)` | **proved exact** |
| Full root-band odd coefficient is `O_L(loglog N)` | **proved exact** |
| Even total parity also loses the derivative | **refuted**; coefficient is `-mu(d)log(kd)` |
| Pre-dyadic odd sector should be compared with global `N/log N` margin | **yes** |
| Therefore an `N polyloglog/log^2N` signed odd theorem would suffice globally | **proved as a budget implication** |
| Such a complete theorem is already supplied by Route026/large sieve | **no; Route026 is ideal scaling, not a theorem** |
| G84's `cN/log^2N` odd examples refute the pre-dyadic global architecture | **no** |
| Fixed-`m` mutual/boundary decomposition has formulas (4.2)--(4.6) | **proved exact** |
| Completing the low-divisor rewrite gives a BV proof of the high tail | **refuted/circular; reconstructs the prime detector** |
| Whole unfiltered root mean can be removed first | **source-verified** |
| Parity/factor-restricted means may be removed separately | **refuted/not justified** |
| Modified low-block + transpose-root packet family changes Route010 leading witness constant | **no; leading `2e^gamma log2` is preserved** |
| Route014 global support margin survives packet redesign | **yes** |
| Route014's old post-pigeonhole `J_q` denominator survives verbatim | **no; must re-pigeonhole new packets** |
| First negative even mutual parity occurs at `Omega=4`, split `2+2` | **proved exact sign classification** |
| Canonical quarter-shell `Omega=4` whole high-divisor tuple tail is negligible | **proved corollary of audited G57 tuple bound** |
| All unbalanced `Omega=4` and all `Omega>=6` even survivors are thereby solved | **no** |
| G80 low-boundary `N/log^2N` countersequence disappears | **no**; it remains, but is subcritical relative to the pre-dyadic global budget |
| Full centered low boundary is known `o(N/log N)` | **no / open** |
| Goldbach conjecture | **open** |

---

## 13. Recommended next theorem target

The next useful child should **not** return to one-dimensional blockwise Cauchy. The clean target exposed here is a two-stage signed theorem:

1. **Odd root packet:** prove a fixed-target transpose-symmetric estimate
   \[
   P_{\rm mut,odd}=o(N/\log N)
   \]
   (ideally `N polyloglog/log^2N`) without absolute values over reciprocal orientations or internal factor scales.
2. **Residual even/boundary packet:** first delete the canonical quarter-shell `Omega=4` whole-tuple sector by (9.3), then isolate the noncanonical even-even and centered low-boundary survivors. These are the places where a genuine parity-breaking/Buchstab-switching theorem is still needed.

Only after those global deletions should the Route010/014 negative mass be localized. This ordering keeps the reciprocal gain, keeps the exact moving endpoint, and does not sacrifice the counterexample witness by a premature triangle inequality.

Task-local reproducibility files: `TRACE.md`, `RESULT.md`, `reciprocal_packet_probe.py`, `reciprocal_packet_probe.txt`.
