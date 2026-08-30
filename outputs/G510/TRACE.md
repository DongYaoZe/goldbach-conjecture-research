# G510 TRACE

## Task / scope

Durable child: `goldbach-g510-260830`.

Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`.

Task: quantify the complete primary constant chain behind Bourgain–Garaev Theorem 13 for `n=3`, decide whether it certifies an explicit G489 post-`9/16` tensor cell, and search later literature for an explicit replacement with the same arbitrary bounded unary coefficient interface.

Constraints obeyed: fixed adversarial target, no Lean/lake, no push, write only under `outputs/G510`.

## Durable session

Fresh Goal-mode logical session:

- session id: `s_a53ae67116cc6cbd95ad5e54`
- run id: `r_eeab05a83f7f9c63227178c9`
- bound child: `goldbach-g510-260830`

## Inputs read

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G510.md`
- `tasks/BATCH_14_G502_G521_MANIFEST.md`
- `tasks/G510_PROMPT.txt`
- `outputs/G489/RESULT.md`
- `outputs/G489/TRACE.md`
- cached Bourgain–Garaev primary source `outputs/G418/sources/bourgain_garaev_1211.4184.ungz`

Pre-write source hashes:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G510 task: `5f07030a7e668d44f5e25508dc1284aa30cda08005ab109c367ec473850a00f8`
- Batch 14 manifest: `5d47247f5c27c1500eed2f381305c58637bbb8ccd5122bf59b599200705f82c4`
- G489 RESULT: `2c8b9b153b5de72f4830d9e46f392fb26f821a7162ce1ff6b124890a0490ac84`
- G489 TRACE: `48ceec079e6f8f4b783352b5396b43f6cf341f0a38750676a057de415c9e1c00`
- Bourgain–Garaev TeX: `47e6937d6b75d7ed5a0652929af65a87d37d9f667b67939a097c58cc95d76b82`

The pre-existing repository was broadly dirty/untracked before G510. I did not modify or clean any pre-existing file.

## Bourgain–Garaev Theorem 13 reconstruction

Theorem 13 reduces to intervals `N_j` satisfying

`p^(epsilon/(2n)) < N_j < p^(1/2)` and `prod N_j > p^(1/2+epsilon)`.

It chooses `k ~ 2/epsilon`, applies Holder `n` times, and creates distributions `gamma_j=T_j/N_j^(2k)`.

The only exponent-bearing inputs are:

1. Bourgain–Garaev Theorem 1 for reciprocal additive energy;
2. Bourgain's multilinear lemma (BG Lemma 1 / Bourgain 2009).

### Printed exponent typo

Theorem 1 says for `J_{2K}`:

`J_{2K} < (N^(2K^2/(K+1)) + N^(2K)/p) N^o(1)`.

The Theorem 13 second moment is `J_{4k}`, so `K=2k` and the correct first exponent is

`8k^2/(2k+1) = 4k-2+2/(2k+1)`.

The source instead prints `4k-2+1/(2k+1)`. This was checked directly against the theorem statement in the same primary TeX. It is nonfatal, but all G510 quantitative work uses the weaker correct exponent.

### Corrected explicit entropy reserve

Set `a_k=4k/(2k+1)`. After normalization,

`sum gamma_j^2 <= N_j^(-a_k+o(1)) + p^(-1+o(1))`.

For `n=3`, choose a safe theorem-loss allowance `epsilon/8`. Since `N_j>p^(epsilon/6)`, the explicit choice

`delta0=epsilon/16`

satisfies both Bourgain-lemma conditions for sufficiently large p:

- `||gamma_j||_2 < p^(-delta0)`;
- `prod ||gamma_j||_2 < p^(-1/2-delta0)`.

An exact rational checker tested representative worst-range values `epsilon=1,1/2,1/4,1/8,1/16`; the symbolic inequalities were also verified from `k>=2/epsilon`.

BG Lemma 1 gives `delta'>(delta0/3)^(3 C_B)` with an unspecified absolute `C_B`. Taking the `(2k)^3` root gives the conditional theorem exponent

`eta_BG13 > (epsilon/48)^(3 C_B)/(2 ceil(2/epsilon))^3`.

The `N^o(1)` constants in Theorem 1 affect the sufficiently-large threshold; `C_B` affects the actual power exponent and is therefore the decisive numerical blocker.

Bourgain's 2010 primary restatement was checked on the web and again states `delta'>(delta/r)^(Cr)` with an unspecified absolute `C`; no numerical value was recovered.

## Conditional G489 consequence of a hypothetical numeric C_B

For `rho=1/16`, `epsilon_BG=1/4`, at `beta=9/16` the entropy ratio is `6/7 > 3/4`.

Then `k=8` and the conditional saving is

`eta_C=(1/192)^(3C_B)/4096`.

For `beta=9/16+t`, the G489 direct tensor threshold is `32t/21`; any `t<(21/32)eta_C` would work. This proves that a numeric `C_B` alone would have produced a nonempty explicit cell.

## Later-literature search

Checked targeted weighted prime-field multilinear/trilinear literature, including:

- Petridis–Shparlinski, weighted trilinear/quadrilinear sums;
- Macourt incidence-based improvements;
- Kerr–Macourt, general class of weights (main theorem n>=4);
- Macourt–Petridis–Shkredov–Shparlinski 2020, arXiv:2003.03493.

The decisive later theorem is MPSSh 2020 Theorem 6.1:

`S <=~ p^(1/4) X^(3/4) Y^(21/26) Z^(1/2) E^x(Z)^(1/8)`

for arbitrary bounded unary weights and `Y<=sqrt(p)`.

After G489's residue split, all three theorem sets are inverse translated intervals of length

`K=T/r=N^(beta/3-rho)`.

Multiplicative energy is invariant under inversion. Bourgain–Garaev's interval multiplicative-energy lemma gives `E^x(K) <= K^(2+o(1))` because `K^2<p`, automatic for the G489 beta range. Thus

`S <= p^(1/4+o(1)) K^(30/13)`.

Relative to `K^3`, the saving is `p^(1/4) K^(-9/13)`.

After substituting `p=N^(1/2-rho)`, `K=N^(beta/3-rho)`, the N-saving is

`g2020 = 3 beta/13 - 1/8 - 23 rho/52`.

G489's exact direct Route200 deficit is

`Delta200=(16 beta-9)/24`.

Exact subtraction gives

`g2020-Delta200 = 1/4 - 17 beta/39 - 23 rho/52`.

Multiplying by 156 yields the clean strict polygon

`68 beta + 69 rho < 39`.

## Explicit witness audit

Selected

`beta=113/200`, `rho=1/200`.

Checks:

- post-wall: `113/200 > 9/16`;
- Route213 ceiling: `rho=1/200 < 2beta-1=13/100`;
- block exponent: `K=N^(11/60)`;
- giant prime: `p=N^(99/200)`;
- `K^2<p`;
- deletion polygon: `68beta+69rho=7753/200<39`;
- theorem saving: `g2020=33/10400`;
- Route200 deficit: `1/600`;
- exact surplus: `47/31200`.

Hence the component has relative factor `N^(-47/31200+o(1))`, so a fixed half-margin survives for all sufficiently large N.

## Scope / hostile guardrails

The later theorem is inserted only in the G489 direct tensor Route200 nonzero component. I did not merge zero/principal pieces into it. The signed Mobius/kappa weights remain arbitrary bounded unary coefficients after residue restriction. The fixed target N is never averaged. The residue triple summation uses actual block volumes, so no artificial residual cardinality loss is introduced.

This remains a component result. It does not cover all Route213 residual cells and does not prove Goldbach.

## Planned finalization

Write `RESULT.md` and `TRACE.md`, run diff/scope/secret checks, compute `RESULT.sha256`, set `RESULT.md` read-only, reverify digest, then durable-complete `goldbach-g510-260830` with the frozen SHA-256 completion reference.

## Final validation before durable completion

- `git diff --check -- outputs/G510`: passed before freeze.
- `secret_scan` on `outputs/G510/*`: no findings.
- Final child-owned file set after freeze: `RESULT.md`, `TRACE.md`, `RESULT.sha256`.
- `RESULT.md` frozen read-only.
- Frozen `RESULT.md` SHA-256: `8f27a8bcb39c52ff52cb5dd37c17f81bf1458ab5bb07a29959fbcd2172cfbc97`.
- `RESULT.sha256` contains that exact digest for `RESULT.md`.
- Scope validation interpretation: no G510-owned file exists outside `outputs/G510`; no pre-existing dirty/untracked repository item was cleaned, reset, or edited by this child.

## Durable completion

`child-complete` succeeded directly.

- `durable_task_status=completed`
- `legacy_task_state=COMPLETED`
- `generation=0`
- `protocol_revision=1`
- `completion_ref=sha256:8f27a8bcb39c52ff52cb5dd37c17f81bf1458ab5bb07a29959fbcd2172cfbc97`

