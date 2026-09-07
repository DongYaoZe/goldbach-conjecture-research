# G911 RESULT — unrestricted Ω(r)=7 coherent beta=4/7 endpoint: exact cross-scale obstruction and successor theorem

Date: 2026-09-01  
Durable child: `goldbach-g911-260901`  
Logical session: `s_32505c22fd9e17d057085870`

## Verdict

\[
\boxed{\textbf{NO ENDPOINT DELETION FROM SCALE COHERENCE ALONE IN THE CURRENT VAUGHAN--IRVING TYPE-I INTERFACE.}}
\]

At the exact endpoint

\[
\beta=\frac47,
\qquad
P=N^{4/7},\quad R=N^{1/7},\quad G=N^{5/14},\quad RG=N^{1/2},
\]

the unrestricted squarefree residual family

\[
\mathcal R_7(R)=\{r\asymp R:\mu^2(r)=1,\ \Omega(r)=7\}
\]

cannot presently inherit the prescribed-seven-window endpoint gain merely by replacing the positive `O((log N)^6)` scale-cell summation with a coherent Vaughan/Irving or Mellin partition.

G911 proves three exact structural facts.

1. **There is no residual Möbius cross-scale sign to exploit.** On the entire physical family
   \[
   \boxed{\mu(r)=(-1)^7=-1.}
   \]
   More generally, on every squarefree Vaughan `mu(d)` subpiece,
   \[
   \boxed{\mu(r)\mu(d)=\lambda(rd),}
   \]
   even when `r` and `d` share prime factors. Thus, after grouping `ell=rd`, the bare Möbius sign is a function of the grouped integer `ell`, not of the residual scale decomposition. A scale partition does not create an alternating arithmetic phase.

2. **Irving's actual Type-I proof destroys the only remaining cross-`ell` interference before the Weil step.** For
   \[
   W_{a,q}=\sum_{\ell\sim L}\alpha_\ell
   \sum_{m\sim M}e_q(a\overline{\ell m}),
   \]
   the primary proof begins with
   \[
   |W_{a,q}|\le
   \sum_{\ell\sim L}|\alpha_\ell|
   \left|\sum_{m\sim M}e_q(a\overline{\ell m})\right|.
   \]
   Therefore any dyadic/Mellin decomposition which is recombined only to feed the same Type-I lemma cannot use cancellation between different residual scales or different `ell`. Coherence must be exploited by a genuinely stronger pre-triangle theorem, not by a different bookkeeping partition.

3. **The terminal prime atom has a literal divisor gap.** G774 shows that every finite multiplicative reopening leaves the terminal configuration in which the giant coordinate is still a prime `p~G`. At beta=4/7, every physical divisor of `rp` formed without `p` is at most `r~N^{1/7}`, while every divisor containing `p` is at least `p~N^{5/14}`. Hence
   \[
   \boxed{N^{1/7}<d<N^{5/14}}
   \]
   contains no physical divisor of the terminal prime atom. This is exactly the missing interior factor range needed to convert the terminal branch to ordinary Irving Type II. Repartitioning the seven residual-prime scales cannot manufacture such a factor.

Consequently, the sharp successor is not another scale partition and not another multiplicative Vaughan/Heath--Brown opening. It is a **residual-averaged terminal Type-I / Mellin-square-function theorem which keeps the unrestricted `r`-sum inside the oscillatory reciprocal form before taking absolute values in `ell`**.

G911 does **not** prove that such a theorem is impossible. It proves that the current Type-I interface and the physical signs do not supply it.

The exact unrestricted endpoint therefore remains

\[
\boxed{\beta=4/7\text{ OPEN for squarefree }\Omega(r)=7.}
\]

Goldbach remains OPEN.

---

## 1. Certified/project context

The controlling promoted strict-interior picture is Route409:

- G858 hostile-promotes the equality-specific G815 hard-modulus separation on every compact `KSubset(9/16,4/7)`;
- G860 then promotes the unrestricted squarefree `Omega(r)=7` extension on the same compact strict interior;
- at `beta=4/7`, prescribed-window endpoint calculations G817/G859 are strong candidates, but the unrestricted endpoint remains open.

G911 uses frozen/hash-valid G815, G817, G858, G859, G860, G721, G747, G775, G818 and G774 as project evidence with their stated status labels. In particular, G817/G859 endpoint numerical ledgers are treated as candidate endpoint normalizations, not silently upgraded beyond their integration status.

No target averaging is used.

---

## 2. Endpoint geometry

Put `L=log N`. At beta=4/7,

\[
P=N^{4/7},\qquad
H=N^{1/14},\qquad
R=N^{1/7},\qquad
G=N^{5/14},\qquad RG=N^{1/2}.
\tag{2.1}
\]

The one-copy centered reciprocal packet, after the certified hard-modulus separation, has schematic oscillatory core

\[
\frac1H\sum_{h\ne0}c_h
\sum_{n\asymp P}\Lambda(n)
\sum_{r\in\mathcal R_7(R)}\mu(r)
\sum_{p\asymp G}^{p\ \mathrm{prime}}
A_{h,n}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right),
\tag{2.2}
\]

where all one-count, smooth/localizer, gcd and target conditions remain in the exact physical coefficient and root-number information has already been reassembled into the centered reciprocal kernel. The principal `1/(n-1)` correction and proper prime powers are fixed-power smaller by the existing audits.

The unrestricted internal residual factorization is

\[
r=\pi_1\cdots\pi_7,
\qquad \pi_1<\cdots<\pi_7,
\tag{2.3}
\]

with the exact canonical dyadic partition of G775/G818/G860. It has six free scale coordinates and `O(L^6)` nonempty dyadic cells.

---

## 3. Exact residual-sign lemma

### Lemma G911.A — no Möbius sign across residual scales

For every `r` in the unrestricted physical residual family,

\[
\boxed{\mu(r)=-1.}
\tag{3.1}
\]

Hence neither the canonical ordering of the seven prime factors nor any dyadic/Mellin partition of their scales produces an alternating residual Möbius phase.

This is immediate from squarefreeness and `Omega(r)=7`.

A slightly stronger identity is useful inside Vaughan pieces.

### Lemma G911.B — grouped Möbius sign is decomposition-blind

Let `r` be squarefree with `Omega(r)=7` and let `d` be squarefree. Then

\[
\boxed{\mu(r)\mu(d)=\lambda(rd),}
\tag{3.2}
\]

where `lambda` is the Liouville function. This remains true if `(r,d)>1`.

Indeed

\[
\mu(r)\mu(d)
=(-1)^{\Omega(r)+\Omega(d)},
\]
while complete-additivity of `Omega` with multiplicity gives

\[
\Omega(rd)=\Omega(r)+\Omega(d).
\]
Thus (3.2) follows.

Consequently, on any pure Vaughan subpiece whose short arithmetic factor is literally `mu(d)`, after grouping

\[
\ell=rd,
\]
all representations of a fixed `ell` have the same bare Möbius sign `lambda(ell)`. No cancellation is available from changing the internal residual scale vector.

**Scope guardrail.** This lemma does not assert that every Vaughan coefficient equals `mu(d)`; W2/W3/W4 have their own source coefficients. Its role is narrower and exact: the physical residual Möbius sign, and the literal `mu(d)` subpieces when present, cannot be the missing six-log cross-scale mechanism.

**Classification:** `proved_lemma`.

---

## 4. A scale partition has no new physical phase

Let `C_k` denote the exact canonical cells of G860, so

\[
1_{\mathcal R_7(R)}(r)=\sum_{\mathbf k}1_{C_{\mathbf k}}(r)
\tag{4.1}
\]

with disjoint support.

A smooth Mellin partition may replace the hard indicators by smooth weights `Phi_j(log pi_1,...,log pi_7)` satisfying

\[
\sum_j\Phi_j=1
\tag{4.2}
\]

on the physical region. But (4.2) is an analytic partition of unity, not a new arithmetic identity. The cell label does not enter the reciprocal phase

\[
e_n(-Nh\overline{rp})
\tag{4.3}
\]

except through the same physical integer `r`, and by (3.1) it does not enter the residual Möbius sign at all.

Therefore any gain from a coherent scale decomposition must arise from a theorem that estimates the recombined `r`-oscillation more efficiently than the sum of cellwise absolute values. The partition itself cannot supply the gain.

**Classification:** `proved structural observation`.

---

## 5. Primary Irving Type-I proof: the decisive triangle barrier

Primary source read directly:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, cached TeX SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

The source defines

\[
W_{a,q}
=\sum_{\ell\sim L,m\sim M\atop(\ell m,q)=1}
\alpha_\ell\beta_m e\!\left(\frac{a\overline{\ell m}}q\right).
\tag{5.1}
\]

When `beta_m=1`, it calls this Type I. The proof writes

\[
\boxed{
|W_{a,q}|
\le
\sum_{\ell\sim L\atop(\ell,q)=1}
\left|
\sum_{m\sim M\atop(m,q)=1}
 e\!\left(\frac{a\overline{\ell m}}q\right)
\right|,
}
\tag{5.2}
\]

and then applies the incomplete reciprocal/Weil estimate separately to the inner `m` sum. Summing in `q` gives the familiar bound

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
(LM+Q^{3/2}L)(aQ)^\epsilon.
\tag{5.3}
\]

Equation (5.2) is the key G911 obstruction. It deliberately discards interference between distinct `ell` before the source oscillatory estimate is used.

Now take a coherent residual scale partition and group a Type-I synthetic factor with the residual, `ell=rd`. Even if all scale cells are recombined before invoking Irving, the resulting theorem-facing coefficient is some aggregate `alpha_ell`. The current proof replaces it by `|alpha_ell|` at (5.2). Thus any cancellation across different `ell`, whether described dyadically, through a Mellin transform, or through a six-dimensional scale Fourier transform, is invisible to this Type-I interface.

This is stronger than saying that a naive proof pays `O(L^6)` cells. It says:

\[
\boxed{
\text{the current endpoint Type-I theorem contains a built-in pre-Weil outer triangle.}
}
\tag{5.4}
\]

Therefore a successful G911-style coherent endpoint proof must replace (5.2) by a bilinear/square-function estimate which retains `ell`-oscillation.

**Classification:** `primary-source theorem-interface no-go` for this mechanism; not an impossibility theorem for stronger estimates.

---

## 6. Terminal prime atom and the physical divisor gap

G774 proves the prime-atom lemma: any finite exact Vaughan/Heath--Brown multiplicative identity evaluated at a prime giant coordinate has terminal configurations with exactly one nonunit factor, and their total reconstructs the original `Lambda(p)` prime packet.

At beta=4/7 the terminal physical reciprocal denominator is

\[
rp,
\qquad r\asymp N^{1/7},\quad p\asymp N^{5/14}\text{ prime}.
\tag{6.1}
\]

### Lemma G911.C — terminal divisor gap

Every divisor `d|rp` formed from physical prime factors satisfies one of two alternatives:

- `p` does not divide `d`, in which case `d|r` and
  \[
  d\le r\ll N^{1/7};
  \]
- `p|d`, in which case
  \[
  d\ge p\gg N^{5/14}.
  \]

Hence, up to the fixed dyadic constants implicit in the physical boxes,

\[
\boxed{
N^{1/7}<d<N^{5/14}
\quad\Longrightarrow\quad
d\nmid rp.
}
\tag{6.2}
\]

At the level of exponent geometry this is exact: all residual-subset exponents lie in `[0,1/7]`, while every subset including the giant prime has exponent at least `5/14`.

The Irving Type-II safe window for the grouped factor is precisely an interior interval between the residual endpoint `theta=lambda=1/7` and the giant endpoint `nu=5/14`. Therefore the terminal prime atom has no physical divisor with which to enter that interior safe window.

Internal repartitioning of the seven residual primes cannot change this: every product of residual primes still divides `r` and has exponent at most `1/7`.

**Classification:** `proved_lemma`.

---

## 7. Why another multiplicative opening does not solve G911

Combining G774 with Lemma G911.C gives a clean decomposition no-go.

A second or higher Vaughan/Heath--Brown opening can make every genuinely factorized nonterminal cell safer, but at prime support it must retain a terminal one-large-factor contribution equal in total to `Lambda(p)`. For that terminal:

1. the seven residual primes together reach only `R=N^{1/7}`;
2. the giant prime begins at `G=N^{5/14}`;
3. there is no physical factor in the gap (6.2);
4. the residual Möbius sign is constant;
5. current Type I triangles the residual/grouped variable before the source oscillation.

Thus multiplicative refactorization plus scale coherence can reorganize the nonterminal corrections, but does not remove the terminal unrestricted endpoint.

**Classification:** `proved no-go for multiplicative-refactorization + existing Type-I mechanism`.

---

## 8. Quantitative endpoint ledger

This section is a **comparison ledger**, not an unconditional theorem, because the exact prescribed-window endpoint is still undergoing integration/audit in sibling work.

### 8.1 Best frozen prescribed-window candidate

G859's asymmetric endpoint optimization gives

\[
U=L^{12/5},\qquad V=L^{4/5}
\]

and the four fixed-log exponents

\[
\max\left\{
 u-4,
 v-3,
 -1-u/4,
 -2-v/4
\right\}
=-\frac85.
\tag{8.1}
\]

This uses prescribed residual mass `R L^{-7+o(1)}`.

### 8.2 Positive unrestricted replacement

The unrestricted whole-family positive ledger available in G860 is only

\[
R L^{-1+o(1)}.
\tag{8.2}
\]

Replacing `-7` by `-1` shifts every endpoint exponent by `+6`. Thus the G859 comparison becomes

\[
\max\left\{
 u+2,
 v+3,
 5-u/4,
 4-v/4
\right\}.
\tag{8.3}
\]

At the same optimal pair

\[
u=12/5,\qquad v=4/5,
\]
this equals

\[
\boxed{22/5.}
\tag{8.4}
\]

The target `o(N/L)` corresponds to a fixed-log exponent strictly below `-1`. Therefore, relative to this candidate normalization, a new coherent theorem would need a gain strictly larger than

\[
\boxed{\frac{22}{5}+1=\frac{27}{5}}
\tag{8.5}
\]

logarithmic powers on the binding branch.

This `27/5` is a **successor-theorem benchmark conditional on the G859 normalization**, not a proved lower bound on every possible method.

For comparison, G817's symmetric ledger gives `-7/5` prescribed and `23/5` after the same unrestricted `+6` replacement, matching G860.

### 8.3 Ideal square-root entropy is still insufficient

Suppose, only as a diagnostic fantasy, that a six-dimensional Mellin/square-function theorem converted the `L^6` scale entropy into its square root `L^3` while retaining the per-cell G859 endpoint bound. Then the exponent would move from

\[
-8/5
\]

to

\[
-8/5+3=7/5,
\]
which is still larger than the required `-1` by

\[
\boxed{12/5.}
\tag{8.6}
\]

Thus even perfect root-entropy orthogonality would not by itself close the endpoint in this comparison ledger. A successful Mellin route must exploit additional reciprocal cancellation in the aggregate residual variable, not merely orthogonality of scale labels.

This is `candidate reasoning / quantitative diagnostic`, not a theorem about all possible square functions.

---

## 9. The exact successor theorem target

The shortest useful new theorem should act on the terminal packet before (5.2).

A schematic target is the following. For fixed material numerator `a=Nh`, hard modulus scale

\[
q\asymp P=N^{4/7},
\]

and physical terminal scales

\[
r\asymp R=N^{1/7},\qquad p\asymp G=N^{5/14},
\]

prove a bound for

\[
\sum_{q\asymp P} w_q
\left|
\sum_{r\in\mathcal R_7(R)} a_r
\sum_{p\asymp G}^{p\ \mathrm{prime}}
 b_p\,
 e_q(a\overline{rp})
 \Psi_q(r,p)
\right|
\tag{9.1}
\]

where:

- `a_r` contains the exact unrestricted seven-prime one-count and physical residual coefficient;
- `b_p` is the source-normalized giant-prime/Von-Mangoldt coefficient;
- `Psi_q` is the certified bounded-variation physical Archimedean/local factor after hard-modulus separation;
- all numerator-gcd, target-exception and centering descendants are retained;
- the theorem keeps the entire `r` sum inside the oscillatory norm rather than replacing it by `sum_r |a_r|`;
- no target averaging is introduced.

Any estimate strong enough, after the certified restoration ledger, to give

\[
N L^{-1-\delta}
\tag{9.2}
\]

for some fixed `delta>0` would close this endpoint component.

Possible theorem forms include:

1. a residual-averaged strengthening of Irving Type I;
2. a two-variable reciprocal large sieve in `(r,q)` compatible with prime `p`;
3. a six-scale Mellin square function whose Plancherel estimate acts on the **reciprocal phase**, not only the partition weights;
4. a dispersion identity exploiting the `r`-variation before outer triangle.

What will **not** suffice by itself:

- another positive summation of prescribed cells;
- a partition of unity with no new analytic estimate;
- residual Möbius signs (`mu(r)` is constant);
- another finite multiplicative factorization of the terminal prime atom;
- the current Irving Type-I lemma applied after recombination.

---

## 10. One-count and sign chronology

G911 stays at one fixed adversarial sufficiently large even target `N`.

- The residual factorization (2.3) is canonical and one-count.
- `mu(r)=-1` is retained in the one-copy coefficient until any positive/absolute theorem step; no erased sign is reused.
- Vaughan signs are retained inside their exact convolution coefficients until theorem application. Lemma G911.B is used only on literal `mu(d)` subpieces.
- Root-number information is not treated as a free sign: by the maintained G673/G815/G858 chronology it has already been reassembled into the centered reciprocal kernel.
- The principal `1/(n-1)` term remains separate and fixed-power small.
- No target averaging is used, even for comparison.

---

## 11. Primary/current source audit

Primary source read directly from the cached project copy:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, especially the Type-I definition/proof and Type-II modulus-average proof. Cached TeX SHA-256:
  `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Primary/current comparison source checked:

- E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011). Cached text SHA-256:
  `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

A current web status check on 2026-09-01 found Irving's arXiv record live and the Fouvry--Shparlinski paper live at the Institute of Mathematics PAN. No withdrawal/correction affecting the statements used here surfaced.

No new modern black-box theorem is used positively.

---

## 12. Diagnostics

`outputs/G911/checker.py` checks exactly:

- 1024 squarefree `(r,d)` cases of `mu(r)mu(d)=lambda(rd)`, including overlaps;
- beta=4/7 scale identities `lambda=1/7`, `nu=5/14`;
- the terminal exponent divisor gap `(1/7,5/14)`;
- G859 prescribed endpoint optimum `-8/5` and unrestricted positive replacement `22/5`;
- conditional successor benchmark `27/5`;
- G817 symmetric unrestricted comparison `23/5`.

Current output:

```text
G911_CHECK_PASS
sign_identity_cases= 1024
beta= 4/7 lambda= 1/7 nu= 5/14
terminal_divisor_gap=( 1/7 , 5/14 )
G859_prescribed_best= -8/5
G859_unrestricted_positive_ledger= 22/5
successor_log_gain_needed_strictly_more_than= 27/5
G817_symmetric_unrestricted= 23/5
```

The finite checker is diagnostic only; the structural proofs are Sections 3, 5 and 6.

---

## 13. Claim table

| Item | G911 status |
|---|---|
| fixed adversarial target, no averaging | **PASS** |
| unrestricted squarefree `Omega(r)=7` canonical one-count | **inherited/proved G775/G818/G860** |
| six-dimensional scale entropy `O(L^6)` | **inherited proved lemma** |
| residual Möbius sign varies across scale cells | **NO: exactly `mu(r)=-1`** |
| `mu(r)mu(d)=lambda(rd)` on squarefree `mu(d)` pieces | **PROVED** |
| scale partition creates a new physical arithmetic phase | **NO** |
| current Irving Type I retains cross-`ell` cancellation | **NO / primary proof has outer triangle** |
| Mellin repartition alone bypasses Type-I triangle | **NO** |
| terminal prime atom survives finite multiplicative refactorization | **inherited G774 + rederived consequence** |
| terminal physical divisor in exponent gap `(1/7,5/14)` | **NO / PROVED** |
| ideal square-root treatment of `L^6` entropy alone closes candidate endpoint | **NO in G859 comparison ledger** |
| G859-based unrestricted positive exponent | **`22/5`, comparison** |
| G859-based new-theorem benchmark | **gain `>27/5` logs, conditional comparison** |
| existing Vaughan--Irving/Mellin partition proves unrestricted beta=4/7 | **NO** |
| successor target | **pre-triangle residual-averaged terminal Type-I / reciprocal square function** |
| unrestricted `Omega(r)=7`, beta=4/7 | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Parent-facing statement

> **G911 coherent-scale endpoint audit.** At beta=4/7, replacing the positive `O(log^6 N)` residual-prime scale sum by a coherent dyadic/Mellin partition does not by itself recover the prescribed-window endpoint gain. The physical residual sign is constant `mu(r)=-1`; on literal squarefree Vaughan `mu(d)` subpieces one has the exact decomposition-blind identity `mu(r)mu(d)=lambda(rd)`. More decisively, Irving's primary Type-I proof applies an outer triangle in the grouped variable before its incomplete-reciprocal Weil estimate, so any cross-scale or cross-`ell` interference is erased if the argument ultimately returns to the same Type-I interface. G774's terminal prime atom also has a physical divisor gap: residual-only divisors are at most `N^(1/7)`, while any divisor using the giant prime is at least `N^(5/14)`, leaving no factor in the Irving Type-II safe interior. Thus another partition or finite multiplicative opening cannot close the unrestricted endpoint. The sharp successor is a new pre-triangle residual-averaged terminal Type-I / Mellin-square-function theorem which estimates the full `Omega(r)=7` reciprocal `r`-sum coherently. In the frozen G859 candidate normalization, merely replacing prescribed residual density by the unrestricted positive ledger worsens the endpoint from `L^(-8/5)` to `L^(22/5)`; a closing theorem would need `>L^(-27/5)` additional gain relative to that ledger. This numerical target is comparison-only. Unrestricted beta=4/7, whole U1 and Goldbach remain OPEN.

No Lean/lake. No push. All G911 writes are confined to `outputs/G911/`.
