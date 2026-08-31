# G599 RESULT — sparse near-full conductor graph gives a fixed K-power deletion on high-gcd cross-modulus pairs

Date: 2026-08-31  
Durable child: `goldbach-g599-260831`  
Logical session: `s_ac7a1993d052d48b09a8c306`

## Verdict

\[
\boxed{\textbf{POSITIVE CROSS-MODULUS SUBFAMILY DELETION + LOW-GCD CRT/SPECTRAL NO-GO; M1 OPEN}}
\]

G599 does **not** prove the whole near-full M1 covariance bound and does not prove Goldbach. It does, however, extract a new deterministic cross-modulus saving from the hostile-certified Route248/254 survivor.

On the true determinant-top collar

\[
R=QK^{-o(1)},\qquad S=q/d=K^{o(1)},\qquad e=(a,r)=K^{o(1)},
\]
fix any constant

\[
0<\gamma<1,
\qquad D:=K^\gamma.
\]

Expand the positive near-full conductor weights on a pair of affine moduli. The component in which the two primitive conductors share a common factor at least `D`,

\[
(d_{j_1},d_{j_2})\ge D,
\]
obeys

\[
\boxed{
\mathcal M_{\mathrm{share}\ge D}
\ll
AR K^2 D^{-1}N^{o(1)}+ARKN^{o(1)}.
}
\tag{599.1}
\]

Consequently, for `D=K^gamma`,

\[
\boxed{
\mathcal M_{\mathrm{share}\ge K^\gamma}
\ll
AR K^{2-\gamma+o(1)}.
}
\tag{599.2}
\]

Thus every fixed positive `gamma` gives the requested genuine fixed `K`-power gain on a legal cross-modulus subfamily. The proof is purely arithmetic and preserves the physical packet until the selected component has been isolated; it does not obtain cancellation by first erasing the Möbius/kappa signs in a global positive norm.

The complementary conductor pairs satisfy

\[
(d_{j_1},d_{j_2})<K^\gamma
\]
and therefore have natural simultaneous CRT modulus

\[
\boxed{
[d_{j_1},d_{j_2}]
\gg Q^2K^{-\gamma-o(1)}.
}
\tag{599.3}
\]

Here `[d_1,d_2]` is only the common modulus for simultaneously recording the two residue systems. G599 does **not** identify it with the primitive conductor of an auxiliary product character; in the physical covariance the two characters are evaluated at different affine forms.

This makes an important structural dichotomy:

- **large shared conductor factor:** sparse and deleted by (599.2);
- **small shared conductor factor:** overwhelmingly large CRT conductor, while the physical `j` and `k` lengths remain only `K^{1+o(1)}`.

The second class is still open. Ordinary CRT completion, same-character orthogonality, and the checked Kloosterman-in-an-arithmetic-progression theorems do not close it.

\[
\boxed{\text{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting packet

Route248 hostile-certifies the principal determinant top face. Write

\[
Q=N^{1/2},\qquad A=Q/K,
\]

and on a determinant gcd layer

\[
e=(a,r),\qquad a=e a_0,\qquad r=e r_0,\qquad N=eN_0.
\]

The exact affine grid is

\[
q_j=q_0+a_0j,
\qquad
b_{j,k}=B_j+q_jk,
\tag{599.4}
\]

with

\[
J_e\asymp Ke
\tag{599.5}
\]

physical `j` values and, on the top quotient `R=QK^{-o(1)}`, `K^{1-o(1)}` physical `k` values. G576 gives the fixed-`e` outer-state count

\[
\boxed{
\#\{(a_0,c_0,k)\}_e\ll \frac{AR}{e^2}N^{o(1)}.
}
\tag{599.6}
\]

G585 proves the exact determinant-top unit relation

\[
\boxed{(a_0,q_j)=1}
\tag{599.7}
\]

throughout the live principal packet.

The near-full primitive conductor is

\[
d_j\mid q_j,
\qquad S_j=q_j/d_j=K^{o(1)}.
\tag{599.8}
\]

The exact nonnegative top-face conductor weights are

\[
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2},
\qquad
w_q(d)\ge0,
\qquad
\sum_{d\mid q}w_q(d)=1.
\tag{599.9}
\]

G585 also proves that primitive/root-number characters are constant along the `k` progression and that one fixed near-full conductor cannot recur at two distinct `j` points. G599 takes those facts as hostile-certified inputs and asks what can still be obtained from **different** near-full conductors.

---

## 2. Pair the conductor states without losing the physical packet

On the hard unit packet, the G585 centered form is schematically

\[
\mathcal M_{near}
=
\sum_{\text{outer }(a_0,c_0,k)}
\left|
\sum_j
\mu(q_j)\Omega_{near}(q_j)
\beta_K^\circ(b_{j,k})W_{j,k}
\right|^2,
\tag{599.10}
\]

where

\[
0\le \Omega_{near}(q)
=
\sum_{\substack{d\mid q\\q/d=K^{o(1)}}}w_q(d)
\le1.
\tag{599.11}
\]

The true semiprime coefficient and the inherited localizers satisfy the pointwise divisor/log bound

\[
|\beta_K^\circ(b)W|\le N^{o(1)}.
\tag{599.12}
\]

This uses only the exact two-prime convolution/divisor-bound structure; no cancellation of `beta_K^circ` is assumed.

For a threshold `D>=1`, define the pair-conductor weight

\[
\Theta_D(q_1,q_2)
:=
\sum_{\substack{d_1\mid q_1,\ d_2\mid q_2\\
q_i/d_i=K^{o(1)}\\
(d_1,d_2)\ge D}}
w_{q_1}(d_1)w_{q_2}(d_2).
\tag{599.13}
\]

Since the weights in (599.9) are nonnegative and sum to one,

\[
0\le \Theta_D(q_1,q_2)\le1.
\tag{599.14}
\]

Moreover `d_i|q_i`, so

\[
\boxed{
\Theta_D(q_1,q_2)\ne0
\Longrightarrow
(q_1,q_2)\ge D.
}
\tag{599.15}
\]

This is the key point: one may isolate the large-shared-conductor pair component **before** taking an absolute bound. No conductor state is counted more than its positive partition weight, and the physical `mu(q_1)mu(q_2)` sign is retained up to that component isolation.

---

## 3. Exact affine gcd identity

Let

\[
j_2=j_1+\Delta,
\qquad 0<|\Delta|\ll J_e.
\]

From (599.4),

\[
q_{j_2}-q_{j_1}=a_0\Delta.
\]

Using (599.7),

\[
\begin{aligned}
(q_{j_1},q_{j_2})
&=(q_{j_1},a_0\Delta)\\
&=(q_{j_1},\Delta).
\end{aligned}
\]

Hence

\[
\boxed{
(q_{j_1},q_{j_2})=(q_{j_1},j_2-j_1).
}
\tag{599.16}
\]

This is stronger than merely saying that a repeated full conductor is impossible. It controls **all shared conductor factors** by the short affine difference.

In particular,

\[
(q_{j_1},q_{j_2})\le |j_2-j_1|\ll Ke=K^{1+o(1)}
\tag{599.17}
\]

for every off-diagonal pair.

---

## 4. Sparse conductor-graph lemma

Fix `j_1` and put `q=q_{j_1}`. If

\[
(q,q_{j_2})\ge D,
\]

then by (599.16)

\[
g:=(q,j_2-j_1)\ge D.
\]

The integer `g` is a divisor of `q` and divides `Delta=j_2-j_1`. Therefore

\[
\begin{aligned}
\#\{j_2:\ 0<|j_2-j_1|\ll J_e,\ (q,q_{j_2})\ge D\}
&\le
\sum_{\substack{g\mid q\\D\le g\ll J_e}}
O(J_e/g)\\
&\ll
\frac{J_e}{D}\tau(q).
\end{aligned}
\tag{599.18}
\]

Since `q~Q=N^(1/2)`, the standard divisor bound gives

\[
\tau(q)=N^{o(1)}.
\]

Thus the graph on physical `j` vertices in which an edge joins two moduli sharing a factor `>=D` has maximum degree

\[
\boxed{
\deg_D(j)\ll J_eD^{-1}N^{o(1)}.
}
\tag{599.19}
\]

The same bound applies a fortiori to the graph defined by

\[
(d_{j_1},d_{j_2})\ge D,
\]

because of (599.15).

This is a genuine cross-modulus structural gain. It does not use same-character recurrence; indeed G585 has already shown that exact same near-full conductors cannot recur off-diagonal.

---

## 5. Restore the complete high-gcd pair subfamily

Expand (599.10), but retain only the pair-conductor states selected by (599.13). By (599.12)--(599.15), the absolute size of this selected component is bounded by the number of allowed physical pair states times `N^{o(1)}`.

For fixed `e`, the off-diagonal pair count is, using (599.6), (599.5), and (599.19),

\[
\begin{aligned}
&\frac{AR}{e^2}
\cdot J_e
\cdot \frac{J_e}{D}N^{o(1)}\\
&\qquad\ll
\frac{AR}{e^2}
\cdot (Ke)^2D^{-1}N^{o(1)}\\
&\qquad=
\boxed{ARK^2D^{-1}N^{o(1)}}.
\end{aligned}
\tag{599.20}
\]

The diagonal `j_1=j_2` contributes at most

\[
\frac{AR}{e^2}J_eN^{o(1)}
\ll
\frac{ARK}{e}N^{o(1)}.
\tag{599.21}
\]

Combining (599.20)--(599.21) proves (599.1). The `e=K^{o(1)}` and near-full `S=K^{o(1)}` restorations cost only subpower factors; the conductor weights themselves are a pointwise partition and do not introduce a polynomial family multiplicity.

Taking

\[
D=K^\gamma,\qquad0<\gamma<1,
\]

gives

\[
\boxed{
\mathcal M_{\mathrm{share}\ge K^\gamma}
\ll
ARK^{2-\gamma+o(1)}.
}
\tag{599.22}
\]

On a fixed-power strict M1 cell, this is a genuine fixed `N`-power deletion. On a subpower `K` collar it remains a genuine `K^{-gamma}` structural gain, but G599 does not claim that this alone pays every inherited logarithmic restoration.

### Interpretation

The hard near-full cross-modulus graph is forced to be essentially **low-gcd**. Any attempt to obtain cancellation from a substantial shared primitive-conductor block is unnecessary: those edges are too sparse to be critical.

---

## 6. The complementary low-gcd CRT conductor is enormous

Now retain only distinct near-full conductor pairs satisfying

\[
(d_1,d_2)<D=K^\gamma.
\]

Since

\[
d_i=q_i/S_i\asymp QK^{-o(1)},
\]

one has

\[
[d_1,d_2]
=\frac{d_1d_2}{(d_1,d_2)}
\gg
\boxed{Q^2K^{-\gamma-o(1)}}.
\tag{599.23}
\]

Thus any literal simultaneous CRT encoding of the two residue systems naturally lives modulo the scale in (599.23). This does **not** create a useful `k`-sum, and no claim is made that this CRT modulus is the primitive conductor of a single auxiliary product character. G585's exact congruence

\[
b_{j,k}\equiv B_j\pmod{d_j}
\]

shows that each primitive character is constant along `k`; hence for a pair

\[
\psi_1(b_{j_1,k})\overline{\psi_2(b_{j_2,k})}
\]

is also constant in `k`. CRT does not turn the physical `K`-length semiprime covariance into a long character sum.

As a scale calibration for **naive simultaneous completion modulo the CRT modulus**, one has

\[
[d_1,d_2]^{1/2}
\gg QK^{-\gamma/2-o(1)}.
\tag{599.24}
\]

Across strict M1,

\[
K\le N^{1/12+o(1)}=Q^{1/6+o(1)}.
\]

Hence for every fixed `0<gamma<1`,

\[
\frac{[d_1,d_2]^{1/2}}{K}
\gg N^{c_\gamma-o(1)}
\tag{599.25}
\]

for an explicit fixed `c_gamma>0` (at the hostile maximal `K`, one may take
`c_gamma=5/12-gamma/24`). This comparison is not asserted as an impossibility theorem for all spectral methods; the exact obstruction is stronger and simpler: the physical primitive-character factors are already constant in `k`, so CRT does not manufacture `k`-oscillation.

Therefore the low-gcd complement is not a promising target for **naive CRT completion followed by an individual conductor estimate**. A successful theorem must use the simultaneous average over many different moduli together with the semiprime/determinant coefficient before that structure is flattened.

---

## 7. Cross-modulus root numbers do not create a free second orthogonality

G585 proves for every physical `q` that summing the primitive family on the determinant top face yields the exact scalar coefficient

\[
\widehat F^{top}_{q,d}
=
\mu(q)\frac{d\phi^*(d)}{\phi(q)}.
\tag{599.26}
\]

Thus, at fixed `(q_1,q_2)`, the double primitive-character sum factors as the product of two exact one-modulus reassemblies. Pairing root numbers from two different moduli does not by itself create a second orthogonality relation: if all primitive characters are summed first, the result is precisely the positive conductor-pair weight already used in (599.13), together with the original physical signs and coefficients.

This is a structural statement, not an impossibility theorem for every pre-reassembly method. It says:

> Any useful cross-modulus root-number theorem must couple **different moduli and the semiprime/determinant coefficient simultaneously**. A theorem that sees only the two independent primitive families before multiplying their already-factorized complete sums cannot yield a new physical saving.

The new graph lemma further narrows where such a theorem could matter: only the low-gcd/high-lcm conductor-pair graph remains critical.

---

## 8. Direct primary-literature comparisons

No external theorem is used positively in (599.16)--(599.22). The positive G599 result is an elementary consequence of hostile-certified project geometry plus the divisor bound. The following primary sources were nevertheless checked directly as candidate cross-modulus inputs.

### 8.1 Blomer--Milićević, Kloosterman sums in residue classes

Primary source: V. Blomer and D. Milićević, *Kloosterman sums in residue classes*, J. Eur. Math. Soc. 17 (2015), 51--69, DOI `10.4171/JEMS/498`. Local G599 PDF: `sources/blomer_milicevic_kloosterman_residue_classes.pdf`, SHA-256 `4BF4FD5B1AD7BACE5E168B67CFA34689F621AE2FFE9EE0FBE8CF5369F7D44F27`.

Their Theorem 1 bounds complete Kloosterman sums against an arithmetic weight. Their Corollary 2 gives, with current `theta=7/64`, a nontrivial estimate for one primitive progression of moduli only when the progression modulus `mathfrak q` is at most

\[
X^{(1-4\theta)/3-\varepsilon}=X^{3/16-\varepsilon}.
\tag{599.27}
\]

In the G599 row, the moduli themselves have scale `X~Q`, while the progression step is

\[
\mathfrak q=a_0\asymp\frac{Q}{Ke}
\gg Q^{5/6-o(1)}
\tag{599.28}
\]

because `K<=Q^(1/6+o(1))` and `e=K^o(1)`. This is far outside (599.27). Even under the conjectural `theta=0`, the same corollary is only nontrivial through `X^(1/3-eps)`, still far from (599.28).

Moreover the literal theorem is for complete Kloosterman sums with an admissible arithmetic weight, not the full `mu(q_j)`-signed centered semiprime coefficient. Thus it does not close the low-gcd complement.

### 8.2 Baier, large sieve with sparse sets of moduli

Primary source: S. Baier, *On the large sieve with sparse sets of moduli*, J. Ramanujan Math. Soc. 21 (2006), 279--295; arXiv:math/0512228. Local G599 PDF: `sources/baier_sparse_large_sieve.pdf`, SHA-256 `DFAF18B5ED2C57F5EE1F0CCEBF35C44CFF67A54B24848C670CEB1E1FF7F6FB2B`.

Baier's general theorem measures the concentration of a sparse set through quantities `A_t(u,k,l)`. The simplified improvement requires the sparse modulus set to be quantitatively well distributed in short arithmetic progressions. It is therefore not a cardinality-only theorem that one may apply to an arbitrary `K`-point modulus family.

The G599 row is itself the highly structured progression

\[
q_j=q_0+a_0j
\]

and additionally carries modulus-dependent semiprime coefficients. G599 finds no literal verification of Baier's distribution hypotheses that produces a `K^{-delta}` bound for this packet. The theorem is a useful warning that “only K moduli occur” is not, by itself, a sparse-large-sieve saving.

### 8.3 Root-number equidistribution at one prime conductor

The standard/equidistribution results for Gauss root numbers average characters **inside one conductor**. This is precisely the direction that G585 proves is unavailable on the affine row: one near-full conductor occurs at at most one `j`, and its character is constant in `k`. Such results do not provide an average over the sequence of different conductors `d_j` required here.

### 8.4 Current complete-Kloosterman technology

G514/G549 already source-audited the 2025--26 varying/fixed-modulus complete-Kloosterman advances. Their obstruction remains after the new graph split: manufacturing a complete Kloosterman family from the surviving low-gcd packet moves the `mu(q)`/semiprime data into a linked dual array or treats one external modulus at a time. G599 finds no current printed theorem that accepts the full low-gcd/high-lcm affine coefficient family and returns a fixed `K` power.

No withdrawn/corrected result is used positively.

---

## 9. Determinant-difference and semiprime overlap audit

The exact determinant identity remains

\[
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}
=(N/e)(j_1-j_2).
\tag{599.29}
\]

Route254/G576 already proves that both physical prime factors inside `beta_K` are larger than `K^2` by fixed powers on compact strict M1 cells. Consequently:

- same-row shared prime factors across two `k` points are impossible on the unit packet;
- same-column shared prime factors across two `j` points are target-forced and separately sparse;
- the remaining off-diagonal semiprime covariance is therefore genuinely a disjoint-prime covariance, not a hidden large diagonal.

G599 attempted to combine (599.29) with the low-gcd CRT conductor (599.23). The two facts point in opposite scale directions: the determinant difference is only `N Delta/e`, but the merged conductor is nearly `Q^2=N`. No elementary divisibility collapse was found that converts the remaining pair into a long physical progression. Thus no additional whole-family `K` gain is promoted from (599.29).

---

## 10. Exact successor theorem after G599

For a fixed `0<gamma<1`, G599 has removed the conductor-pair graph

\[
(d_{j_1},d_{j_2})\ge K^\gamma.
\]

The genuinely live cross-modulus object can therefore be restricted to

\[
\boxed{
(d_{j_1},d_{j_2})<K^\gamma,
\qquad
[d_{j_1},d_{j_2}]\gg Q^2K^{-\gamma-o(1)}.
}
\tag{599.30}
\]

A sufficient new theorem would be any fixed `delta>0` estimate of the form

\[
\boxed{
\mathcal M_{\rm low\text{-}gcd}
\ll
ARK^{2-\delta}N^{o(1)},
}
\tag{599.31}
\]

uniformly for the fixed adversarial target, with

- physical `mu(q_j)` signs retained;
- the exact determinant relation (599.29);
- the true centered two-prime coefficient retained;
- near-full conductor weights retained before reassembly;
- subpower `R,S,e` restoration controlled.

The theorem would have to be genuinely cross-modulus. It cannot be ordinary same-character orthogonality because the same conductor does not recur; it cannot obtain `k`-oscillation from the primitive characters because they are constant in `k`; and naive CRT completion lands at the huge conductor (599.23).

---

## 11. Claim classification

| Claim | Status |
|---|---|
| top-face `(a0,q_j)=1` and affine grid | **hostile-certified input (G585/Route248)** |
| exact pair gcd identity (599.16) | **proved_lemma** |
| large-shared-factor graph degree (599.19) | **proved_lemma** |
| high-gcd conductor-pair mean square (599.22) | **proved component bound** |
| fixed `K^-gamma` gain on `(d1,d2)>=K^gamma` | **PROVED / positive G599 subfamily** |
| full conductor-pair high-gcd family restored over subpower `e,S` | **proved up to inherited `N^o(1)` restoration** |
| low-gcd lcm lower bound (599.23) | **proved_lemma** |
| CRT pair characters gain k-oscillation | **REFUTED structurally: each character is k-constant** |
| free pair root-number orthogonality after full primitive summation | **REFUTED as a free mechanism by exact reassembly** |
| Blomer--Milićević AP Kloosterman theorem closes the row | **NO; scale and coefficient mismatch** |
| sparse-modulus large sieve gives cardinality-only K gain | **NO such literal input; distribution hypotheses remain** |
| low-gcd/high-lcm cross-modulus covariance | **OPEN** |
| whole near-full M1 `ARK^(2-delta)` | **NOT PROVED** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Finite diagnostics

`outputs/G599/checker.py` checks only exact finite algebra/exponent bookkeeping. It reports:

```text
PASS affine gcd/degree: q0=101, a0=210, J=80, D=5, max_ratio=0.0469
PASS affine gcd/degree: q0=211, a0=330, J=100, D=10, max_ratio=0.1000
PASS affine gcd/degree: q0=1009, a0=2310, J=120, D=12, max_ratio=0.1125
PASS BM progression-scale ledger: 3/16 vs 5/6
PASS CRT square-root gap gamma= 1/10 N-exponent >= 33/80
PASS CRT square-root gap gamma= 1/2 N-exponent >= 19/48
PASS CRT square-root gap gamma= 9/10 N-exponent >= 91/240
ALL G599 DIAGNOSTIC CHECKS PASS
```

These checks are diagnostic only and are not evidence for the infinite Goldbach conjecture.

---

## Parent-facing conclusion

G599 finds a nontrivial deterministic use of the near-full conductor graph. On every true top-collar gcd layer,

\[
\gcd(q_j,q_{j+\Delta})=\gcd(q_j,\Delta),
\]

so two different near-full conductor states can share a factor `>=K^gamma` for only `K^(1-gamma+o(1))` neighbors of a fixed `j`. After the exact outer-family restoration this gives

\[
\boxed{
\mathcal M_{\mathrm{share}\ge K^\gamma}
\ll ARK^{2-\gamma+o(1)}.
}
\]

Thus the high-overlap cross-modulus conductor graph is rigorously subcritical and may be removed from the M1 successor theorem.

The remaining pairs have almost coprime near-full conductors and natural simultaneous CRT modulus `>=Q^2K^{-gamma-o(1)}`. Primitive characters remain constant along `k`, and current Kloosterman-in-progression/sparse-large-sieve interfaces do not supply the missing fixed power for the extremely sparse affine modulus chain. The final near-full wall is therefore sharpened to a **low-gcd, high-CRT-modulus, centered semiprime cross-modulus covariance theorem**.

\[
\boxed{\textbf{M1 OPEN. Goldbach OPEN.}}
\]
