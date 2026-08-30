# G39 TRACE — exact parity content of Li 2026's 1.9728 Chen certificate

Status: in progress. This is an adversarial configuration-level audit. No Lean/lake/local formalization compile was run; no push was performed.

## 0. Scope, durable session, and inputs

Task: audit Runbo Li (2026), *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, especially Theorem 1.1, Lemma 3.1 and equations (9)–(34), and isolate the weakest exact parity-sensitive one-sided lemma that would force a prime complement.

Durable LWS session: `s_ef2fda676ccdc77d0d328531`, currently active takeover run `r_07d70ff735b762cba91bf8e2`, bound to child `goldbach-g39-260828`. An attempted fresh logical session `s_1a2091677554f28398afb517` was rejected by LWS because this child was already durably bound to `s_ef2fda...`; that unbound orphan was cancelled, and the supported `resume(takeover=true)` path created this new active run on the already-bound durable session.

Read-only project inputs:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G39.md`, SHA-256 `9bc73acc27e700c73f06b08d6296b1931e41f10c321340a60169ccceaed6bfec`;
- `outputs/G05/RESULT.md`, SHA-256 `f9a9b3eab7034106216832b01035851f2f446392ff88564a5aaa535f5eab8622`;
- `outputs/G27/RESULT.md`, SHA-256 `da0d810cc9f1757dfc4e1020fb9cfd0a319769254e7371fa38d09564c66353f4`.

The protocol also asks for global `audit/ACTIVITY.jsonl` writes, while G39's task says the only write scope is `outputs/G39/`; I obey the narrower child ownership and put the complete trace here.

## 1. Primary-source record and normalization

Primary source inspected on 2026-08-28: Runbo Li, *Mathematical Reports* 28(78) (2026), nos. 1–2, pp. 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`, publisher PDF `https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf`.

Li defines `P_r` as an integer with at most `r` prime factors counted with multiplicity and

`D_{1,2}(N)=#{p prime: p<=N, N-p=P_2}`.

Theorem 1.1 states

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`

for sufficiently large even `N`.

The exact final certificate is not `1.9728` directly. Lemma 3.1 gives

`4 D_{1,2}(N) >= 3S1+S2-2S3-S4-S5-S6-S7+S8+S9+S10-2S11-S12-S13-S14-S15+O(N^(10.49/11.49))`.

Equations (13)–(34) give the numerical bounds used at the end:

- `S1 >= 12.902021 M`, `S2 >= 6.533916 M`;
- `S3 <= 10.436523 M`, `S4 <= 3.311305 M`, `S5 <= 0.272301 M`, `S6 <= 5.259433 M`, `S7 <= 2.659313 M`;
- `S8 >= 2.421452 M`, `S9 >= 1.382532 M`, `S10 >= 0.960457 M`;
- `S11 <= 1.30656 M`, `S12 <= 3.912436 M`, `S13 <= 2.835087 M`, `S14 <= 0.193502 M`, `S15 <= 0.183611 M`,

where `M=C(N)N/(log N)^2`. Substitution yields `7.891266 M` before rounding, hence the published `4D_{1,2} >= 7.8912 M` and `D_{1,2}>=1.9728 M`.

Decision: the tiny number `2-1.9728=0.0272` is **not** itself a parity gap. The exact certificate has scale 4 and includes positive semiprime configurations and negative higher-factor configurations before the final summation.

## 2. Simplifying Lemma 3.1 back to Wu's exact Chen weight

Li states that Lemma 3.1 follows by taking

`kappa1 = a := 1/11.49`, `kappa2 = b := 1/6.18`

in Wu (2008), Lemma 2.2. I inspected the primary Wu source, arXiv:0709.3764, Lemma 2.2 and proof.

Set

`a=1/11.49 = 0.0870322019...`,
`b=1/6.18 = 0.1618122977...`,
`g=1/2-3a = 0.2389033943...`.

Wu's unsplit certificate is

`W = 3Y1 + Y2 - Y3 - Y4 + Y5 + Y6 - 2Y7 - Y8 - Y9 - Y10 - Y11`,

where:

- `Y1=S(A;P(N),N^a)`;
- `Y2=S(A;P(N),N^b)`;
- `Y3=sum_{N^a<=r<N^(1/3)} S(A_r;P(N),N^a)`;
- `Y4=sum_{N^a<=r<N^g} S(A_r;P(N),N^a)`;
- `Y5=sum_{N^a<=r<s<N^b} S(A_{rs};P(N),N^a)`;
- `Y6=sum_{N^a<=r<N^b<=s<N^g} S(A_{rs};P(N),N^a)`;
- `Y7=sum_{N^g<=r<s<(N/r)^(1/2)} S(A_{rs};P(Nr),s)`;
- `Y8=sum_{N^a<=r<N^(1/3)<=s<(N/r)^(1/2)} S(A_{rs};P(Nr),s)`;
- `Y9=sum_{N^b<=r<N^g<=s<(N/r)^(1/2)} S(A_{rs};P(Nr),(N/(rs))^(1/2))`;
- `Y10,Y11` are four-prime extracted-factor terms.

Li's `S3`–`S15` are range partitions/refinements of these `Yi` chosen so different analytic tools can be used. For parity classification, the unsplit Wu weight is cleaner and exactly equivalent at the combinatorial level before Li's later analytic estimates.

Wu's proof is important: the final Lemma 2.2 is obtained by adding two Chen weighted inequalities, applying exact Buchstab identities, then lower-bounding a residual `Delta_2` by negative four-factor terms. This explains why higher-`Omega` configurations can carry negative certificate weight; the certificate is not a nonnegative P2 witness.

## 3. Non-coprime exceptional representations

Most displayed extracted-prime sums impose `(product,N)=1`, while the base sieve uses `P(N)`, the primes not dividing `N`. If `q=N-p0` shares a prime factor `r` with `N`, then `r|p0`; because `p0` is prime, necessarily `p0=r`. Thus such representations are indexed by prime divisors of `N` and number at most `omega(N)=N^{o(1)}`. Their total contribution is negligible relative to `M~N/log^2 N` for asymptotic positivity.

For the configuration analysis below I therefore first state the clean `(q,N)=1` branch, then treat non-coprime and small-complement cases as an `o(M)` exceptional contribution. This is not a claim about exact equality for every individual small `N`.

## 4. Correction: naive pointwise evaluation of `S(A_d;P,z)` is invalid

An initial pass tried to evaluate each `S(A_{p_1\cdots p_j};P,z)` on a fixed complement `q` by demanding that the **original** `q` be coprime to `P(z)`. That interpretation is inconsistent with the Buchstab construction and is rejected.

Concrete sanity check: Li's `S14` and `S15` explicitly extract four primes, some below the displayed sieve threshold. If the original `q` were still required to be coprime to every prime below that threshold, the term would be identically zero, contrary to the proof and its nonzero numerical estimate. Likewise the exact switching identity for `S11` re-parameterizes a complement as `q=p_1p_2m` and then sieves the **remaining/switching variable**, not the already extracted factors.

Correct rule: the nested `A_d` terms must be interpreted through the Buchstab factor-extraction history. The displayed primes are known factors; the sieve condition constrains the unextracted residual cofactor (with special exclusions such as `P(Np_1)`), not those extracted primes again.

Therefore the earlier semiprime coefficient table based on direct gcd tests has been deleted. All prime/semiprime coefficients below will be reconstructed from ordered-factor/Buchstab semantics. This failed route is recorded because it would otherwise manufacture false threshold conditions such as `u+3v>=1` from the final sieve parameter.

## 5. What can already be said without reconstructing every Buchstab cell

Two robust facts survive the correction.

1. **Prime squares are negligible.** There are only `O(sqrt(N)/log N)` possible square complements `r^2<N`, and every combinatorial coefficient in Lemma 3.1 is bounded by an absolute constant. Hence their total certificate contribution is `o(M)`, where `M=C(N)N/log^2 N`.
2. **The certificate is signed before pruning.** Wu's proof of Lemma 2.2 obtains the final expression by adding two weighted inequalities, applying exact Buchstab identities, and replacing a residual `Delta_2` by lower bounds involving four-extracted-factor terms. Therefore the right-hand side is not a nonnegative weight supported only on `P2`; configurations with `Omega>=3` may have negative net coefficient. Any parity bridge that subtracts only a positive semiprime mass must first prove an exact decomposition or control the higher-factor signed remainder.

The next step was therefore to reconstruct the ordered-factor coefficient from Wu's underlying pointwise weight and then cross-check it independently against Li's literal `S1`--`S13` ranges.

## 6. Exact term-level configuration table for Li Lemma 3.1

Write

- `a=1/11.49=0.0870322019...`,
- `b=1/6.18=0.1618122977...`,
- `h=25/128=0.1953125`,
- `g=1/2-3a=0.2389033943...`,
- `r=57/224=0.2544642857...`.

The quotient/Buchstab convention is essential: after an extracted product `d`, the sieve acts on the residual cofactor. With that convention, the literal Li terms have the following configuration possibilities before the final one-sided estimates. `P` means an actual prime complement; `D2` a product of two distinct primes; `Sq` a prime square; `3+` means at least three prime factors counted with multiplicity. The table records *possibility*, not positive net weight.

| term | coeff. | extracted-factor range / residual sieve | Li estimation mode | P | D2 | Sq | 3+ |
|---|---:|---|---|:--:|:--:|:--:|:--:|
| S1 | +3 | no extraction; rough at `N^a` | unswitched, double/linear sieve | yes | yes | yes | yes |
| S2 | +1 | no extraction; rough at `N^b` | unswitched, double/linear sieve | yes | yes | yes | yes |
| S3 | -2 | `a<=t<h`; residual rough at `N^a` | unswitched | yes | yes | yes | yes |
| S4 | -1 | `h<=t<1/4`; residual rough at `N^a` | unswitched | yes | yes | yes | yes |
| S5 | -1 | `1/4<=t<r`; residual rough at `N^a` | unswitched | yes | yes | yes | yes |
| S6 | -1 | `r<=t<1/3`; residual rough at `N^a` | unswitched | yes | yes | yes | yes |
| S7 | -1 | `h<=t<g`; residual rough at `N^a` | unswitched | yes | yes | yes | yes |
| S8 | +1 | `a<=p2<p1<b`; residual rough at `N^a` | unswitched | no | yes | no | yes |
| S9 | +1 | `a<=p2<b<=p1<h`; residual rough at `N^a` | unswitched | no | yes | no | yes |
| S10 | +1 | `a<=p2<b`, `h<=p1<g`; residual rough at `N^a` | unswitched | no | yes | no | yes |
| S11 | -2 | `g<=p1<p2<(N/p1)^(1/2)`; residual sifted at `p2` | **Chen switching**, eqs. (26)--(28) | no | yes | no | yes |
| S12 | -1 | `a<=p1<1/3<=p2<(N/p1)^(1/2)`; residual sifted at `p2` | **Chen switching**, analogous after (29) | no | yes | no | yes |
| S13 | -1 | `b<=p1<g<=p2<(N/p1)^(1/2)`; residual sifted at `(N/(p1p2))^(1/2)` | **Chen switching**, analogous | no | yes | no | yes |
| S14 | -1 | four distinct extracted primes `a<=p4<p3<p2<p1<b`; residual sifted at `p3` | **Harman-sieve device**, eqs. (32)--(33) | no | no | no | `Omega>=4` |
| S15 | -1 | four distinct extracted primes `a<=p1<p2<p3<b<=p4<N^(1/2-2a)/p3`; residual sifted at `p2` | **Harman-sieve device**, eq. (34) | no | no | no | `Omega>=4` |

Checks against the primary source:

- Li says directly before (26) that the remaining `S11`-type terms are handled by Chen switching plus Lemma 2.2. For `S11` he defines the switched set `A'` and notes that its residual `m` is a prime or `P2`; this is a factor-count restriction, not a prime-versus-semiprime discriminator.
- Li says directly before (32) that `S14,S15` use a device from Harman's sieve. These terms already have four extracted distinct primes, so they cannot contribute to the prime or semiprime branch.

Primary URLs used here: Li publisher PDF `https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf`; Wu 2008 arXiv `https://arxiv.org/pdf/0709.3764`; Wu 2004 arXiv `https://arxiv.org/pdf/0705.1652`.

## 7. Pointwise Chen weight and exact P/D2 coefficient

Wu 2004, Lemma 9.1, rewrites the basic Chen inequality pointwise. On a squarefree `N^kappa`-rough complement `q` coprime to `N`, define

`delta_{kappa,sigma}(q)=1 - s1(q)/2 - s2(q) - s3(q)/2 + s4(q)/2`.

The primary proof checks that `delta<=1_{Omega(q)<=2}` and, for every squarefree `Omega(q)>=3` configuration, the displayed case split gives `delta=0`. Prime-square/non-squarefree contributions are removed at cost `O(N^(1/2))`; the later replacement of the weighted sum costs `O(N^(1-kappa))`.

Wu 2008 Lemma 2.2 is built from the two instances

- `(kappa,sigma)=(a,1/3)`,
- `(kappa,sigma)=(b,g)`.

Before the later one-sided losses, the combined clean pointwise weight is

`w0(q)=2 delta_{a,1/3}(q)+2 delta_{b,g}(q)`.

### 7.1 Prime complement

For `q` prime write `u=log q/log N`. Then exactly away from endpoint conventions,

`2 delta_{kappa,sigma}(q)=0` for `u<kappa`, `=1` for `kappa<=u<sigma`, and `=2` for `u>=sigma`.

Hence the combined prime coefficient is

`c(u)=0` for `u<a`,
`c(u)=1` for `a<=u<b`,
`c(u)=2` for `b<=u<g`,
`c(u)=3` for `g<=u<1/3`,
`c(u)=4` for `u>=1/3`.

Therefore, if `G_c(N)` denotes the prime-complement contribution with this weight,

`G_c(N)=4 D_{1,1}(N)+o(M)`

because the representations with prime complement `<N^(1/3)` are only `O(N^(1/3))=o(M)`, and the non-coprime exceptions are also `o(M)`.

### 7.2 Distinct semiprime complement

Let `q=rs` with distinct primes `r<s`, and put `u=log r/log N`, `v=log s/log N`. For a single basic Chen weight, direct substitution into Wu's `s1,s2,s3` gives

`2 delta_{kappa,sigma}(rs)=0` if `u<kappa` or `u+2v<1`,
`=1` if `kappa<=u<sigma` and `u+2v>=1`,
`=2` if `u>=sigma` and `u+2v>=1`.

Thus in Li's combined certificate the exact distinct-semiprime coefficient is

`w2(u,v)=c(u) * 1_{u+2v>=1}`.

Define the localized weighted semiprime mass

`H_c(N)= sum c(u)`

over representations `N-p0=rs` with `p0,r,s` prime, `r<s`, `(rs,N)=1`, `u>=a`, and `u+2v>=1`.

This is the exact semiprime branch of the main squarefree/coprime certificate. It is far narrower than the unrestricted count of all semiprime complements.

### 7.3 Independent literal-S_i check

I wrote `outputs/G39/coefficient_audit.py` and checked the formula in two independent ways on a dense endpoint-avoiding exponent grid:

1. evaluate Wu's pointwise `delta` definitions directly;
2. evaluate Li's published `S1`--`S13` term ranges directly on a prime or distinct-semiprime factorization.

The first version of the literal `S_i` evaluator **failed** at `(u,v)=(0.00155,0.0879)` because it counted an extracted one-factor term while the unextracted factor was below `N^a`; this violated residual roughness. That was a genuine bookkeeping error. After requiring the residual cofactor to pass the sieve cutoff, the two independent computations agree on the dense grid. Current script SHA is to be recorded at final verification.

Output after correction:

`grid checks: PASS`

This finite algebraic check is not an infinite-number-theory proof; its purpose is to hostilely validate the configuration case split.

## 8. Where the higher-factor sign enters

The raw sum `w0` above vanishes on clean squarefree `Omega>=3` configurations. The published Wu/Li certificate becomes signed because Wu deliberately replaces parts of this raw pointwise identity by **lower** bounds:

1. **First irreversible loss: Wu 2008 (2.3).** In the `(b,g)` application, the positive `S4(b,g)` term is explicitly “dropped by non-negativity.” `S4` has three extracted prime factors, so this changes only `Omega>=3` cells and leaves all prime/P2 coefficients from Section 7 unchanged.
2. **Further loss: Wu 2008 (2.4)--(2.6).** A Buchstab upper bound is substituted for `S3(b,g)`, introducing the triple-factor residual `Delta_1`/`Delta_2` bookkeeping. Again P/P2 cells are untouched.
3. **Final combinatorial loss: Wu 2008 after (2.6).** The proof lower-bounds `Delta_2` by `-Y10-Y11+O(N^(1-a))`; the displayed differences of sieve counts are nonnegative by monotonicity, and `Y10,Y11` have four extracted primes. This is the exact line where several higher-factor cells are collapsed to a one-sided negative allowance.

Consequently, modulo prime squares, non-coprime cases and the stated `o(M)` errors, the final Li/Wu right-hand side has the configuration form

`W_Li(N) = G_c(N) + H_c(N) + R_{>=3}(N) + o(M)`,    (G39-1)

where `R_{>=3}` is a **signed aggregate** over higher-factor configurations. Because the published final functional is obtained from the raw two-Chen-weight functional only by one-sided lower replacements supported on higher-factor cells, one has the aggregate comparison

`W_Li(N) <= G_c(N)+H_c(N)+o(M)`, hence `R_{>=3}(N) <= o(M)`.    (G39-1a)

However, this sign is emphatically **not pointwise**. A second hostile check expanded all fifteen Li terms on random clean squarefree `Omega=3,...,6` exponent configurations. Among 139,671 sampled cells, the final coefficient ranged from `-6` to `+4`; 791 sampled cells were positive. A concrete `Omega=4` cell

`(u1,u2,u3,u4)=(0.0884883,0.1301599,0.1616160,0.1749873)`

has net Li coefficient `+1`. Thus positive and negative higher-factor cells cancel only after the Buchstab/sieve aggregation. My earlier intermediate claim that every clean `Omega>=3` cell had nonpositive final weight was **false and is withdrawn**. The script was changed from an invalid sign assertion to a signed-range audit.

This correction sharpens the parity diagnosis: the irreversible Wu steps do not merely attach a negative pointwise penalty; they destroy configurationwise sign information and retain only an aggregate one-sided inequality. Li's equations (9)--(34) estimate the **whole signed functional** `W_Li`; they do not separately determine `G_c`, `H_c`, or the positive/negative pieces of `R_{>=3}`.

## 9. The exact one-sided bridges and the 7.8912 threshold

Li proves

`W_Li(N) >= (7.8912+o(1)) M`,

with the unrounded displayed numerical substitution equal to `7.891266 M` before the paper rounds down.

### 9.1 Weakest pure-semiprime constant inequality from the published lower bound

Using (G39-1a) and Li's proved lower bound, the sharp scalar **pure semiprime upper bound** sufficient to force a prime contribution is

`PB-Li-strong(eta):  H_c(N) <= (7.8912-eta) M`                 (G39-2)

for some fixed `eta>0`, uniformly for every sufficiently large even `N`.

Indeed, (G39-1a) and Li's lower bound give

`G_c(N)+H_c(N) >= (7.8912-o(1))M`,

so (G39-2) gives `G_c>0`, and hence `D_{1,1}(N)>0` for sufficiently large `N`.

The constant `7.8912` is sharp for a statement that talks **only** about an upper bound for `H_c` and otherwise uses no information beyond `W_Li>=7.8912M` and the raw-weight comparison `W_Li<=G_c+H_c+o(M)`: an abstract scalar configuration with `G_c=0`, `H_c=7.8912M` saturates those constraints. Thus replacing `7.8912` by any larger universal threshold cannot logically force a prime branch from the published lower bound alone.

### 9.2 Adversarial heuristic: the pure-semiprime bridge is probably too strong

The standard fixed-power least-factor heuristic from G27 predicts semiprime/prime ratio density `du/(u(1-u))`. Weighting by `c(u)` gives

`I_c = int_a^b du/[u(1-u)] + 2 int_b^g ... + 3 int_g^(1/3) ... + 4 int_(1/3)^(1/2) ...`
`    = 5.847075692749...`.

(The cutoff `u+2v>=1` removes only a power-smaller lower portion of the larger-factor range at fixed `u`, so it does not alter this leading fixed-power heuristic.) If the prime Goldbach branch has the Hardy--Littlewood scale `D_{1,1}~2M`, this predicts

`H_c(N) ~ 2 I_c M = 11.6941513855... M`,

well **above** `7.8912M`.

This is only a heuristic, not a disproof of (G39-2), but it is a strong hostile warning: the apparently clean semiprime-only upper bound is probably false in the expected model. It also explains why the `0.0272` comparison was structurally misleading.

### 9.3 Genuinely weakest exact signed branch lemma

The weakest scalar one-sided condition relative to the **actual signed certificate** and Li's proved lower bound is instead

`PB-Li(eta):  H_c(N) + R_{>=3}(N) <= (7.8912-eta) M`          (G39-3)

(up to the explicitly negligible square/non-coprime terms), uniformly for every sufficiently large even `N`.

Here `R_{>=3}` must be kept as the full signed aggregate; because it is not pointwise nonpositive, it cannot be replaced by a cellwise truncation without a new argument. Then (G39-1) immediately gives `G_c(N)>=eta M+o(M)>0`.

Equivalently, without introducing `R_{>=3}` abstractly, decompose every published `S_i` by the factorization class of the **original complement** and let `W_nonprime` be the same coefficient combination

`3S1+S2-2S3-S4-S5-S6-S7+S8+S9+S10-2S11-S12-S13-S14-S15`

restricted to non-prime complements. Then `PB-Li` is exactly the one-sided upper bound

`W_nonprime(N) <= (7.8912-eta) M`.

This formulation uses exactly Li's ranges and coefficients and is strictly narrower than a generic Möbius/Elliott--Halberstam assertion: it asks for one scalar, one-sided estimate on one fixed Chen/Buchstab functional for each target `N`, not distribution of a Möbius twist across all moduli/residue classes.

## 10. Current-literature stress test of PB-Li

Literature checked through 2026-08-30:

- **Chen switching in Li 2026:** equations (26)--(28) rewrite `S11` as a switched prime-sifting problem. The residual `m` is only known to be prime or `P2`; the upper sieve treats these cases together. Switching improves estimability but supplies no sign separating `m=1/prime` from `m=P2`, hence no proof of (G39-2) or (G39-3).
- **Harman device in Li 2026:** equations (32)--(34) upper-bound `S14,S15`, which lie entirely on `Omega>=4`. This quantifies part of `R_{>=3}` but does not separate the prime and semiprime branches in `S1`--`S13`.
- **Distribution level `19101/32000` in Li:** Li explicitly records this as the maximum Goldbach-side level used before/after switching. It controls ordinary prime progression errors for the sieve functional, not a Liouville/Möbius parity sign.
- **Lichtman 2023 / Pascadi 2025:** modern triply/well-factorable distribution beyond `1/2` (Pascadi reaches `5/8-o(1)` in the stated setting) strengthens ordinary sieve estimates but does not provide the localized one-sided nonprime-class estimate (G39-3).
- **Matomaki--Zuniga Alterman, weighted sieves with switching:** the framework uses original and switched distribution hypotheses and obtains an almost-prime output (in its stated general application, a prime together with a `P3` at level `0.267` on both sides). It does not break the P/P2 parity in Li's fixed certificate.
- **Friedlander--Iwaniec asymptotic sieve:** this is the relevant precedent in the opposite direction: their extra bilinear axiom is introduced precisely to break the classical parity problem and detect primes. It supports the diagnosis that an additional parity-sensitive input, not another ordinary distribution constant, is required.
- **Cantarini 2026:** current work on diagonal Elliott--Halberstam twisted by `mu` studies exactly the sort of parity-sensitive reflected correlation relevant to Goldbach, but the pointwise diagonal estimate needed for every fixed target remains conjectural; the proved results are weighted average variants under additional hypotheses. It is much broader/stronger than the localized PB-Li target above.
- **Grimmelt--Teravainen 2025/2026:** their two-Chen-prime work constructs a nonnegative approximant and obtains a power-saving exceptional set. The theorem still allows exceptional targets and concerns Chen primes rather than isolating the P/P2 sign of Li's one-target certificate. It does not give PB-Li uniformly in every even `N`.
- **Jiamin Li--Jianya Liu, `Theorem (1+1.9) on the Goldbach Conjecture`, arXiv:2606.05224, manuscript dated 2026-08-12:** this is the most directly relevant current refinement I found. They define Proposition `(1+a)` by requiring a representation `N=p+rq` with `r=1` or prime and `r<=q^(a-1)`, prove `(1+1.9)` unconditionally, and state that more intricate parameters plus Wu's double sieve improve `1.9` to `1.894`. Their Theorem 1.3 gives `(1+1.4)` under `WEH(0.999)`. This is a genuine geometric narrowing of the semiprime branch: if the second summand is semiprime, its smaller factor is forced below a fixed power of the larger. But it remains an existential `prime + (prime or constrained semiprime)` theorem. It neither upper-bounds Li's localized mass `H_c`, nor the signed nonprime functional `H_c+R_{>=3}`, nor forces `r=1`. Hence it does not supply PB-Li. Primary source: `https://arxiv.org/abs/2606.05224` (Theorem 1.1 and remark after it).
- **Runbo Li, `... almost prime twins III` (2025 preprint, still current on the author's 2026 page):** improves/simplifies short-interval `P2/P3` results; it does not claim a prime-complement parity separation and does not supersede the 1.9728 certificate in the direction needed here.

Primary/current references consulted: Li 2026 publisher article; Wu 2004 and 2008 arXiv primary papers; arXiv:2309.08522 (Lichtman); arXiv:2505.00653 (Pascadi); arXiv:2405.19063 (Matomaki--Zuniga Alterman); arXiv:math/9811186 (Friedlander--Iwaniec); arXiv:2607.09110 (Cantarini); arXiv:2508.16400 (Grimmelt--Teravainen); Cambridge Open Engage DOI `10.33774/coe-2025-5kl50` (Li III).

## 11. Interim verdict before RESULT

- The record `1.9728` is a lower bound for a **signed weighted P2 certificate**, not a near-proof of `D_{1,1}`.
- The prime and distinct-semiprime coefficients *can* be extracted exactly on the main squarefree/coprime branch: prime weight `c(u)`, semiprime weight `c(u)1_{u+2v>=1}`.
- Prime squares and non-coprime target divisors are `o(M)` and do not carry the missing asymptotic parity mass.
- The first irreversible sign loss is Wu 2008 equation (2.3), where positive `S4(b,g)` is dropped. The most explicit later collapse is the post-(2.6) bound `Delta_2 >= -Y10-Y11+O(...)`.
- The final higher-factor coefficient is sign-indefinite **configurationwise** (sampled range `[-6,+4]`), even though the total higher-factor contribution is bounded above in aggregate by the raw two-weight comparison. This is exactly the sort of sign information the published certificate no longer resolves.
- A pure-semiprime bridge needs the exact threshold `7.8912M` (with a fixed margin), but the standard heuristic predicts `H_c` around `11.69M`, so this bridge is probably too strong.
- The weakest exact viable scalar target is the **signed nonprime branch** PB-Li in (G39-3), retaining the full signed `Omega>=3` aggregate. No checked 2025--2026 theorem supplies it uniformly for every even target.

## 12. Final reproducibility and closure checks

Final diagnostic run of `outputs/G39/coefficient_audit.py` on 2026-08-30:

- prime/P2 dense-grid identities: `PASS`;
- squarefree `Omega>=3` configurations sampled: `139671`;
- sampled final-Li coefficient range: `[-6,+4]`;
- positive/zero/negative sampled cells: `791/111586/27294`;
- weighted semiprime heuristic integral: `5.847075692749`;
- corresponding heuristic `H_c` constant under `D_11~2M`: `11.694151385497 M`.

`git status --short -- outputs/G39` reported only the scoped untracked directory `?? outputs/G39/`; no project file outside the owned output directory was written by this child. `git diff --check -- outputs/G39` returned no error. No Lean/lake command was run and no git push was performed.

Independent SHA-256 checks before LWS completion:

- `RESULT.md`: `b20c20c6f873e45f921d4fc134776586a16491f1529542b440ee8e88d5ff69f0`;
- `coefficient_audit.py`: `650efa9f202d76182914e4b6241ab712259d001156adfc612f762c910f0639f6`.

Final verdict is recorded in `RESULT.md`. The LWS completion reference is exactly `sha256:b20c20c6f873e45f921d4fc134776586a16491f1529542b440ee8e88d5ff69f0`.

LWS completion command succeeded. Registry response: durable task status `completed`, generation `1`, protocol revision `4`, legacy state `COMPLETED`, with the same completion reference. The mathematical research status remains `open`: PB-Li was isolated, not proved.
