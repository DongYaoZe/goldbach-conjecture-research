# G877 TRACE — arithmetic compression audit for the G844 physical prime Fourier vectors

Date: 2026-09-01  
Logical session: `s_d5bdbf7907f8054894796804`

## 0. Assignment and protocol boundary

Task: `tasks/G877.md`, SHA-256

`9235ca51aadf6547460c28567f83edf86dddbce705ce303cae2a78879cfc61e1`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Objective: determine whether the actual smooth prime Fourier vectors exposed by frozen G844 can be compressed, before positivity, into a bounded-complexity Blomer--Pascadi-admissible family using prime arithmetic, Vaughan decompositions, multiplicative inverses, sparsity or uncertainty; otherwise prove a no-go.

Hard rules maintained throughout:

- fixed adversarial even `N`; no almost-all or target averaging;
- preserve physical Möbius/kappa/root-number/one-count chronology;
- no sign is reused after a positive norm;
- no Lean/lake;
- no push;
- writes only under `outputs/G877`;
- finite/diagnostic calculations are not promoted to infinite proof.

## 1. Dependency gate

The packet singled out G824 and G830 because both were unfinished at dispatch.

Disk recheck at G877 gate:

### G824

`outputs/G824/RESULT.md`

SHA-256:

`728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.

At the gate:

- Windows read-only: YES;
- `RESULT.sha256`: present and exactly matching.

Therefore G824 had become frozen/hash-valid before G877's positive dependency gate. It was allowed if needed. The core G877 proof does not require it.

### G830

`outputs/G830/RESULT.md`

SHA-256 at inspection:

`87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`.

At the gate:

- Windows read-only: NO;
- `RESULT.sha256`: MISSING.

Therefore G830 was not positive evidence for G877 and is not used mathematically below.

### Frozen controlling inputs

`outputs/G844/RESULT.md`

SHA-256:

`1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94`.

Read-only and sidecar-matched.

`outputs/G829/RESULT.md`

SHA-256:

`ce1541a2dfbce4e910de0403c08c0db7ee8b090e0d41c125b1708e9c1af67dc7`.

Read-only and sidecar-matched. Used only as a comparison with a different reciprocal-prime transform.

Other frozen ancestry read for scale/sign context included G791 and G789.

## 2. G844 exact object reconstructed

G844 proved the centered incidence identity

\[
B_{d,C}(u,v)
=d^{-2}\sum_{a,b\bmod d}
\widehat u(a)\widehat v(b)K^\circ_{d,C}(a,b),
\]

where

\[
K^\circ_{d,C}(a,b)
=S(a,Cb;d)-\frac{c_d(a)c_d(b)}{\phi(d)}.
\]

It also proved exactly

\[
\|K^\circ_{d,C}\|_{op}=d,
\]

with nonzero singular value `d` of multiplicity `phi(d)-1`.

The physical vectors are prime-supported vectors on smooth/dyadic intervals of length `asymp P`, with

\[
d\asymp Q,
\qquad
P=Q^{\beta+o(1)},
\qquad
4/7<\beta<7/12.
\]

Thus `P/d -> 0`.

G844 already showed that positive block restoration defeats the current BP gain. G877's narrower question is whether the actual prime vectors can be proved to lie in a much smaller additive-frequency subspace before that positivity occurs.

## 3. First uncertainty route: prime cyclic groups

The first hostile route was to use a sharp uncertainty principle.

Primary comparison source checked:

Terence Tao, *An uncertainty principle for cyclic groups of prime order*, arXiv:math/0308286.

The current arXiv record was available on 2026-09-01. Its primary abstract states

\[
|supp(f)|+|supp(\widehat f)|\ge p+1
\]

for nonzero functions on `Z/pZ`.

For a prime modulus this would already imply that a prime-supported physical vector with at most `O(P/log P)` nonzero entries has Fourier support `p-o(p)`.

Problem: the hard G844 incidence modulus is not uniformly prime. Restricting the proof to a prime-modulus subfamily would not be a theorem for the actual full physical family. A composite-modulus extension was needed.

## 4. Second uncertainty route: general finite abelian group

Primary comparison source checked:

Roy Meshulam, *An uncertainty inequality for finite abelian groups*, arXiv:math/0312407.

Its primary abstract gives, for consecutive divisors `d1<d2` around time support size `k`,

\[
|supp(\widehat f)|
\ge
\frac{n(d_1+d_2-k)}{d_1d_2}.
\]

This is useful in some divisor geometries but can weaken substantially when the group order has divisors near `k`. It does not by itself give an almost-full support theorem uniformly for the squarefree composite moduli in G844.

At this stage a generic uncertainty-principle-only proof was not sufficient.

## 5. Decisive exact observation: physical interval localization

The actual vector has more structure than generic sparsity: all its nonzero coefficients lie inside one **nonwrapping integer interval of width `O(P)<d`**.

Let the cell interval be

\[
I=[m,m+L_0]\cap\mathbb Z,
\qquad L_0\ll P<d.
\]

For any nonzero physical coefficient vector `u` supported inside `I`, define

\[
F(z)=\sum_{x\in I}u_x z^{x-m}.
\]

Then `F` is a nonzero ordinary complex polynomial with

\[
\deg F\le L_0.
\]

The complete additive DFT is

\[
\widehat u(a)
=\sum_xu_xe_d(-ax)
=e_d(-am)F(e_d(-a)).
\]

As `a` runs mod `d`, the points `e_d(-a)` are `d` distinct roots of unity. Since `F` has at most `L_0` distinct roots,

\[
|\{a:\widehat u(a)=0\}|\le L_0,
\]

hence

\[
\boxed{|supp(\widehat u)|\ge d-L_0\ge d-O(P).}
\]

This is exact, elementary, and works for **all moduli**. It is stronger here than Tao/Meshulam because it exploits the physical interval width, not only support cardinality.

Checks made against possible loopholes:

1. Prime restriction: irrelevant to the proof; arbitrary coefficient zeros inside the interval only lower the polynomial's number of nonzero monomials, not its degree.
2. Unit mask: setting coefficients to zero at primes failing `(p,d)=1` still leaves support inside the same interval.
3. Complex weights: allowed; the root-count theorem is over `C`.
4. Smooth localizer: changes coefficients only; it does not enlarge degree.
5. Modulus composite: irrelevant; distinct `d`th roots remain distinct.
6. Wrap-around: absent for sufficiently large `N` because `L_0=O(P)=o(d)` on every fixed M2 cell. A shifted interval is handled by the harmless factor `e_d(-am)`.
7. Zero physical vector: trivial cell and irrelevant; lemma is stated for nonzero cells.

This became the controlling exact no-go.

## 6. Exact BP block count

Assume an exact decomposition

\[
\widehat u=\sum_{j=1}^K\alpha^{(j)}
\]

with each `alpha^(j)` supported on an additive-frequency interval of length at most `L_BP`.

Then

\[
supp(\widehat u)\subseteq\bigcup_j supp(\alpha^{(j)}),
\]

so

\[
K L_{BP}\ge d-O(P).
\]

### Physical-width target

For `L_BP\asymp P=d^{beta+o(1)}`,

\[
K\gg d/P=d^{1-\beta-o(1)}.
\]

Across the M2 strip this is at least roughly `d^(5/12)` and reaches `d^(3/7)` near the lower edge.

Thus bounded/polylog/`d^{o(1)}` exact compression is impossible.

### Fixed-saving balanced BP target

Primary positive source:

Valentin Blomer and Alexandru Pascadi,
*Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, 27 July 2026.

Local primary TeX:

`literature/blomer_pascadi_2607.24311/main.tex`

SHA-256:

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The theorem's balanced factor is

\[
L^{1/8}d^{-3/32}
+L^{5/16}d^{-3/16}
+L^{2/3}d^{-7/18}.
\]

Current arXiv record was rechecked on 2026-09-01 and still lists the submitted 27 July 2026 version; no withdrawal/correction superseding the statement was found.

If a block must save `d^{-delta}`, the mandatory third term gives

\[
L_{BP}\le d^{7/12-3\delta/2+o(1)}.
\]

Therefore

\[
K\gg d^{5/12+3\delta/2-o(1)}.
\]

Even using blocks as long as the fixed-saving BP range permits does not make the exact decomposition bounded-complexity.

## 7. Vaughan / Heath-Brown decomposition audit

Question: could a fixed-log Vaughan decomposition itself yield a bounded set of additive-frequency blocks?

Answer: no exact support consequence.

A Vaughan/Heath-Brown identity decomposes the coefficient sequence linearly into Type-I/II arithmetic convolutions. After additive DFT, this becomes a fixed-log sum of transformed convolution pieces, but each piece can still be nonzero at essentially every additive frequency. No identity forces the DFT support of the final physical vector into short intervals.

Moreover the exact polynomial lemma applies to the final physical vector independently of its arithmetic derivation. Thus no exact Vaughan reassembly can contradict the block-count lower bound.

Classification: useful for pointwise estimates; no exact additive-frequency compression.

## 8. Prime distribution / major-minor audit

Question: could strong prime exponential-sum estimates make most frequency blocks unnecessary?

For **exact** compression, no: small is not zero. The polynomial lemma says at least `d-O(P)` coefficients are nonzero, even if many are tiny.

For **approximate** compression, this question remains meaningful and requires a norm ledger.

## 9. Approximate compression norm ledger

Let

\[
\widehat u=U+r,
\qquad
\widehat v=V+s.
\]

From G844,

\[
B=d^{-2}\langle\widehat u,K^\circ\widehat v\rangle,
\qquad
\|K^\circ\|_{op}=d.
\]

Parseval gives

\[
\|\widehat u\|_2=\sqrt d\|u\|_2.
\]

If

\[
\|r\|_2\le\epsilon_u\|\widehat u\|_2,
\qquad
\|s\|_2\le\epsilon_v\|\widehat v\|_2,
\]

then the terms containing tails are bounded by

\[
O((\epsilon_u+\epsilon_v+\epsilon_u\epsilon_v)\|u\|_2\|v\|_2).
\]

Therefore if the compressed component is to be controlled with a fixed BP power `d^{-delta}`, a generic operator-norm restoration of the tail requires

\[
\epsilon_u,\epsilon_v\le d^{-\delta+o(1)}.
\]

This is the correct approximate-compression interface.

Consequences:

- `log^{-A}` relative `L^2` leakage is not enough for fixed `delta`;
- pointwise logarithmic minor-arc bounds are not enough merely by summing over `asymp d` frequencies;
- a valid approximation theorem must be power-accurate in the **same `L^2` norm** that feeds G844's exact operator.

G877 does not prove that such a theorem is impossible. It proves that this, rather than exact sparsity, is what a surviving compression route would have to establish.

## 10. Restriction-theory comparison

Primary comparison source checked:

Ben Green and Terence Tao,
*Restriction theory of the Selberg sieve, with applications*, arXiv:math/0405581.

The current primary record/text was accessible on 2026-09-01. Its introduction/Theorem 1.1 gives prime(-tuple) exponential-sum `L^p` bounds for fixed `p>2`, and the text explicitly notes that the corresponding statement is expected to fail logarithmically at the endpoint `p=2`.

This is not a defect in the paper. It shows that a standard `p>2` restriction theorem is not already the local power-accurate `L^2` projection theorem required by the G844 compression interface.

No claim was made that Green--Tao proves a lower bound against every possible chosen union of frequency intervals; it is comparison-only evidence about the missing norm endpoint.

## 11. Multiplicative-inverse / G829 comparison

Frozen G829 proves a different coherent mechanism: after expanding the reduced-frequency primitive character and contracting the complete kernel, a reciprocal-prime sum can gain a small fixed power on certain divisor components before the reduced-frequency vector is restored.

That theorem:

- is exact and useful;
- deletes a new thin active collar;
- still fails on the near-full active face because its exponent is much smaller than the material `H` exponent;
- does **not** state that `widehat u(a)` from G844 is `L^2`-concentrated on few additive-frequency intervals.

Therefore G829 cannot be relabeled as G877 compression without a new transform-equivalence/reassembly theorem.

## 12. Sign chronology

The exact polynomial/support proof is coefficientwise and occurs before any positive norm. It does not use:

- `mu(d)` across moduli;
- descendant Möbius signs;
- kappa signs;
- root-number phases;
- a one-count selector as cancellation.

Thus no physical sign is spent or reused.

The approximate-tail estimate uses only the already-proved positive operator norm from G844. Once that norm is invoked, no sign is claimed afterward to recover the lost tail.

## 13. What was not proved

G877 explicitly does NOT prove:

1. that every approximate compression into few intervals is impossible;
2. that the actual prime vector has equidistributed Fourier energy;
3. a lower bound on the best few-block `L^2` approximation error;
4. a new prime pair-correlation theorem;
5. a cross-modulus Kloosterman theorem;
6. M2;
7. binary Goldbach.

The exact no-go concerns exact/support compression. Approximate compression survives only as a new power-accurate `L^2` theorem target.

## 14. Final theorem extracted

### G877 exact compression no-go

For every nonzero legal G844 physical prime vector supported on an integer interval of width `L_0=O(P)<d`,

\[
|supp(\widehat u)|\ge d-L_0.
\]

Hence any exact decomposition into `K` additive-frequency intervals of length `L_BP` satisfies

\[
K L_{BP}\ge d-L_0.
\]

In particular a physical-width `P` compression needs `K\gg d/P`, and a bounded/polylog exact compression into genuinely fixed-power-saving balanced BP blocks is impossible.

### Remaining approximate interface

A few-block approximation can be useful only if its discarded DFT tail has relative `L^2` norm `d^{-delta+o(1)}` (or if a new theorem treats that tail jointly before positivity). Existing checked Vaughan/pointwise/restriction inputs do not certify such a theorem.

## 15. Claim status

- exact interval-support Fourier lemma: `proved_lemma`;
- exact bounded/polylog BP compression: `refuted`;
- fixed-saving block-count exponent: `literature-dependent + proved consequence` from current BP primary source;
- Vaughan exact compression: `refuted as an identity-level inference`;
- universal approximate compression no-go: `open`;
- power-accurate approximate compression theorem: `open`;
- M2: `open`;
- Goldbach: `open`.

## 16. Output/provenance ledger before closeout

Expected final task-owned files:

- `outputs/G877/TRACE.md`;
- `outputs/G877/RESULT.md`;
- `outputs/G877/RESULT.sha256`.

No shared synthesis file was edited.
