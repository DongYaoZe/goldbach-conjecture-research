# G765 TRACE

## Task and write scope

- Read `00_RESEARCH_PROTOCOL.md`.
- Read `tasks/G765.md`, SHA256 `8b939585a3219a3449e9012648b680051b4950992c00a020171ac6c61209103e`.
- Started durable Goal session `goldbach-g765-260901`.
- Unique write scope: `outputs/G765` only.
- No Lean/lake. No push.

## Shared project context consulted

Searched shared `synthesis/` rather than sibling `RESULT/TRACE` files.  The relevant current parent notes were:

- `PARENT_ROUTE_378_candidate_global_Goldbach_gcd_incidence_and_LiLiu_gate.md`
- `PARENT_ROUTE_379_wave32_breakthrough_summary.md`
- `PARENT_ROUTE_380_wave32_maintained_frontier.md`

Route378 records the Li–Liu `(1+1.9)` gate and the exact exponent conversion

\[
r\le q^{9/10}\iff r\le (rq)^{9/19},\quad q\ge(rq)^{10/19}.
\]

This was treated only as a pointer; the task required a fresh primary-source reading before relying on Li–Liu's theorem.

## Primary Li–Liu reconstruction

Primary source inspected: Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2, 2026.

Checked the following points directly:

1. Definition of `D_{1,a}(N)` as the count of `N=p+rq` with `p,q` prime, `r=1` or prime and `r\le q^{a-1}`.
2. The unconditional theorem gives `D_{1,1.9}(N)>0.0004 C(N)N/log^2N` for sufficiently large even fixed `N`.
3. Proposition 4.1's physical weight
   \[
   1_{P^-(n)\ge N^\alpha}
   -1_{\Omega(n)=2}1_{P^-(n)\ge N^\tau}
   +1_{\Omega(n)\ge3}1_{P^-(n)\ge N^\tau}
   -1_{\Omega(n)\ge3}1_{P^-(n)\ge N^\alpha}
   \]
   is proved by Li–Liu to be `0/1`; on semiprimes it is `1` exactly in the corridor `N^alpha<=r<N^tau` with the corresponding large cofactor.
4. Parameters in the unconditional `(1+1.9)` proof: `alpha=4/53`, `beta=4/33`, `gamma=3/11`, `tau=9/19-epsilon`.
5. Proposition 4.3 is not a literal signed identity for the semiprime mass.  Its twelve `G_j` combination is a lower bound obtained by first applying an earlier weighted inequality twice with two distinct parameter pairs and then performing Buchstab manipulations.
6. Final numerical proof has `4D_{1,1.9} >= 0.00172 C(N)N/log^2N`, from which the stated `0.0004` theorem follows safely.
7. The standard linear-sieve formulas and Goldbach local factor normalization used by Li–Liu were checked so that the zero-mode scale could be compared correctly.
8. Li–Liu's own discussion of stronger distribution shows an upper-sieve main coefficient being reduced, not erased.  This is consistent with the barrier found here.

### Important correction during the child

An early line of thought risked conflating three different objects:

- the full physical semiprime branch `D_sp`;
- the semiprime portion of one Proposition 4.1 auxiliary weight;
- the final Proposition 4.3 signed `G_j` combination.

After reading the Proposition 4.3 construction, this conflation was discarded.  RESULT.md keeps the three objects separate.  In particular no sign from the final Buchstab inequality is re-used as if it were a physical sign on `D_sp`.

## Reciprocal/Kloosterman theorem audit

### Bettin–Chandee

Primary source inspected: Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

Theorem 1 controls a trilinear oscillatory sum with phase `e(theta a \bar m/n)` and arbitrary complex coefficient sequences.  It is well matched to a nonzero reciprocal-frequency block but contains no mechanism for removing the zero Fourier mode of a positive progression count.

### Fouvry–Shparlinski

Primary theorem checked: Fouvry–Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), Theorem 3.3:

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
\quad1\le x\le Q^{3/2}.
\]

Again this controls a reciprocal-prime exponential sum, hence a nonzero mode.

Shared parent `PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md` was also read only to compare the already-audited statement/range; the theorem itself was independently checked before positive use.

### Blomer–Pascadi

Primary cached TeX inspected directly:

`literature/blomer_pascadi_2607.24311/main.tex`, SHA256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The balanced-length theorem bounds bilinear forms in complete Kloosterman sums against arbitrary coefficient sequences and gives a `c^{-1/32}` saving in the square-root critical range.  This is post-completion oscillatory control and does not affect the principal mode.

### DFI

Bibliographic/interface check: Duke–Friedlander–Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43.  G765 does not rely on a new DFI estimate positively; it is used only as a classical comparison interface, with the modern Bettin–Chandee primary paper recording the relevant DFI-type bound.

## Fixed-N dispersion analysis

For a dyadic prime `r~R`, a sieve modulus `d` imposes the progression

\[
q\equiv N\bar r\pmod d.
\]

Subtracting the expected progression density produces a discrepancy.  Additive completion or character/dispersion manipulations split it into:

- `h=0`: positive density/main term;
- `h!=0`: reciprocal phase `e(hN\bar r/d)` and subsequent Kloosterman-type transforms.

The candidate theorems above can improve only the second bullet.  Because the object to be bounded is a positive count, there is no legal step that lets a pre-Cauchy sign be recovered after an `L^1/L^2` norm to cancel the first bullet.

This became the principal G765 conclusion.

## Quantitative corridor computation

Used the exact limiting exponents

\[
\alpha=4/53,\qquad \tau=9/19.
\]

For the positive semiprime corridor, the prime-pair principal population has logarithmic integral

\[
I=\int_\alpha^\tau\frac{du}{u(1-u)}
=\log\left(\frac{\tau/(1-\tau)}{\alpha/(1-\alpha)}\right)
=\log(441/40).
\]

A diagnostic Local Shell Python calculation returned:

- `I = 2.4001654213329098`
- `2I = 4.8003308426658196`
- `4I = 9.600661685331639`
- `8I = 19.201323370663278`
- `(8I)/0.0004 = 48003.308426658194`

Sub-corridor diagnostics:

- `[4/53, 0.1]`: `I=0.3083013596545168`, `8I=2.4664108772361346`
- `[0.1,1/6]`: `I=0.587786664902119`, `8I=4.702293319216952`
- `[1/6,1/3]`: `I=0.9162907318741551`, `8I=7.330325854993241`
- `[1/3,9/19]`: `I=0.587786664902119`, `8I=4.702293319216952`

Under a hypothetical distribution level `theta` up to 1, the standard dimension-one upper-sieve zero-mode coefficient with `z=N^(1/2)` is `4I/theta`.  Thus:

- theta=1/2: `19.20132337`
- theta=4/7: `16.80115795`
- theta=3/5: `16.00110281`
- theta=1: `9.600661685`

The point is not that these constants are sharp.  The point is that they are **principal zero-mode constants**.  Improving an oscillatory theorem by a power does not turn them into `o(1)`.

## Mean-value provenance caveat

The explicit `8I` level-1/2 envelope uses the same kind of weighted mean-value input stated as Li–Liu Lemma 3.1 and attributed there to Pan–Ding.  I located primary-author bibliographic evidence for C. D. Pan, *A New Mean Value Theorem and Its Applications*, Chinese Annals of Mathematics 1(1) (1980), 149–160, but the original full scan was not retrievable in this run.

Accordingly RESULT.md labels the concrete `8I` implementation **conditional on Li–Liu Lemma 3.1 / the Pan–Ding input as quoted**, rather than falsely claiming a fresh complete source audit of Pan–Ding.  The qualitative zero-mode barrier is independent of this caveat.

## Full-branch size diagnostic

For fixed small prime `r`, the expected two-prime main scale is roughly

\[
C(N)N/(r\log^2N)
\]

(up to local and `1/(1-u)` factors).  Summing over prime `r` to a fixed power of `N` introduces `sum 1/r ~ log log N`.  Therefore the full physical semiprime branch is naturally expected at `N log log N/log^2N` scale.

This was recorded only as **heuristic main-term guidance**, not a proved fixed-N lower bound.

## Dead ends / rejected shortcuts

1. **Treat a signed transformed sum as the requested semiprime upper bound.** Rejected: the task requires the actual positive semiprime contribution.
2. **Use a Kloosterman power saving on nonzero frequencies and silently omit `h=0`.** Rejected: this loses the dominant positive main term.
3. **Reuse a Möbius/kappa/root-number sign after Cauchy or an absolute norm.** Rejected by protocol and by the exact physical weight.
4. **Identify Proposition 4.3's twelve-term RHS with `D_sp`.** Rejected after primary-source reconstruction of the two-stage lower-bound argument.
5. **Claim a rigorous `log log N` lower bound for `D_sp`.** Rejected: only heuristic/main-term guidance is justified here.
6. **Claim stronger Kloosterman estimates are globally useless.** Rejected: they may substantially improve remainder terms or other architectures.  The no-go is specific to using them to make this already-positive semiprime mass tiny.
7. **Use the apparent statement/application tension in one Li–Liu upper-sieve lemma as a paper-gap claim.** Rejected.  It is irrelevant to the G765 barrier and was not independently audited sufficiently for such a claim.

## Final status

G765 produces a negative but useful theorem-interface result:

- the reciprocal/Kloosterman route can control the oscillatory remainder of the unbalanced semiprime corridor;
- it cannot by itself upper-bound the physical positive Li–Liu semiprime branch below the `0.0004 C(N)N/log^2N` theorem gate because the positive zero mode remains;
- even an idealized level-one version of the same upper-sieve architecture has a corridor principal coefficient `4 log(441/40)=9.600661685...`;
- a viable successor must change the weighted certificate before positivity or obtain a direct positive prime-branch lower bound.

Goldbach remains OPEN.

## Completion bookkeeping

- Durable LWS child `goldbach-g765-260901` bound successfully to Local Shell session `s_f9c07670af8143c30de459f4` via `python -m lws child-bind-session ...`.
- Path-local `git status --short --untracked-files=all -- outputs/G765` showed only `RESULT.md` and `TRACE.md` before completion artifacts were added.
- `git diff --check -- outputs/G765` returned clean.
- Local Shell `secret_scan` over `outputs/G765/**/*` returned no findings.
- No file outside `outputs/G765` was intentionally written by this child.
- Frozen `RESULT.md` SHA256: `d03cc79cf72d216656e894e71f2df9cba6b4c2f91913975dde3a376b2f5612d9`; `RESULT.sha256` records the same digest and `RESULT.md` is read-only.
- LWS `child-complete goldbach-g765-260901 --completion-ref sha256:d03cc79cf72d216656e894e71f2df9cba6b4c2f91913975dde3a376b2f5612d9` succeeded with durable status `completed` / legacy state `COMPLETED`.
