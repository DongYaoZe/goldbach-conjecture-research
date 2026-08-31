# G638 TRACE

Date: 2026-08-31
Durable child: `goldbach-g638-260831`
Logical session: `s_5501ce0fa7d803ab4bbbf8bf`

## Scope

Task: strict blind hostile duplicate of G630 H4 `r_g=1/2` no-cancellation and third-pole anatomy.
Only intentional workspace writes are under `outputs/G638`.
No Lean/lake. No push. Fixed adversarial even target throughout; no target averaging.

## Durable setup

- Started fresh logical session `s_5501ce0fa7d803ab4bbbf8bf` in Goal mode.
- Bound successfully:
  `goldbach-g638-260831 session=s_5501ce0fa7d803ab4bbbf8bf`.

## Strict blind phase

Before provisional freeze, did not read:

- `outputs/G630/*`;
- Route295;
- Route298;
- syntheses derived from them.

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G638.md`;
- hostile-certified Route261;
- hostile-certified Route279;
- hostile-certified Route288;
- pre-G630 Route250/251/282 only to unpack definitions already summarized by the certified inputs.

Blind derivation:

1. retained the projector pole, long-`n` `1/L` pole, physical `mu(u)mu(g)g^{-i tau}`, `(M,g)=1`, and the material/localizer guardrails;
2. independently checked primitive real characters mod 4 and both mod 8;
3. split `u=hv`, `(v,C)=1`, obtaining the exact bare coefficient `A_tau(h)mu(v)chi(v)`;
4. derived the 2-adic target-sharing table using `b=v2(B)`, `c2=v2(C)`, `epsilon=v2(h)`;
5. found the unique mixed row at `b=0,c2=nu` with exact factor `1-2^{-s-i tau}`;
6. proved nonvanishing at `s=beta0` by `|2^{-beta0-i tau}|<1`;
7. derived the target-coprime Euler product `E_tau(s)/L(s,chi)` and hence the third pole direction;
8. kept full localization and the gcd mask outside the bare Euler factor, so no full asymptotic was claimed.

Created `blind_local_check.py`; diagnostic PASS.

## Blind freeze

Wrote and froze `BLIND_PROVISIONAL.md` before any comparison.

SHA-256:
`17b546ec70ceb46dceecaebd7a815d1f9ec97f709d2bed95c18bce237cd23b3c`.

`BLIND_PROVISIONAL.md` was made read-only and `BLIND_PROVISIONAL.sha256` written before opening G630/Route295/298.

## Post-provisional comparison

Then read:

- `outputs/G630/RESULT.md`;
- `synthesis/PARENT_ROUTE_295_candidate_H4_exceptional_third_pole_functional.md`;
- `synthesis/PARENT_ROUTE_298_wave26_partial_maintained_frontier.md`.

Comparison verdict: central blind algebra agrees exactly.

G630 additionally provides:

- sharp `r_g=2` support `v2(C) in {nu-1,nu}`;
- explicit same-pole local factors for `(M,g)=1`;
- a fully localized two-pole residue functional and a third-pole residue template.

No sign/factor discrepancy was found.

After comparison, independently rederived the same-pole gcd-mask local factors from the periodic residue exclusion. These are included in final RESULT but were not used to obtain the frozen blind central factor.

## Primary-source audit

Directly read cached primary exceptional-character material:

- KMT `kmt_linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`;
- KMT `kmt_mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`;
- Guo `guo_exceptional_modulus.tex`, SHA-256 `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`.

KMT directly states the possible exceptional zero is real/simple and tied to one real character in the relevant alternative. Guo directly supplies one global primitive real conductor over the outer KMT family via a common Landau--Page window.

No source is used to assert a complete third-pole asymptotic.

## Final claim

Blind hostile PASS on the central G630 structural claim:

`r_g=1` and `r_g=2` do not cancel at the bare exceptional pole; exact mixed factor `1-2^{-s-i tau}` is nonzero, and the target-coprime variable contributes another `1/L(s,chi)` direction.

Complete localized matched/third-pole asymptotic remains OPEN. Goldbach remains OPEN.

## Final freeze

RESULT.md frozen read-only.
SHA-256: `291c906c1a5bb93ece27762cb5bc38b56eabf992a4332627a6b2db7d0e5082ce`
Secret scan: PASS (no findings).
Scope: only `outputs/G638` intentionally written.

