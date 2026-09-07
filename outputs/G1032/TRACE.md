# G1032 TRACE

Date: 2026-09-02

## Task

Task packet: `tasks/G1032.md` (`a2e75af7995d3a771dceecf4798782f521d6a40f15bc734fe2ade5a836f4eef7`).

Objective: a high-risk fixed-`N` attack on Proposition `(1+a)` below `1.751`, preserving physical one-count, sign chronology, explicit main coefficients, current-primary-source audit, and child-only output scope.

Protocol read: `00_RESEARCH_PROTOCOL.md` (`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`).

No Lean/lake was run. No push was performed.

## Durable work

A Local Shell Goal session was used and resumed across web turns. The active continuation session is `s_711b199542ea05a45ef4f2ee`.

Goal plan:
1. physical/source legality gate;
2. outward certificate;
3. primary/current source audit;
4. RESULT/TRACE/checker artifacts;
5. scope/hash/freeze/durable completion.

## Initial state

Immediate predecessor outputs G1021--G1027 and G1029--G1031 were absent. G1028 existed but did not certify a new threshold. The maintained promotion-grade point available at the start was frozen G960, `a=1.7510548`.

Frozen dependency status/hash checks performed during the audit included:

- G851 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G854 `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`;
- G856 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G894 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`;
- G895 `ce31d9e1342ff51cda13863dd5eb48b210f1a021d9863f61c28f89b2461ad515`;
- G896 `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf`;
- G960 `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

G958 was found non-frozen/hash-mismatched and was therefore not promoted as a dependency; only the already frozen G960 repair was used positively.

## Discovery path

The key observation was that G960's numerical gain used only a tiny rising-branch triangle with `s+v<=25/128`, while the same `Q2=ell*p` source assignment remains principal-source legal after the anatomy peak as long as the descending level remains above the old level and the residual `Q3` exponent stays positive.

A private SciPy diagnostic over the broad legal region gave a total two-Buchstab gain of about `9.06e-4`. Restricting only to the descending branch gave about `8.94e-4`. This was diagnostic only and is not the proof certificate.

At the strict target `a=1.75099`, the frozen G896 outward evaluator returned the old excess

`[0.0006007536584345903705975350665208728226915754515908315741992539203351746447741846443598,
  0.0006007536584346179147346796447363478601591399378689069060362930382835937262663790568273]`.

That left enough room to seek a conservative directed lower certificate from only the compact post-peak core.

## Physical/source gate

The final core takes

- `eps=1e-10`, fixed total-level shrink `lambda=20 eps=2e-9`;
- `delta=1e-6`;
- `s0=11251/100000`;
- `s_cross=147/1280+lambda/5`;
- `s1=7/50`;
- `z=x^(1/20)`.

For the first `s` piece the lower `v` wall is `25/128-s+delta`; for the second it is `19/160-s/3-2 lambda/15+delta`. The upper wall is `25/96-4s/3-delta`.

Exact `Fraction` checks in `checker.py` give:

- strong anatomy gap `3/2000000 = 1.5e-6`;
- largest retained `t = 668737/3000000 = 0.222912333333... <107/480`;
- strong `Q3` margin `162479/15000000000 = 1.0831933333e-5`;
- literal P5.2 reserves `2.8e-9`, `2.2e-9`, `3.0875e-9`;
- full old-level all-second-prime reserve `74999999/500000000 = 0.149999998`;
- minimum retained second-prime exponent `270316249/3750000000 = 0.072084333066... >1/20`;
- freeze power `3s1=21/50=0.42<1`;
- outer-level margin below `1/a` `96785175099/87549500000000`;
- compact endpoint margin `29/50-1/a = 77871/8754950`;
- no-medium margin `53/768`.

This closed the previously identified physical `p`-range/cutoff blocker: the exact Buchstab identity may be taken with `z=x^(1/20)`, below every new cell, while old-level coverage holds for the complete second-prime sum on each expanded first-prime cell.

## Primary/current sources

### Lichtman

Directly read `outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`, lines around the proposition labelled `proposition:MainProp`. File SHA-256: `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

The literal hypotheses with `-8 eps` and `-15 eps`, 1-bounded source arrays, roughness support, and uniform fixed-residue range were inspected directly.

The live arXiv 2309.08522 record was queried again on 2026-09-02. Targeted searches for correction/withdrawal/erratum found no adverse notice affecting the used proposition.

### Matomäki--Zuniga--Alterman

Directly read `outputs/G128/matomaki_zuniga_2405.19063.txt`, lines around equation (4). SHA-256: `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

The source states `(sF(s))'=f(s-1)` and `(sf(s))'=F(s-1)` with the standard initial pieces. Cambridge Core was checked again; the published 2025 article remains live and targeted erratum/correction searches surfaced no adverse notice.

### Runbo Li

Re-read `outputs/G806/sources/li_2026_published.pdf`, SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`, via `pdftotext`. Theorem 1.1 gives `D_{1,2}(N) >= 1.9728 C(N)N/(log N)^2` for sufficiently large even `N`.

The Romanian Academy 2026 journal record was checked again; targeted correction/retraction searches surfaced no adverse notice.

## Checker construction

Created `outputs/G1032/checker.py`.

The checker uses exact rational geometry throughout. For `Phi` it uses

`Phi(u)=(1+int_2^(u-1) log(t-1)/t dt)/u`, `3<=u<=5`,

and

`-Phi'(u)=[1+I(u)-u log(u-2)/(u-1)]/u^2`.

It partitions `[3,5]` into 256 exact rational bins. `I(a)` on each bin is outward-enclosed by composite Simpson quadrature with an explicit interval fourth-derivative remainder. The lower derivative endpoint is rounded one extra ulp downward and converted to an exact binary rational.

The weakest certified derivative lower bound is

`1290972394438875/1152921504606846976 = 0.0011197400597355535 >0`.

The `(s,v)` core is then divided into exact rational rectangles, 128 x 128 in each of the two `s` pieces. A cell for which the common guaranteed subinterval `[u0_max,u1_min]` is empty is discarded by positivity. This is deliberately conservative.

## Final checker run

Command:

`D:\Program Files\anaconda\python.exe outputs/G1032/checker.py`

Exit code: `0`.

Key output:

- `A=175099/100000 = 1.75099`;
- `postpeak used cells=31774`;
- `postpeak skipped-gap cells=994`;
- retained rational area `1293762146855861179/3200000000000000000000`;
- post-peak source-shrunk saving
  `[0.0006434415127279316397169033362990957891609265247496010314536856121142430423137428226507,
    0.0006434415127279316397169033362990957891609265247496010314536856121142430423137592938055]`;
- frozen G896 old excess
  `[0.0006007536584345903705975350665208728226915754515908315741992539203351746447741846443598,
    0.0006007536584346179147346796447363478601591399378689069060362930382835937262663790568273]`;
- certified net margin
  `[0.00004268785429331372498222369156274792900178658688069412541739257383064931604736376582345,
    0.00004268785429334126911936826977822296646935107315876945725443169177906839753957464944571]`;
- terminal line `G1032_A_1_75099_CERTIFICATE=PASS`.

The original redirected `checker.txt` was UTF-16 because of PowerShell's default redirection encoding; it is regenerated in UTF-8 during closeout.

## Interpretation

The numerical crossing is no longer heuristic. It is a directed interval coefficient certificate on a physically/source-legal region disjoint from G960's original rising-branch gain.

Under the frozen G851--G896 bridge and the rechecked literature inputs, this yields a literature-dependent internally certified proof of Proposition `(1+1.75099)`.

Protocol status is nevertheless `candidate_breakthrough`: an independent blind/hostile audit is still mandatory before project promotion.

Goldbach remains OPEN.

## Scope note

The research protocol normally asks substantive work to be recorded in shared `audit/ACTIVITY.jsonl`, but the G1032 child packet explicitly forbids writes outside `outputs/G1032`. This TRACE is therefore the child-owned durable trace; the parent/integrator may mirror it into shared audit state later.
