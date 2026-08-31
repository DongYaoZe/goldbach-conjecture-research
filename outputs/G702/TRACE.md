# G702 TRACE

Date: 2026-08-31
Durable child: `goldbach-g702-260831`
Logical session: `s_f8aac70a03802faab8be552b`

## 1. Session / protocol

- Started a NEW Local Shell MCP logical session for G702 and a six-step Goal plan.
- The first assumed date suffix `260830` was not used. The active LWS registry was inspected read-only and the actual durable task was resolved as `goldbach-g702-260831`.
- Bound successfully with:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g702-260831 --session-id s_f8aac70a03802faab8be552b`.
- Read `tasks/G702.md` and `00_RESEARCH_PROTOCOL.md` first.
- Constraints maintained: fixed adversarial target; no target averaging; no resurrection of spent signs; no Lean/lake; no push; writes only under `outputs/G702`.

Task objective: hostile duplicate and primary-source audit of G697's I30 two-moving PSD Rankin--Selberg product-Gram interface, explicitly starting from hostile-certified Route319 plus repaired Route344.

## 2. Independent order of reading

To avoid simply inheriting G697's conclusion, the audit order was:

1. Route319 hostile-certified moving-level/Hadamard interface;
2. Route344 repaired p-adic spectral interface and G684's primary-source normalization audit;
3. Pascadi--Thorner primary TeX;
4. independent reconstruction of the repaired common-`k` packet and theorem-shape comparison;
5. only then G697 RESULT/TRACE and the parent candidate files were opened for PASS/REPAIR/FAIL comparison.

No explicit blind-sibling fence was stated in G702, but this ordering preserved an independent source audit of the disputed literature step.

## 3. Starting theorem geometry

Route319 retained two balanced spectral sides with common `q,r,d,k`, raw/target coordinates

`P^6 -> P^(11/2-2delta)`

and same-b diagonal `P^5`. Algebraically the old deficit is `P^(1/2+2delta)`.

Route344/G684 later repaired the local source normalization. The repaired one-side data are:

- `v=q/(q,sc)`;
- `c=h c0`, `S=sh`, `(c0,v)=1`;
- the additive residual phase is a coherent character packet
  `A_v(chi;alpha)=bar(chi)(alpha) tau_v(chi)/phi(v)`;
- `sum_chi |A_v|^2=1`;
- for primitive conductor `d_chi|v`, source-legal level `L_chi=S d_chi`;
- cusp packet size parameter `g_chi=(S,d_chi)`;
- width/index dilation `w_chi=d_chi/g_chi`;
- source-normalized Kloosterman/Kuznetsov insertion carries an explicit `sqrt(w_chi)` factor and uses Fourier index `w_chi k`.

Most important hostile warning from G684/Route344: the old global I30 power ledger was **not re-certified** after these normalization factors were restored. A successor must recompute it.

## 4. Repaired common-k packet reconstruction

The two sides were combined without separating the character/cusp families. Schematically the source-facing object is

`B(d,k) = sum_{q,r,cells} sum_{chi+,chi-} A_+ conj(A_-) sqrt(w_+ w_-)`

`           * sum_{u+,u-} sum_{f+,f-} Omega(...)`

`           * R_{f+,u+/S+}(w_+ k) conj(R_{f-,u-/S-}(w_- k))`,

where `R` denotes the source-normalized Kuznetsov Fourier factor and Maaß, holomorphic, and Eisenstein spectra are all retained.

The common physical base index is still `k`, but the actual spectral indices need not be equal: they are `w_+ k` and `w_- k`, with widths depending on the character conductors/local cells. This matters when comparing with a standard Rankin--Selberg Dirichlet coefficient at a single ideal.

## 5. Pascadi--Thorner primary source audit

Primary source copied child-locally:

`outputs/G702/sources/V4_PascadiThorner_LargeSieve.tex`

SHA-256:
`4998504F027DF388CB17E132CAEAEE0B86D6F5B534306EDD7B2F23FA1F35BAEB`.

Direct theorem checks:

### Proposition `prop:inequality-RS-covers`

Lines around the proposition were read directly. Part (ii) explicitly begins with two finite moving sets `S1,S2`. For weights `v,w`, the square of the weighted pair coefficient sum

`sum_{pi1 in S1, pi2 in S2} v(pi1) w(pi2) lambda^circ_{pi1 x pi2}(n)`

is bounded by the product of two self-correlation Gram sums, one over `S1 x S1` and one over `S2 x S2`.

Taking `L^circ=L^+=L` gives the literal Rankin--Selberg coefficient version.

Conclusion independently frozen before G697 comparison:

**the two-moving PSD claim is real and source-literal.**

### Theorem `thm:large_sieve2`

The actual power-saving theorem is a quadratic norm over one moving family `S`, with an optional fixed partner `pi0`.

### Corollary `cor:large_sieve2`

The short-sum Holder interpolation has

`N |S|^((h-1)/h) + Q^(n/h) |S|`

for integer `h>=1`. It still acts on one moving family/fixed-partner setup; it is not a theorem for `sum_k G_+(k)G_-(k)`.

Thus G697's source headline passes, and its refusal to claim a product-Gram large sieve is also correct.

## 6. Local-vector applicability audit

PT's two-moving proposition is pointwise in a single Rankin--Selberg Dirichlet coefficient at one ideal `n`.

The repaired I30 packet instead contains:

- generalized-cusp Fourier coefficients;
- character-wise moving levels;
- ramified local vectors;
- unequal dilations `w_+ k`, `w_- k` in general;
- common DFI/local-cell data linked to the same physical tuple.

No theorem in PT was found that converts this entire packet to a single standard RS coefficient with uniform conductor/norm control.

Therefore the safe interface is conditional:

`legal local-vector -> RS conversion`

implies

`|pair(k)|^2 <= G_+(k)G_-(k)`.

The conversion itself remains open on the full repaired packet.

## 7. Hecke-product / GL4 guardrail

The standard clean unramified first-prime coefficient is compatible with Rankin--Selberg:

`lambda_{pi x sigma}(p) = lambda_pi(p) lambda_sigma(p)`

(up to the usual conjugation for the contragredient partner).

But blanket coefficient identification fails at prime squares. With trivial central characters and `a=lambda_pi(p)`, `b=lambda_sigma(p)`:

`lambda_pi(p^2) lambda_sigma(p^2)=(a^2-1)(b^2-1)`,

while the GL4 tensor Euler coefficient at `p^2` is

`a^2 b^2-a^2-b^2+2`.

Difference: exactly `1`.

`CHECKER.py` verifies this algebra on a finite grid. The proof is the elementary Euler-factor expansion.

## 8. Ramakrishnan primary-source audit

Primary PDF copied child-locally:

`outputs/G702/sources/ramakrishnan_2000.pdf`

SHA-256:
`5EB24DC4F43248652D3C04A2829B931F9DD58630BFA2D6FD80942CB50E722368`.

The old PDF's embedded text layer is severely garbled. `pdftotext` and PyMuPDF text extraction were therefore **not used as mathematical evidence**. The first pages and theorem pages were rendered to PNG and inspected visually; no OCR was used.

Direct visual checks:

- printed page 1: title and the unramified four-root Rankin--Selberg Euler product;
- printed page 2: introduction explicitly formulates existence of an automorphic `f box g` on GL4 whose standard L-function matches the Rankin--Selberg product;
- printed page 8: **Theorem M** states existence of an isobaric automorphic `pi box pi'` on GL4 with all finite local L- and epsilon-factors matching `pi_v x pi'_v`;
- printed page 9: cuspidality criterion and explicit terminology “automorphic tensor product.”

Conclusion: Ramakrishnan genuinely supplies representation-level GL2 x GL2 -> GL4 packaging. It does not identify the particular generalized-cusp vectors in the repaired I30 packet with standard GL4 coefficients and does not provide the needed pair-family large sieve.

## 9. Quantitative repair found

After opening G697/Route351/Route355, the core literature conclusion matched the independent audit.

The quantitative issue is subtler. G697 says the old hostile-certified `P^6 -> P^(11/2-2delta)` ledger is unchanged. But repaired Route344 explicitly says the full global energy exponent needs re-audit after `sqrt(w_chi)`, character/cusp and Fourier normalizations are restored.

The width is not automatically subpower: on a full-conductor deep-overlap example with `S` p-adically trivial and `d_chi=p^e`, one has `w_chi=p^e`, so `sqrt(w_chi)` is a positive power.

Hence the correct global status is:

- old `P^(1/2+2delta)` deficit remains the certified Route319 target on power-neutral cells;
- it remains a conditional target if the Route344 restoration is proved power-neutral;
- it is **not yet a globally source-certified numerical deficit across all repaired overlap cells**.

This is the reason for verdict `REPAIR`, not `PASS`.

## 10. Idealized PT calibration replay

Assume only for calibration that the whole pair packet has already become a standard GL4 family with

`|S_pair|=P^mu`, `Q_pair=P^kappa`, coefficient length `P`.

PT Corollary gives gains `mu/h` and `1-4kappa/h`. Their continuous crossing is

`h=4kappa+mu`,

with envelope

`g_PT=mu/(4kappa+mu)`.

To exceed inherited `1/2+2delta` requires

`mu > 4 kappa (1+4delta)/(1-4delta)`.

This replay agrees with G697. It is an optimistic continuous envelope because PT's Holder parameter is integral, and it is only a conditional model because actual I30 pair-family conductor/cardinality has not been established after the local-vector repair.

## 11. Parent naming collision

The task refers to `Route351` as the G697 I30 candidate. During parallel synthesis, a different M1 route also received number 351. The older I30 candidate exists in the late-parent audit directory, while the maintained Wave30 synthesis renumbers the G697 candidate as:

`synthesis/PARENT_ROUTE_355_candidate_I30_two_moving_PSD_RS_Gram_interface.md`.

The mathematical audit applies to this G697 I30 product-Gram candidate regardless of the parent number collision.

## 12. Final verdict

- PT two-moving PSD theorem: **PASS**.
- Product of two self-Grams after a legal RS conversion: **PASS as the correct consequence**.
- Direct applicability to full repaired cusp packet: **OPEN / requires local-vector conversion**.
- Ramakrishnan GL4 tensor packaging: **PASS as packaging only**.
- Blanket GL2 coefficient product = GL4 coefficient: **false at p^2**.
- Global all-overlap numerical deficit `P^(1/2+2delta)` after Route344: **needs re-audit**.
- Product-Gram common-k covariance: **OPEN**.

Overall G697/Route351(current Route355):

**REPAIR, NOT FAIL.**

I30 remains OPEN. Goldbach remains OPEN.

## 13. Diagnostics / files

`outputs/G702/CHECKER.py` checks:

- PT primary source contains the genuinely two-moving proposition structure;
- Route319 deficit algebra;
- the `p^2` Hecke/GL4 mismatch;
- the idealized PT continuous envelope and threshold equivalence;
- repaired Route344 width can be polynomial.

Final checker output before freeze:

`CHECK=PASS: PT two-moving proposition present; deficit algebra, p^2 mismatch, PT envelope, and Route344 width guardrail verified`

The garbled `ramakrishnan_2000.txt` extraction is not a source of record and is removed before the final UTF-8/control audit. Rendered page images are retained as the direct visual audit record.

No Lean/lake. No push.
