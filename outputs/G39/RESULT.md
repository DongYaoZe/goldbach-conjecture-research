# G39 RESULT — exact parity content of Li 2026's 1.9728 Chen certificate

Date: 2026-08-30

**Overall status: open. No proof of binary Goldbach is claimed.**

## 1. Verdict

The number `1.9728` is not a `0.0272`-sized numerical gap from Goldbach. Runbo Li's 2026 theorem proves a lower bound for a **signed Chen `P2` certificate**. After reconstructing the certificate at the factor-configuration level, the prime and distinct-semiprime branches can be separated exactly on the main squarefree/coprime support, but the published Buchstab/switching reductions retain only aggregate one-sided information on the `Omega>=3` branch.

The clean conclusions are:

1. **[literature]** Li's exact final inequality is
   
   `4 D_{1,2}(N) >= W_Li(N) + O(N^(10.49/11.49))`,
   
   where
   
   `W_Li = 3S1+S2-2S3-S4-S5-S6-S7+S8+S9+S10-2S11-S12-S13-S14-S15`,
   
   and equations (13)--(34) give `W_Li >= 7.8912 M` after rounding, with
   `M=C(N)N/(log N)^2`. Dividing by four gives `1.9728 M`.
2. **[proved_lemma, literature-dependent definitions]** On a clean squarefree complement, the two Chen weights behind Wu 2008 Lemma 2.2 give an exact prime coefficient `c(u)` and distinct-semiprime coefficient `c(u) 1_{u+2v>=1}` described below.
3. **[refuted]** The final published Li functional is **not** pointwise nonpositive on `Omega>=3`. A direct configuration audit finds both positive and negative higher-factor cells. Thus one may not delete the higher-factor branch cellwise and call the remainder a nonnegative `P2` witness.
4. **[proved_lemma]** Nevertheless, Wu's derivation shows an **aggregate** comparison: the final functional is obtained from the sum of two basic Chen weights by one-sided lower replacements supported on higher-factor configurations. Since the basic weights vanish on clean squarefree `Omega>=3`,
   
   `W_Li(N) <= G_c(N)+H_c(N)+o(M)`,
   
   where `G_c` is the weighted prime-complement mass and `H_c` the localized weighted distinct-semiprime mass.
5. **[proved_lemma]** Therefore the sharp pure-semiprime scalar condition obtainable from Li's published `7.8912` lower bound is
   
   `H_c(N) <= (7.8912-eta)M`                                            `(PB-Li-strong)`
   
   for some fixed `eta>0`, uniformly in every sufficiently large even `N`. It would force `G_c(N)>0`.
6. **[heuristic warning]** The standard fixed-power semiprime model predicts `H_c ~ 11.69415 M`, well above `7.8912M`. Thus `PB-Li-strong` is probably much too strong; the closeness `1.9728~2` does not make it plausible.
7. **[conditional target / exact certificate reduction]** The genuinely weakest scalar one-sided lemma relative to Li's **actual signed certificate** is instead
   
   `B_Li(N) <= (7.8912-eta)M`,                                           `(PB-Li)`
   
   where `B_Li` is exactly the same fifteen-term Li functional restricted to **non-prime original complements**. Equivalently, up to negligible square/non-coprime terms,
   
   `B_Li = H_c + R_{>=3}`,
   
   with `R_{>=3}` the full signed higher-factor aggregate. Then the prime restriction of `W_Li` is positive. `PB-Li` is strictly narrower than generic Möbius/Elliott--Halberstam hypotheses: it asks for one one-sided estimate on one fixed Chen/Buchstab functional, with Li's exact factor windows, for each target `N`.
8. **[open]** No primary/current result checked through 2026-08-30 proves `PB-Li` uniformly for every sufficiently large even target. Chen switching, Harman's sieve, the `19101/32000` distribution exponent, and newer 2025--2026 refinements improve the ordinary sieve geometry but do not supply this missing signed non-prime estimate.

## 2. Exact numerical certificate

Li (2026), Theorem 1.1 states

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`

for sufficiently large even `N`.

In Lemma 3.1 and equations (13)--(34), writing `M=C(N)N/(log N)^2`, the estimates used are

- positive terms: `S1>=12.902021M`, `S2>=6.533916M`, `S8>=2.421452M`, `S9>=1.382532M`, `S10>=0.960457M`;
- negative terms: `S3<=10.436523M`, `S4<=3.311305M`, `S5<=0.272301M`, `S6<=5.259433M`, `S7<=2.659313M`, `S11<=1.30656M`, `S12<=3.912436M`, `S13<=2.835087M`, `S14<=0.193502M`, `S15<=0.183611M`.

Substitution gives `7.891266M` before the paper rounds down to `7.8912M`. Therefore `2-1.9728=0.0272` is not a deficit in the prime-prime count; it is the difference between two unrelated normalizations/targets.

## 3. Configuration table for the fifteen Li terms

Put

`a=1/11.49`, `b=1/6.18`, `h=25/128`, `g=1/2-3a`, `r0=57/224`.

The sieve in an extracted-factor term acts on the **residual cofactor**, not on already extracted primes. With that convention:

| term | coefficient | factor window / residual condition | analytic mode | possible original complement classes |
|---|---:|---|---|---|
| `S1` | `+3` | no extraction; `N^a`-rough | unswitched | prime, distinct `P2`, square, `Omega>=3` |
| `S2` | `+1` | no extraction; `N^b`-rough | unswitched | prime, distinct `P2`, square, `Omega>=3` |
| `S3` | `-2` | `a<=t<h`; residual `N^a`-rough | unswitched | prime, `P2`, `Omega>=3` |
| `S4` | `-1` | `h<=t<1/4`; residual `N^a`-rough | unswitched | prime, `P2`, `Omega>=3` |
| `S5` | `-1` | `1/4<=t<r0`; residual `N^a`-rough | unswitched | prime, `P2`, `Omega>=3` |
| `S6` | `-1` | `r0<=t<1/3`; residual `N^a`-rough | unswitched | prime, `P2`, `Omega>=3` |
| `S7` | `-1` | `h<=t<g`; residual `N^a`-rough | unswitched | prime, `P2`, `Omega>=3` |
| `S8` | `+1` | `a<=p2<p1<b`; residual `N^a`-rough | unswitched | distinct `P2`, `Omega>=3` |
| `S9` | `+1` | `a<=p2<b<=p1<h`; residual `N^a`-rough | unswitched | distinct `P2`, `Omega>=3` |
| `S10` | `+1` | `a<=p2<b`, `h<=p1<g` | unswitched | distinct `P2`, `Omega>=3` |
| `S11` | `-2` | `g<=p1<p2<(N/p1)^(1/2)`; residual sifted at `p2` | **Chen switching** | distinct `P2`, `Omega>=3` |
| `S12` | `-1` | `a<=p1<1/3<=p2<(N/p1)^(1/2)` | **Chen switching** | distinct `P2`, `Omega>=3` |
| `S13` | `-1` | `b<=p1<g<=p2<(N/p1)^(1/2)`; residual sifted at `sqrt(N/(p1p2))` | **Chen switching** | distinct `P2`, `Omega>=3` |
| `S14` | `-1` | four distinct extracted primes below `N^b`; residual sifted at third factor | **Harman device** | `Omega>=4` only |
| `S15` | `-1` | four distinct extracted primes in Li's mixed `a,b` window | **Harman device** | `Omega>=4` only |

Prime-square and non-coprime exceptional contributions are `o(M)`: square complements number `O(sqrt(N)/log N)`, while if a complement shares a prime divisor with `N`, the prime summand must equal that divisor of `N`.

## 4. Exact prime and semiprime weights

Wu 2004 Lemma 9.1 defines the pointwise basic Chen weight

`delta_{kappa,sigma}=1-s1/2-s2-s3/2+s4/2`.

Wu 2008 Lemma 2.2 combines the two parameter pairs

`(kappa,sigma)=(a,1/3)` and `(b,g)`.

For a prime complement `q=N^u`, the combined coefficient is

`c(u)=0` for `u<a`,
`c(u)=1` for `a<=u<b`,
`c(u)=2` for `b<=u<g`,
`c(u)=3` for `g<=u<1/3`,
`c(u)=4` for `u>=1/3`.

For a distinct semiprime `q=rs`, `r<s`, with

`u=log r/log N`, `v=log s/log N`,

the exact combined coefficient is

`w_2(u,v)=c(u) * 1_{u+2v>=1}`.

Thus define

`G_c(N) = sum_{N-p prime} c(log(N-p)/log N)`

and

`H_c(N) = sum_{N-p=rs, r<s primes} c(log r/log N) 1_{log_N r+2log_N s>=1}`

on the clean coprime support, with the negligible exceptional cases absorbed into `o(M)`.

Since prime complements below `N^(1/3)` contribute only `O(N^(1/3))`,

`G_c(N)=4D_{1,1}(N)+o(M)`.

The formula for `w_2` was checked independently in `outputs/G39/coefficient_audit.py` both from Wu's pointwise `delta` and by literal evaluation of Li's `S1`--`S13` ranges on a dense exponent grid.

## 5. Failed routes and the exact sign loss

### 5.1 Rejected residual-sieve interpretation

An initial term-by-term pass incorrectly required the **original** complement to be rough after extracting factors. That would make terms such as `S14,S15` spuriously zero. The correct Buchstab interpretation is to sieve the residual cofactor. This false route is preserved in `TRACE.md`.

### 5.2 Literal evaluator bug caught adversarially

The first independent `S_i` checker counted a one-factor term even when the unextracted least factor was below `N^a`. It failed at `(u,v)=(0.00155,0.0879)`. After enforcing residual roughness, the independent computations agree. This failure is also recorded in `TRACE.md`.

### 5.3 Higher-factor pointwise sign is false

A stronger attempted statement -- that every final `Omega>=3` Li cell has nonpositive coefficient -- is **refuted**. The literal full-certificate checker sampled 139,671 clean squarefree configurations with `Omega=3,...,6` and found coefficients from `-6` to `+4`; 791 samples were positive. For example, an `Omega=4` exponent cell approximately

`(0.0884883, 0.1301599, 0.1616160, 0.1749873)`

has coefficient `+1`.

This finite checker is not a proof of an infinite theorem, but one explicit correctly interpreted configuration is enough to refute the claimed pointwise sign.

### 5.4 Where information is irreversibly lost

The primary derivation identifies the precise loss:

- **Wu 2008 equation (2.3):** applying the second basic Chen inequality, the positive `S4(kappa2,1/2-3kappa1)` term is explicitly **dropped by non-negativity**. This is the first irreversible lower-bound step and affects only higher-factor configurations.
- **Wu 2008 equations (2.4)--(2.6):** Buchstab substitutions and an upper bound for an `S3` term create the signed `Delta_1,Delta_2` residual.
- **After (2.6):** `Delta_2` is only retained through the aggregate lower bound `Delta_2 >= -Y10-Y11+O(N^(1-a))`.

Therefore the certificate no longer retains a configurationwise sign on `Omega>=3`; it keeps just enough aggregate information to lower-bound `D_{1,2}`.

## 6. The exact missing one-sided lemma

Let `W_P(N)` be `W_Li` restricted to original complements that are prime, and `B_Li(N)` the same fifteen-term functional restricted to all non-prime original complements. Then, aside from the explicit negligible exceptional terms,

`W_Li = W_P + B_Li`,

and `W_P=G_c`.

Li already proves

`W_Li >= (7.8912-o(1))M`.

Hence the following is sufficient:

### `PB-Li` — localized signed non-prime bound

For some fixed `eta>0`, uniformly for every sufficiently large even `N`,

`B_Li(N) <= (7.8912-eta) C(N)N/(log N)^2`.

Then

`W_P(N) >= eta M-o(M)>0`,

so at least one complement is prime and `N` is a sum of two primes.

This is the **weakest scalar one-sided condition relative to the fixed published certificate and its already-proved lower bound**: it upper-bounds exactly the part of that certificate which could remain if no prime complement existed. This is not a claim of absolute logical minimality among all possible number-theoretic hypotheses.

A pure-semiprime variant follows from the aggregate comparison with the two raw Chen weights:

`PB-Li-strong: H_c(N) <= (7.8912-eta)M`.

The number `7.8912` is the sharp threshold available from the published scalar lower bound alone. But it is not plausibly the true semiprime constant: the usual fixed-power model gives

`I_c = integral_a^b du/(u(1-u)) + 2 integral_b^g + 3 integral_g^(1/3) + 4 integral_(1/3)^(1/2)`
`    = 5.847075692749...`,

and with the Hardy--Littlewood heuristic `D_{1,1}~2M` predicts

`H_c ~ 11.6941513855 M`.

So the narrow but realistic research target is `PB-Li`, not the stronger semiprime-only bound.

## 7. Do switching, Harman, or newer distribution results supply PB-Li?

**No result checked supplies it.**

- **Runbo Li 2026:** for `S11`, Chen switching rewrites the remaining cofactor problem and states that the residual `m` is a prime or a `P2`; the switched upper sieve still treats the two parity branches together. The Goldbach-side maximum distribution exponent `19101/32000` improves estimation of the ordinary sieve functional but does not distinguish prime from semiprime residuals.
- **Harman device:** Li uses it for `S14,S15`, both already on `Omega>=4`. It controls part of the higher-factor error, not the prime-versus-semiprime split in the positive mass.
- **Lichtman 2023 / Pascadi 2025:** stronger structured levels of distribution help ordinary sieve estimates but are parity-blind in the required sense; they do not yield the one-target signed restriction `B_Li`.
- **Matomaki--Zuniga Alterman 2025:** weighted switching gives useful almost-prime conclusions under original/switched distribution hypotheses, not a pointwise P/P2 parity separator for this certificate.
- **Friedlander--Iwaniec asymptotic sieve:** this is the relevant precedent for what is missing: an additional bilinear/parity-sensitive axiom can break the parity problem. It does not verify the specific Goldbach `PB-Li` estimate.
- **Cantarini 2026:** diagonal Elliott--Halberstam estimates twisted by `mu` are much closer in *kind* to the needed parity input, but the pointwise every-target statement remains conjectural; proved results are weighted averages under additional hypotheses. Such a theorem would also be substantially broader than `PB-Li`.
- **Jiamin Li--Jianya Liu, August 2026:** arXiv:2606.05224 proves unconditionally Proposition `(1+1.9)`: every sufficiently large even `N` has `N=p+rq` with `r=1` or prime and `r<=q^0.9`; they state an improvement to `1.894` using more intricate parameters and Wu's double sieve. This is a genuine narrowing of the semiprime geometry, but it remains `prime + (prime or constrained semiprime)`. It does not upper-bound `H_c` or `B_Li` and therefore does not prove `PB-Li`.
- **Grimmelt--Teravainen 2025/2026:** the two-Chen-prime exceptional-set theorem gives strong almost-all information but still leaves exceptional targets and does not give the required every-target parity sign on Li's certificate.

## 8. Why PB-Li is narrower than generic `EH_mu`

A generic Möbius-twisted Elliott--Halberstam hypothesis controls many moduli/residue classes and usually a range of truncation parameters. `PB-Li` asks only for the single one-sided number obtained by:

1. fixing the target even `N`;
2. using exactly Li's `a,b,h,g,r0` factor windows;
3. using exactly the coefficients `3,1,-2,-1,...` of Lemma 3.1;
4. using the exact switching/Harman residual conditions of `S11`--`S15`;
5. restricting that fixed functional to non-prime complements;
6. proving only that it lies below `(7.8912-eta)M`.

Thus `PB-Li` is a configuration-local parity bridge. A proof might use a Möbius/Liouville-sensitive bilinear estimate, but the lemma itself demands far less than a full distribution theorem.

## 9. Remaining blockers

1. **[open] PB-Li itself:** no current theorem proves the required every-target one-sided signed non-prime bound.
2. **[open] Analytic representation:** a useful next step is to rewrite `B_Li` as the smallest possible family of bilinear/trilinear signed sums, preserving the exact switching windows rather than upgrading immediately to generic `EH_mu`.
3. **[open] Pointwise target uniformity:** average-over-`N` or exceptional-set results are insufficient for binary Goldbach for every sufficiently large even `N`.
4. **[open] Effectivity:** even a sufficiently-large proof would still need an effective threshold plus finite verification below it to settle all even `N>=4`.

## 10. Reproducibility and provenance

Local audit script:

`outputs/G39/coefficient_audit.py`

It checks the prime/P2 coefficient identities, independently expands Li's literal term ranges, records the corrected residual-roughness failure, samples the full higher-factor signed coefficient range, and evaluates the heuristic semiprime constant. It is an algebraic diagnostic only; it is not a proof of Goldbach.

Primary/current literature used:

1. Runbo Li, **On Chen's theorem, Goldbach's conjecture and almost prime twins II**, *Mathematical Reports* 28(78) (2026), 39--61. DOI `10.59277/mrar.2026.28.78.1.2.39`. Publisher: `https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf`; arXiv `2405.05727`.
2. J. Wu, **Chen's double sieve, Goldbach's conjecture and the twin prime problem**, *Acta Arith.* 114 (2004), 215--273; arXiv `0705.1652`. Relevant: Lemma 9.1 and its pointwise weight proof.
3. J. Wu, **Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2**, *Acta Arith.* 131 (2008), 367--387; arXiv `0709.3764`. Relevant: Lemma 2.2, equations (2.3)--(2.6), and the bound for `Delta_2`.
4. Jared Duker Lichtman, **Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier**, arXiv `2309.08522`.
5. Alexandru Pascadi, **On the exponents of distribution of primes and smooth numbers**, arXiv `2505.00653`.
6. Kaisa Matomaki and Sebastian Zuniga Alterman, **Weighted sieves with switching**, arXiv `2405.19063`, published 2025.
7. John Friedlander and Henryk Iwaniec, **Asymptotic sieve for primes**, *Annals of Mathematics* 148 (1998), 1041--1065; arXiv `math/9811186`.
8. Marco Cantarini, **Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights**, arXiv `2607.09110` (2026).
9. Lasse Grimmelt and Joni Teravainen, **The Exceptional Set in Goldbach's Problem with two Chen Primes**, arXiv `2508.16400`, revised 2026-07-29.
10. Jiamin Li and Jianya Liu, **Theorem (1+1.9) on the Goldbach Conjecture**, arXiv `2606.05224`, manuscript dated 2026-08-12.

## 11. Bottom line for parent synthesis

**[open]** Li's record Chen theorem does not cross the parity barrier.

**[proved_lemma / exact reduction]** Its main squarefree/coprime prime and semiprime coefficients are explicitly recoverable:

`prime: c(u)`,

`distinct semiprime: c(u) 1_{u+2v>=1}`.

**[refuted]** The published functional's `Omega>=3` part has no pointwise favorable sign; an explicit configuration audit finds positive cells.

**[conditional, precise target]** The missing certificate-level statement is the one-sided bound `PB-Li` on the **signed non-prime restriction** of Li's exact fifteen-term functional. This is the narrowest scalar bridge extracted here and is strictly more localized than generic Möbius/Elliott--Halberstam conjectures.

No checked 2025--2026 theorem, including the new `(1+1.9)` result, currently proves that bound for every sufficiently large even `N`.
