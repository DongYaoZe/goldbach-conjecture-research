# G853 TRACE — small-ν Type-II endpoint repair

## 0. Task and protocol

Task: `tasks/G853.md`.

Objective: resolve the exact `ν in [epsilon,2epsilon)` defect in the Bado/Lichtman Type-II transfer, either by a separate small-ν case or by a two-margin Heath--Brown hierarchy. Verify every Lichtman Proposition 5.2 inequality and the complementary Proposition 3.2 inequalities with explicit slack.

Durable child: `goldbach-g853-260901`.

Logical session: `s_f294b4eb136404d0962f7ff1`.

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`09a524864572b8546bc1832ec5b6585cf04ee0bbd0f43a27387b71d93e9a1c44`.

Prompt SHA-256:

`f61566a9420ecd7319a099184f0771be89be9277fb2dd9e16eba52b6a9b2a73c`.

No Lean/lake. No push. Writes restricted to `outputs/G853`.

## 1. Dependency gate

The task packet names G824/G830 as unfinished-at-dispatch and forbids positive use unless later freeze/hash-valid before the dependency gate.

Observed at the gate:

- G824: `RESULT.md` read-only, but `RESULT.sha256` absent.
- G830: `RESULT.md` writable, `RESULT.sha256` absent.

Therefore neither was imported as positive evidence. The G853 proof does not depend on them.

Relevant older hostile guidance/corroboration:

- G800 `RESULT.md`, observed SHA-256
  `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5`.
  It pointed to the double-HB geometry and the `D1<1` endpoint defect. Because G800 had no `RESULT.sha256` sidecar at this check, G853 did not treat it as a frozen load-bearing dependency; the geometry and defect were re-read from Bado's current author full text and checked against Lichtman's primary TeX.
- G809 was used only as a proposition-number/source map. The positive theorem hypotheses were then read directly from the primary Lichtman TeX.

## 2. Exact defect reconstructed

G800's audited Bado Type-II setup has a selected medium factor

`U=X^ν`

and the same-epsilon split

`D1=X^(ν-2epsilon)`,
`D3=X^(vartheta_*-s-ν+2epsilon)`.

The first Lichtman 5.2 condition is

`Q1<U X^(-epsilon)`.

For `ν in [epsilon,2epsilon)`, `D1<1`. At `ν=epsilon`, replacing `D1` by 1 cannot satisfy the strict source inequality, whose right side is also 1 on the exponent scale. This is a literal source-range defect, not merely missing epsilon prose.

## 3. Primary-source audit

Local primary archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`.

Inspected `primesAPGold2.tex` directly with `tar -xOf`.

### Proposition 3.2 mapping

Author TeX lines 516--529, label `proposition:DoubleDivisor`:

- `N1,N2>=x^(3epsilon)`;
- `N1N2M~x`;
- `Q<=(x/M)^(2/3-3epsilon)`;
- two large variables rough;
- residual coefficient divisor-bounded;
- uniform in all nonzero residues;
- optional one `log n1` factor.

### Proposition 5.2 mapping

Author TeX lines 1176--1194, label `proposition:MainProp`:

- `Q1<N x^(-epsilon)`;
- `N^2 Q2 Q3^2<x^(1-8epsilon)`;
- `a^theta NQ1Q2^5Q3^2<x^(2-15epsilon)`;
- `(NQ3/Q2)^(2theta)NQ1Q2^5Q3^2<x^(2-15epsilon)`;
- convolution coefficients 1-bounded; short one SW and rough;
- modulus coefficients 1-bounded;
- uniform `0<|a|<x^(1+epsilon)`.

A current arXiv check on 2026-09-01 showed arXiv:2309.08522 still as v1, submitted 30 Aug 2023, with no withdrawal notice found.

A current ResearchGate source check exposed Bado's author full text dated 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`. Lemma 4.4 and Proposition 4.5 were read there directly for the load-bearing double-HB geometry and the literal same-epsilon Type-II split. Bado is the object under repair, not an imported positive theorem in G853.

## 4. Chosen repair

Rejected approach: set `Q1=1` on the small-ν endpoint. This fails at `ν=epsilon` because the source inequality is strict and gives no exponent room.

Chosen approach: two independent margins.

Let

`δ = epsilon_Lichtman`,

`0<δ<=10^(-4)`,

and use Heath--Brown scale threshold

`η=4δ`.

Define

`vartheta(s)=min{(1+s)/2,57/64-3s/2,(32-34s)/39}`,

`vartheta_*=vartheta-50δ`.

Classification:

- small `<η`;
- medium `[η,1/3-η]`;
- large `>1/3-η`.

Priority: any medium factor -> Type II; otherwise -> two-large complement.

This deliberately reclassifies the old dangerous lower band as small rather than pretending it creates a legal Type-II modulus factor.

## 5. Coverage geometry

Each k=3 HB expansion has at most six factors.

For `δ<=10^-4`, six small factors have total exponent `<24δ<=0.0024`, impossible for either physical prime scale (`rho>21/50`, `L>1/2`).

Two large factors have product exponent `>2/3-8δ>=0.665866...`, larger than both prime-scale upper exponents (`1/2` and `29/50`).

Therefore no-medium implies exactly one large variable from each expansion and at most ten small residual factors:

`M<=X^(40δ)`.

The outer s interval remains nonempty. Worst principal width:

`19/96-4/25=91/2400`.

With one `δ` endpoint margin on each side:

`91/2400-2δ >=2263/60000` at `δ=10^-4`.

## 6. Anatomy calculations

Two exact bounds were proved.

### Maximum level

The increasing branch `(1+s)/2` and decreasing branch `57/64-3s/2` meet at

`s=25/128`,

with common value

`153/256`.

The third branch is larger there, so

`max vartheta=153/256`.

### D3 floor

Branchwise on the relevant s interval,

`vartheta-s-1/3>=1/16`.

Equality for the controlling branch occurs at `s=19/96`.

## 7. Type-II split and exact source slacks

For a genuine medium factor

`4δ<=ν<=1/3-4δ`,

set

`Q1=X^(ν-2δ)`,
`Q2=X^s`,
`Q3=X^(vartheta_*-s-ν+2δ)`.

Then:

- `Q1` exponent at least `2δ`;
- `Q3` exponent at least `1/16-44δ`, hence at least `581/10000` for `δ<=10^-4`.

Lichtman 5.2 slacks:

1. `Q1<U X^-δ`: exponent slack `δ`.
2. `U^2Q2Q3^2<X^(1-8δ)`: slack `88δ`.
3. fixed-target `a=N0` condition: use `N0<X^(1+δ)` for sufficiently large N0. Slack
   `[100-(17+theta)]δ=(2649/32)δ` for `theta=7/32`.
4. exceptional-spectrum condition: slack
   `[100(1+theta)-(17+4theta)]δ=104δ`.

All are fixed positive exponents once `δ` is fixed. Polylog/dyadic transport costs are `X^o(1)` and can be absorbed while retaining a positive fraction of these reserves.

## 8. Complementary Prop. 3.2 slacks

No-medium gives

`N1,N2>X^(1/3-4δ)`,
`M<=X^(40δ)`.

The source lower-size condition has reserve

`1/3-7δ`.

The modulus level satisfies

`Q<=X^(153/256-50δ)`.

The source permits exponent

`(1-40δ)(2/3-3δ)`.

Difference:

`53/768 +(61/3)δ+120δ^2`.

At `δ=10^-4` this is

`1420899/20000000=0.07104495`.

Thus the complement actually has more than the zero-margin `53/768` reserve after the deliberate `-50δ` level lowering.

## 9. Fixed-target, sign, and one-count audit

- Goldbach target remains one fixed adversarial even `N0`.
- No target average inserted.
- HB identities and their Mobius/log signs unchanged.
- Medium branch gets priority; complement is only no-medium. No double count.
- No physical sign is recreated after a positive discrepancy norm.
- `Q1/Q2/Q3` refactor only the pre-existing well-factorable modulus level.

Separate log-removal and divisor-bounded normalization obligations are explicitly not promoted here.

## 10. Diagnostic arithmetic

Created `CHECKER.py` using exact `fractions.Fraction` arithmetic.

It checks:

- `max vartheta=153/256` landmark;
- principal `D3` floor `1/16`;
- all exact displayed slacks at `δ=10^-4`;
- a dense rational s-grid as a non-load-bearing consistency check.

Expected key values:

- Q1 positivity `1/5000`;
- Prop5.2 #1 `1/10000`;
- Prop5.2 #2 `11/1250=0.0088`;
- Prop5.2 #3 `2649/320000=0.008278125`;
- Prop5.2 #4 `13/1250=0.0104`;
- Q3 positivity `581/10000=0.0581`;
- Prop3.2 large-variable `9979/30000`;
- Prop3.2 modulus `1420899/20000000=0.07104495`;
- s-window `2263/60000`.

Finite diagnostics are not proof; RESULT contains the symbolic proof.

A second hostile diagnostic substituted the repaired `Q1,Q2,Q3` exponents directly into all four literal Proposition 5.2 inequalities on a `501 x 501` rational `(s,nu)` grid, rather than reusing the simplified slack formulas. It returned positive minima for every condition and independently verified the Proposition 3.2 worst-case modulus inequality. The fourth direct inequality had much more room than the conservative branchwise proof bound; this is consistent because the third anatomy branch is not normally active on the worst sampled cells.

## 11. Classification

G853 result classification:

`proved_local_repair`.

It closes one exact proof-interface defect from G800: the small-ν lower Type-II endpoint.

It does not certify all of Bado Proposition 4.5 or the `(1+1.768)` headline. Goldbach remains OPEN.

## 12. Output inventory before freeze

- `RESULT.md` — self-contained endpoint repair theorem and proof.
- `TRACE.md` — this audit/research trace.
- `SOURCE_AUDIT.md` — direct primary-source and dependency-gate audit.
- `CHECKER.py` — exact-rational diagnostics.

Final validation, hash/freeze, sidecar creation, and durable completion are recorded below after they occur.

## 13. Pre-freeze acceptance

Final pre-freeze rerun passed:

- exact-rational `CHECKER.py`: PASS, including the direct 501 x 501 substitution into all four literal Proposition 5.2 inequalities;
- `git diff --check -- outputs/G853`: PASS;
- scoped status: only `?? outputs/G853/` in the G853 scope;
- UTF-8/NUL audit: PASS;
- native task-scoped secret scan: 0 findings.

Pre-freeze RESULT SHA-256:

`c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`.

The next step freezes that exact RESULT and creates the matching sidecar.

## 14. Freeze and durable completion

Freeze/post-freeze acceptance completed successfully:

- frozen `RESULT.md` SHA-256:
  `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`;
- `RESULT.sha256` matches that hash;
- `RESULT.md` is read-only;
- post-freeze `CHECKER.py`: PASS;
- post-freeze `git diff --check -- outputs/G853`: PASS;
- post-freeze task-scoped secret scan: 0 findings;
- final owned inventory: `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, `SOURCE_AUDIT.md`, `TRACE.md`.

LWS durable completion command accepted the frozen completion reference and returned

`durable_task_status = completed`

for child `goldbach-g853-260901`.

G853 is therefore administratively complete. Mathematical status remains exactly as RESULT states: **proved local small-nu endpoint repair only; Bado Proposition 4.5 as a whole and Goldbach remain unpromoted/open.**
