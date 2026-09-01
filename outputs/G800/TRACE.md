# G800 TRACE

Task: hostile audit of Bado double Heath–Brown factorization ranges.  
Cutoff: 2026-09-01.  
Durable Local Shell session: `s_43196f69bfb00aade322ea2b`.  
Write scope: `outputs/G800` only.

## Protocol intake

1. Read `tasks/G800.md` and `00_RESEARCH_PROTOCOL.md`.
2. Read frozen/maintained parent evidence: `outputs/G771/RESULT.md`, `outputs/G771/TRACE.md`, `synthesis/PARENT_ROUTE_385_candidate_Bado_1plus1p768_breakthrough_gate.md`, Route392, Route395, and the Wave34 manifest.
3. Did not use unfinished Wave34 sibling outputs as proof inputs.
4. Kept one adversarial sufficiently large fixed even `N`; no averaging over targets was substituted.
5. No Lean/lake. No push. No destructive operation. Wrote only under `outputs/G800`.

## Primary-source audit

### Bado preprint

Primary item inspected online:
- Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, 19 Aug 2026, DOI 10.13140/RG.2.2.17384.64003.
- ResearchGate publication page: `https://www.researchgate.net/publication/412685441_Restricted_almost-prime_representations_in_the_binary_Goldbach_problem`.

Sections/lines reconstructed:
- §2.2: Bado's restatement of Lichtman Proposition 5.2 and the three-factor modulus conditions.
- Lemma 4.3: freezing the moving Buchstab cutoff on short `ell` intervals; support primes of `d` are `<Y<ell`, so `(d,ell)=1`.
- Lemma 4.4: double Heath–Brown bookkeeping.
- Proposition 4.5: Type-II and two-large complementary cells.
- Appendix A: two-dimensional Abel passage from `Λ(r)Λ(q)` to prime indicators.
- Appendix B: order of parameters and polylog restoration.
- Appendix E: repeated algebra for the transfer proposition.

Status search on 2026-09-01:
- source still labels the item a preprint / early-stage work;
- targeted searches found no arXiv version, journal publication, correction, withdrawal, or retraction.
- Therefore the preprint was treated as an unverified candidate, not established literature.

### Lichtman primary source

Primary item inspected:
- Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1, `https://arxiv.org/pdf/2309.08522`.

The following statements were read directly from the primary PDF:
- Lemma 3.3 (Heath–Brown identity): each single `k=3` expansion contributes one `log n1` factor.
- Proposition 3.2: `N1,N2>x^(3epsilon)`, `N1N2M~x`, `Q<=(x/M)^(2/3-3epsilon)`, divisor-bounded `alpha_m`, uniform nonzero residue; the paper explicitly adds a version with one factor `log n1`.
- Lemma 4.1: Shiu-type divisor-function bound in progressions.
- Lemma 4.3: truncating a rough divisor-bounded **Siegel–Walfisz short sequence** by `tau(n)<=log^C x` preserves Siegel–Walfisz.
- Proposition 5.2: 1-bounded `alpha_n,beta_m`; rough SW short coefficient; 1-bounded three modulus-factor coefficients; uniform `0<|a|<x^(1+epsilon)`.
- Section 6: Iwaniec's modified upper/lower linear-sieve weights are well-factorable, with the original ordinary weights not well-factorable by a minor technicality.

Mandatory PDF screenshots were inspected for the source theorem pages (Prop. 3.2, Prop. 5.2, Lemmas 4.1/4.3) during the web audit.

## Reconstruction trail

### 1. Double HB geometry

For `r~N^rho`, `q~N^(1-rho)`, `21/50<rho<1/2`, apply the `k=3` identity to both prime variables.
- each expansion has at most six factors;
- total at most twelve;
- under failure of the medium interval `[N^eta,N^(1/3-eta)]`, each expansion must contain a large factor because six small factors cannot produce its full size;
- each expansion can contain at most one large factor for sufficiently small `eta`;
- hence the complement has exactly two large factors, one from each expansion, and at most ten small factors with product `M<=N^(10eta)`.

Hostile correction: Lemma 4.4's phrase “exactly one alternative” is not a logically disjoint dichotomy. The proof establishes `not TypeII => two-large`; a Type-II box could also satisfy the geometric two-large description. For coverage, prioritize Type II whenever a medium variable exists.

### 2. Type-II exponent map

For isolated `A=x^nu`, Bado sets
- `D1=x^(nu-2epsilon)`;
- `D3=x^(vartheta_*-s-nu+2epsilon)`;
- `Q1~D1`, `Q2~x^s`, `Q3~D3`.

Recomputed the principal exponents from Lichtman Proposition 5.2:
- condition (9): `2 vartheta_*-s<1` => `vartheta_*<(1+s)/2`;
- condition (10): `theta+2vartheta_*+3s<2`; for `theta=7/32`, `vartheta_*<57/64-3s/2`;
- condition (11): `2theta(vartheta_*-2s)+2vartheta_*+3s<2`; for `theta=7/32`, `vartheta_*<(32-34s)/39`.

Thus Bado's three principal facets are correct.

### 3. Exact diagnostics

Used Local Shell Python with exact `fractions.Fraction` arithmetic.
- at `s=19/96`, the three `vartheta` branches are `115/192`, `1213/1872`, `19/32`; the minimum is `19/32`;
- `19/32 - 19/96 - 1/3 = 1/16`, so the top `s` endpoint leaves a positive principal `D3` margin;
- `2/3 - 153/256 = 53/768 ~=0.0690104167`.

For the complementary modulus check, solved the conservative small-epsilon inequalities numerically using only standard Python:
- with original `M<=x^(10epsilon)`, `153/256+2e < (1-10e)(2/3-3e)` remains true below the smaller root about `0.0060079969`;
- with a repair hierarchy `eta_HB=4e`, hence `M<=x^(40e)`, the analogous smaller root is about `0.0021975770`.

These computations are diagnostic support for margin existence, not an infinite theorem by themselves.

## Concrete defects found

### A. Lower Type-II epsilon split

Bado takes `epsilon<=nu<=1/3-epsilon` but prescribes `D1=x^(nu-2epsilon)`.
- for `epsilon<=nu<2epsilon`, `D1<1`;
- at `nu=epsilon`, setting `Q1=1` would still fail the strict source inequality `Q1<A x^(-epsilon)`.
- the proof explicitly checks `D3>=1` but not `D1>=1`.

Proposed repair (not silently imported): separate HB margin and source margin, e.g. `eta_HB=4epsilon_source`, or reclassify factors below a larger threshold as small. The complementary exponent gap can absorb the increased residual product.

### B. Two logarithms, not one

Each HB identity has a `log n1`; applying it to `Λ(r)` and `Λ(q)` yields a product of two log factors in generic boxes.
- Bado Lemma 4.4 says only “one possible logarithmic factor”.
- the complementary cell says “at most one logarithmic factor on a large variable”.
- Lichtman Proposition 3.2 explicitly states only a one-log extension.
- Lichtman Proposition 5.2 requires 1-bounded coefficients.

Therefore a uniform two-log removal/normalization lemma is missing. Polylog size suggests an elementary repair via partial summation/normalization plus stronger requested log saving, but the source theorem cannot simply be cited verbatim as the text currently does.

### C. Wrong truncation citation

Bado claims Lichtman Lemma 4.3 truncates divisor-bounded `beta_v` to polylog size with arbitrary log saving. Direct source reading refutes that attribution.
- Lemma 4.3 only preserves the SW property of a rough short `alpha_n` after a `tau` cutoff.
- Lichtman's own Proposition 3.1 proof first uses Lemma 4.1 to discard the high divisor-coefficient set and then invokes Lemma 4.3 only to preserve SW.

A Shiu/Lemma-4.1-style reduction with Bado's actual modulus and interval ranges must be supplied.

## Positive interface checks

1. Fixed residue: in Prop. 5.2, residue uniformity `|a|<x^(1+epsilon)` accommodates `a=N` because `x` differs from `N` only by polylog factors on the retained product range. Prop. 3.2 is uniform over nonzero residue.
2. Cutoff freezing removes dependence of lower-sieve coefficients on the running `ell`.
3. HB coefficients are box-dependent but modulus-independent.
4. In the complementary Prop. 3.2 use, `(ell,d)->ell d` has bounded/in fact unique multiplicity because all primes of `d` are below `Y<ell`; `ell` is the unique largest prime factor of the source modulus.
5. Restoration count is polylogarithmic: at most `log^12 N` HB dyadic boxes plus fixed log powers from short intervals, modulus splitting, and inequality separation.
6. No separate single-large terminal cell survives the double decomposition's no-medium complement.

## Classification decision

- Principal exponent polytope: passed.
- Exhaustive cell geometry after priority interpretation: passed.
- Source-legal theorem invocation as written: failed on three local interfaces (epsilon split, two logs, truncation lemma).
- Irreparable uncovered exponent cell: none found.
- Candidate repair: plausible but conditional; requires a new end-to-end re-audit.
- Goldbach: OPEN.

## Output operations

Created only:
- `outputs/G800/RESULT.md`
- `outputs/G800/TRACE.md`

After content finalization, the completion sequence performs scope validation, secret scan, SHA-256 generation, RESULT read-only freeze, and durable plan/session completion.

## Final freeze / validation

- RESULT.md read-only: PASS.
- Frozen SHA-256: $h.
- RESULT.sha256 stores the standard sha256sum-style line and matches the frozen bytes: PASS.
- Task-scoped native secret scan over Markdown files: zero findings before freeze; repeated full-tree scan follows.
- Scoped git status --short -- outputs/G800: only the new task-owned outputs/G800/ tree.
- Exact owned files: RESULT.md, RESULT.sha256, TRACE.md.
- No file outside outputs/G800 was written by G800.
- Mathematical status remains: Bado Prop. 4.5 **not certified as written**; repairs plausible but conditional; Goldbach OPEN.
