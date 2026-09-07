# G957 TRACE

## Task
Strict-blind hostile duplicate of G901 second-Buchstab theorem, with fixed-target discipline and endpoint test at a=1.7510548.

## Strict-blind phase
Read only:
- `00_RESEARCH_PROTOCOL.md`
- `synthesis/PARENT_ROUTE_417_hostile_certified_repaired_threshold_1p7510558.md`
- `outputs/G851/RESULT.md`
- `outputs/G852/RESULT.md`
- `outputs/G853/RESULT.md`
- `outputs/G854/RESULT.md`
- primary/current Lichtman, linear-sieve, and Runbo Li sources.

Did not read G901, G898, Route418, Route425, or derivatives before PROVISIONAL. No broad grep/search of forbidden output/synthesis areas before PROVISIONAL.

Blind derivation recovered:
- physical bad range `1/2 <= L < 1/a`;
- first exposed-prime band `max(1/9,2L-1)<s<19/96`;
- endpoint `vartheta(19/96)=3(19/96)`, hence lower-sieve parameter 2;
- nested Buchstab sign chronology: lower-bound first-exposed residual as lower main term minus upper-bounded two-prime tail, so the outer subtraction gives negative lower main + positive refill;
- therefore a valid gain must reduce the positive refill through a stronger legal two-atom distribution level, not through sign reuse.

A PROVISIONAL report was explicitly stored in durable session `s_f618407a6763aa943af78b10` before forbidden comparison.

## Post-PROVISIONAL comparison
Opened:
- `outputs/G901/RESULT.md`
- `outputs/G898/RESULT.md`
- `synthesis/PARENT_ROUTE_418_candidate_second_Buchstab_1p7510548.md`
- `synthesis/PARENT_ROUTE_425_wave36_maintained_frontier.md`
- later, `outputs/G901/cert_u5_rect.py` only to compare implementation strategy after independent reasoning and an independent Decimal calculation were already obtained.

Recovered proposed triangle:
`1/9 <= s <= 147/1280`, `(1-s)/11 <= v <= 25/128-s`.

Independently audited Lichtman Proposition 5.2. The q2 coefficient is 1-bounded, not prime-supported, so ordered composite `q2=ell*p` is legal. Substitution of Q1/Q2/Q3 exponents reproduces exactly the repaired three-branch level `vartheta(s+v)`.

Checked one-count chronology: on the triangle `v<s`, residual sieve primes are below p, so ell and p are uniquely recovered as largest and second-largest exposed prime factors.

## Primary-source checks
- Lichtman source archive `literature/lichtman_2309.08522_source.tar`; inspected Proposition 5.2 and source line ~1738 with standard linear-sieve formulas.
- Runbo Li published 2026 paper from `outputs/G806/sources/li_2026_published.pdf` / extracted text. Theorem 1.1 states `D_{1,2}(N) >= 1.9728 C(N)N/(log N)^2` for sufficiently large even N.
- Current-source audit found no correction/withdrawal affecting these positive interfaces.

## Independent numerical work
First diagnostic independently evaluated the full favorable triangle numerically and found saving about `1.2225222873e-5`.

A separate old G856 coefficient diagnostic, using the G898 formula rather than G901's checker, gave approximately `1.97280913985423`, matching the published project interval to roughly 1e-10 scale. This was diagnostic only and is not needed in the final decisive argument.

A first fully rational/log-series attempt timed out and produced no usable certificate.

Then built a standard-library-only Decimal certificate with:
- exact `Fraction` geometry;
- 70-digit Decimal arithmetic;
- composite Simpson integration for `log(x-1)/x`;
- analytic `|g''''|<13` bound on `[2,4]` and Simpson remainder;
- 8x8 inscribed rectangle core;
- an extra global `1e-10` numerical guard subtracted from the saving.

Persisted as `outputs/G957/verify_g957.py`.

Executed output:
- guarded second-Buchstab core lower = `9.7913717198798487368e-6`;
- old excess upper from Route417 only = `9.3370323097822742320e-6`;
- independent positive margin = `4.5433941009757450480e-7`;
- PASS.

The old-excess upper is deliberately independent of G901/G856 coefficient integration. It uses only Route417's root bracket `a_*<1.7510558012` and `B(L)<=4/L`, giving exact rational
`47966810228419895783527/5137265100621506875000000000`.

## Source hashes captured
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- Route417: `557a90ecd99faf02f3a0fb20d11babed9d74206da97b1c0f3e519436901a9389`
- G851: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`
- G852: `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`
- G853: `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`
- G854: `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`
- G901 post-PROVISIONAL: `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`
- G898 post-PROVISIONAL: `546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0`
- Route418 post-PROVISIONAL: `7696be77ab9397beec9e688a5e9daf5083bc5788adb3a83375fe7a4df2dbe7fc`
- Route425 post-PROVISIONAL: `63c06e6a5718c11852a1aed2e3cc7d362a3eb57728e51e1205f3bf034984bcce`
- Li published PDF: `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`
- Lichtman source archive: `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`

## Final mathematical status
Hostile duplicate PASS. Endpoint a=1.7510548 has a fixed positive coefficient margin. Recommend parent promotion of Route418 subject to ordinary parent-level scope/hash acceptance. This is not a proof of binary Goldbach; Goldbach remains OPEN.
