# G802 — Bado singular-series and normalization audit

## Verdict

**REPAIR.** The central normalization comparison is correct: Bado's bad-semiprime coefficient and Runbo Li's published `D_{1,2}` lower bound are expressed in the **same unweighted representation-count normalization and the same `C(N)` convention**. I find no missing factor `2`, no ordered/unordered semiprime multiplicity error, and no extra prime-log weight in the coefficient comparison.

Two repairs are nevertheless required before this module can be treated as source-level certified:

1. **Appendix A prime-power removal is over-stated as written.** Its claim for an arbitrary discrepancy kernel merely bounded by `1` drops the outer modulus-weight sum when bounding the proper-prime-power support. That conclusion does not follow from boundedness of the kernel alone. For the actual congruence discrepancy there is a plausible and standard repair using divisor support plus `1/phi(d)` summability (and, in the Buchstab transfer, the corresponding `ell d` divisor ledger), but that repair is not written in the preprint and is not imported here as an already-proved theorem.
2. **Literal `Omega(1)` endpoint.** Bado rewrites `D_{1,2}` as `#{p : Omega(N-p)<=2}`. Under the standard convention `Omega(1)=0`, this can include `N-p=1`, whereas Lemma 3.1 says every counted complement is prime or a product of two primes. This affects at most one `p` and is asymptotically harmless; require `N-p>=2`, use Li's `P_2` convention literally, or subtract `O(1)`.

Thus the answer to the task's central question is:

> **Yes, after those repairs, the two main terms are normalized on exactly the count needed for the one-count subtraction.** Bado's `B_a(N)` is a once-counted subset of the semiprime branch of Li's unweighted `D_{1,2}(N)`, and both main terms carry `C(N)N/(log N)^2` with the same `C(N)`.

This audit does **not** certify Bado's distribution-transfer proposition, Heath–Brown coverage, Buchstab sign chronology, or numerical inequality. Those are separate Wave34 tasks. Bado's claimed `(1+1.768)` remains a `candidate_breakthrough`, not verified literature. Goldbach remains OPEN.

---

## 1. Primary sources and status used

### Runbo Li

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, **Mathematical Reports** 28(78), nos. 1–2 (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Primary author PDF and the journal record were checked. Li defines `P_r` as an integer with at most `r` prime factors counted with multiplicity and

\[
D_{1,2}(N)=\#\{p\le N: p\text{ prime},\ N-p=P_2\}.
\]

He defines

\[
C(N)=\prod_{\substack{\ell\mid N\\ \ell>2}}\frac{\ell-1}{\ell-2}
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\tag{1.1}
\]

and proves, for every sufficiently large even `N`,

\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}.
\tag{1.2}
\]

The final proof gives first `4D_{1,2} >= 7.8912 C(N)N/log^2 N` and then divides by `4`. A targeted current-status check on 2026-09-01 found the published article and no correction/retraction notice. This theorem is a legitimate `literature` input for the normalization comparison.

### Idriss Olivier Bado

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

The author-uploaded full text was read directly. It is a very recent preprint, not promoted here to peer-reviewed literature. A targeted status check did not locate a correction/withdrawal notice; absence of such a notice is not mathematical validation.

Bado quotes the same Li lower bound and prints exactly the same formula (1.1) for `C(N)`.

---

## 2. Exact count ledger: `D_{1,2}` versus `B_a`

Fix throughout one adversarial sufficiently large even integer `N`.

Bado defines, for `1<a<2`, an `a`-bad representation by

\[
N=p+rq,\qquad p,r,q\in\mathbb P,\qquad r\le q,\qquad r>q^{a-1},
\tag{2.1}
\]

and lets `B_a(N)` be the number of such representations.

For any prime `p` for which `m=N-p` has exactly two prime factors counted with multiplicity, there is a **unique nondecreasing factorization**

\[
m=rq,\qquad r,q\in\mathbb P,\quad r\le q.
\tag{2.2}
\]

Therefore the map

\[
(p,r,q)\mapsto p
\]

is injective on Bado's bad triples, and its image is exactly the bad subset of the semiprime branch of `D_{1,2}`. There is no factor `2` from `(r,q)` versus `(q,r)`.

### Distinct prime factors

If `m=rq` with `r<q`, the unordered semiprime has two ordered factorizations, but Bado keeps only `r<=q`. It is counted once, exactly as Li counts the corresponding prime `p` once.

### Prime-square complements

If `m=r^2`, the factorization with `r<=q` is still unique. It is counted once. No half-weight or doubling is appropriate. Since `a<2`, `r=r` satisfies `r>r^{a-1}` for `r>1`, so a square complement belongs to the bad semiprime branch when it falls in the analytic range. Such squares lie at the diagonal `rho=1/2+o(1)` after the small-product reduction and are absorbed by Bado's separately treated endpoint band. They are **physical semiprimes**, not the “prime-power contamination” that occurs when removing von Mangoldt weights in Appendix A; those two issues must not be conflated.

### Prime complements

If `N-p=q` is prime, it belongs to `D_{1,2}` but not to `B_a`. Bado writes it as `1*q` for the target proposition, so it is automatically good. This is exactly the desired one-count architecture: only bad semiprimes are subtracted from the larger `p+P_2` count.

### The `1` endpoint repair

Bado writes

\[
D_{1,2}(N):=\#\{p\in\mathbb P:p<N,\ \Omega(N-p)\le2\}.
\tag{2.3}
\]

With the usual `Omega(1)=0`, a prime `p=N-1` would satisfy (2.3), although `N-p=1` is neither prime nor a product of two primes. Hence the literal sentence in Lemma 3.1 is false for that isolated endpoint unless `P_2` is understood to mean an integer at least `2`.

Repair any one of the following ways:

- define `D_{1,2}` using Li's `P_2` convention with `N-p>=2`;
- put `2<=N-p` in (2.3); or
- replace `D_{1,2}` by `D_{1,2}+O(1)` at this bridge.

Because the final coefficient gap is multiplied by `N/log^2 N`, an `O(1)` correction cannot affect the sufficiently-large-`N` comparison.

---

## 3. Singular-series convention: exact derivation of `C(N)`

Bado's Goldbach sieve local density for an odd prime `ell` not dividing `N` is

\[
g(\ell)=\frac1{\ell-1}.
\tag{3.1}
\]

This can be derived directly. In the relevant prime-pair boxes, `r` and `q` are nonzero modulo `ell`. Among the `(ell-1)^2` pairs of nonzero residue classes, the congruence

\[
rq\equiv N\pmod\ell
\]

has exactly `ell-1` solutions when `ell` does not divide `N`, hence density `1/(ell-1)`. If `ell|N`, then `rq≡0 (mod ell)` has no solution with both residues nonzero, so the bad local class is absent and the corresponding sieve factor is omitted.

Thus

\[
V_N(z)=\prod_{\substack{2<\ell<z\\ \ell\nmid N}}
\left(1-\frac1{\ell-1}\right).
\tag{3.2}
\]

For each odd prime,

\[
1-\frac1{\ell-1}
=\frac{\ell-2}{\ell-1}
=\left(1-\frac1\ell\right)
 \left(1-\frac1{(\ell-1)^2}\right).
\tag{3.3}
\]

Mertens' theorem gives

\[
\prod_{2<\ell<z}\left(1-\frac1\ell\right)
\sim \frac{2e^{-\gamma}}{\log z}.
\tag{3.4}
\]

Removing from (3.2) every odd `ell|N` divides out `(ell-2)/(ell-1)`, hence multiplies by `(ell-1)/(ell-2)`. Combining (3.3)–(3.4),

\[
V_N(z)=\left(2e^{-\gamma}+o(1)\right)\frac{C(N)}{\log z},
\tag{3.5}
\]

where `C(N)` is exactly (1.1).

This independently reproduces Bado's equation (7) and Li's convention. In the common Hardy–Littlewood convention the binary Goldbach singular series is `2C(N)`. That fact creates **no missing factor two here**: Li's theorem (1.2) and every Bado coefficient being compared with `1.9728` are both intentionally written with `C(N)`, not with `2C(N)`.

The prime `2` is also consistent. In the interior bad-semiprime ranges `r,q` are large odd primes and `N` is even, so `N-rq` is odd. There is no `2`-sieving loss; the factor `2` in (3.4) is exactly the standard omission of the prime `2` from Mertens' product.

---

## 4. Why Bado's local coefficient is `4/L`, not `2/L` or `8/L`

Let a short bad-factor block have

\[
r\asymp N^\rho,\qquad L=1-\rho,
\]

and let `X_rho` be the unsifted mass of prime pairs `(r,q)` in that block. Bado's Lemma 3.5 gives

\[
dX_\rho=(1+o(1))\frac{N}{\log N}
\frac{d\rho}{\rho(1-\rho)}.
\tag{4.1}
\]

This `X_rho` is already an **unweighted prime-pair count**. Away from the diagonal, `rho<1/2-delta` implies `q>r` for all sufficiently large `N`, so the `r<=q` ordering is automatic and no symmetry factor is hidden in (4.1).

For the baseline upper sieve, take the final primality sifting threshold `z=N^{1/2}` and baseline level `D=N^{L-o(1)}`. Then the linear-sieve parameter is

\[
s=\frac{\log D}{\log z}=2L+o(1).
\]

In the relevant range the standard upper function is

\[
F(s)=\frac{2e^\gamma}{s},
\]

while (3.5) at `z=N^{1/2}` gives

\[
V_N(N^{1/2})=(4e^{-\gamma}+o(1))\frac{C(N)}{\log N}.
\]

Hence

\[
V_N(N^{1/2})F(2L)
=\left(\frac4L+o(1)\right)\frac{C(N)}{\log N}.
\tag{4.2}
\]

This is Bado's baseline coefficient. The factors are fully accounted for:

- `2` from omitting the prime `2` in Mertens;
- another `2` because `log(N^{1/2})=(1/2)log N`;
- `e^{-gamma}` cancels `e^{gamma}` in the sieve function;
- no `(r,q)` ordering factor remains.

The improved local proposition replaces `4/L` by

\[
\frac4L-\Delta(L),
\tag{4.3}
\]

without changing the `C(N)X_rho/log N` normalization.

---

## 5. Global coefficient and independent reconstruction of `K_0(a)`

Bado's location lemma puts every non-small `a`-bad semiprime into

\[
\rho\ge\tau(a)-O\left(\frac{\log\log N}{\log N}\right),
\qquad
\tau(a)=\frac{a-1}{a},
\tag{5.1}
\]

with `rho<=1/2`. Multiplying the local upper coefficient (4.3) by (4.1) gives the global coefficient

\[
K(a)=\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho,
\tag{5.2}
\]

so that, subject to the analytic transfer and de-weighting inputs,

\[
B_a(N)\le (K(a)+o(1))C(N)\frac{N}{\log^2N}.
\tag{5.3}
\]

Deleting the correction `Delta` gives the independently checkable baseline

\[
K_0(a)=4\int_{\tau(a)}^{1/2}
\frac{d\rho}{\rho(1-\rho)^2}.
\tag{5.4}
\]

Use

\[
\frac1{\rho(1-\rho)^2}
=\frac1\rho+\frac1{1-\rho}+\frac1{(1-\rho)^2}.
\]

An antiderivative is

\[
\log\rho-\log(1-\rho)+\frac1{1-\rho}.
\]

At `rho=1/2` it equals `2`; at `tau=(a-1)/a` it equals `log(a-1)+a`. Therefore

\[
\boxed{K_0(a)=4(2-a-\log(a-1)).}
\tag{5.5}
\]

For `a=221/125=1.768`,

\[
\tau(a)=\frac{96}{221}=0.4343891402\ldots,
\]

and diagnostically

\[
K_0(a)=1.9838621833\ldots,
\qquad K_0(a)-1.9728=0.0110621833\ldots.
\]

The decimal evaluation is diagnostic only; (5.5) is exact algebra. It confirms that the ordinary baseline sieve narrowly misses Li's `1.9728` coefficient, so Bado's claimed Buchstab correction must save a little more than `0.01106` in this same normalization. G802 does not re-certify the separate rational-rectangle inequality proving that saving; that belongs to G803.

---

## 6. Log-weight ledger

There are three logically distinct kinds of logarithms in the argument.

### 6.1 Prime densities inside `X_rho`

The PNT evaluation of the unweighted prime pairs `(r,q)` gives (4.1), contributing one global `1/log N` after integrating the two prime densities in the hyperbolic region. This is already built into `X_rho`.

### 6.2 Sifting `N-rq` to a prime

The Goldbach sieve product (3.5) and linear-sieve function contribute the second `1/log N`, yielding the scale

\[
C(N)N/\log^2N.
\]

### 6.3 Von Mangoldt weights in the distribution theorem

The distribution transfer is first proved for `Lambda(r)Lambda(q)`. Bado's Appendix A applies two-dimensional Abel summation with `1/log r` and `1/log q`, converting this to

\[
\frac{\Lambda(r)\Lambda(q)}{\log r\log q}.
\tag{6.1}
\]

On genuine primes this equals `1`. Thus, **if proper prime powers are rigorously removed**, the distribution theorem feeds an unweighted prime-pair count. There is no residual factor `log r`, `log q`, or `log N` that must multiply `K(a)` before comparison with Li.

Consequently the displayed objects

\[
B_a(N)\quad\text{and}\quad D_{1,2}(N)
\]

are both raw representation counts indexed once by the Goldbach prime `p`, not logarithmically weighted counts.

---

## 7. Prime-power contamination: the substantive repair

This is the one normalization-adjacent point where the preprint's written proof is not sufficient.

Appendix A states a generic principle. Let `E(u,v;d)` be **any** discrepancy kernel bounded by `1` and suppose a von-Mangoldt-weighted, `d`-weighted discrepancy estimate is available. After Abel summation it notes that proper prime powers in `(R,2R]` and `(Q,2Q]` number

\[
O(R^{1/2})\quad\text{and}\quad O(Q^{1/2}),
\]

and then claims all terms with at least one proper prime power are

\[
O\bigl((R^{1/2}Q+RQ^{1/2})(\log N)^{O(1)}\bigr).
\tag{7.1}
\]

### Why (7.1) does not follow from the stated hypotheses

The expression being controlled still contains the outer modulus sum

\[
\sum_d \lambda_d E(u,v;d).
\]

From only `|E|<=1`, absolute values give a factor such as `sum_d |lambda_d|`; boundedness of `E` does not make this factor polylogarithmic. Thus the displayed counting argument silently discards the modulus-weight ledger. For a generic bounded kernel the claim is false.

This is not merely stylistic: Proposition 4.5 explicitly invokes Appendix A to remove `Lambda(r)Lambda(q)` after the double Heath–Brown transfer.

### A repair tailored to the actual congruence kernel

The actual kernels are not arbitrary. They have the arithmetic form, schematically,

\[
E(u,v;m)=1_{uv\equiv N\pmod m}
-\frac{1_{(uv,m)=1}}{\varphi(m)},
\tag{7.2}
\]

with `m=d` in the baseline or `m=ell d` after a Buchstab prime is exposed. On the physical ranges the sieve weights are bounded/well-factorable (or divisor-bounded after decomposition).

For `uv-N != 0`, the congruence part in (7.2) forces

\[
m\mid uv-N,
\]

so the absolute modulus multiplicity is controlled by a divisor function, `N^{o(1)}`, rather than by the full level. The expected part is controlled by sums of the shape

\[
\sum_{d\le D}\frac{|\lambda_d|}{\varphi(d)},
\]

which are polylogarithmic for the standard bounded/divisor-bounded sieve weights. With the exposed `ell`, the same reasoning uses divisor pairs `ell d | uv-N` plus the corresponding reciprocal-phi sum. These bounds would multiply the proper-prime-power count by only `N^{o(1)}`, and since `R,Q>=N^c`, the loss remains a fixed power smaller than `RQ`, hence smaller than every required logarithmic error.

The exceptional exact equality `uv=N`, for which every modulus divides `uv-N=0`, must be removed separately at the sequence-definition level (or bounded with its actual sparse factorization) rather than hidden inside the generic divisor argument. It contributes no physical prime `N-uv` and is naturally excluded from the prime-complement sequence.

This gives a clear route to repair Appendix A, but the preprint does not provide this ledger. G802 therefore records:

- **prime-power de-weighting as written:** `REPAIR REQUIRED`;
- **normalization once de-weighting is repaired:** `PASS`;
- **no extra main-term constant is suggested by the repair:** the issue concerns an error term, not `C(N)` or the coefficient `4/L`.

A downstream integrator should require either a written proof of the corrected congruence-kernel lemma or an independent sibling audit before certifying Proposition 4.5.

---

## 8. Endpoint and truncation ledger

### Small products

Bado removes

\[
rq\le N/(\log N)^K
\]

at cost

\[
O_K\left(\frac{N\log\log N}{(\log N)^{K+1}}\right)
=o(N/\log^2N)
\]

for fixed sufficiently large `K`. This does not change the `C(N)` coefficient. Since `C(N)` is bounded below by the positive base twin-prime product, it is also negligible relative to `C(N)N/log^2N`.

### Lower `rho` endpoint

The badness inequality gives a shift of size

\[
O(\log\log N/\log N)
\]

below `tau(a)`. The integrand in (5.2) is bounded on a compact neighborhood of `tau(221/125)=96/221>21/50`; hence this contributes `o(1)` to the coefficient. No fixed endpoint constant is lost.

### Diagonal `rho=1/2`

Distribution is used only on compact subintervals below `1/2`. Bado separately upper-bounds

\[
N^{1/2-\delta}<r\le N^{1/2},\qquad r\le q
\]

by

\[
O\left(\delta C(N)N/\log^2N\right)+o(N/\log^2N).
\]

The parameter order is `N->infinity` first, then `delta->0`. Hence this band leaves no fixed coefficient in `K(a)`. It also contains the possible `r=q` semiprime squares, so no diagonal half-weight is missing.

### Primes dividing `N`

For an odd local sieve prime dividing `N`, the forbidden congruence is impossible for nonzero prime residues; this is exactly why its factor is removed from `V_N` and why `(ell-1)/(ell-2)` appears in `C(N)`. At the diagonal Selberg-sieve step, if the outer prime `r|N`, primality of `N-rq` forces `N-rq=r`, giving at most one `q` for each such `r`; this is negligible and does not change the Euler product.

### Prime `2`

In the interior bad range `r,q` are odd and `N-rq` is odd, so no special physical representation at `2` contributes a main term. The local normalization already handles parity through the leading `2` in (3.5).

---

## 9. Same-count comparison theorem for this audit

Define the repaired Chen count

\[
D^*_{1,2}(N)
=\#\{p\in\mathbb P:p<N,\ 2\le N-p,\ \Omega(N-p)\le2\}.
\]

For every fixed even `N`:

1. each bad triple `(p,r,q)` satisfying (2.1) maps to one `p` in `D^*_{1,2}`;
2. unique factor ordering `r<=q` makes that map injective;
3. its image is precisely the `a`-bad semiprime subset;
4. prime complements in `D^*_{1,2}` are outside `B_a` and are automatically good;
5. semiprime-square complements are counted once on both sides.

Therefore

\[
B_a(N)<D^*_{1,2}(N)
\]

really does imply at least one good representation, with no multiplicity conversion.

Moreover, if the analytic upper bound

\[
B_a(N)\le(K(a)+o(1))C(N)N/\log^2N
\]

is established after the Appendix A repair, and Li's published lower bound is applied to the same `P_2>=2` convention, then the inequality

\[
K(a)<1.9728
\]

is a **legitimate coefficient comparison on the same count**. There is no hidden conversion

- from ordered to unordered semiprimes,
- from `C(N)` to `2C(N)`,
- from von Mangoldt weights to prime indicators,
- or from a dyadic/block count to the global `D_{1,2}` count.

The only remaining obligations are the correctness of the analytic bad-count bound itself and the numerical strict inequality.

---

## 10. Audit matrix

| Item | Finding | Status |
|---|---|---|
| Li definition of `D_{1,2}` | one count per prime `p`, complement `P_2`, factors counted with multiplicity | PASS / literature |
| Bado definition of `B_a` | one triple with canonical `r<=q` per bad semiprime complement | PASS |
| distinct semiprime ordering | no factor `2` | PASS |
| semiprime square `r=q` | counted once; lies in diagonal endpoint regime | PASS |
| prime complement | in `D_{1,2}`, not in `B_a`, automatically good via `r=1` | PASS |
| `N-p=1` under `Omega(1)=0` | literal Bado rewrite can include one spurious endpoint | REPAIR, `O(1)` |
| `C(N)` formula | exactly identical in Li and Bado | PASS |
| HL convention | ordinary HL series is `2C(N)`; irrelevant because both compared quantities use `C(N)` | PASS |
| local density `g(ell)` | `1/(ell-1)` for odd `ell` not dividing `N`; zero obstruction when `ell|N` | PASS |
| baseline coefficient | `4/L`, independently derived | PASS |
| global baseline `K_0(a)` | `4(2-a-log(a-1))`, independently derived | PASS |
| PNT prime-pair mass | unweighted; supplies one `1/log N` | PASS |
| sieve primality factor | supplies second `1/log N` | PASS |
| `Lambda(r)Lambda(q)` removal | main prime weight becomes exactly `1` after Abel | PASS algebraically |
| proper-prime-power error in Appendix A | generic bounded-kernel estimate drops outer modulus sum | **REPAIR REQUIRED** |
| small-product cutoff | `o(N/log^2N)` | PASS |
| lower `rho` shift | `o(1)` coefficient | PASS |
| diagonal endpoint | `O(delta)` coefficient then `delta->0` | PASS |
| direct comparison `K(a)` vs `1.9728` | same unweighted count and same `C(N)` after repairs | **PASS CONDITIONALLY** |

---

## 11. Claim classification and downstream instruction

### `proved_lemma` within G802

- the exact Euler-factor identity producing Bado/Li `C(N)`;
- the absence of an ordered/unordered factor `2` under `r<=q`;
- the exact baseline normalization `4/L`;
- the exact integral identity `K_0(a)=4(2-a-log(a-1))`;
- the fact that the two displayed main terms are on the same raw-count scale once prime-power de-weighting and the `1` endpoint are repaired.

### `literature`

- Runbo Li's published fixed-target lower bound `D_{1,2}(N)>=1.9728 C(N)N/log^2N`.

### `candidate_breakthrough`, not certified here

- Bado's Proposition `(1+1.768)`;
- the improved coefficient `4/L-Delta(L)` as a valid theorem-facing bad-count bound;
- the final hand-certified inequality `K(221/125)<1.9728`.

### Required integration gate

Do **not** reject Bado because of a factor-two or singular-series mismatch: G802 finds none. Do **not** promote Bado yet either. Require a repaired source-level proof of the Appendix A proper-prime-power removal (or an equivalent direct prime-indicator distribution transfer), plus the independent G798/G799/G800/G801/G803 checks.

**Goldbach remains OPEN.**
