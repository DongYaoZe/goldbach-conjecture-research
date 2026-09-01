# G853 RESULT — Small-ν Type-II endpoint repair for the Bado/Lichtman transfer

Status: **PROVED LOCAL REPAIR (range/exponent interface)**.

Global status: **Goldbach remains OPEN.** This result removes the specific lower Type-II endpoint defect identified in G800. It does not by itself certify Bado Proposition 4.5 end to end; the separate double-Heath--Brown logarithm and coefficient-normalization/truncation interfaces belong to other repair modules.

## 1. Defect being repaired

Let `X` denote the local analytic product scale in the Bado bad-semiprime cell, and let `N0` denote the fixed adversarial Goldbach target. Up to fixed powers of `log N0`, one has `X \asymp N0` in the source transfer.

The double `k=3` Heath--Brown decomposition isolates, in the Type-II branch, a factor

`U = X^ν`.

Bado's same-margin classification permits

`epsilon <= ν <= 1/3-epsilon`

and then proposes a first modulus factor

`D1 = X^(ν-2epsilon)`.

For `ν in [epsilon,2epsilon)` this is `<1`. At `ν=epsilon`, replacing it artificially by `1` still does not satisfy the strict first hypothesis of Lichtman Proposition 5.2,

`Q1 < U X^(-epsilon)`.

Thus the lower endpoint defect is real. The correct repair is not to force a nonexistent modulus block; it is to separate the Heath--Brown scale threshold from Lichtman's theorem epsilon.

## 2. Repaired two-margin hierarchy

Fix once and for all a source parameter

`0 < δ <= 10^(-4)`

and put

`η = 4δ`.

Here `δ` is the epsilon appearing in the literal Lichtman Propositions 5.2 and 3.2, whereas `η` is the independent Heath--Brown medium-factor threshold.

For `theta=7/32`, define the Bado/Lichtman anatomy function

`vartheta(s) = min{ (1+s)/2, 57/64 - 3s/2, (32-34s)/39 }`.

Use the deliberately lowered distribution level

`vartheta_*(s) = vartheta(s) - 50δ`.

Classify every dyadic factor from the two Heath--Brown expansions as

- small: exponent `<η`;
- medium: exponent in `[η,1/3-η]`;
- large: exponent `>1/3-η`.

The priority rule is:

1. if at least one medium factor exists, use the Type-II branch and select one such factor as `U`;
2. otherwise use the complementary two-large-variable branch.

This is a partition by priority, not a claim that the two geometric descriptions are logically disjoint. Hence no physical representation is counted twice.

## 3. The no-medium geometry remains complete

Each `k=3` Heath--Brown expansion has at most six factor variables. In the Bado region

`r \asymp N0^rho`, `21/50 < rho < 1/2`,

and

`q \asymp N0^L`, `L=1-rho`, `1/2 < L < 29/50`.

Suppose one expansion has no medium factor.

If it had no large factor, all at most six factors would be small, so its product exponent would be `<6η=24δ <= 0.0024`, impossible for either `r` or `q`.

If it had two large factors, their product exponent would exceed

`2/3 - 2η = 2/3 - 8δ >= 0.665866...`,

which is larger than both the `r` upper exponent `1/2` and the `q` upper exponent `29/50=0.58`.

Therefore, in the no-medium branch, each prime expansion contributes exactly one large factor. There are at most ten residual small factors, so their product `M` satisfies

`M <= X^(10η) = X^(40δ)`

up to harmless dyadic constants. This proves complete coverage after replacing the old threshold by `η=4δ`.

The outer Buchstab-prime corridor is also not collapsed. Its worst principal width is

`19/96 - 4/25 = 91/2400`.

After retaining a `δ` margin at each endpoint the width is at least

`91/2400 - 2δ >= 2263/60000 > 0`

when `δ<=10^(-4)`.

## 4. Two exact anatomy bounds

Two elementary bounds drive all later inequalities.

First,

`max_s vartheta(s) = 153/256`.

Indeed `(1+s)/2` meets `57/64-3s/2` at `s=25/128`, where both equal `153/256`; the third branch there is larger. Since the first branch is increasing and the second decreasing, the minimum cannot exceed this value and equality occurs there.

Second, throughout the relevant `s` corridor,

`vartheta(s) - s - 1/3 >= 1/16`.

This follows branch by branch. At the worst top endpoint `s=19/96`, the second branch gives equality:

`57/64 - (3/2)(19/96) - 19/96 - 1/3 = 1/16`.

The first and third branches give larger values on the same corridor.

## 5. Repaired Type-II branch: all four Proposition 5.2 inequalities

Let a selected medium factor have

`U=X^ν`, `4δ <= ν <= 1/3-4δ`.

Split the well-factorable modulus level as

`Q1 = X^(ν-2δ)`,

`Q2 = X^s`,

`Q3 = X^(vartheta_*(s)-s-ν+2δ)`.

Thus `Q1 Q2 Q3 = X^vartheta_*`.

All displayed powers may be changed by fixed dyadic/polylogarithmic factors in the actual cell. Since every inequality below has a fixed positive exponent reserve for fixed `δ`, these factors are `<X^{cδ}` for sufficiently large `N0` and may be absorbed by retaining, say, half the displayed reserve.

### 5.1 Positivity of the modulus factors

Because `ν>=4δ`,

`log_X Q1 = ν-2δ >= 2δ > 0`.

For `Q3`, using `ν<=1/3-4δ` and the anatomy floor above,

`log_X Q3`
`>= vartheta-s-1/3 -(50-6)δ`
`>= 1/16 - 44δ`.

For `δ<=10^(-4)`, this is at least

`581/10000 = 0.0581`.

Thus the formerly missing first factor is now genuinely nontrivial, and the third factor has a much larger fixed reserve.

### 5.2 Proposition 5.2 condition 1

The source requires

`Q1 < U X^(-δ)`.

The right exponent is `ν-δ`, while the left is `ν-2δ`. Hence the strict exponent slack is exactly

`δ`.

This is the step which fails in the original same-epsilon hierarchy and is repaired here.

### 5.3 Proposition 5.2 condition 2

The source requires

`U^2 Q2 Q3^2 < X^(1-8δ)`.

The left exponent is

`2ν+s+2(vartheta_*-s-ν+2δ)`
`= 2vartheta_* - s +4δ`.

Since `2vartheta-s <=1`,

`2vartheta_* -s+4δ <= 1-96δ`.

Therefore the source exponent `1-8δ` is satisfied with slack

`88δ`.

### 5.4 Proposition 5.2 condition 3

The source requires

`|N0|^theta U Q1 Q2^5 Q3^2 < X^(2-15δ)`.

Because `X=N0 (log N0)^(-O(1))`, for sufficiently large fixed-target scale one has

`|N0| < X^(1+δ)`.

Hence the left exponent is at most

`theta(1+δ) + 2vartheta_* +3s +2δ`
`= theta +2vartheta_*+3s +(theta+2)δ`.

The second anatomy branch gives

`theta+2vartheta+3s <=2`

for `theta=7/32`. Thus the left side is at most

`2 - [100-(theta+2)]δ`.

Compared with `2-15δ`, the exponent slack is

`[100-(17+theta)]δ`
`= (2649/32)δ`.

At the illustrative choice `δ=10^(-4)`, this equals

`2649/320000 = 0.008278125`.

### 5.5 Proposition 5.2 condition 4

The source requires

`(UQ3/Q2)^(2theta) UQ1Q2^5Q3^2 < X^(2-15δ)`.

Its left exponent is

`2theta(vartheta_*-2s) +2vartheta_*+3s +(4theta+2)δ`.

The third anatomy branch is exactly equivalent to

`2theta(vartheta-2s)+2vartheta+3s <=2`.

Replacing `vartheta` by `vartheta-50δ` therefore gives a left exponent at most

`2 - [100(1+theta)-(4theta+2)]δ`.

After comparison with the source right side `2-15δ`, the exponent slack is

`[100(1+theta)-(17+4theta)]δ`.

For `theta=7/32`, this coefficient is exactly `104`. Hence condition 4 has slack

`104δ`,

or `0.0104` when `δ=10^(-4)`.

### 5.6 Type-II conclusion

Every factor newly called medium lies safely inside a legal Proposition 5.2 cell. In particular the entire old interval `ν in [epsilon,2epsilon)` has disappeared from the Type-II obligation: factors below `4δ` are deliberately classified as small and are handled only through the complementary geometry if no genuine medium factor exists.

No artificial `Q1=1` endpoint is needed.

## 6. Complementary branch: Proposition 3.2 with explicit reserve

If no medium factor exists, Section 3 gives exactly two large variables and

`N1,N2 > X^(1/3-4δ)`,

`M <= X^(40δ)`.

Lichtman Proposition 3.2 requires first

`N1,N2 >= X^(3δ)`.

The exponent reserve is

`1/3-4δ-3δ = 1/3-7δ`.

At `δ=10^(-4)` this is

`9979/30000 = 0.332633333...`.

For the modulus condition, the repaired Bado level gives

`Q <= X^(vartheta_*) <= X^(153/256-50δ)`.

Proposition 3.2 permits

`Q <= (X/M)^(2/3-3δ)`.

Using `M<=X^(40δ)`, the permitted exponent is at least

`(1-40δ)(2/3-3δ)`.

Thus the exponent reserve is

`(1-40δ)(2/3-3δ) - (153/256-50δ)`
`= 53/768 + (61/3)δ +120δ^2`.

This is not merely positive for small `δ`; it is larger than the zero-margin reserve `53/768`. At `δ=10^(-4)` it equals exactly

`1420899/20000000 = 0.07104495`.

Therefore enlarging the residual small product from the old `X^{10epsilon}` scale to `X^{40δ}` does **not** create an endpoint loss. Proposition 3.2 has ample fixed room.

## 7. Sign, one-count, and fixed-target chronology

This repair changes only a dyadic scale classification and the chosen factorization levels before the source discrepancy theorems are invoked.

- The two Heath--Brown identities are not altered.
- Their Möbius signs and logarithmic weights remain exactly where the identities place them.
- A box containing a medium factor is assigned once to Type II by priority.
- A box with no medium factor is assigned once to the two-large complement.
- No representation is first upper-bounded and then reintroduced with a recovered sign.
- No averaging over the Goldbach target is introduced: `N0` remains one fixed adversarial even integer. Lichtman Proposition 5.2 is uniform up to `|a|<X^(1+δ)`, and Proposition 3.2 is uniform over nonzero residues.

The separate question of removing two logarithmic factors before using a one-log/1-bounded source interface is **not** answered here. Likewise, this result does not replace the separate truncation/normalization lemma for a divisor-bounded Type-II coefficient.

## 8. Exact endpoint-repair theorem

**Theorem G853 (two-margin Bado/Lichtman endpoint repair).**

Fix `theta=7/32`. There exists an absolute `δ0>0`; one may take `δ0=10^(-4)`, such that for every fixed `0<δ<=δ0`, the following replacement of the lower Type-II split is source-legal at the exponent/range level:

1. take the Heath--Brown medium threshold `η=4δ`;
2. lower the anatomy level to `vartheta_*=vartheta-50δ`;
3. give priority to Type II for any factor exponent `ν in [4δ,1/3-4δ]` and use
   `Q1=X^(ν-2δ)`, `Q2=X^s`, `Q3=X^(vartheta_*-s-ν+2δ)`;
4. if no such factor exists, use the two-large-variable complement with residual product `M<=X^(40δ)`.

Then all four literal range inequalities of Lichtman Proposition 5.2 and both literal scale inequalities of Lichtman Proposition 3.2 hold with positive fixed exponent reserve. The smallest displayed Type-II source slack is `δ`; the third modulus factor has reserve at least `1/16-44δ`; and the complementary modulus inequality has reserve at least

`53/768 +(61/3)δ+120δ^2`.

Consequently the exact `ν in [epsilon,2epsilon)` defect identified in G800 is removed without introducing a new uncovered Heath--Brown cell.

## 9. What this does and does not promote

Promoted by G853:

- the lower Type-II endpoint repair itself;
- the two-margin priority dichotomy;
- the complete Prop. 5.2 exponent verification after that repair;
- the complementary Prop. 3.2 range verification with explicit reserve.

Not promoted by G853:

- the generic two-Heath--Brown-log normalization;
- the full divisor-bounded-to-1-bounded Type-II truncation argument;
- all remaining sieve/Buchstab/sign/numerical parts of Bado Proposition 4.5;
- Bado's headline `(1+1.768)` theorem;
- binary Goldbach.

The correct status is therefore **local endpoint repair proved, global Bado gate still pending**.

## 10. Dependency chronology and source status

G824 and G830 were barred by the task packet unless freeze/hash-valid at the dependency gate. At that gate G824 lacked a `RESULT.sha256` sidecar and G830 was still writable with no sidecar; neither was used positively.

G800 was used as hostile guidance to locate the defect, but it also lacked a `RESULT.sha256` sidecar at the G853 check. Therefore the load-bearing double-Heath--Brown geometry and the same-epsilon split were re-read directly from Bado's current author full text, *Restricted almost-prime representations in the binary Goldbach problem*, ResearchGate preprint dated 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`, especially Lemma 4.4 and Proposition 4.5.

The positive external theorem was audited directly from Lichtman's author TeX archive `literature/lichtman_2309.08522_source.tar`, SHA-256

`A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`.

A current arXiv check on 2026-09-01 shows arXiv:2309.08522 as v1, submitted 30 Aug 2023, with normal PDF/HTML/TeX access and no withdrawal notice found.

## 11. Diagnostics

`outputs/G853/CHECKER.py` verifies with exact rational arithmetic the anatomy landmarks and every displayed slack, and additionally scans a dense rational grid over the `s` corridor as a non-load-bearing sanity check.

Finite/grid computation is diagnostic only; the proof is the symbolic inequality chain above.

**Final G853 verdict: PASS — the small-ν Type-II endpoint defect has a rigorous two-margin repair with explicit source slack. Goldbach remains OPEN.**
