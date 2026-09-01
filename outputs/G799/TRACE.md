# G799 TRACE

Task: Independent Lichtman interface audit for Bado fixed-N residues.  
Date: 2026-09-01.  
Durable child: `goldbach-g799-260901`.  
Bound Local Shell logical session: `s_1c471d1a01765a44c1105014`.  
Write scope: `outputs/G799` only.

## Protocol intake

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G799.md`.
- Read `tasks/G799_PROMPT.txt`; bound the required durable child session with:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g799-260901 --session-id s_1c471d1a01765a44c1105014`.
- Read the Wave34 manifest and Route385 parent synthesis to identify the intended audit boundary.
- Read `outputs/G771/RESULT.md` and `TRACE.md` only as project/provisional context for locating Bado/Lichtman references; did not treat that sibling result as independent mathematical evidence.
- Enforced one adversarial fixed even Goldbach target `N`; target averaging was never used as a positive substitute.
- No Lean/lake. No push. No writes outside `outputs/G799` after assignment.

## Primary sources inspected

### Lichtman

Primary source:
- Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.
- Local primary TeX archive: `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`.

Exact primary-source items inspected:
- Definition 2.1 (Siegel–Walfisz condition).
- Proposition 3.1 / Type-II framework and its proof.
- Proposition 3.2 (divisor function in progressions).
- Heath–Brown identity and Lichtman's own post-HB reduction.
- Lemmas 4.1, 4.2, 4.3.
- Proposition 5.2 (well-factorable estimate for convolutions).
- Section 6 definition of `D^well`, the anatomy function `vartheta_alpha(t)`, modified Iwaniec sieve weights, and Proposition 6.6.

Status check through 2026-09-01:
- arXiv record showed only v1, submitted 2023-08-30.
- No newer arXiv version, correction or withdrawal surfaced in the targeted check.
- No journal reference was displayed on the arXiv record checked.
- Classified as primary preprint source, not as refereed publication.

### Bado

Primary manuscript inspected:
- Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded preprint, 2026-08-19, DOI `10.13140/RG.2.2.17384.64003`.

Relevant portions independently traced:
- baseline Proposition 4.1 and its Lichtman Proposition 5.2 substitution;
- Proposition 4.5 and double Heath–Brown factor split;
- discussion explicitly saying Proposition 4.5 is not a direct application of Lichtman Proposition 6.6;
- Appendix B hierarchy and assertion that coupled inequalities are separated into polylogarithmically many boxes.

## Exact theorem-interface checks

### A. Growing residue

Lichtman Proposition 5.2 explicitly has
`sup_{0<|a|<x^(1+eps)}`.
Thus Bado may take `a=N` provided the local convolution scale satisfies `N<x^(1+eps)`. In Bado `x=N^(1+o(1))`, so this is true for every fixed small `eps` and sufficiently large `N`.

Lichtman Proposition 3.2 explicitly has
`sup_{a!=0}`.
No exceptional residue set occurs.

Conclusion: no fixed-N quantifier failure at these two interfaces.

### B. Proposition 6.6 warning

Lichtman Proposition 6.6 is displayed with implied constant `<<_{a,A,eps}`. Direct substitution of a growing `a=N` is therefore not licensed by its statement. Bado explicitly avoids treating it as the analytic input and returns to Propositions 5.2/3.2; this escape was recorded as valid.

### C. Sequence hypotheses

Definition 2.1 requires a full Siegel–Walfisz condition with an auxiliary coprimality variable `d`. The source explicitly lists `1`, `mu`, and prime indicator as examples.

Proposition 5.2 additionally requires the short sequence to be supported on `P^-(n)>=z0` and both bilinear sequences to be 1-bounded.

Lichtman's own proof after applying Heath–Brown with `k=3` retains roughness on every factor and groups medium factors (including Möbius factors) into his Type-II proposition. This establishes the intended rough-HB interface, although Bado's citation should state the route more explicitly.

### D. Coefficient truncation

Bado attributes long-coefficient truncation to Lichtman Lemma 4.3.

Primary-source check:
- Lemma 4.3 only says a rough divisor-bounded sequence that is already Siegel–Walfisz remains Siegel–Walfisz after imposing `tau(n)<=log^C x`.
- It does not prove that the tail of an arbitrary divisor-bounded long coefficient is negligible.
- In Lichtman's own proof, the negligible tail is discarded using Lemma 4.1 (divisor-function/Shiu bound); only then is the surviving coefficient normalized to 1-bounded size, with Lemma 4.3 used to preserve SW on the short side.

Classification: wrong citation/incomplete local argument, repairable by following Lichtman's proof literally.

### E. Separation of inequalities

Double HB boxes retain parent-product constraints for the `r` and `q` prime blocks. Lichtman Lemma 4.2 is a uniform-in-residue separation lemma for finitely many monomial inequalities and provides the appropriate short-box reduction. Bado's appendix asserts such separation but the Proposition 4.5 interface does not spell it out.

Classification: unresolved bookkeeping interface; likely repairable but must be written and re-audited.

## Exponent calculations

### Baseline Proposition 4.1

Substitution:
- short factor `U=x^rho`;
- `Q1=x^(rho-2eta)`;
- `Q2=x^(1-2rho-10eta)`;
- neutral factor intended as `Q3=1`;
- residue `a=N=x^(1+o(1))`;
- spectral exponent `theta=7/32`.

The two critical zero-order thresholds obtained from Proposition 5.2 are:
- condition 3: `rho>(3+theta)/8=103/256`;
- condition 4: `rho>(3-2theta)/(8-6theta)=41/107`.

Difference:
`103/256-41/107=525/27392≈0.0191662`.

Margins relative to the theorem losses:
- condition 3: `8(rho-103/256)+37 eta-o(1)`;
- condition 4: `(8-6theta)(rho-41/107)+(37-20theta)eta-o(1)`.

`Q2>1` follows from `rho<=1/2-delta` with `eta<<delta`.

Minor literal point: Lichtman's convention is `q~Q` iff `Q<q<=2Q`, so the atom `q3=1` is not literally represented by `Q3=1`. Recorded as an elementary neutral-factor patch.

### Anatomy-dependent Proposition 4.5

For Goldbach scale `alpha=1`, `theta=7/32`, Lichtman's Section 6 function is
`vartheta_1(s)=min{(1+s)/2,(32-34s)/39,57/64-3s/2}`,
with balance point `25/128` and maximum `153/256`.

Bado sets lower-sieve level `x^(vartheta_1(s)-s-Ceps)` and Type-II modulus split
- `D1=x^(nu-2eps)`;
- middle factor `ell~x^s`;
- `D3=x^(vartheta_1(s)-s-nu+2eps)`.

Substitution into Proposition 5.2 gives the three branch inequalities exactly:
- second size inequality corresponds to `vartheta<(1+s)/2`;
- residue-sensitive inequality corresponds to `vartheta<1-(theta+3s)/2`;
- exceptional-spectrum ratio inequality corresponds to `(1+theta)vartheta<1-(3/2-2theta)s`.

A fixed `C` such as 10 has room to absorb the explicit `8eps`, `15eps` losses before reserving further hierarchy for local `o(1)` conversions.

At `s=19/96`, `nu=1/3`, raw third-factor margin:
`19/32-19/96-1/3=1/16`.

### Type-II lower endpoint defect

Bado states `eps<=nu<=1/3-eps`, but `D1=x^(nu-2eps)` is below 1 whenever `nu<2eps`. At `nu=eps`, Proposition 5.2's first condition would require a nondegenerate modulus scale below 1.

Classification: literal failure of written factor split on `nu in [eps,2eps)`. Repair requires a separate case/neutral factor or a wider Type-II lower threshold with nested small parameters. No such repair was found in the current manuscript.

### Complementary Proposition 3.2 branch

Bado has remaining coefficient product `M<=N^(10eps)` and modulus
`ell d<=x^(vartheta_1(s)-c eps)<=x^(153/256-c eps)`.

Proposition 3.2 allows modulus up to `(x/M)^(2/3-3eps)`.
Zero-order margin:
`2/3-153/256=53/768≈0.0690104`.
Thus small `M=x^{O(eps)}` and theorem losses can be absorbed for sufficiently small `eps`.

Because `P^+(d)<ell`, the factor `ell` is the unique largest prime of `ell d`; hence `(ell,d)->ell d` is injective. Modified well-factorable sieve weights are 1-bounded by the definition of well-factorability (factor level as `D*1`). This lets the weighted pair sum be dominated by the unweighted modulus sum in Proposition 3.2 after dyadic subdivision.

Remaining literal bookkeeping: separate product-range inequalities/subintervals and the possible second HB logarithm must be removed/handled explicitly.

## Coprimality audit

Propositions 5.2 and 3.2 require modulus factors coprime to the residue. Bado's Goldbach sieve physically excludes primes dividing `N`; the Buchstab prime is also restricted away from `N`, so the intended moduli are coprime to `N`.

Bado's sentence that noncoprime terms can be discarded merely because the congruence has no solutions is insufficient after the sum has been written as a discrepancy: the expected term can survive. The proof should derive coprimality from the original sieve support instead. Recorded as a wording/interface correction, not an exponent obstruction.

## Final adversarial ledger

Positive findings:
1. Proposition 5.2 genuinely supports a growing fixed Goldbach residue `N`.
2. Proposition 3.2 is uniformly valid for every nonzero residue.
3. Bado correctly avoids direct use of nonuniform Proposition 6.6.
4. Baseline `rho>103/256` substitution has explicit positive margins.
5. Interior anatomy-dependent Type-II inequalities match all three branches of Lichtman's function.
6. Complementary two-large branch has fixed modulus margin `53/768`.

Defects/gaps:
1. Wrong citation/incomplete argument for long-coefficient truncation (Lemma 4.3 vs Lemma 4.1 + 4.3).
2. Genuine unhandled small-`nu` endpoint `D1<1` on `nu in [eps,2eps)`.
3. Coupled HB parent-range inequalities not locally separated into the literal theorem formats.
4. Coprimality explanation must come from physical sieve support, not “no congruence solution” alone.
5. Neutral `q3=1` is not literally a `q3~1` dyadic block under Lichtman's convention.
6. Rough-HB Siegel–Walfisz interface should be cited through Lichtman's own HB reduction rather than asserted from Definition 2.1 alone.
7. Complementary branch should explicitly reduce possible logarithmic/subinterval decorations to the exact Proposition 3.2 statement.

## Conclusion before mechanical completion

G799 certifies the primary Lichtman residue-uniformity interface and the main exponent algebra, but does **not** certify Bado Proposition 4.5 as literally proved. The Bado `(1+1.768)` preprint remains a repairable candidate breakthrough requiring a revised endpoint/interface proof and independent re-audit. Goldbach remains OPEN.

## Mechanical completion

- Scope validation: pre-freeze output tree contained only `outputs/G799/RESULT.md` and `outputs/G799/TRACE.md`; repository status for the owned path was `?? outputs/G799/`, with no child write outside the owned directory.
- Secret scan of G799 Markdown files: no findings.
- `RESULT.md` frozen read-only.
- SHA-256 independently computed and rechecked: `008309f922ac73f2e2647e9f5f3be5e824c7e72f182e231238e28ec71a458b03`.
- Hash recorded in `RESULT.sha256`.
