# G989 TRACE — centered restricted-Parseval matrix covariance

Date: 2026-09-01
Durable child: `goldbach-g989-260901`
Logical session: `s_a4512a9197596d51a07ed7c4`

## T0 — assignment, session, and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G989.md`.

Task: start from frozen G933's exact restricted-Parseval decomposition `M_d=n_2E_d+D_d` and seek a joint bound for the centered discrepancy across the whole physical difference spectrum, without restoring reciprocal-prime Fourier coefficients one frequency at a time.

Constraints enforced throughout:

- one fixed adversarial sufficiently large even Goldbach target `N`;
- no target averaging promoted to a pointwise theorem;
- physical one-count / Möbius / kappa / root-number chronology inherited exactly from the frozen packet;
- no sign reused after the G867/G933 positive sampled moment;
- no Lean/lake;
- no push/reset/clean;
- writes confined to `outputs/G989`.

Started a new durable logical session and bound it with

`python -m lws child-bind-session goldbach-g989-260901 --session-id s_a4512a9197596d51a07ed7c4`.

## T1 — dependency gate

The principal positive project inputs were independently re-hashed before finalization and are frozen/read-only:

- G867: `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G868: `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- G869: `408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`;
- G933: `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- G935: `36dc6b386a97d7f48af3612be56a996730c7e6a9f02ea40f7d989709311c14a2`;
- G936: `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`.

G867/G868/G869 provide the legal hard-shell packet, one-sided Cauchy/Parseval chronology, prime-density ledger, and top-collar target. G933 supplies the exact all-residue split and off-diagonal difference-spectrum matrix. G935/G936 are used only as frozen structural/literature cross-checks: neither supplies the new covariance theorem positively.

No external literature theorem is invoked positively in the new G989 proof. Therefore no new primary-source theorem or correction/withdrawal status enters a promoted inference.

## T2 — exact starting packet

For one hard large-divisor shell, retain G933 notation

`A_d(x)=sum_{u in U_d} c_u e_d(ux)`

with injective occupied frequencies

`U_d={C_d h inv(p_1) mod d}`,

energy

`E_d=sum_u |c_u|^2`,

and physical inverse-prime sample set

`S_2={inv(p_2) mod d}`, `n_2=|S_2|`.

The sampled moment is

`M_d=sum_{x in S_2}|A_d(x)|^2`.

G933 centers the sample indicator against all `d` additive residues and obtains exactly

`M_d=n_2E_d+D_d`.

The new observation is that every physical inverse-prime sample is nonzero. Thus the natural frame for the restriction problem is the complete set of `d-1` nonzero additive residues, not all `d` residues.

## T3 — nonzero-frame exact recentering

Set

`S_d=A_d(0)=sum_u c_u`.

Define

`nu_d(x)=1_{S_2}(x)-n_2/(d-1)` for `x != 0`, and `nu_d(0)=0`.

Complete Parseval gives

`sum_x |A_d(x)|^2=dE_d`,

hence

`sum_{x != 0}|A_d(x)|^2=dE_d-|S_d|^2`.

Therefore exactly

`M_d = n_2/(d-1) (dE_d-|S_d|^2) + K_d`,

where

`K_d=sum_{x != 0} nu_d(x)|A_d(x)|^2`.

This is an exact algebraic identity, not an equidistribution assumption.

On coefficient space this is the Gram decomposition

`G_d = n_2(dI-J)/(d-1) + K_d`,

where `J` is the all-ones rank-one matrix. A direct operator estimate

`||K_d||_{2->2} << d/log^2 P`

would therefore give the full second prime-density logarithm without frequency-by-frequency absolute restoration. This operator estimate is OPEN.

## T4 — exact recentering of the physical difference spectrum

Define

`C_d(k)=sum_{u-v=k mod d} c_u conj(c_v)`.

The diagonal coefficient is `C_d(0)=E_d`, while

`sum_k C_d(k)=|S_d|^2`.

Hence over nonzero differences the exact mean is

`q_d=(|S_d|^2-E_d)/(d-1)`.

Orthogonal projection onto constants on the `d-1` nonzero difference classes gives the exact Pythagorean identity

`sum_{k != 0}|C_d(k)|^2`

` = (|S_d|^2-E_d)^2/(d-1) + sum_{k != 0}|C_d(k)-q_d|^2`.

This exposes a deterministic rank-one floor inside G933's raw difference-energy sufficient criterion.

For the inverse-prime Fourier coefficient

`muhat_d(k)=sum_{p_2} e_d(k inv(p_2))`,

one has for every nonzero sample `x`

`sum_{k != 0} e_d(kx)=-1`,

so

`sum_{k != 0} q_d muhat_d(k)=-n_2 q_d`.

Consequently

`K_d = sum_{k != 0}(C_d(k)-q_d)muhat_d(k) = D_d+n_2q_d`.

Thus the large deterministic mean in the raw difference spectrum affects G933's discrepancy only through one scalar rank correction; it should not be paid through Cauchy against the full reciprocal-prime Fourier norm.

## T5 — punctured centered fourth-moment identity

Let

`barE_d=(dE_d-|S_d|^2)/(d-1)`.

For `x != 0`, subtracting `barE_d` from `|A_d(x)|^2` removes exactly the mean over the nonzero additive frame. Finite Fourier Parseval then gives

`d sum_{k != 0}|C_d(k)-q_d|^2`

` = sum_{x != 0} (|A_d(x)|^2-barE_d)^2`.

This is the correct punctured centered fourth moment. It differs materially from the uncentered/full-residue fourth moment because the deterministic `x=0` spike has been removed before positivity.

## T6 — corrected sufficient theorem

Parseval for the physical inverse-prime sample indicator gives

`sum_{k != 0}|muhat_d(k)|^2 = d n_2-n_2^2 <= d n_2`.

Cauchy applied only after the exact recentering therefore shows that

`sum_{k != 0}|C_d(k)-q_d|^2 << d E_d^2/(n_2 log^4 P)`

is sufficient for

`|K_d| << dE_d/log^2 P`.

The density term in the nonzero-frame decomposition is already power-smaller than this target because

`n_2 E_d / (dE_d/log^2 P) ~ P log P/d = d^{beta-1+o(1)}`.

The scalar rank correction is also power-small. With `m_d=|U_d| << HP/log P` and `|S_d|^2<=m_dE_d`, its ratio to the full-second-log target is

`<< d^{4 beta-3+o(1)}`,

which equals `d^{-5/7+o(1)}` at `beta=4/7` and `d^{-2/3+o(1)}` at `beta=7/12`.

Thus the re-centering is source-legal and loses no relevant density.

## T7 — obstruction to the old G933 raw energy condition

In the coherent flat model `c_u=1` on `m_d` occupied frequencies,

`E_d=m_d`, `|S_d|^2=m_d^2`.

The deterministic nonzero-difference floor alone is then about

`m_d^4/d`.

Against G933's earlier raw sufficient target

`dE_d^2/(n_2 log^4 P)`,

using `m_d~HP/log P` and `n_2~P/log P`, the ratio is

`~ (log P) d^{7 beta-4+o(1)}`.

At `beta=4/7` this already grows logarithmically, and for every interior `beta>4/7` it grows by a fixed power, reaching exponent `1/12` at `beta=7/12`.

Therefore the old raw energy criterion is not a viable coefficient-uniform theorem. This does not refute G933's exact discrepancy reduction; it sharpens its sufficient matrix target by removing a deterministic component that the true covariance almost annihilates.

## T8 — weaker successor scale

For a flat packet, a weighted balanced-energy theorem of the form

`sum_{k != 0}|C_d(k)-q_d|^2 << E_d^2 m_d^(1/2) d^{o(1)}`

would imply the corrected sufficient theorem throughout M2. The exponent ratio is

`d^{(5 beta-3)/2+o(1)}`,

which is power-small because `beta<7/12<3/5`.

The spare powers are exactly

- `1/14` at `beta=4/7`;
- `1/24` at `beta=7/12`.

For unit flat weights this is the familiar `m_d^{5/2+o(1)}` balanced-energy scale. G989 does not prove it for the actual ratio set `{h inv(p) mod d}` uniformly for each adversarial rough squarefree hard modulus.

This gives the minimal successor family:

1. direct nonzero-frame operator covariance;
2. balanced difference-energy bound;
3. punctured centered fourth moment;
4. a stronger incidence estimate at roughly the weighted `E_d^2 m_d^{1/2}` scale.

All keep the averaging joint until after the physical difference spectrum has been centered.

## T9 — finite diagnostics

Created `outputs/G989/CHECKER.py` and recorded `CHECKER.txt`.

The checker verifies:

- endpoint exponents for the old deterministic floor, rank correction, and `m^{5/2}` successor margin;
- exact nonzero-frame decomposition on finite prime-modulus toy cells;
- exact relation `K=D+n_2q`;
- exact Pythagorean split of raw versus balanced difference energy;
- exact punctured centered fourth-moment identity.

Fresh final rerun ended with

`G989_CENTERED_MATRIX_CHECKER_PASS`.

Finite diagnostics are not promoted as proof of any infinite theorem. The promoted statements are exact finite-Fourier identities and symbolic exponent inequalities.

## T10 — final mathematical classification before freeze

Promote as proved lemmas/consequences:

- exact nonzero-frame restricted-Parseval split;
- exact sampled Gram decomposition into `dI-J` plus a centered covariance matrix;
- exact balanced difference-spectrum Pythagorean split;
- exact relation between the G933 discrepancy and the new centered covariance;
- exact punctured centered fourth-moment identity;
- G933's raw energy target contains a deterministic floor and is too strong as a coefficient-uniform theorem;
- the corrected balanced-energy condition is sufficient for a full second sampled logarithm;
- weighted `E_d^2 m_d^{1/2}` balanced energy would suffice with fixed-power room across M2.

Do not promote:

- the operator bound itself;
- the balanced-energy/incidence theorem for the actual physical ratio set;
- M2 deletion;
- binary Goldbach.

No positive external theorem was newly used. G935/G936 serve only as frozen evidence that the needed fixed-level joint covariance is not already supplied by the audited project/literature packet.

Final mathematical status before the mechanical freeze: G989 gives an exact sharper theorem interface and a stricter diagnosis of the G933 matrix target, but the required analytic covariance bound remains OPEN. M2 and binary Goldbach remain OPEN.

## T11 — freeze, validation, and durable completion

Final mechanical validation was performed after the mathematical text was complete:

- reran `outputs/G989/CHECKER.py`; terminal line `G989_CENTERED_MATRIX_CHECKER_PASS`;
- `git diff --check -- outputs/G989` returned clean;
- child-owned file enumeration before sidecar creation contained only `CHECKER.py`, `CHECKER.txt`, `RESULT.md`, and `TRACE.md` under `outputs/G989`;
- Local Shell secret scan on `outputs/G989/**` returned zero findings;
- no Lean/lake command and no push/reset/clean operation was used.

Final RESULT SHA-256:

`70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9`.

Wrote `RESULT.sha256`, independently re-read and matched the digest, and set `RESULT.md` read-only. No edit to `RESULT.md` occurred after hashing.

Then ran LWS durable completion:

`python -m lws child-complete goldbach-g989-260901 --completion-ref sha256:70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9 --json`.

LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1, with the same completion reference.

G989 is therefore frozen/hash-valid and durably complete. The new exact recentering sharpens the successor theorem, but the physical balanced covariance/operator bound, M2 deletion, and binary Goldbach remain OPEN.
