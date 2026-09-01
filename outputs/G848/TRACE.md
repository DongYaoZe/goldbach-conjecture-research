# G848 TRACE

Date: 2026-09-01
Logical session: `s_aa385b8bc6777ae2af65020d`

## 0. Task packet and protocol

Read before substantive work:

- `tasks/G848.md`, SHA-256 `0EE9713D7BBD087E6FA2A41262574006B3944A39F6E356BD34B77A6AED7D73DA`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.

Task objective: independently re-audit the numerical integrations and inequalities behind Runbo Li's published `1.9728` lower coefficient; use rigorous interval/rational arithmetic where possible; either certify the decimal internally or identify the precise remaining uncertified numerical residue.

Hard constraints respected: fixed target, no target averaging, no Lean/lake, no push, only `outputs/G848` written. Unfinished G824/G830 were not used as positive evidence.

## 1. Prior frozen project evidence

Read frozen `outputs/G805/RESULT.md`, SHA-256 `9B34FD26B5974CEBFA2844B4DD8E41F0F75E23BDDD23B3224680C4CCCCAD2355`, only to identify how the parent project had classified the Runbo Li theorem. G805 treated the theorem as a primary-source literature input; it did not provide an internal validated numerical enclosure for the `1.9728` decimal.

No sibling result was imported to establish the numerical conclusions of G848.

## 2. Direct primary-source recovery

Located Runbo Li's primary paper/source chain and the arXiv ancillary files for version `2405.05727v4`.

Downloaded directly from arXiv into task-owned storage:

- `outputs/G848/sources/_Goldbach_II.nb`
  - SHA-256 `B100E3FFB6798A25B8E3FE1EFD8FD366E191B918DAABB0814EA5EA1AC442775B`;
- `outputs/G848/sources/SieveFunctions.m`
  - SHA-256 `D05105AD6DDA489B8114BB1C3C0BD1928BC71C783367023125FDA198BA85A545`.

The notebook is an official author-supplied ancillary computation. This provided the actual Mathematica definitions and stored outputs rather than requiring reconstruction from rounded paper decimals.

## 3. Exact final sign ledger

The final weighted numerical functional is

`L = 3*S1 + S2 - 2*S3 - S4 - S5 - S6 - S7 + S8 + S9 + S10 - 2*S11 - S12 - S13 - S14 - S15`.

Extracted the paper's directed printed constants:

- lower: S1 `12.902021`, S2 `6.533916`, S8 `2.421452`, S9 `1.382532`, S10 `0.960457`;
- upper: S3 `10.436523`, S4 `3.311305`, S5 `0.272301`, S6 `5.259433`, S7 `2.659313`, S11 `1.30656`, S12 `3.912436`, S13 `2.835087`, S14 `0.193502`, S15 `0.183611`.

Exact `Decimal` arithmetic gives:

- positive printed contribution `50.004420`;
- negative printed contribution `42.113154`;
- net `7.891266`;
- quarter `1.9728165`;
- margin over `1.9728`: `0.0000165`.

Thus if all paper-directed integral inequalities are valid, the final decimal arithmetic is unquestionably sufficient.

## 4. Author-notebook outputs

Extracted from `_Goldbach_II.nb`:

- S1  `12.902021198305567`
- S2  `6.533916074413712`
- S3  `10.43652258102573`
- S4  `3.3113047428125117`
- S5  `0.27230091024872316`
- S6  `5.25943291095352`
- S7  `2.6593129122924477`
- S8  `2.4214527588254584`
- S9  `1.382532357898414`
- S10 `0.9604572683326614`
- S11 `1.3065591849421172`
- S12 `3.9124355230893557`
- S13 `2.8350861016936713`
- S14 `0.1935019824660735769` with Mathematica precision tag `8.`
- S15 `0.1836102905953584272` with Mathematica precision tag `8.`

Notebook final output: `1.9728182870748967`.

Independent exact decimal recombination of these displayed strings gives:

- raw net `7.8912731482995908359`;
- raw coefficient `1.972818287074897708975`;
- raw coefficient margin above `1.9728`: `0.000018287074897708975`;
- adverse error budget in the unquartered net: `0.0000731482995908359`.

All raw outputs lie on the paper-required side of the rounded printed constants.

## 5. Directed rounding cushions

Computed exact directed raw-to-print distances. The smallest is S14:

`0.193502 - 0.1935019824660735769 = 1.75339264231e-8`.

This immediately establishes that a paper-style termwise rigorous audit needs error control much tighter than a generic six-decimal recomputation for S14.

## 6. Numerical-method source audit

Scanned the official notebook itself.

Found explicit suppression of:

- `NIntegrate::slwcon`;
- `NIntegrate::inumr`;
- `NIntegrate::eincr`.

Found no `AccuracyGoal` and no `PrecisionGoal` string in the notebook.

Several integrations use `WorkingPrecision -> 15`. Critical four-dimensional S14 and S15 use `WorkingPrecision -> 8`, global adaptive Gauss--Kronrod and `MaxErrorIncreases -> 1000`.

Scanned official `SieveFunctions.m`. Near the beginning the package states that it cannot guarantee the accuracy of results computed with the package.

Evidence classification adopted:

- notebook values are strong reproducibility evidence;
- notebook values are not outward-rounded mathematical interval enclosures;
- the absence of visible NIntegrate warnings is not meaningful because relevant warnings are disabled.

No claim is made that any of these implementation choices cause an incorrect result.

## 7. Local independent rerun attempts

Checked for a local Wolfram engine (`wolframscript`, `MathKernel`, `math`, `WolframKernel`): none installed.

Attempted a direct independent four-dimensional numerical cross-check using SciPy-style adaptive integration, but the project Python environment has no SciPy. This attempt produced no numerical result and is not used as evidence.

A second ordinary floating-point quadrature would not have supplied the rigorous one-sided error enclosure requested by G848 in any event, so the audit focused on exact source reconstruction and rigorous residual reduction rather than installing or trusting another nonvalidated numerical stack.

## 8. G1 splice discovery

The notebook defines/evaluates auxiliary

`G1 = 6.069319445274914`.

The paper uses the safe directional decimal

`G1 < 6.06932`.

However S11--S15 in the notebook embed the raw machine value rather than the safe upper endpoint.

Set

`1+r = 6.06932 / 6.069319445274914`.

Exact Decimal arithmetic gives

`r = 9.139823517311558...e-8`.

For nonnegative `A,B` and `r>=0`, proved elementary lemma

`min(A,(1+r)B) <= (1+r) min(A,B)`.

Therefore scaling the raw S11--S15 values by `1+r` is a coarse but source-safe way to account for replacing the embedded raw G1 by the paper upper endpoint, conditional on the raw base integral values.

Results:

- S11 remains below paper upper by about `6.9564e-7`;
- S12 remains below by about `1.1932e-7`;
- S13 remains below by about `6.3918e-7`;
- S15 remains below by about `6.9262e-7`;
- S14 scales to `0.193502000151813276798...`, which exceeds `0.193502` by
  `1.518132767982807...e-10`.

Equivalent raw-S14 threshold under this repair:

`0.193501982314260313977...`.

Notebook raw S14 is above that threshold by

`1.518132629228164...e-10`.

Interpretation recorded carefully: this is not a counterexample to the mathematical integral bound. It is the precise failure of the simplest monotone repair of the notebook/paper G1 mismatch.

## 9. S14/S15 linear-sieve simplification

The S14 well branch uses

`s=(Theta(t1,t2,t3)-t1-t2-t3-t4)/t4`.

Its last Boolean inequality gives `s>1`.

Use source maximum distribution level `Theta <= 19101/32000`, all `ti>=1/k1`, and `k1=11.49=1149/100`:

`s <= (19101/32000)*(1149/100)-4 = 9147049/3200000 = 2.8584528125 < 3`.

Exact rational arithmetic verifies the inequality.

For dimension-one linear sieve, source definition has `F(s)=2e^gamma/s`, `f(s)=0` for `s<=2`, and `(sF(s))'=f(s-1)` for `s>=2`. Thus for `2<s<3`, `f(s-1)=0`, and the same formula for F continues. Therefore throughout the S14 well branch

`F(s)=2e^gamma/s` exactly.

The same reversed argument applies to S15.

Consequence: a successor rigorous interval checker for S14/S15 can eliminate the legacy SieveFunctions numerical F call from the sensitive 4D branch. It still needs:

- a certified one-sided G1 value;
- explicit interval handling of Theta/Boole/Min boundaries;
- interval evaluation of the explicit omega1/log/dilog branch and four-dimensional integral.

## 10. Why full G848 internal certification stops here

A complete termwise certificate would need validated one-sided enclosures for all numerical integrals, especially S14. The official notebook contains ordinary adaptive quadrature values and precision metadata, not a proof that the exact integral lies on one side of each printed decimal.

G848 found no source-supplied interval/error certificate that can be combined with the tiny S14 cushion.

The strongest exact positive outcome is therefore:

- full source reconstruction;
- exact signed arithmetic certification;
- exact rounding-direction/cushion certification relative to stored raw outputs;
- exact identification of the numerical-method gap;
- exact G1/S14 residual `1.51813e-10` for the simplest safe repair;
- exact simplification of the S14/S15 linear-sieve branch.

The final evidence status is `PARTIAL INTERNAL NUMERICAL CERTIFICATION`, not full certification and not refutation.

## 11. Task-owned checker

`checker.py` verifies:

- input/source hashes;
- source output strings;
- exact printed/raw signed arithmetic;
- all directed raw/print comparisons and smallest cushion;
- notebook warning/precision markers and package disclaimer;
- G1 monotonicity residual;
- exact rational `s<3` bound.

The checker explicitly states that it does not certify the NIntegrate values themselves.

## 12. Final classification

- Runbo Li `1.9728` theorem: literature/primary-source result, **not refuted**.
- Exact decimal combination: **proved**.
- Author notebook reconstruction: **source-verified**.
- Full numerical interval certification: **open**.
- Sharpest paper-style residue: **S14 outward upper enclosure**, with the G1 monotone-repair discrepancy `1.51813e-10`.
- Binary Goldbach: **OPEN**.
## 13. Continuation clarification: local S14 residue versus global coefficient

Exact Decimal recomputation after the continuation shows that the G1 splice identified above is not itself a global threat to `1.9728`.

If only S14 is enlarged from the printed `0.193502` to the crude G1-safe scaled raw value `0.1935020001518132768...`, retaining every other paper-directed decimal, the final coefficient is

`1.97281649996204668080042982459863432599...`,

still above `1.9728` by `1.6499962046680800e-5`.

If, more coarsely, all raw G1-dependent terms S11--S15 are multiplied by `6.06932/6.069319445274914` and the other paper-directed values retained, the conditional coefficient is

`1.97281721056448369312332719537531174179...`.

Therefore the `1.51813e-10` S14 excess is classified only as a failure of the simplest *individual printed-bound* repair. The actual unresolved certification gate remains the lack of validated outward enclosures for the underlying numerical integrations.
## 14. Primary-source status recheck

On 2026-09-01, rechecked the official Romanian Academy / Mathematical Reports 2026 issue, the current author publication page, and targeted title/DOI searches. The article remains listed as published in vol. 28(78), nos. 1--2, pp. 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`. No erratum, correction, retraction, or withdrawal notice surfaced in the targeted searches.

This status check was used only to satisfy the protocol requirement that positively cited external material be current; it does not upgrade the uncertified numerical quadratures.

