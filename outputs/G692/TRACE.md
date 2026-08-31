# G692 TRACE — H4 exceptional N-to-R synchronization

Date: 2026-08-31

## 0. Durable protocol

- Task packet: `tasks/G692.md`, SHA-256 `d94b491b551172d7669ae6af9b0faa68a49a85256583db3b3ac99871083ec0bb`.
- Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Fresh logical session: `s_9785b8ccd1f5db6e79f215a0`.
- Actual registered durable child resolved as `goldbach-g692-260831` and bound successfully.
- Goal plan: `f3ae37c6a209425a8fbd860d6f4412f8`.
- Workspace writes restricted to `outputs/G692`.
- No Lean/lake. No push/reset/rebase/clean.
- Fixed adversarial even Goldbach target throughout; no target averaging used as proof.

## 1. Assigned problem

Route337/G676 had proved the physical conductor estimate

`log D_max <<_A (log log N)^4`

but left Guo's super-parameter `R` independent of physical Goldbach `N`. The requested work was to trace whether an earlier hidden identification supplied the missing comparison and, if not, redesign the exceptional theorem interface with explicit `R=R(N)` while respecting Guo/KMT source ranges.

## 2. Starting sources

Read:

- `synthesis/PARENT_ROUTE_337_H4_exceptional_conductor_and_finite_main_frontier.md`, SHA-256 `343eddb2bb3ae17d45630de703c380bb3ee6cbb9d1bde48decb6cd435d414881`;
- `outputs/G676/RESULT.md`, SHA-256 `98775c672bf80c04a8bde8805c387c5357d3788cde61b69da88b71cc5b7fbb3b`;
- `outputs/G676/TRACE.md`, SHA-256 `316b0c21f680650f9c87f1373ed3ef0326939d4bff11ea0777f851faf8d60b57`.

G676's negative statement was confirmed: no existing certified ancestry explicitly equated physical `N` with Guo's `R` or `x`. Its physical conductor estimate and its warning against `C<=H_R` without a theorem attachment were retained.

## 3. Full Guo/KMT-to-H4 ancestry traced

### 3.1 Physical H4 anatomy

Read Route118, Route127, G295/G328 and G479.

Relevant exact facts:

- Route118 selector cutoff `q<=Q_A=exp(O_A((loglog N)^4))`;
- Route127/G295/G328 derivative cutoff `q_orig<=Q_partial=exp(O_A((loglog N)^4))`;
- G479 normalized H4 equation `Ek+Bun=C` and physical target
  `C=N/(gFH)`;
- G676 ancestry gives `q_orig=FHBu` and `g<=Bu`.

New exact combination:

`gFH <= Bu FH = q_orig <= Q_partial`, hence

`N/Q_partial <= C <= N`.

Therefore `log C=log N+O((loglog N)^4)=(1+o(1))log N`.

This made the H4 heavy d=1 target quantitatively macroscopic and removed an ambiguity in G676's prose.

### 3.2 G520 — first Guo comparison

Read `outputs/G520/RESULT.md`, SHA-256 `a10895459c505e1628f9c495fe7ae2811cd5f67e15930e9219da7063cadc88eb`.

G520 was the first relevant H4 stage that compared the sparse target family `C/d` to Guo growing-shift results. Crucially it already said the arithmetic exception test applies only *if* the selected physical target lies inside Guo's permitted shift window. If not, Guo's theorem does not attach. G520 proved no such inclusion.

Thus Guo's `R` did not enter through a physical scale equality.

### 3.3 G538 — q0 retained as arithmetic diagnostic

Read `outputs/G538/RESULT.md`, SHA-256 `e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`.

G538 used the possible Guo/KMT exceptional conductor `q0` to form exact H4 residual conductor ratios `q0/(q0,C/d)`. It explicitly warned that even the arithmetic-good branch does not attach Guo directly because the reflection/weight/component geometry differs.

Hence q0 had become an arithmetic exceptional-character label, not evidence that `C/d` was literally a Guo shift.

### 3.4 G610 / Route279 — exceptional character enters H4 pole algebra

Read `outputs/G610/RESULT.md`, SHA-256 `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`, and Route273/279.

The H4 projector is twisted by the inherited possible primitive real exceptional character `chi`, conductor `q0`, producing exact `1/L` and `-L'/L` exceptional-pole directions. G610 repairs the coherent 2-adic branch to `q0/(q0,c) in {1,2}`.

No Guo growing-shift theorem is used on the physical H4 target in this pole algebra.

### 3.5 G639 -> G660 -> G676

- G639, SHA-256 `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`, finds the `(M,g)=1` mask can generate auxiliary twists whose conductors are not shown inside Guo's original window.
- G660, SHA-256 `d40a14fdc9e50ee7a18eaed5d1a9f85286b8dc67a0194860afc109f49fb0528d`, proves exact primitive conductors `q0 d`, `d|D_+`.
- Route317 records the escaping family.
- G676 sharpens `log Dmax` but leaves `R` unsynchronized.

Conclusion of ancestry trace: the missing N-to-R relation was never present. It was not accidentally lost; `R` remained an unspecified source scale after q0 had been repurposed as an H4 exceptional-character label.

## 4. Primary Guo v3 source inspected directly

Copied/extracted the project-preserved primary archive into `outputs/G692/sources/guo/`.

Archive hash inherited from G610/G676:

`9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

Direct reads:

### Section 08 progression Fourier

`sections/08_progression_fourier.tex`, SHA-256 `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`.

Source conditions:

- `a>0`, `0<rho<5`, `2.01<gamma<beta`, `rho<gamma`;
- `a<(1-eps_b)/200`;
- `rho<gamma-200a`;
- `H_R=floor(e^{R^rho})`, `Omega=R^2`, `epsilon_K=R^-a`;
- shift range `1<=h<=H_R`;
- local base range `e^{R^{1-eps_b}}<=M<=e^R` and `log Z>=R^gamma-R`.

### Section 09 exceptional modulus

Direct source states `log x=R^beta`. All KMT bases in the outer family satisfy, for large R,

`1/2 R^gamma <= log X' <= 2 R^beta`.

Global exceptional-conductor lemma gives at most one possible primitive real character over that source family, conductor

`q0<=Q_R=e^{R^rho}R^2`,

with surviving zero inside a strip of width `O(R^{-(gamma-200a)})`. The source itself checks

`R^{-(gamma-200a)} log Q_R ->0`

before invoking Landau–Page uniqueness.

### Section 10 optimized family

`sections/10_superpolylog_transfer.tex`, SHA-256 `f3d38a68cd7c558af5a8a55f5ee4fdc615243643b3d0274c0b9c81d9d9eb0d0d`.

For every `0<eta<1`, Guo explicitly chooses

`beta=5`, `rho=5eta`, `gamma=(5/2)(1+eta)`, `a=(1-eta)/1000`

and proves all parameter conditions. It computes

`gamma-200a-rho=(23/10)(1-eta)>0`.

This is the source for G692's explicit eta=1/2 convention.

## 5. Primary KMT / Landau–Page sources inspected

Copied under task-owned `outputs/G692/sources/`:

- KMT `mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`;
- KMT `linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

KMT's Möbius corollary explicitly uses Landau–Page/Siegel machinery to isolate one possible exceptional modulus and explains why its multiples must be excluded when a Siegel zero biases Möbius progressions.

Also copied/read Ford--Maynard--Tao, *Chains of large gaps between primes*, Lemma 2.1, SHA-256 `91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`. The lemma states the standard Landau–Page alternative for all primitive conductors <=Q: zeros are separated by a constant multiple of `1/log(Q(1+|t|))`, except possibly one unique real quadratic exceptional character.

## 6. New hostile theorem-interface no-go

Physical H4 has `log C~log N`.

Assume one attempts to use Guo literally with physical `h=C`. Source shift admissibility gives

`R^rho >= log C = (1-o(1)) log N`.

But the same source family requires

`log X' >= 1/2 R^gamma`.

Therefore

`log X' >> (log N)^(gamma/rho)`.

Because `gamma/rho>1`, this exceeds `A log N` for every fixed A. Any actual H4 Liouville/Möbius base comes from variables in `Ek+Bun=C<=N` and is at most polynomial in N. Hence no literal physical theorem call can use the macroscopic C as Guo h while preserving the source base range.

This strengthens G676's “not certified” to a genuine source-range incompatibility for the macroscopic d=1 face.

It also explains why the repair must keep q0 as an exceptional-character bookkeeping label, not revive a direct Guo correlation application.

## 7. Explicit noncircular synchronization

Use Guo eta=1/2:

- beta=5;
- rho=5/2;
- gamma=15/4;
- a=1/2000;
- kappa=gamma-200a=73/20.

Define for each fixed physical N:

`R_N=(log N)^(1/5)`, `x=N`.

Then `log x=R_N^beta` exactly. This convention is fixed before q0, D+, or any H4 row is examined.

Guo's own source family remains valid. It has

- `H_R=exp((log N)^(1/2)+o(1))`;
- source KMT base logs between about `(log N)^(3/4)` and `2 log N`.

The physical macroscopic C is intentionally **not** passed as source shift h.

## 8. Synchronization and explicit enlarged cutoff

Exact exponent arithmetic:

`R_N^kappa=(log N)^(73/100)`,
so

`(loglog N)^4 / R_N^kappa ->0`.

Thus G676 physical bound implies `R_N^-kappa log Dmax ->0`.

To remove q0-dependence/circularity from the final cutoff, define

`Q_N=e^{R_N^rho} R_N^2`

and

`T_N=Q_N Q_partial`.

Every auxiliary conductor satisfies

`q0 d <= Q_N Q_partial=T_N`.

Furthermore

`R_N^-kappa log T_N`

is bounded by

`R_N^(rho-kappa) + R_N^-kappa log R_N + R_N^-kappa (loglog N)^4`,

whose three terms tend to zero. Numerically the main fixed log exponents are

- `(rho-kappa)/beta=-23/100`;
- `-kappa/beta=-73/100`.

Therefore the Guo bad-zero strip is eventually contained in the standard Landau–Page uniqueness window for all primitive conductors <=T_N.

If the original Guo q0 exists, it occupies that one possible exceptional direction; all distinct auxiliary quadratic `q0 d`, d>1, are nonexceptional in the inherited strip. If the original Guo slot is empty, the enlarged window still contains at most one primitive real exceptional character. The repaired interface therefore defines one global `chi_N^*` at cutoff `T_N` and retains it explicitly if realized by an auxiliary twist, rather than asserting the larger window is empty.

This closes Route317/337's first conductor-range/source gap without a new zero-free theorem: all original and auxiliary real directions lie in one explicit uniqueness window, with at most one global exceptional label.

## 9. Exact checker

Created `outputs/G692/checker.py`, SHA-256 `8a5853ba5dcfa87f922e951822e730c8df1de9a70797a362752ddd0729550b48`.

It verifies exactly using rational arithmetic:

- beta=5;
- rho=5/2;
- gamma=15/4;
- a=1/2000;
- kappa=73/20;
- rho/beta=1/2;
- gamma/beta=3/4;
- kappa/beta=73/100;
- (kappa-rho)/beta=23/100;
- gamma/rho=3/2.

It also performs finite asymptotic diagnostics for the decreasing synchronization/LP ratios and the growing direct-shift base conflict. Output preserved in `checker.txt`:

`ALL G692 EXACT/ASYMPTOTIC DIAGNOSTICS PASSED`.

Finite diagnostics are not used as proof.

## 10. Claim classification reached before final freeze

- Hidden inherited N-to-R relation: **absent**.
- Physical C macroscopic: **proved exact from project identities**.
- Literal C-as-Guo-shift attachment: **source-range impossible**.
- Explicit R_N convention: **proved source-legal construction**.
- G676 synchronization: **proved under explicit convention**.
- q0-independent T_N contains all H4 auxiliary twists: **proved**.
- Landau–Page uniqueness through T_N: **literature-dependent proved application**.
- Global exceptional label after restoration: **at most one `chi_N^*`; equals Guo chi when the latter exists; otherwise may be one newly exposed auxiliary direction**.
- Route317/337 auxiliary conductor window: **closed/repaired**.
- Localized third-pole/main control: **open**.
- Whole H4 and Goldbach: **open**.

## 11. Freeze / completion audit

- Final `RESULT.md` frozen read-only.
- Final RESULT SHA-256: `6c1f1c7106436a39e5135bb1895f57ceedf81bc9bd6110efc64ab0e52aa2f128`.
- `RESULT.sha256` written under `outputs/G692`.
- Pre-freeze checker, secret scan, scoped git status and `git diff --check` passed.
- Source copies/extractions, checker, TRACE and RESULT are all inside `outputs/G692`.
- No Lean/lake and no push were used.
