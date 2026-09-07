# G933 TRACE — inverse-prime restricted Parseval / second-density audit

Date: 2026-09-01
Logical session: `s_b042db4547d7a7c8efce4a74`

## T0 — assignment and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G933.md`.

Task: revisit the G867/G868 one-sided-Cauchy Parseval repair before the final complete prime `L^2` normalization and test whether a second prime-density logarithm can be retained without violating fixed-target chronology, one-count, or sign discipline.

Constraints enforced:

- fixed adversarial sufficiently large even target `N` throughout;
- no target averaging promoted to pointwise control;
- no Lean/lake;
- no push/reset/rebase/clean;
- writes confined to `outputs/G933`;
- no physical Möbius/kappa/root-number sign reused after positivity.

Started/resumed durable logical session `s_b042db4547d7a7c8efce4a74`.

## T1 — dependency gate

Frozen/hash-valid positive inputs checked before final use:

- G867: `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G868: `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- G869: `408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`;
- G828: `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- G878: `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`;
- G935: `36dc6b386a97d7f48af3612be56a996730c7e6a9f02ea40f7d989709311c14a2`;
- G936: `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`.

G925 and G932 were present but writable and lacked final hash sidecars at the G933 dependency gate, so they were not used positively. Their content was treated only as provisional consistency evidence.

## T2 — exact G867/G868 starting packet

For one large-divisor hard cell, retained

`T_d = sum_{p2} b2(p2) A_d(inv(p2))`

with

`A_d(x)=sum_{h,p1} a_h b1(p1) e_d(C_d h inv(p1) x)`.

G867 supplies injectivity of `(h,p1) -> h inv(p1) mod d` on `d>C_*HP`, and complete Parseval

`sum_x |A_d(x)|^2 = d E_d`,

where

`E_d=sum_{h,p1}|a_h b1(p1)|^2`.

G868 gives prime-indicator norms

`||b_i||_2^2 << P/log P`, `||a||_2^2 << H`,

and the clean existing shell bound

`|T_d| << P sqrt(dH)/log P`.

The Route125 macroscopic physical weight contributes `~log N`, while `log P~log N`, so the existing one density log is exactly spent.

## T3 — new exact restricted-Parseval decomposition

Let `P2` be the physical second-prime support and `n2=|P2|`. On the large-divisor branch inverse-prime samples are distinct.

Defined the centered sampling measure

`mu_d(x)=1_{x=inv(p2), p2 in P2} - n2/d`.

Then exactly

`M_d := sum_{p2}|A_d(inv(p2))|^2 = n2 E_d + D_d`,

with

`D_d=sum_x mu_d(x)|A_d(x)|^2`.

This uses only the constant-mode projection of the sample indicator plus complete Parseval; there is no probabilistic assumption.

For prime-indicator normalization,

`n2~P/log P`, `E_d~HP/log P`,

so the density main is

`n2 E_d~HP^2/log^2 P`.

Compared with the sufficient full-second-log target

`d E_d/log^2 P`,

the ratio is `P log P/d=d^(beta-1+o(1))`, a fixed negative power on M2. Hence the true density main is harmless; all difficulty lies in the centered discrepancy.

## T4 — exact off-diagonal reciprocal-prime matrix

Expanded the discrepancy before any new positivity. Injectivity kills all diagonal frequencies because `sum_x mu_d(x)=0`.

Obtained exactly, up to the fixed unit `C_d`,

`D_d = sum_{(h,p1)!=(h',p1')} c_{h,p1} conj(c_{h',p1'})`

`       * sum_{p2} e_d((h inv(p1)-h' inv(p1')) inv(p2))`.

Thus the missing second log is a covariance between the `(h,p1)` difference spectrum and the inverse-prime Fourier spectrum. It is not a missing diagonal prime-counting factor.

## T5 — primary Korolev--Changa source audit

Checked the current primary journal record/full source for:

M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mat. Zametki 108:1 (2020), 94--101; Math. Notes 108:1 (2020), 87--93; DOI `10.4213/mzm12693` / `10.1134/S0001434620070081`.

Theorem 1 treats the homogeneous reciprocal-prime/von-Mangoldt sum for arbitrary modulus and has the range beginning at `q^(1/2+epsilon)`. Its first branch on the M2 interval is

`T_q(X) << X q^delta (X q^(-1/2))^(-alpha)`,

with

`alpha=(29-5 sqrt(33))/8 = 0.0346483459...`

and branch endpoint `beta0=0.649625...`.

Since `4/7<beta<7/12<beta0`, the numerical M2 length is in range.

This also resolves the apparent conflict with a neighboring literature note using a `q^(3/4+epsilon)` threshold: that longer threshold concerns a more general inhomogeneous phase, whereas G933 needs the homogeneous reciprocal phase.

No correction/withdrawal affecting the used theorem was found in the current journal record.

G933 does not rely on a positive transfer of the source's von-Mangoldt prefix theorem to the exact physical localizer. For the no-go calculation it grants the strongest favorable smooth/unweighted transfer; therefore any omitted transfer cost would only strengthen the negative conclusion.

## T6 — pointwise theorem plus L1 correlation restoration fails by a large power

If one grants a uniform pointwise bound

`|sum_{p~P} e_d(t inv(p))| << P d^(-sigma) L^O(1)`

for every nonzero `t`, then triangle over the full correlation matrix yields

`|D_d| << H^2 P^3 d^(-sigma) L^O(1)`

at power scale.

To beat the G869 sampled-moment scale by even one fixed logarithm this architecture requires

`H^2 d^(-sigma) L^O(1) << 1`,

hence

`sigma >= 2 eta + o(1)`, where `eta=2 beta-1`.

Korolev--Changa's first branch gives ideally

`sigma_KC=alpha(beta-1/2)=alpha eta/2`

when the source `delta` tends to zero.

The coefficient ratio is therefore

`2/(alpha/2)=4/alpha=115.445626...`.

Conclusion: the relevant pointwise theorem is in range but is structurally unusable after `L1` restoration of the `H^2` correlation family. The next theorem must average the matrix before absolute values.

## T7 — exact sufficient matrix/energy theorem

Defined

`C_d(k)=sum_{u-v=k mod d} c_u conj(c_v)`,

where `c_{h inv(p1)}=a_h b1(p1)` on the injective occupied spectrum.

Then exactly

`D_d=sum_{k!=0} C_d(k) muhat_d(k)`

and

`sum_k |muhat_d(k)|^2 = d n2(1-n2/d)`.

Hence Cauchy shows that

`sum_{k!=0}|C_d(k)|^2 << d E_d^2 /(n2 log^4 P)`

is sufficient for

`|D_d| << d E_d/log^2 P`,

which implies

`M_d << d E_d/log^2 P`.

Equivalent centered fourth-moment form:

`sum_x (|A_d(x)|^2-E_d)^2 << d^2 E_d^2/(n2 log^4 P)`.

This theorem is OPEN. It is the sharp G933 successor target.

## T8 — physical log ledger under the hypothetical full second log

If

`M_d << d E_d/log^2 P`,

then the one outer `p2` Cauchy gives

`|T_d| << P sqrt(dH)/log^2 P`.

G868's exact divisor/lift restoration gives

`Q^2/log^2 P`

before the Route125 macroscopic factor. Multiplying by `~log N` leaves the clean arithmetic reserve

`Q^2/log N`.

This is a genuine spare log, but does not automatically pay the currently only-quantified-as-positive `L^(C_rest)` tensor/Mellin/endpoint restoration budget. Therefore no M2 closure is claimed.

## T9 — sibling cross-check

Frozen G935 independently recasts the same hard arithmetic as a joint same-character prime-spectrum incidence/fourth-moment theorem and proves marginal Parseval tails are insufficient.

Frozen G936 independently audits current 2025--2026 Kloosterman/spectral literature and finds strong local power but no black-box theorem whose exact physical interface supplies the fixed-level matrix covariance or signed cross-level substitute.

These are consistency checks, not additional gains to multiply with G933.

## T10 — diagnostics

Created `outputs/G933/CHECKER.py` and recorded `CHECKER.txt`.

The checker verifies exactly:

- `eta=1/7` and `1/6` at the M2 endpoints;
- occupied-frequency density exponent `3 beta-2` runs from `-2/7` to `-1/4`;
- density-main/full-second-log ratio exponent `beta-1` runs from `-3/7` to `-5/12`;
- pointwise+L1 architecture needs `sigma=2/7` to `1/3`;
- idealized KC exponent is only `0.002474881851...` to `0.002887362159...`;
- `4/alpha=115.445626465380...`.

Recorded terminal line:

`G933_EXPONENT_LEDGER_PASS`.

Finite diagnostics are not proof; promoted claims are the exact identities and symbolic inequalities in RESULT.

## T11 — final classification before freeze

Promote:

- exact density/discrepancy restricted-Parseval split;
- exact off-diagonal reciprocal-prime correlation matrix;
- density main is power-smaller than the full-second-log sampled target;
- Korolev--Changa homogeneous pointwise theorem is numerically in M2 range;
- pointwise theorem + absolute restoration is structurally far too weak;
- centered additive-energy/matrix theorem stated in RESULT is sufficient;
- a full second sampled log would leave one clean `1/log N` after Route125.

Do not promote:

- the matrix/energy theorem itself;
- a positive transfer of KC to the exact physical localizer;
- payment of every fixed tensor/interface logarithm;
- M2 deletion;
- binary Goldbach.

Final status: G933 is a structural reduction and sharp architecture no-go. M2 and binary Goldbach remain OPEN.

## T12 — freeze, validation, and durable completion

Final validation sequence:

- reran `outputs/G933/CHECKER.py`; terminal line `G933_EXPONENT_LEDGER_PASS`;
- `git diff --check -- outputs/G933` returned clean;
- scope check showed only `outputs/G933/` as the child-owned untracked path;
- Local Shell secret scan on `outputs/G933/**` returned zero findings;
- removed a redundant recheck transcript and empty temporary source-cache directory before freeze.

Final RESULT SHA-256:

`4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`.

Wrote `RESULT.sha256`, independently recomputed the hash, verified an exact match, and set `RESULT.md` read-only. No RESULT edit occurred after hashing.

Then ran LWS child completion from `D:\Documents\tools\localshell-web-supervisor`:

`python -m lws child-complete goldbach-g933-260901 --completion-ref sha256:4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4 --json`.

LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1, with the same completion reference.

G933 is therefore frozen/hash-valid and durably complete. M2 and binary Goldbach remain OPEN.
