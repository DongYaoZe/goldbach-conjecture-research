# G571 TRACE

Date: 2026-08-31
Durable child: `goldbach-g571-260831`
Logical session: `s_3e884e9d3a386e26e6a9905b`

## Blindness fence

Before freezing `PROVISIONAL.md`, G571 read only the task/protocol and the explicitly allowed required inputs:

- `synthesis/PARENT_ROUTE_201_certified_M2_primitive_divisor_projector.md`
- `synthesis/PARENT_ROUTE_237_hostile_certified_repaired_M2_proper_projector_tail.md`
- `synthesis/PARENT_ROUTE_243_hostile_certified_repaired_fixed_small_m_M2_near_top_frequency.md`
- `outputs/G547/RESULT.md`
- `outputs/G558/RESULT.md`
- `outputs/G559/RESULT.md`

It did **not** read `outputs/G566`, Route246, Route247, or G566-derived synthesis before the provisional freeze.

## Independent derivation notes

1. Reconstructed the complete fixed-m literal projector from Route201/237 and used G547 only to certify that numerator-gcd descendants are part of that literal family rather than a separate theorem.
2. Applied h-Poisson at fixed m before any positive norm.
3. Derived `q=dm`, `j=mk`, exact common localizer `Hj/q`, and incidence `d|N-ju`.
4. On primitive numerator support derived `(d,k)=1`, hence `m=(q,j)`.
5. On the full numerator family derived `(d,k)=(d,N)` and, using inherited `(m,N)=1`, `(q,j)=m(q,N)`.
6. Proved the converse map and uniqueness `m=(q,j)/(q,N)`.
7. Reworked low-frequency, zero, exact resonance and principal ledgers. Notably: primitive zero is absent; full zero can occur only at reduced modulus 1 and is `QH^2 N^o(1)`; proper-m resonance is absent; m=1 resonance can occur but is only `QH N^o(1)`.
8. Isolated one common near-top theorem target retaining physical `mu(q)`.

## Finite diagnostic

Transient checker counts:
- forward exact tuples: 1,054,164
- converse exact tuples: 751,806

No finite experiment is used as proof.


## Post-unblinding comparison

After the blind provisional was frozen read-only and hashed, G571 opened:

- `outputs/G566/RESULT.md`
- `outputs/G566/TRACE.md`
- `synthesis/PARENT_ROUTE_246_wave22_direct_attack_map.md`
- `synthesis/PARENT_ROUTE_247_wave22_maintained_live_frontier.md`

The primitive/common-j derivation matched G566 independently.

A substantive descendant-ledger distinction was then found. G566's numerator descent stops at
`d=atr, h=t h0` and writes `(q/t,j)=am` after h0-Poisson. The corrected G559 infrastructure requires the exact expansion of `1_(h0,r0)=1` before Poisson. Writing `r0=cr, h0=cy` gives the complete formula

- `q=amtcr`
- `j=amk`
- `ar | N-ju`
- `(q/(tc),j)=am`
- `(q/t,j)=am(c,k)` in general.

The common physical localizer remains exact:
`(H/(tc))*k/r = H*j/q`.

A transient sampled checker verified 120,000 corrected c-layer tuples; 2,546 had `(q/t,j)>am`, while `(q/(tc),j)=am` held in every tuple.

An earlier exhaustive descendant checker attempt timed out at 60 seconds without producing a result; it was replaced by a sampled exact checker that verified 120,000 G547 descendant tuples successfully. The timeout is recorded here for reproducibility and is not evidence for or against any mathematical claim.

Final classification: **REPAIR/PASS** G566. Primitive/common-frequency core passes; full descendant gcd/theorem target must retain the corrected c layer.


## Final freeze / scope audit

- `PROVISIONAL.md` remained read-only and hash-stable after unblinding:
  `4efad4d8dd3d313503e9c6f51ee3d7a45d3291a29f64c504f13df1a8a7285064`.
- Final `RESULT.md` SHA-256:
  `b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624`.
- `RESULT.md` was set read-only after hashing and the digest was independently re-read from disk.
- `git diff --no-index --check` found no whitespace errors in child artifacts; Git emitted only line-ending conversion warnings.
- Local Shell `secret_scan` over `outputs/G571/**` returned zero findings before freeze; a final scan is run after this TRACE append.
- Project writes were confined to `outputs/G571`.
- No Lean/lake command was run. No push was performed. No destructive workspace operation was used.
