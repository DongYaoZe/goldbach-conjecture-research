# G857 TRACE — strict-blind duplicate of G815 Irving-interface repair

Date: 2026-09-01  
Durable child: `goldbach-g857-260901`  
Logical session: `s_4cdefbd0c8315bc61d630db2`

## T00 — assignment, protocol, durable session

Read first:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G857.md` — SHA-256 `f7baaac9b225d670dd8bda4f4ea44118fa0ab08b3c22fd0a2a3141138609fdc0`;
- `tasks/G857_PROMPT.txt` — SHA-256 `db7278e9694c12038e5b27ee012b3498442f5e1e6bb361be19066e7354b961c9`.

Started a new Local Shell MCP durable logical session in Goal mode and bound it to the persisted child:

`goldbach-g857-260901 session=s_4cdefbd0c8315bc61d630db2`.

Task: strict-blindly duplicate G815's U1 Irving-interface repair. Before a frozen provisional, do not read G815, Route399 or G817. Start from G721/G747 exact equality packet and Irving primary proof, classify every non-kernel hard-modulus dependence, prove an equality-specific modulus-separation lemma or exhibit a blocking discrete selector. Fixed adversarial even target throughout. No Lean/lake; no push; writes only under `outputs/G857`.

## T01 — blind controlling inputs

Before any blinded sibling was opened, read directly:

- G721 RESULT — SHA-256 `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- G747 RESULT — SHA-256 `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`;
- G747 TRACE — SHA-256 `e5a17a09cb6d4f9882e5d6a8a408acbc13e8a0970211b4c2f3e91450815eb781`;
- Route253 — SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route301 — SHA-256 `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`;
- Route314 — SHA-256 `cb41895dd3be4549c0ee1acc1ebdf2ff5c67e368bb0fa39675f8b4d8b4478729`;
- G482 RESULT — SHA-256 `282cf9c1ddd9a51c9baae911e9cb4a4c4ba21cc9c8f938a0956425f8d267cc34`;
- G484 RESULT — SHA-256 `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`;
- G562 RESULT — SHA-256 `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G583 RESULT — SHA-256 `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- G598 RESULT — SHA-256 `6f5f967c7e185266d62c4d80923eef21f36dfa8112f15e8a988645b925a8b143`;
- G603 RESULT — SHA-256 `be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044`;
- G627 RESULT — SHA-256 `278742a69084f84e9f34b7de24b989984e7a37dcf126bb11a13e4b1643060471`;
- G635 RESULT — SHA-256 `ce31e12307500c74de6a9a9efec3d9e9ff699711b186b336a9abebeb2673a621`;
- G645 RESULT — SHA-256 `4801a3a8012214ab959b5f4b016ceaac49e4a4db9dd71fe2dd814e4017047395`;
- G673 RESULT — SHA-256 `d6d3512db4b8eee38a91c421b6ba19d92fbe327687a1edaf0e4a7bfefaac376e`;
- G529/G550 for the actual pre-triangle packet and exact location of Irving's first triangle/Cauchy sign loss.

No G815, Route399 or G817 content was read in this phase.

## T02 — primary Irving proof audit

Read the cached primary TeX:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Rechecked the exact proof of Irving Lemma 3.2:

1. the outer reciprocal variable is triangle-summed;
2. for fixed `l`, Cauchy is taken over the running modulus `q`;
3. opening `(m1,m2)` places the coefficient product outside the modulus sum only if it is independent of `q`;
4. reciprocity produces an incomplete reciprocal modulus sum;
5. the Archimedean factor is removed by summation by parts;
6. the proof already uses arbitrary interval endpoints through a maximum over `Q <= q < Q'`;
7. numerator gcd support is removed by `a=uvc` and changes reciprocal-variable coefficients but does not create running-modulus dependence.

Also rechecked the Type-I lemma: the long variable has literal coefficient `1`; product/interval support can be inserted by the same direct proof/partial summation. Therefore G747's modulus-independence objection is a real theorem-interface condition.

## T03 — reconstruct the actual equality packet rather than schematic `w_n`

G747 deliberately used the safe hostile notation

`alpha_n(h,r,p)=c_h mu(r) w_n(h,r,p)`

without assuming factorization. That notation does not establish that every conceivable `n` dependence is physically present.

The actual maintained one-copy packet in G550/G562 and the Route125 normalization has the schematic form

`H^{-1} sum_h c_h sum_{n~P} [hard weight] sum_r mu(r) sum_{p~G prime} Gamma_{n,h}(r,p) e_n(-Nh overline{rp}) e(Nh/(rpn))`,

with the modular reciprocal phase explicitly visible. The task is therefore to unpack `Gamma` and classify its hard-`n` dependence rather than treat it as an arbitrary three-variable array.

## T04 — exhaustive blind inventory of discrete hard-n dependence

Independently audited each possible discrete layer.

1. **Prescribed-window deterministic one-count.** It selects physical residual/giant factors and, after giant-prime Vaughan, synthetic factor cells. It depends on `(r,s,m)`/their windows, not on the hard modulus.
2. **Reciprocal coprimality.** On G721 scales `rsm ~ Q0 < P ~ n`; hard `n` is prime, so `(n,rsm)=1` automatically.
3. **Material numerator.** `|h| << H L^B < P` by a fixed power on compact strict cells, hence `n|Nh` implies `n|N` for sufficiently large `N`.
4. **Target-divisor hard prime.** Because `P>N^(1/2)`, fixed `N` has at most one prime divisor in the hard box. The exact nonprincipal reassembly vanishes on this layer.
5. **Numerator gcds with reciprocal variables.** These are Irving's own `u,v` descents and depend on `(N,h,ell,m)`, not the running modulus.
6. **Root numbers.** G673 reassembles them into the centered reciprocal kernel `e_n(-Nx)+1/(n-1)`. They are not an independent coefficient available to hide inside the pair array. The principal correction is handled separately.
7. **Hard arithmetic family.** The equality ancestry reassembles the difficult hard variable to the physical `Lambda(n)`/prime family; this is a one-variable modulus weight, not a pair-coupled selector.
8. **Route125 gcd/share data.** Binding gcd layers are restored with absolutely summable reciprocal powers; fixed-target/share arithmetic does not produce a new pair-coupled `n` predicate.

Blind conclusion: no genuine nonexceptional **discrete selector depending jointly on the running hard modulus and the Irving pair variables** remains outside the reciprocal kernel.

## T05 — smooth/local hard-n dependence and exact Abel route

The remaining non-kernel `n` dependence is smooth/local: Route125 share/localizer factors and the Archimedean reciprocity correction

`e(Nh/(rsmn))`.

On normalized variables and `rsm~Q0`, `n~P`, one has

`NH/(Q0 P)=1`.

Hence normalized mixed derivatives of order `j` cost at most a fixed polynomial in `(1+|h|/H)`. G583's concrete `C^12` material cutoff and direct Abel normalization already control the needed derivative moments.

Rather than approximate by a finite Fourier/Mellin tensor, G857 chose exact multidimensional Abel/Stieltjes summation. This creates no approximation error.

For a smooth remainder `F_h(n/P,r/R,s/S,m/M)`, repeated Abel expresses the weighted sum exactly as boundary terms plus Stieltjes integrals of rectangular partial sums. Each atom contains only:

- an interval cutoff in `n`;
- interval cutoffs in physical/synthetic variables;
- an arithmetic `(r,s,m)` coefficient independent of `n`;
- the original reciprocal phase `e_n(-Nh overline{rsm})` untouched.

After grouping `ell=rs`, the theorem-facing joint array `gamma_{ell,m}` is independent of the running modulus. G482's proof-level joint-pair extension is therefore legal for Type II.

## T06 — source legality of Abel rectangles

The new `n<=n0` prefixes do not break Irving. His primary proof itself reaches a maximum over arbitrary upper endpoints before applying the incomplete reciprocal estimate. G603 independently hostile-certified the same arbitrary-interval endpoint use in the maintained Abel implementation.

Thus every Stieltjes atom inherits the original Irving powers.

For Type I, once hard-`n` dependence is transferred, the long variable retains only interval/product support plus source-compatible smooth/log weighting. One-dimensional Abel/partial summation reduces that to coefficient `1` on an interval, matching the printed Type-I interface.

## T07 — material restoration

Four theorem-facing Abel coordinates cost at most `(1+|h|/H)^4`. Irving's conductor factor costs `(1+|h|/H)^(1/2)`. G583 gives `|c_h| << (1+|h|/H)^(-12)`.

Therefore the normalized material summand decays as

`(1+|h|/H)^(-12+4+1/2) = (1+|h|/H)^(-15/2)`,

which is absolutely summable. No material-cardinality log is introduced.

## T08 — conditional exponent ledger becomes source-legal

Imported G747's independently hostile-checked conditional G721 exponents.

For Type II, with smaller Vaughan factor `s=N^delta`, `theta=lambda+delta`:

`1-E1=(nu-theta)/2`,

`1-E2=delta/4`.

For Type I with `d<=N^eta`:

`E_I=7 beta/2 - 1 + eta`.

For every compact `K subset (9/16,4/7)`, choose fixed positive Vaughan margins. Both Type-I/II deficits are fixed positive powers, so any fixed-polylog Abel/partial-summation/hard-one-variable cost is absorbed.

At `beta=4/7`, the fixed-width Type-I exponent becomes `1+eta`, so G857's interior fixed-power argument deliberately does not decide the endpoint.

## T09 — strict-blind provisional freeze

Before opening G815, Route399 or G817, wrote:

`outputs/G857/PROVISIONAL.md`.

Then froze it read-only and wrote `PROVISIONAL.sha256`.

Frozen SHA-256:

`bc66324ba8f2c472d00b963d430f719dccc4da9256c303be9f32a6dac650a95d`.

The sidecar matched and Windows attributes reported `ReadOnly, Archive`.

Blind provisional verdict: **PASS WITH EQUALITY-SPECIFIC ABEL/STIELTJES REPAIR**. No blocking discrete hard-modulus selector was found; the repaired compact interior range is the G747 conditional envelope `K subset (9/16,4/7)`.

## T10 — post-freeze comparison with blinded siblings

Only after T09 were G815, Route399 and G817 opened.

G815 RESULT SHA-256:

`1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`.

Route399 SHA-256:

`d2d7f6e8d62e44c03c846fe26f3fe3be6c64b7324e1e4d1032265570d70cbc79`.

G817 RESULT SHA-256:

`ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`.

Comparison result:

- G815 independently uses essentially the same exhaustive discrete inventory;
- it independently identifies the remainder as bounded-variation smooth/local dependence;
- it independently proves exact multidimensional Abel/Stieltjes projective separation;
- it keeps the reciprocal phase as Irving's kernel;
- it obtains the same repaired compact interior range;
- it also leaves the endpoint to a separate audit.

Therefore G857 is a genuine strict-blind duplicate of the G815 repair rather than an after-the-fact paraphrase.

G817 independently reconstructs the same modulus separation and then performs a different endpoint fixed-log audit. G857 records this only as post-freeze consistency evidence and does not import the endpoint into its main theorem.

## T11 — post-freeze wording repair: hard Lambda(n)

The blind provisional abbreviated the hard family primarily as a prime modulus subfamily. Post-freeze comparison with maintained equality normalization made one wording point sharper: the actual difficult hard weight is `Lambda(n)`/prime-weighted, not merely unit weight on primes.

This does not alter the interior theorem. It is a scalar one-variable modulus weight; after pair-array separation it can be carried by Abel/partial summation, and any fixed logarithmic cost is absorbed by the fixed-power interior margin.

It does matter at exact endpoint log resolution, which is another reason G857 does not infer a `beta=4/7` result from the interior proof.

No other substantive difference from the frozen provisional was found.

## T12 — G824/G830 chronology gate

The task packet warned that G824 and G830 were unfinished at dispatch and must not be used positively unless they later froze before the dependency gate.

At the post-provisional status check:

- G824 had become read-only/hash-valid, RESULT SHA-256 `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`;
- G830 remained writable (`Archive`) and had no `RESULT.sha256`; its read-time RESULT SHA-256 was `87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`.

Neither G824 nor G830 was read or used positively in G857's mathematical proof. Their status is recorded solely to satisfy the chronology guardrail.

## T13 — result and diagnostic checker

Wrote self-contained `RESULT.md` and `CHECKER.py` under `outputs/G857`.

`CHECKER.py` uses exact rational arithmetic and verifies:

- representative beta cells are strictly in `(9/16,4/7)`;
- `lambda+nu=1/2`;
- Type-II deficit identities;
- positive interior margins;
- limiting Type-I frontier `beta=4/7`;
- material exponent `-15/2<-1`;
- the frozen provisional SHA marker.

Executed checker and saved output in `CHECKER.txt`:

```text
G857_DIAGNOSTICS_PASS
typeI_frontier_beta= 4/7
material_weight_exponent= -15/2
strict_blind_provisional_sha256=bc66324ba8f2c472d00b963d430f719dccc4da9256c303be9f32a6dac650a95d
```

`python -m py_compile outputs/G857/CHECKER.py` also passed.

A targeted RESULT audit confirmed:

- no endpoint theorem is claimed;
- `Goldbach remains OPEN` is explicit;
- strict-blind provisional chronology is explicit;
- G824/G830 status chronology is explicit;
- the final hard-`Lambda(n)` wording correction is explicit.

## T14 — final mathematical classification

G857 verdict:

**STRICT-BLIND DUPLICATION PASS / POSITIVE INTERFACE REPAIR.**

The G747 blocker is discharged for deterministic prescribed-seven-window G721 interior cells by an equality-specific exact Abel/Stieltjes modulus-separation lemma. Every nonexceptional discrete arithmetic selector outside Irving's reciprocal kernel is hard-modulus independent; target-divisor exceptions are lower-dimensional; the hard `Lambda(n)` family is a one-variable modulus weight; the remaining joint dependence is smooth/local bounded variation. After exact Abel/Stieltjes transfer, Type-II pair arrays are independent of the running modulus and Type-I long coefficients are source-compatible.

Combining this interface with G747's already hostile-checked conditional exponent ledger makes the G721 compact interior attachment source-legal on

`K subset (9/16,4/7)`.

This is an independent duplicate of G815 and supports promotion of that interface repair through the parent's normal integration gate. It does not by itself certify the separate exact endpoint, unrestricted `Omega(r)=7`, whole U1 equality, or Goldbach.

Final validation/freeze/hash/scope/secret/durable completion is recorded below.

## T15 — final freeze / validation / completion preparation

Final `RESULT.md` SHA-256 after all mathematical edits:

`04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889`.

`RESULT.sha256` contains exactly

`04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889  RESULT.md`.

Windows attributes after freeze: `ReadOnly, Archive`.

Pre-freeze/freeze validation already passed:

- `CHECKER.py`: `G857_DIAGNOSTICS_PASS`;
- `python -m py_compile`: PASS (transient `__pycache__` removed afterward);
- `git diff --check -- outputs/G857`: clean;
- `git status --short -- outputs/G857`: task-owned untracked directory only;
- frozen PROVISIONAL hash/sidecar/read-only recheck: PASS;
- Local Shell secret scan on `outputs/G857/**/*`: no findings;
- only task-owned files were written; no Lean/lake and no push.

Post-freeze revalidation passed: frozen RESULT hash/sidecar/read-only all matched; `git diff --check -- outputs/G857` remained clean; the task directory contained exactly `CHECKER.py`, `CHECKER.txt`, `PROVISIONAL.md`, `PROVISIONAL.sha256`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`; no `__pycache__`; repeated Local Shell secret scan found no findings.

## T16 — official durable completion

Official LWS command:

`python -m lws child-complete goldbach-g857-260901 --completion-ref sha256:04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889 --json`

returned durable status `completed`, completion reference

`sha256:04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889`,

with legacy task state `COMPLETED`.

No Lean/lake. No push. Goldbach remains OPEN.
