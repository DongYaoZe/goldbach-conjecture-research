# G608 TRACE — blind duplicate of H4 punctured-tau reduction

Date: 2026-08-31
Durable child: `goldbach-g608-260831`
Logical session: `s_0affac141be1673f02698e75`

## T00 — startup and blindness fence

Started a new Local Shell logical session in Goal mode and bound `goldbach-g608-260831`.

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G608.md`. The task imposes a strict pre-provisional blindness fence: do not read G595 or Routes272/274 before the independent provisional is frozen. That fence has been respected.

## T01 — blind proof base

Read only permitted project inputs relevant to the exact coordinate:

- `synthesis/PARENT_ROUTE_261_hostile_certified_H4_all_tau_primitive_collapse_and_recentering.md`;
- `outputs/G552/RESULT.md` and TRACE for the original physical factor-cell / ratio-Mellin interface;
- `outputs/G586/RESULT.md` for the independently certified all-tau localizer scale map;
- selected pre-forbidden G567 lines only to verify that the centered ordinary density has a removable continuous tau=0 limit.

Source hashes recorded before provisional freeze:

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- task G608: `1D1E59EF8D34DB35D9476D18BFEBD88AE35FDC24981A28635A335F19C0A8D85C`;
- Route261: `799DB30E92EC56584904115084E312BBE330A7183305C6D9EAE002D7911C8426`;
- G552 RESULT: `405EA4596CE9363829EE95174C141D8B79CBE2BCA9D0FD152A8154D0553A5194`;
- G552 TRACE: `7C72B8F3D2ECBD1C1BCBEC3270EBAAB32EAEE7B540D12A0DF62470CCAFF410C5`;
- G586 RESULT: `EF0CA489B67E89CD057F4A2B559ACFAE4FE5AAE5627FA53BC0C2A42C84DF58B6`.

No new external theorem is used positively in the puncture/tail proof; the new steps are elementary Fourier inversion/integration by parts and divisor counting on the inherited Route261 geometry. Therefore no additional primary-literature theorem is imported in the blind proof.

## T02 — exact kernel derivation

For each actual product value `m`, introduced `z=log(k/E)` and the exact `m`-dependent profile `Phi_m(z)`. Fourier inversion yields the identity (P1) in PROVISIONAL. The kernel remains inside the `(u,n)` sum. This avoids the invalid move of replacing a physical factor cell by its zero-twist completed projector.

Route261/G586's scale map changes `E_0` and ratio scale but not the normalized smooth seminorms; the factor `g^{-i tau}` has modulus one.

## T03 — absolute outer restoration

Used only

`|P_1^(tau)(M)| <= L tau(M)`.

For `M=c-an`, `(a,c)=1` implies every divisor `d|M` is coprime to `a`, so one residue class modulo d occurs. Divisor pairing gives

`sum_{n~Y} tau(c-an) << Y L + sqrt(Mmax) << Y L`

on the inherited macroscopic H4 support. After `u~X` and all fixed/polylog physical weights are restored, the complete absolute mass is `XY L^C` for one fixed bookkeeping C. Möbius signs are discarded at this point and never reused.

## T04 — small neighborhood

The contribution of `|tau|<=epsilon` is bounded by the kernel L1 mass on that interval times the full absolute outer mass. With `epsilon=L^-J0`,

`S_small << XY L^(-J0+C)`.

Hence for each requested A choose `J0(A)>A+C`. This proves arbitrary-log negligibility as a parameterized puncture. It explicitly does not prove that one fixed J0 gives all A, and does not claim pointwise smallness at tau=0.

## T05 — high tail

Repeated integration by parts in the original `Phi_m` gives uniform Schwartz decay. Therefore `|tau|>L^D` is `XY L^-A` after choosing enough derivative order. If legal normalized seminorms grow like `L^(c0+c1 r)`, require `D>c1`; standard fixed-profile cells have c1=0.

The tail is removed before invoking Route261's centering theorem, so no uniformity beyond its `|tau|<=L^D` statement is silently assumed.

## T06 — blind verdict

Independent result: the physical H4 cell reduces, to arbitrary logarithmic accuracy, to the punctured band

`L^-J0(A) <= |tau| <= L^D`.

This removes the literal zero-twist point as a necessary theorem input for the reconstructed physical cell, but does not estimate the surviving punctured band. H4 and Goldbach remain open.

The independent derivation is now written in `PROVISIONAL.md`; the next step is to freeze/hash it before opening the forbidden comparison sources.

No Lean/lake. No push. All writes are under `outputs/G608`.

## T07 — post-freeze comparison

Verified frozen provisional hash before opening the blinded sources:

`B64A68EACD73B06FD4A5FBADEBC985429E7D66B89E6F004F0FE1259B348FE543`.

Then opened G595 RESULT and Routes272/274. Their hashes are recorded in RESULT. The independent proof agrees on the m-dependent kernel, divisor first moment with sqrt(c), physical outer restoration, central-window width saving, Schwartz tail, and punctured surviving range.

Two parent-safe wording refinements were retained in final RESULT:

1. arbitrary-log central deletion means choose J depending on requested A; a single fixed finite J does not prove every A;
2. for a general legal seminorm budget `N_R<=L^{C_R}`, choose R and then D sufficiently large for A. A universal D is only automatic for stronger fixed-profile / controlled derivative-growth classes.

No contradiction with G595 was found.

## T08 — certification scope

G608 certifies only the puncture/tail component assigned by the task. It does not independently source-audit G595's Mobius-BV Type-I theorem or certify every Wave24 attachment.

Parent-facing conclusion: Route272's puncture/tail statement may be promoted from one-child candidate to hostile-certified structural reduction. The punctured balanced Type-II fixed-target theorem remains open.

## T09 — freeze and durable completion

Frozen `RESULT.md` read-only.

RESULT SHA-256:

`9A94E3A1C912FFE48DD1A62E01A3DC938D3DDEE6EC6B5D9EE45611EAD69EAE0A`.

`RESULT.sha256` contains the same digest. Frozen blind `PROVISIONAL.md` remains unchanged at SHA-256

`B64A68EACD73B06FD4A5FBADEBC985429E7D66B89E6F004F0FE1259B348FE543`.

Official durable completion succeeded for `goldbach-g608-260831` with completion reference

`outputs/G608/RESULT.md#sha256=9A94E3A1C912FFE48DD1A62E01A3DC938D3DDEE6EC6B5D9EE45611EAD69EAE0A`.

No Lean/lake. No push.
