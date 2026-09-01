# G747 TRACE

Date: 2026-09-01  
Durable child: `goldbach-g747-260901`  
Logical session: `s_425c7307bddc8d54a8eb0e4c`

## T00 — protocol / task / session

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G747.md`;
- `tasks/G747_PROMPT.txt`.

Started a NEW Local Shell MCP durable logical session in Goal mode and bound it to the persisted child:

`goldbach-g747-260901 session=s_425c7307bddc8d54a8eb0e4c`.

Task requirements: hostile primary-source audit of G721/Route370; fixed adversarial even `N`; no target average; no Lean/lake; no push; only write under `outputs/G747`; return PASS/REPAIR/FAIL with maximal certified beta range.

## T01 — G721 / Route370 reconstructed

Read directly and hash-checked:

- `outputs/G721/RESULT.md` — `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- `outputs/G721/TRACE.md` — `fcdd78eb9f87841e34e7d35c1b2a32d693ce8cac8989f6fe63ec77bec3d1378d`;
- Route370 — `4e63ed055fd1b59d1f6d790a6ee6e559bdfec01858398c889fade9d4fc774ef6`.

G721's claimed theorem:

- deterministic prescribed-window `J=7` equality;
- `9/16<beta<4/7` on every compact substrip;
- hard prime `n~P` kept as Irving averaged modulus;
- Vaughan applied to unique giant prime `p~G`;
- physical residual `r` grouped with a synthetic Vaughan factor;
- Type II moved inside Irving safe factor window;
- Type I creates new limiting frontier `beta=4/7`.

Route370 correctly remained a one-child candidate requiring immediate hostile/source duplication.

## T02 — Irving primary TeX read line-by-line

Primary file:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Read directly the Type-II fixed-numerator proof (source lines around 210--283), Type-I lemma/proof (around 285--306), and Vaughan reduction (around 308--329).

Confirmed:

1. Lemma 3.2 is stated for every integer `a>0`, `L,M,Q>=1`, `epsilon>0`.
2. The exact bound quoted by G721 is correct.
3. The proof explicitly removes gcd support with `a` by `a=uvc`; no `(a,q)=1` hypothesis is needed.
4. Type I requires the inner long-variable coefficient to be `1` in the printed lemma.
5. Irving's source Vaughan reduction uses `U=V<=x^(1/3)`, Type I `L<=U`, Type II `U<=L<=x/U` after promoting overlap Type I to Type II.
6. Proper prime powers are explicitly removed in the source prime theorem.

Also checked current arXiv metadata for arXiv:1301.6372 on 2026-09-01; the paper is live and no withdrawal notice surfaced.

## T03 — decisive coefficient-independence audit

This was the binding check.

Irving's Lemma 3.2 proof fixes `l`, takes Cauchy over the running modulus `q`, expands the square, and reaches an incomplete reciprocal `q`-sum. The fixed coefficient product is outside that `q`-sum.

With a legal modulus-independent joint pair coefficient `gamma_{l,m}`, the G482 proof-level extension still works: after fixing `l`, expansion gives `gamma_{l,m1} overline(gamma_{l,m2})`, independent of `q`, so it can be bounded outside the reciprocal `q`-sum.

With an arbitrary physical coefficient `gamma_{q,l,m}`, expansion instead leaves

`gamma_{q,l,m1} overline(gamma_{q,l,m2})`

inside the reciprocal `q`-sum. Irving's Weil estimate no longer applies to that arbitrarily weighted sum.

Conclusion: theorem-modulus independence is a genuine source hypothesis of the proof-level interface, not a cosmetic normalization preference.

## T04 — older Route205 scope checked

Read:

- G482 RESULT — `282cf9c1ddd9a51c9baae911e9cb4a4c4ba21cc9c8f938a0956425f8d267cc34`;
- G484 RESULT — `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`;
- Route205.

G482 explicitly states the guardrail: the Archimedean reciprocity factor and remaining smooth Route125 amplitude must be transferred before Irving so that the pair array is independent of the theorem modulus.

But this audit was for the earlier residual-free Route200 balanced-Type-III packet, where the averaged modulus and pair variables arise from a different factorization/orientation.

Therefore G721 cannot simply cite Route205/G482/G484 as proof that the later equality packet has the same theorem-facing independence.

## T05 — exact equality chronology checked

Read hostile-certified / maintained equality sources:

- Route301 — equality restoration budget;
- Route314 — exact proportional Gram packet;
- Route315 — positivity-only `J=8` deletion and `J=7` boundary;
- Route330 — quadratic dispersion barrier;
- G645 — exact physical coefficient packet;
- G673 — exact signed/root-number linear reassembly;
- G658/G635/G627 relevant normalization sections.

The canonical later packet keeps, for fixed hard prime `n`,

`alpha_n(h,r,p)=c_h mu(r) w_n(h,r,p)`

with all physical one-count, smooth/localizer, gcd/numerator, fixed-target and root-number/phase data retained in `w_n`; no factorization of `w_n` is assumed.

This is not itself an impossibility theorem for an `n`-separation. It shows that such a separation is not part of the hostile-certified starting interface.

## T06 — later Wave32 chronology checked

Read:

- G720 RESULT — `ef1308095a32a1b2b6a8fa9cad88e1d7b40ce2a25137410e8d84e10275494248`;
- Route372 — `16e19f970eae41a660d73c0621f387e374d39c58d2c9159d1f879e0cd05f2481`;
- G724 RESULT — `60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728`;
- G726 RESULT — `d6e580979688c8519b58c885d506831ddef7360000a442f7ed4ee6c46c1e1e83`;
- Route379 / Route380.

Route372 explicitly records that the physical Gram vector moves with hard prime `n`. G724 identifies the exact `n`-dependent non-tensor physical weight as the obstruction to direct tensor attachment. G726 likewise states that the exact slope aggregate changes with `n` through one-count/gcd/localizer/fixed-target support.

These later children are corroborating chronology/interface evidence, not substitutes for the primary Irving proof. The source-level failure of arbitrary modulus-dependent coefficients was already established in T03.

G720 was separately inspected because it applies a hard-prime Fouvry--Shparlinski theorem on the same equality ancestry. Its legal order fixes outer `(h,r,p)`, applies the prime theorem uniformly to `n`, then takes outer absolute values. That does not establish the stronger joint `(n,l,m)` separation required after G721 fuses `r` with a synthetic Vaughan factor before Irving's Cauchy step.

## T07 — numerator and conductor

Physical fixed numerator is `a=Nh`.

- `h=0` is outside the nonprincipal reciprocal packet / handled separately.
- For negative `h`, conjugate coefficient arrays and use `|Nh|`; absolute values preserve the bound.
- Irving's own `a=uvc` descent handles common numerator factors.
- With `LM=Q0` and theorem modulus `P`,

`|Nh|/(Q0 P) << polylog(N)`

on the material range, so the conductor factor is harmless on a compact fixed-power strip.

PASS.

## T08 — Type-II exponent replay

Set

`lambda=2 beta-1`, `nu=3/2-2 beta`.

Vaughan smaller synthetic factor:

`s=N^delta`, `eta<=delta<=nu/2`.

Group

`ell=r s`, `theta=lambda+delta`, `L=N^theta`, `M=N^(1/2-theta)`.

Then

`1-E1=(nu-theta)/2`, `1-E2=(theta-lambda)/4=delta/4`.

Also

`nu/2-lambda=7/4-3 beta>0`

throughout `beta<7/12`.

Hence on every compact substrip, Type II has fixed power margin if the missing modulus-separation interface is supplied.

PASS conditionally.

## T09 — Type-I exponent replay and exact 4/7 stress test

For Type I, `d<=U=N^eta` and `ell=r d`, hence

`L<=N^(lambda+eta)`.

Irving Type I gives dangerous exponent

`3 beta/2 + lambda + eta = 7 beta/2 -1 + eta`.

Interior:

For every compact `K subset (9/16,4/7)`, choose fixed positive `eta < min_K(2-7 beta/2)` (and below `nu_min/3`). Then Type I is fixed-power small. Source epsilon can be chosen fixed below that margin.

Endpoint:

At `beta=4/7`, the limiting `eta=0` exponent is `1`, but every actual fixed `eta>0` gives exponent `1+eta`. Therefore G721 has not proved that the endpoint is merely logarithmic. To obtain a log/subpower endpoint one would need `U=N^(o(1))` and explicit control of source epsilon/divisor/Fourier/partial-summation losses. The endpoint remains OPEN.

Above endpoint:

For fixed `beta>4/7`, even `eta=0` has positive power excess `(7 beta-4)/2`; finite log density cannot repair it.

## T10 — one-count, prime powers, centering

One-count:

Deterministic seven prescribed prime windows plus canonical giant-prime slot makes the physical representation one-count. Extending the non-primality smooth/product giant-prime coefficient to the dyadic integer box before multiplying by `Lambda` is pointwise legal. Fixed-depth Vaughan convolutions are divisor/log bounded. Type I long coefficient can be reduced to the source interface after smooth partial summation **if** all hard-`n` dependence has first been separated.

Prime powers:

G721 exponent

`beta+lambda+nu/2 = 2 beta -1/4`

is at most `11/12` at the hostile `7/12` top; fixed-power negligible. PASS.

Principal centering:

`K_n(x)=e_n(-Nx)+1/(n-1)`.

The correction loses one full hard-modulus factor and has absolute scale at most `Q0 polylog(N)` after hard-family restoration, hence fixed-power below `N/log N`. If `n|N`, the nonprincipal component is exactly zero by G673. PASS.

## T11 — verdict selection

Considered PASS / REPAIR / FAIL.

- Not PASS: the coefficient-independence step is a binding source hypothesis and is not proved for the exact equality packet.
- Not an unconditional impossibility / terminal FAIL: the G721 exponent mechanism would work if an equality-specific polylog/subpower modulus-separation lemma were proved, or if an Irving variant for the actual modulus-dependent array were established.

Chosen verdict:

**BLOCKING REPAIR**.

Printable ranges:

- conditional source-valid envelope after repair: every compact `K subset (9/16,4/7)`;
- newly hostile-certified G721 range now: empty.

Route370 should remain candidate. `J=7` equality remains open. Goldbach remains OPEN.

## T12 — output preparation

Wrote self-contained `outputs/G747/RESULT.md` and this `TRACE.md` only under the authorized output directory.

A provenance typo in the initially written G484 SHA line of RESULT was corrected before freeze; the corrected hash is

`f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`.

Next closeout steps: re-read output, freeze RESULT read-only, write `RESULT.sha256`, run scope validation and secret scan, then durable-complete.

## T13 — final freeze / scope / secret evidence

Final frozen `RESULT.md` SHA-256:

`aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`.

Validation after freezing:

- Windows read-only attribute: `True`;
- `RESULT.sha256` contains `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371  RESULT.md`;
- independent `certutil -hashfile` returned the same hash;
- `git diff --check -- outputs/G747`: clean;
- `git status --short -- outputs/G747`: `?? outputs/G747/` only;
- child-owned directory contains exactly `RESULT.md`, `RESULT.sha256`, `TRACE.md` at this stage;
- Local Shell secret scan on `outputs/G747/**/*`: no findings.

The earlier pre-freeze marker-check failure was diagnostic-only: its PowerShell expected string used two literal backslashes for `\\varnothing`; rerunning with the correct single LaTeX backslash passed. No artifact change resulted from that failed check.

Official LWS durable completion follows using the frozen RESULT hash as completion reference.
## T14 — official durable completion

Official LWS command:

`python -m lws child-complete goldbach-g747-260901 --completion-ref sha256:aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371 --json`

returned:

```json
{
  "child_task_id": "goldbach-g747-260901",
  "durable_task_status": "completed",
  "completion_ref": "sha256:aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

No Lean/lake. No push. Goldbach remains OPEN.