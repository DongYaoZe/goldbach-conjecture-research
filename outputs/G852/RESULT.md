# G852 RESULT — uniform two-log removal for double Heath–Brown Goldbach boxes

Date: 2026-09-01  
Task: G852  
Durable session: `s_abaaed2bca6d7da7f6ba4dc6`

## Verdict

\[
\boxed{\textbf{PASS: THE DOUBLE-HEATH--BROWN TWO-LOG INTERFACE IS CLOSED AS A STANDALONE MODULE}}
\]

The specific defect isolated by G800/Route396 is repairable without changing any material exponent and without enlarging the Siegel–Walfisz or 1-bounded source classes.

If Heath–Brown's identity is applied separately to the two prime variables `r` and `q`, a fixed product box carries two weights

\[
(\log u)(\log v),
\]

where `u` is a distinguished factor from the `r` expansion and `v` is a distinguished factor from the `q` expansion. Put

\[
L:=\log(2x).
\]

For every `1<=u,v<=2x`, exactly

\[
\boxed{
(\log u)(\log v)
=L^2\int_0^1\int_0^1
\mathbf 1_{u>(2x)^s}\mathbf 1_{v>(2x)^t}\,ds\,dt.
}
\tag{0.1}
\]

Thus the two logarithms can be removed **before grouping the Heath–Brown coordinates**. On a dyadic/subinterval box, each new condition is merely a tail subinterval in one original factor coordinate. Minkowski/triangle inequality then costs at most `L^2`, while the arithmetic coefficients, Möbius signs, roughness, Siegel–Walfisz sequence, modulus weights, and one-count structure remain the same as in the corresponding log-free box.

The primary-source interval interfaces needed for this are genuinely available:

1. In Lichtman's proof of his well-factorable Type-II estimate, after the divisor-tail normalization he explicitly reduces to estimates **uniform over arbitrary intervals** `I_N subset [N,2N]` and `I_M subset [M,2M]` before applying the 1-bounded convolution proposition.
2. In Maynard's proof of Proposition 5.2, which is the source behind Lichtman's divisor-function-in-progressions endpoint, he explicitly reduces to **arbitrary intervals** `I_M`, `I_1`, `I_2`; the proof then states that the same argument handles a factor `log n_1` because it only changes the smooth weight. Therefore stripping both logs to the unweighted interval endpoint is source-compatible.

Consequently, if a log-free Bado box has a source estimate

\[
\mathfrak D(B)\ll_A \frac{x}{(\log x)^A}
\]

uniformly over the required subinterval refinements, then the same box with both Heath–Brown logarithms satisfies

\[
\boxed{
\mathfrak D_{\log\log}(B)
\ll_A (\log x)^2\frac{x}{(\log x)^{A+2}}
\ll_A \frac{x}{(\log x)^A}.
}
\tag{0.2}
\]

More generally, composing this with any fixed polylogarithmic restoration cost `(log x)^kappa` only requires asking the source theorem for saving exponent `A+kappa+2`. Since both relevant source theorems permit arbitrary `A`, the cost is harmless.

This closes **only** the two-log bookkeeping defect. It does not by itself close G800's separate small-`nu` Type-II endpoint defect or the Shiu/divisor-tail normalization repair, and it does not promote the full Bado Proposition 4.5 or the `(1+1.768)` claim.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Exact source of the two logarithms

Lichtman's primary source states the Heath–Brown identity in the form

\[
\Lambda(n)
=
\sum_{j=1}^k(-1)^j\binom{k}{j}
\sum_{\substack{n=n_1\cdots n_jm_1\cdots m_j\\m_i\le 2x^{1/k}}}
\mu(m_1)\cdots\mu(m_j)\log n_1.
\tag{1.1}
\]

Bado's relevant decomposition uses `k=3` separately on the two prime variables. Therefore, before any grouping, a generic product term is

\[
C_{j_+,j_-}
\Bigl(\prod_{i=1}^{j_+}\mu(m_{+,i})\Bigr)
\Bigl(\prod_{i=1}^{j_-}\mu(m_{-,i})\Bigr)
(\log n_{+,1})(\log n_{-,1}),
\tag{1.2}
\]

where

\[
C_{j_+,j_-}
=(-1)^{j_++j_-}\binom{3}{j_+}\binom{3}{j_-}.
\tag{1.3}
\]

There are at most six coordinates in each expansion and at most twelve in the product box. The two logarithms are attached to two distinct original coordinates, even if later grouping puts them in the same long convolution coefficient.

G800 correctly identified that replacing (1.2) by “at most one logarithmic factor” is not legal. G852 keeps both logarithms and removes them exactly.

**Classification:** source-audited input + exact bookkeeping.

---

## 2. The exact layer-cake identity

### Lemma 2.1 — one logarithm

For `1<=n<=2x`, let `L=log(2x)`. Then

\[
\boxed{
\log n
=L\int_0^1\mathbf 1_{n>(2x)^t}\,dt.
}
\tag{2.1}
\]

### Proof

The indicator equals one exactly when

\[
0\le t<\frac{\log n}{\log(2x)}.
\]

The measure of this interval is `log n/L`. Multiplying by `L` proves (2.1). For `n=1` both sides vanish. `square`

### Lemma 2.2 — two logarithms

For `1<=u,v<=2x`,

\[
\boxed{
(\log u)(\log v)
=L^2\int_{[0,1]^2}
\mathbf 1_{u>(2x)^s}\mathbf 1_{v>(2x)^t}\,ds\,dt.
}
\tag{2.2}
\]

This is the product of two instances of Lemma 2.1.

No approximation, smoothing error, discretization, or asymptotic argument occurs in (2.1)–(2.2).

**Classification:** proved lemma.

---

## 3. Boxwise transfer lemma

Let `B` be a fixed Heath–Brown box. Its original factor coordinates are

\[
z_1,\dots,z_R,
\qquad R\le 12,
\]

with each coordinate already restricted to a dyadic interval or a source-created subinterval. The box may also carry a fixed finite collection of monomial inequalities, roughness conditions, parent-product conditions, and the fixed Goldbach residue `N`.

Let `u=z_i` and `v=z_j`, `i!=j`, be the two distinguished log coordinates. For `s,t in [0,1]`, define `B_{s,t}` by replacing their intervals with

\[
I_u(s):=I_u\cap((2x)^s,\infty),
\qquad
I_v(t):=I_v\cap((2x)^t,\infty).
\tag{3.1}
\]

Each is again an interval or empty. Every other condition in `B` is unchanged.

Let `T_B` be the relevant linear discrepancy form before the final source norm, and let `||.||_S` denote any homogeneous subadditive source seminorm used here, including:

- a signed well-factorable modulus sum followed by absolute value;
- a sum over moduli of absolute discrepancies;
- a supremum over the allowed fixed residue followed by either of the above.

The finite Heath–Brown sums permit Fubini. Lemma 2.2 gives

\[
T_B[(\log u)(\log v)c]
=L^2\int_{[0,1]^2}T_{B_{s,t}}[c]\,ds\,dt.
\tag{3.2}
\]

Therefore Minkowski gives

\[
\boxed{
\bigl\|T_B[(\log u)(\log v)c]\bigr\|_S
\le
L^2\sup_{s,t\in[0,1]}
\|T_{B_{s,t}}[c]\|_S.
}
\tag{3.3}
\]

An integral average could be retained instead of the supremum; the supremum is merely the cleanest source-facing majorant.

For `m=0,1,2` logarithmic coordinates, the identical argument costs `L^m`.

**Classification:** proved lemma.

---

## 4. Why this preserves one-count and signs

Equation (2.2) is an identity **for each individual original Heath–Brown tuple**. It does not create a second arithmetic representation of that tuple. The integral mass attached to that tuple is exactly

\[
\frac{\log u}{L}\frac{\log v}{L},
\]

which restores its original weight once multiplied by `L^2`.

The coefficient

\[
(-1)^{j_++j_-}inom3{j_+}\binom3{j_-}
\prod_i\mu(m_{+,i})\prod_i\mu(m_{-,i})
\tag{4.1}
\]

is unchanged inside every `B_{s,t}`. In particular:

- no Möbius sign is converted into positivity by the log-removal identity;
- no sign is used twice;
- no Buchstab/sieve sign is created;
- no target averaging is introduced;
- the fixed adversarial even `N` is a passive residue parameter throughout.

Triangle/Minkowski is taken only when passing from the exact integral identity to the same positive discrepancy norm that the source theorem already estimates. No sign erased by that positive norm is reused later.

**Classification:** proved chronology statement.

---

## 5. Preservation of the source coefficient classes

The key design choice is:

\[
\boxed{\text{strip the logarithms before grouping and before source normalization.}}
\tag{5.1}
\]

This avoids the dangerous move of replacing a Siegel–Walfisz coefficient `alpha_n` by `alpha_n log n` and then asserting, without proof, that the same source hypothesis remains true.

### 5.1 Siegel–Walfisz short coefficient

If a distinguished log coordinate is the short/medium coordinate used as the source `alpha` variable, G852 does **not** modify the coefficient sequence. It retains the original arithmetic coefficient and realizes the log through the external tail interval (3.1).

The needed interval-uniform endpoint is present at proof level in Lichtman's source: after his divisor-tail reduction, the proof of the well-factorable Type-II proposition explicitly reduces to a target uniform over

\[
\mathcal I_N\subseteq[N,2N],
\qquad
\mathcal I_M\subseteq[M,2M].
\tag{5.2}
\]

Thus the tail is passed as an interval parameter of the source proof, not smuggled into the definition of the SW sequence.

So the SW certificate is exactly the same certificate as in the corresponding log-free box.

### 5.2 A log inside the long grouped coefficient

Suppose a log coordinate is one of several original factors later grouped into a long variable `v`. Impose its tail condition before grouping. The resulting grouped coefficient is another fixed convolution coefficient supported on a subset of the original representations.

Its absolute representation multiplicity is no larger than the same divisor-type envelope used for the log-free group. Therefore:

- the divisor exponent `B_0` does not increase;
- the coefficient remains independent of the running modulus;
- the separate Shiu/Lemma-4.1 tail reduction may be run with the same class of bound;
- after the usual normalization, the coefficient is again 1-bounded.

If both logarithms land in the same long group, the same conclusion holds with two constituent tail restrictions.

G852 does not re-prove G800's separate Shiu-tail repair; it proves that the two logs create no additional obstruction to that repair.

### 5.3 Normalized-log alternative

For any original factor coordinate,

\[
0\le \frac{\log n}{L}\le1.
\tag{5.3}
\]

Hence when a source coefficient has no SW requirement, one may equivalently absorb a normalized log into that coefficient without breaking 1-boundedness. The layer-cake form is preferred because it works uniformly for the SW-facing placement as well.

**Classification:** proved source-class preservation relative to the log-free box certificate.

---

## 6. Type-II branch in the Bado geometry

The Type-II branch singles out a medium Heath–Brown factor and groups the remaining coordinates into the complementary long coefficient. There are only the following placements of the two logs.

### Case A: the medium factor carries one log

Use Lemma 2.1 on that factor. Its tail becomes an external subinterval of the medium source variable. The arithmetic coefficient remains the same `1`/Möbius-type coefficient used in the log-free box, so no new SW assertion is needed.

The other log is treated in its original coordinate before the long variables are grouped. The resulting long coefficient remains divisor-bounded with the same fixed divisor exponent, then undergoes the ordinary source normalization.

### Case B: the medium factor carries no log

Both log coordinates lie among the variables grouped into the long coefficient. Apply Lemma 2.2 before grouping. Each `(s,t)` fiber produces another divisor-bounded long coefficient of the same class. The short SW coefficient is literally untouched.

### No third case

The two logarithms originate in the two disjoint Heath–Brown expansions, so they cannot both be weights on the same single medium coordinate.

Therefore the source-facing Type-II data after log stripping are exactly those of a log-free Bado box:

- same short scale and long scale;
- same modulus factorization;
- same roughness;
- same SW sequence;
- same 1-bounded normalized arrays;
- same fixed residue `N`;
- same exponent inequalities.

The only additional factor is `L^2` before the arbitrary-`A` logarithmic saving is restored.

**Classification:** proved application of Lemma 3.3 to the Type-II box architecture. This does not fix the separate small-`nu` range defect.

---

## 7. Complementary two-large-factor branch

The no-medium branch leaves two genuinely large factors and a small product `M=x^{O(epsilon)}`. The intended source endpoint is Lichtman's divisor-function-in-progressions proposition, which is based on Maynard's Proposition 5.2.

The bare displayed source statement explicitly allows one factor `log n_1`, not two. G852 does not infer a two-log theorem from that sentence. Instead it strips the logarithms and uses the **unweighted interval endpoint**.

### 7.1 Logs on the two large variables

Maynard's primary proof of Proposition 5.2 first applies the separation lemma and states that it suffices to prove the estimate uniformly for arbitrary

\[
\mathcal I_M\subseteq[M,2M],
\quad
\mathcal I_1\subseteq[N_1,2N_1],
\quad
\mathcal I_2\subseteq[N_2,2N_2].
\tag{7.1}
\]

This is exactly the endpoint required by (2.2). Tail restrictions in either large variable remain legal subintervals.

The source proof then notes that one `log n_1` is handled by a mild adjustment of the smooth function. We do not need even that extension: after G852 stripping, the endpoint is unweighted.

### 7.2 A log inside the small product

If one or both distinguished log coordinates are among the variables grouped into `m`, impose their tail restrictions before grouping. The resulting `alpha_m` is still bounded by the same fixed divisor function power. Proposition 3.2/5.2 permits such a divisor-bounded `alpha_m`.

Thus every placement of the two logs is covered by the same unweighted source endpoint.

**Classification:** proved application, with the interval robustness directly audited in the Maynard primary proof and the growing-residue uniformity supplied by Lichtman's source-facing version.

---

## 8. Compatibility with coupled range inequalities

Bado's double Heath–Brown boxes also carry parent-product and anatomy inequalities. Lichtman's separation lemma is designed for a fixed finite set of inequalities

\[
z_1^{a_1}\cdots z_R^{a_R}\le B.
\tag{8.1}
\]

It replaces them by a polylogarithmic collection of subinterval boxes plus an arbitrarily logarithmically small error, uniformly in the residue.

G852 commutes with this operation:

1. first separate the existing coupled inequalities into source-legal subinterval boxes;
2. on each resulting box use (2.2), which only intersects two coordinate intervals with tails;
3. or reverse the order: the tail conditions are themselves one-coordinate inequalities and may be added to the finite inequality list.

Either order changes only a fixed logarithmic exponent. There is no material-length restoration.

For double `k=3` Heath–Brown there are at most `R=12` original factor coordinates. Hence every subdivision/separation entropy appearing here is a fixed power of `log x`, never `x^c`.

**Classification:** proved compatibility with the source separation lemma.

---

## 9. Fixed logarithmic restoration ledger

Let `kappa_box` denote the total exponent of all **pre-existing** polylogarithmic box restoration operations: dyadic subdivisions, separation of the finitely many coupled inequalities, frozen Buchstab subintervals, and similar fixed-dimensional bookkeeping.

The two-log module adds exactly two powers:

\[
\boxed{
\kappa_{\rm total}=\kappa_{\rm box}+2.
}
\tag{9.1}
\]

If the source theorem is asked for

\[
\frac{x}{(\log x)^{A+\kappa_{\rm box}+2}},
\tag{9.2}
\]

then after restoring all boxes and both logs the final error is

\[
\ll\frac{x}{(\log x)^A}.
\tag{9.3}
\]

Both relevant source estimates are stated for every `A>0`, so (9.2) is legal.

This is the precise sense in which the double-log repair costs only a **fixed logarithmic power**.

No attempt is made to assign a fake universal numerical value to `kappa_box`, because it depends on which already-fixed Bado partition/separation package is composed with the lemma. The new contribution of G852 itself is exactly `+2`.

---

## 10. Fixed-target discipline

No step averages the Goldbach target.

For each fixed adversarial even `N`, the discrepancy residue remains `a=N`. The parameters `s,t` in (2.2) are integration variables controlling factor intervals, not target variables. The source residue uniformity is invoked exactly as in the corresponding log-free Bado boxes.

In particular, G852 does not turn a fixed-`N` theorem into an average-`N` theorem or vice versa.

---

## 11. Primary-source audit and current status

### 11.1 Lichtman

Directly inspected primary source:

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv `2309.08522`.

Local source bundle:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

The source statements directly checked include:

- the Siegel–Walfisz definition;
- Heath–Brown identity with exactly one `log n_1` per application;
- divisor-function-in-progressions proposition and its one-log extension;
- separation of inequalities into subintervals;
- the cutoff-preserves-SW lemma;
- the 1-bounded lower convolution proposition;
- the proof-level reduction of the Type-II theorem to arbitrary `I_N,I_M`.

A fresh arXiv status check on 2026-09-01 shows the record still lists only `v1`, submitted 30 Aug 2023. No later arXiv revision is displayed. No correction/withdrawal was surfaced in the targeted status check.

### 11.2 Maynard

Directly inspected primary author source:

James Maynard, *Primes in arithmetic progressions to large moduli II: Well-factorable estimates*, arXiv `2006.07088v1`.

The exact proof of Proposition 5.2 was inspected. It explicitly:

1. removes the large divisor-bounded `m` tail;
2. applies separation to reduce to arbitrary subintervals `I_M,I_1,I_2`;
3. smooths the two large rough variables;
4. notes that a `log n_1` factor only changes the smooth weight.

The arXiv submission history currently lists only `v1` (12 Jun 2020). The work is now published in *Memoirs of the American Mathematical Society* **306** (1543), 2025; the current AMS publication record lists product `MEMO/306/1543`. No correction or withdrawal surfaced in the targeted current-status search.

G852 uses Maynard only to audit the interval robustness of the divisor-function endpoint; the growing fixed-residue uniformity needed by Bado is taken from Lichtman's source-facing version, not silently imported from Maynard's fixed-residue convention.

---

## 12. Dependency chronology

The G852 task explicitly warned that G824 and G830 were unfinished at dispatch.

At G852's dependency gate on 2026-09-01:

- `G824/RESULT.md` had become read-only and its `RESULT.sha256` matched. Hash: `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.
- `G830/RESULT.md` existed but was not read-only and had no `RESULT.sha256`; therefore G830 was **not** admitted as positive evidence.
- G850 and G851 had no `RESULT.md` at the gate and were not used.

G824 is unrelated to the proof of this log-removal lemma and was not needed positively despite being eligible. G830/G850/G851 were not used.

The frozen hostile predecessor actually used for problem identification was G800:

`outputs/G800/RESULT.md`

SHA-256:

`3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5`.

G799 was used only as a navigation/checking aid before the primary sources were independently re-opened; the positive theorem facts in G852 are based on the directly inspected primary sources above.

During source navigation, `literature/maynard_2006.08250_source.tar` was initially inspected because it contains analogous divisor/interval machinery. It is Maynard's distinct *Uniform residue classes* paper, not the JM2 paper cited by Lichtman for Proposition 5.2. It was therefore quarantined and **not used positively**. The exact JM2 Proposition 5.2 statement and proof were then read directly from primary arXiv `2006.07088`, including the arbitrary-`I_M,I_1,I_2` reduction and the one-log smooth-weight remark.

---

## 13. Finite diagnostic

`outputs/G852/CHECKER.py` is dependency-free and diagnostic only. It verifies:

- exact two-log layer-cake reconstruction on random finite complex sums by integrating the exact breakpoint step function;
- the Minkowski inequality for a toy source seminorm `sum_q |F_q|`;
- `0<=log n/log(2x)<=1` on the full test range;
- intersection of a factor interval with a layer-cake tail is again an interval or empty.

Output:

```text
G852 CHECKER PASS
two-log exact layer-cake random cases=100
source-seminorm Minkowski random cases=80
max reconstruction error= 6.382240250356295e-13
normalized-log 1-bounded check through 20000
tail-subinterval closure cases=1000
```

These finite tests support implementation sanity only; the actual lemma is the exact identity (2.2) plus Minkowski.

---

## 14. What G852 closes and what it does not

| Item | G852 status |
|---|---|
| Double HB creates two logs | **PROVED/source-audited** |
| Exact removal of both logs by tail integrals | **PROVED** |
| New cost from the two-log module | **exactly `(log x)^2`** |
| Uniformity over Bado dyadic/subinterval boxes | **PROVED from box closure + source interval endpoints** |
| SW coefficient must be multiplied by `log` | **NO / avoided** |
| SW certificate of log-free short factor is changed | **NO** |
| 1-bounded normalized class is enlarged | **NO** |
| Long divisor exponent increases because of logs | **NO** |
| Coupled-inequality separation remains polylogarithmic | **YES** |
| Fixed adversarial target preserved | **YES** |
| HB one-count preserved | **YES** |
| Möbius/sign chronology preserved | **YES** |
| G800 small-`nu` Type-II endpoint repaired here | **NO** |
| G800 Shiu/divisor-tail lemma fully re-proved here | **NO** |
| Bado Proposition 4.5 fully certified | **NO** |
| Bado `(1+1.768)` promoted | **NO** |
| Goldbach proved | **NO** |

---

## 15. Provenance hashes

```text
fc3dcb94c93725db96d82862525540b785cb4fe59b768080e3bc0123c1bc4e76  tasks/G852.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5  outputs/G800/RESULT.md
728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045  outputs/G824/RESULT.md
008309f922ac73f2e2647e9f5f3be5e824c7e72f182e231238e28ec71a458b03  outputs/G799/RESULT.md
a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f  literature/lichtman_2309.08522_source.tar
```

G824's hash is recorded only to document the task-mandated dependency chronology; it is not a mathematical input to G852.

---

## Bottom line

The two logarithms are not a new analytic obstruction. The correct repair is not to pretend one of them is absent and not to multiply the SW coefficient by an un-audited log weight. Keep both, use the exact identity

\[
\log u\log v
=\log^2(2x)
\int_{[0,1]^2}
1_{u>(2x)^s}1_{v>(2x)^t}\,dsdt,
\]

and apply the already-needed source theorem uniformly to the resulting tail-subinterval boxes. This leaves every arithmetic coefficient class unchanged and charges exactly two logarithmic powers, absorbable by the arbitrary-`A` savings of the Lichtman/Maynard endpoints.

Therefore the **G800 double-log defect is closed as a standalone module**.

The remaining Bado repair gate must still settle its other modules independently.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
