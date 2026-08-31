# G544 TRACE

Date: 2026-08-31
Task: blind end-to-end duplicate of the M1 full-covariance induced-conductor projection.
Owned write scope: `outputs/G544/` only.

## Session / protocol

- Fresh logical session: `s_0ccd87d381f2859a7935d2f4`.
- Goal mode started successfully through Local Shell MCP.
- Before the G544 packet itself was readable, one attempted Python LWS CLI bind was made using guessed id `goldbach-g544-260831`; it returned `unknown child dispatch` and wrote no child binding. After reading the task packet, the explicit prohibition on Python / Python LWS CLI was discovered. No further Python, Python LWS CLI, git, Lean/lake, or push operation was performed. Deferred registry completion is therefore used exactly as the task permits.

## Blindness gate

Before freezing `PROVISIONAL.md`, the following were NOT read:

- G531;
- Route230;
- Route233;
- Route234;
- any synthesis derived from G531.

Blind-stage inputs read:

- `00_RESEARCH_PROTOCOL.md`;
- Route207;
- G496 RESULT;
- G497 RESULT;
- G511 RESULT;
- G512 RESULT;
- G514 RESULT.

Hashes are recorded in `PROVISIONAL.md`.

## Blind derivation summary

1. Returned to the exact linear centered covariance instead of the detached positive product variance.
2. Used exact unit-group Fourier inversion for arbitrary numerator `A=Nh`.
3. For squarefree `q=ds` and a character induced from primitive `psi mod d`, derived
   \[
   G_{ds}(\chi;A)=c_s(A)\psi(s)\overline{\psi(A)}\tau_d(\psi),
   \]
   with zero when `(A,d)>1`.
4. For `g=(A,s)`, squarefreeness gives `c_s(A)=mu(s/g)phi(g)`. The factor `phi(g)` cancels exactly against the corresponding local factor of `phi(s)` in the Fourier normalization.
5. After grouping lifts by `g|Nh`, the complete induced-lift weight for one fixed primitive character is `d^{-1/2}N^{o(1)}`.
6. Keeping the q-dependent `(h,t2)` packet and all inducing-cofactor exclusions inside the linear sum therefore gives one-character scale `XY/sqrt(d)`.
7. A dyadic conductor block `d~D` has at most `O(D^2)` primitive characters, giving `XY D^(3/2)`.
8. Summing `2<=d<K` gives `XY K^(3/2)=QH^2K^(3/2)`, whose ratio to `Q^2H` is `HK^(3/2)/Q <= N^(-7/24+o(1))` at the hostile top.
9. Principal `d=1` is the already-separated Ramanujan packet. Nonunits are exact exclusions. Numerator gcd with `d` kills the primitive Gauss factor; numerator gcd with `s` is covered by the exact local cancellation. Real/quadratic/Siegel-type low conductors require no special analytic theorem because the bound is absolute and uses only `|tau_d|=sqrt(d)`.
10. The spectrum partitions disjointly into principal `d=1`, low `2<=d<K`, and high `d>=K`. The high range remains covered at critical scale by the pre-G531 primitive-large-sieve side, leaving the signed/subcritical high-conductor theorem open.

Blind provisional verdict: **PASS on the low-conductor projection mechanism; no M1 deletion.**

## PowerShell-only finite checks

`CHECKER.ps1` was written under the owned directory. The initial large grid timed out twice; the reduced exact grid then completed successfully:

- 228 induced Gauss/Ramanujan identity cases;
- maximum complex numerical error `5.57402725057882E-14`;
- tested numerator/lift gcd local cancellation `|c_s(A)|/phi(s)=1/phi(s/g)`;
- hostile-top exponent ledger `-7/24`.

No Python checker was used.

## Blind freeze

`PROVISIONAL.md` was set read-only before any G531 access.

Frozen provisional SHA-256:

`6ABB62DECAF127DD750658C357726A8E78773C285CA1D9C12950DF69E4ACB088`

The file was not modified after this fence.

## Post-freeze comparison

Only after the provisional freeze, read:

- G531 RESULT, SHA-256 `9BD24833172934F394E5147C90F504B86B517BAEC71332EA3088E487EEE21497`;
- G531 TRACE, SHA-256 `8FD96BE4AA72AA7D447EA5BD7F3092033C399230CF9C832AE5BAEBAD07039161`;
- Route230, SHA-256 `F5DBFA5F02647AED42627FE97DA7403EC83A93FB8447D272513C65C9EAB3175E`;
- Route233, SHA-256 `95556F740DD0D980C9F4B5D07333C2DC6301F2A33AB35DE6F26E8B1B4A38EB3A`;
- Route234, SHA-256 `64AE8BD059F1DB1C45C4201F7BF74B02D9D90DD29C1A4D66E75BA32DCE522CA7`.

The blind derivation independently matched G531 on the decisive `sqrt(d)` Gauss normalization, `XY/sqrt(d)` one-character bound, `XY D^(3/2)` dyadic block, whole-low-spectrum margin `N^(-7/24+o(1))`, exceptional-character harmlessness, and high-conductor large-sieve splice.

A theorem-scope gap was found in G531's written proof: its main displayed projection uses the unit/primitive-numerator specialization `c_s(Nh)=mu(s)` and explicitly leaves nonunit numerator sectors as separate components. The literal phrase “whole full covariance” therefore needs repair.

G544 supplies the repair with the general identity

\[
G_{ds}(\chi;A)=c_s(A)\psi(s)\overline{\psi(A)}\tau_d(\psi),
\qquad A=Nh,
\]

and, for `g=(A,s)`, squarefree `s`,

\[
c_s(A)=mu(s/g)phi(g).
\]

The factor `phi(g)` cancels exactly against the corresponding factor in `phi(s)`; after summing `g|Nh`, the lift weight remains `d^(-1/2)N^o`. If `(A,d)>1`, the primitive Gauss term vanishes. Hence the G531 conclusion survives on the genuinely full numerator-gcd covariance.

Final classification chosen for G544: **REPAIR — core claim validated and strengthened; no M1 deletion.**

## Finalization plan

Freeze `RESULT.md` read-only, hash with PowerShell `Get-FileHash`, rerun the PowerShell-only checker, and validate the owned directory by direct file listing. No git or Python will be invoked. The task explicitly permits deferred registry completion while Python/LWS CLI repair is ongoing; this will be recorded rather than bypassing the prohibition.

## Final validation

PowerShell-only final checker passed:

- 228 induced Gauss/Ramanujan identity cases;
- maximum numerical error `5.57402725057882E-14`;
- local numerator-gcd/lift-factor cancellation checks passed;
- hostile-top exponent `-7/24` passed.

`RESULT.md` was then set read-only. Final frozen SHA-256:

`E527B7373563C6F83E5AB7BD77EF3A644923F9C9701709610CD35F6AE0AFD28A`

Blind `PROVISIONAL.md` remained read-only with unchanged SHA-256:

`6ABB62DECAF127DD750658C357726A8E78773C285CA1D9C12950DF69E4ACB088`

Owned directory validation by direct listing shows exactly four task-owned files:

- `CHECKER.ps1`;
- `PROVISIONAL.md`;
- `RESULT.md`;
- `TRACE.md`.

No git operation was used for scope validation because the task explicitly prohibited git while repair is ongoing. No Python or Python LWS CLI was used after the task packet prohibition became known. No Lean/lake and no push were performed.

## Registry completion status

Deferred exactly as permitted by `tasks/G544.md`. The only pre-task bind attempt guessed `goldbach-g544-260831`, returned `unknown child dispatch`, and created no binding. Because the task explicitly says not to invoke Python LWS CLI and permits deferred registry completion, G544 does not bypass that prohibition merely to mark the child complete. The Local Shell logical Goal session itself is completed normally; child-registry completion remains deferred for the parent/infrastructure repair pass.
