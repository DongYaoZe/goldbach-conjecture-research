# G673 TRACE — signed linear U1 proportional-dispersion search below J=8

Date: 2026-08-31

Durable child: `goldbach-g673-260831`

Logical session: `s_a2fd389d665cda2aac1d9c7f`

## 0. Protocol and write scope

Read first:

- `tasks/G673.md`;
- `00_RESEARCH_PROTOCOL.md`.

Task constraints observed:

- fixed adversarial even `N` throughout;
- no target averaging;
- retain the physical one-count, Möbius/kappa and Gauss/root-number information until a declared positive operation;
- no Lean/lake;
- no push;
- writes only under `outputs/G673`.

The exact durable id was located in the LWS registry as `goldbach-g673-260831` and bound to the new logical session before substantive work.

## 1. Required hostile-certified inputs

Read directly:

1. Route301 — `PARENT_ROUTE_301_hostile_certified_U1_equality_Beq6_ledger.md`.
   - conservative complete-central linear restoration `B_lin,eq <= 3`;
   - conservative energy restoration `B_eq=6`;
   - formal full-proportional-centering threshold `J>3+E_prop/2`;
   - literal-only threshold `J>6+E_diag`.
2. Route314 — `PARENT_ROUTE_314_hostile_certified_U1_proportional_Gram_PSD_nogo.md`.
   - exact slope `rho=h/(rp)`;
   - exact fibre amplitude `A_n(rho)` retaining all physical weights;
   - exact proportional Gram `G_n=sum_rho |A_n(rho)|^2`;
   - nontrivial positive exact projector no-go.
3. Route315 — `PARENT_ROUTE_315_hostile_certified_U1_prescribed_J8_positivity_deletion.md`.
   - all-positive prescribed-window bound
     `|U_J^eq| << N L^((5-J)/2+o(1))`;
   - `J=7` is exactly the `N/L` boundary;
   - `J=8` is strictly sufficient.

Supporting hostile-certified/project inputs read:

- Route253 equality incidence;
- Route291 density/ratio hierarchy;
- G562 direct pre-triangle/root-number packet;
- G605 normalization ledger;
- G646 affine arithmetic-main obstruction;
- G658 end-to-end J=8 component theorem.

## 2. Blind rederivation before opening Route320

Before opening candidate Route320 I rederived the relevant indefinite/linear obstruction from the exact slope packet.

For fixed hard prime `n`, set

`m=n-1`.

Route314 gives

`T_n(chi)=sum_rho A_n(rho) chi(rho)`.

The exact principal-centered character energy is

`E_n^circ = (1/m) sum_{chi != chi0} |T_n(chi)|^2`.

Writing `pi_n(rho)` for the residue of the rational slope in `F_n^*` and

`B_n(x)=sum_{pi_n(rho)=x} A_n(rho)`, `S_n=sum_x B_n(x)`,

character orthogonality gives the exact observable quotient

`E_n^circ = sum_x |B_n(x)|^2 - |S_n|^2/m`.

The proportional Gram is finer:

`G_n=sum_rho |A_n(rho)|^2`.

Thus proportional equality is an exact-rational two-copy object, whereas the one-copy character/root-number packet sees only the coarser mod-`n` residue aggregate `B_n`.

I then defined the quadratic indefinite remainder

`D_n=E_n^circ-(1-1/m)G_n`

without consulting Route320 and checked the following:

- one exact slope can have `D_n=0` although its physical centered reciprocal term is nonzero;
- exact slopes in the same residue produce invisible directions for the linear packet and can make `D_n` negative;
- even after quotienting those invisible directions, the apparent quadratic `1/m` saving is exactly paid back by the dual root-number kernel norm.

Only after these calculations was Route320 opened. Its one-child candidate conclusion is consistent with the independent derivation: indefinite subtraction is algebraically real but cannot be converted into a useful coefficient-uniform positive control without restoring the Gram.

## 3. Exact Gauss/root-number linear transform

This is proved directly, so no external theorem is imported positively.

Assume first `(N,n)=1`. If `n|N`, the reciprocal phase is constant on `F_n^*`, hence its entire nonprincipal multiplicative Fourier packet is zero and belongs to the already separated principal mode.

For a character modulo prime `n`, define

`tau(bar chi)=sum_{u in F_n^*} bar chi(u) e_n(u)`.

Character orthogonality gives for every `y in F_n^*`

`(1/m) sum_chi tau(bar chi) chi(y)=e_n(y)`.

The principal Gauss sum equals `-1`, so

`boxed: (1/m) sum_{chi != chi0} tau(bar chi) chi(y)=e_n(y)+1/m`.

With normalized primitive root number `epsilon(bar chi)=tau(bar chi)/sqrt(n)`, this is

`e_n(y)+1/m = (sqrt(n)/m) sum_{chi != chi0} epsilon(bar chi) chi(y)`.

Therefore the physical nonprincipal hard-prime packet at fixed `n` is exactly

`L_n(A)=sum_rho A_n(rho) K_n(pi_n(rho))`,

where

`K_n(x)=e_n(-N x)+1/m`.

Equivalently,

`L_n(A)=(1/m) sum_{chi != chi0} tau(bar chi) chi(-N) T_n(chi)`.

This is an exact dual transform, not an estimate.

The kernel satisfies

`sum_{x in F_n^*} K_n(x)=0`

and

`sum_x |K_n(x)|^2 = m-1/m`.

Thus normalized root numbers are a unitary/flat change of coordinates; summing them exactly reconstructs the physical centered reciprocal phase.

## 4. Exact optimal one-copy centering

Define

`B_n^circ(x)=B_n(x)-S_n/m`.

Because `sum_x e_n(-Nx)=-1`, one has the exact linear identity

`boxed: L_n(A)=sum_x B_n^circ(x) e_n(-Nx)`.

Also

`boxed: E_n^circ=sum_x |B_n^circ(x)|^2`.

So principal/uniform centering is already the optimal obvious one-copy linear centering. It removes the constant residue mode exactly.

There is no analogous one-copy “proportional main” to subtract. The proportional object `G_n=sum |A_n(rho)|^2` is created only after two copies are paired. In the original linear packet an exact slope fibre contributes simply

`A_n(rho) K_n(pi_n(rho))`.

Any fibre-local operation that changes the fibre sum `A_n(rho)` changes the physical linear packet by the same amount. Any operation whose changes sum to zero inside the fibre leaves both the physical fibre sum and the proportional Gram unchanged. Therefore exact proportional deletion is not a free one-copy centering operation.

## 5. Prescribed-J singleton literal fibres

Route253 zero-shift coordinates are

`h=sigma a d`, `r=a s`, with common `p`, `d`, `s` and `(a,s)=1` on squarefree support.

Fix a physical residual `s` which already consists of exactly `J` primes in the prescribed positive-power windows under deterministic one-count. The `a=1` tuple lies in the exact slope fibre

`rho=sigma d/(s p)`.

Any second tuple in that same exact fibre has `r=a s` with `a>1`. Squarefreeness forces `(a,s)=1`, so `as` contains more than `J` prime factors and leaves the exact prescribed-`J` component. Hence the literal `a=1` atom is a genuine singleton exact-slope fibre inside the prescribed-`J` support.

For such a one-slope packet,

`E_n^circ=(1-1/m)|A|^2`, `G_n=|A|^2`, hence

`boxed: D_n=0`.

But

`L_n=A K_n(x)`

and

`|K_n(x)| >= 1-1/m >0`.

Therefore no coefficient-uniform/fibre-local inequality of the form

`|L_n|^2 <= polylog(N) * |D_n|`

can hold. This does not prove a lower bound for the full physical prescribed-window sum; it proves that a signed linear theorem cannot be obtained by treating the proportional-subtracted quadratic form as a local norm.

## 6. Best-case observable quotient still gives no gain

The negative directions of `D_n` coming from two different exact slopes with the same residue are invisible to `L_n`, so simply saying “D is indefinite” is not the strongest linear analysis. Quotient them out and make the situation maximally favorable.

Assume a collision-free residue support and restrict to the mean-zero observable subspace `S_n=0`. Then

`E_n^circ=G_n=sum_x |B_n(x)|^2`

and

`boxed: D_n=(1/m) sum_x |B_n(x)|^2`.

Since `K_n` is mean zero, Cauchy on this exact quotient is sharp. Taking `B_n=conj(K_n)` gives

`sup_{S_n=0} |L_n|^2/D_n = m ||K_n||_2^2 = m^2-1`.

Thus the formal quadratic improvement `D=E/m` is accompanied by an exactly compensating extra factor `m` in the squared dual constant. Relative to the original centered energy:

`|L_n|^2 <= (m-1/m) E_n^circ`,

whereas after proportional subtraction on this best-case quotient:

`|L_n|^2 <= (m^2-1) D_n`.

Since `D_n=E_n^circ/m`, these are the same conductor-scale bound. No negative power of `log N` is created. The cancellation supplied by the root numbers is exactly the cancellation needed to reassemble a unit-size reciprocal phase, no more.

## 7. Positive regularization ledger after the linear audit

Only after exploiting the physical linear root-number packet did I examine the positive repair.

Route291 gives the prescribed-`J` raw scales:

- literal proportional Gram: `P L^{-J-1+o(1)}`;
- nonzero bounded shifts: `P L^{-2J-2+o(1)}`.

The first is larger than the second by `L^{J+1+o(1)}`.

A coefficient-uniform PSD repair of

`D_n=E_n^circ-(1-1/m)G_n`

must add at least `(1-1/m)G_n`; otherwise a same-residue fibre-internal direction remains negative. Therefore a positive repair relative to the nonzero-shift scale has energy cost at least

`E_prop >= J+1`.

Route301's hostile-certified full-proportional ledger requires

`J > 3 + E_prop/2`.

Substitution gives

`J > 3 + (J+1)/2`, i.e.

`boxed: J>7`.

So the first strict integer is again `J=8`. This independently reconstructs the Route320 regularization threshold after, rather than before, the signed linear audit.

## 8. Required genuinely signed linear gain below J=8

Route315 supplies the fully restored positivity baseline

`|U_J^eq| << N L^{(5-J)/2+o(1)}`.

Suppose a future theorem acts on the original physical linear packet before positivity and supplies an additional fully restored factor `L^{-sigma}` while retaining the fixed target, exact one-count and root-number/coefficient structure. Then

`|U_J^eq| << N L^{(5-J)/2-sigma+o(1)}`.

To obtain `o(N/L)` one must have

`boxed: sigma > (7-J)/2`.

Hence the strict requirements are:

- `J=7`: any fixed `sigma>0`;
- `J=6`: `sigma>1/2`;
- `J=5`: `sigma>1`;
- `J=4`: `sigma>3/2`;
- `J=3`: `sigma>2`;
- `J=2`: `sigma>5/2`;
- `J=1`: `sigma>3`.

G673 proves no positive `sigma`. Exact Gauss/root-number reciprocity and all algebraic proportional manipulations audited here have effective `sigma=0` on the physical linear packet.

## 9. What remains genuinely open

A route below `J=8` must exploit cancellation between distinct observable residue slopes and/or distinct hard prime moduli before a positive norm. It cannot be:

- fibre-local proportional centering;
- exact Gauss/root-number reassembly alone;
- a unitary change of character basis;
- `D_n` used as if it were a norm;
- `D_n` followed by coefficient-uniform PSD regularization.

For `J=7`, the missing theorem is especially sharp: any genuine fixed logarithmic saving in the **fully restored original linear packet** would suffice.

G646 also warns that on nonzero affine prime-pair cells the natural arithmetic main is a nontrivial singular series rather than the uniform principal mode. Thus a future cross-slope theorem must either cancel that arithmetic main with the actual physical signed coefficient or center by the correct singular-series main before estimating the fluctuation. G673 does not prove either step.

## 10. Literature probe

A fresh 2026 comparison search was made for Gauss/root-number weighted large-sieve or cross-modulus bilinear theorems. No literal theorem matching the present fixed-target three-variable reciprocal/root-number packet was identified.

In particular, the current Blomer–Pascadi 2026 theorem on bilinear forms with complete Kloosterman sums (arXiv:2607.24311) concerns a different complete-Kloosterman bilinear form and its proof uses positive Cauchy/high moments; no direct map to the required pre-positive signed linear U1 packet was established. It is not used positively here.

No external theorem is imported positively in the new G673 lemmas; the Gauss identity is proved directly above.

## 11. Diagnostic finite check

`outputs/G673/check_g673.py` checks, for small prime moduli:

- `sum K_n=0`;
- `||K_n||_2^2=m-1/m`;
- exact best-case dual ratio `m^2-1`;
- nonvanishing singleton kernel;
- negative same-residue invisible directions of the raw `D_n`;
- the strict signed-gain table;
- the regularized `J>=8` threshold.

Current output ends with

`G673 diagnostic checks: PASS`.

The finite check is diagnostic only; the displayed identities are proved algebraically.

## 12. Source hashes

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- G673 task: `7020733550455FAD34989E227A63C4F1953847360ACDF4E577ADF23023A79EA6`
- Route301: `A4AB7BBFC7D9932FCCB6975177AC4D176247EC023B1A7C6227792CC0123EBF38`
- Route314: `CB41895DD3BE4549C0EE1ACC1EBDF2FF5C67E368BB0FA39675F8B4D8B4478729`
- Route315: `73D4847AE3A323CFBE8817DF592141ECB0AAA50471918BB4343CD3ADF4BA9141`
- Route253: `43E2A30FB44228AFF8979AFF6E4CC87E8F4A06928D5AA394546B524BB478C089`
- Route291: `D6EBA859159655B9AEF5DF38C9C175A18A751F3367AA1FC9422DC906F17A18E2`
- Route320 candidate, read only after independent derivation: `AC310628325C6DAC1DC2B49A9B77C5F9FC4C6770F60F3569B63C5EC951E237ED`
- G562 RESULT: `EB0855136AD881C54C71AA38F0AE4196523D912F14328A26C37E96C38496DFEE`
- G605 RESULT: `840F54149A65FBDF4064B6088CFE3ED57F58AEE4168FA3312C88BEC74440B1A7`
- G646 RESULT: `993A90F3961877EC06DF354CF6101CD951FFA5D8E6D4B3D13CFF2F48CE1ECFC0`
- G658 RESULT: `7D04D9E1B0CB1CCC6042CDB63691427E1B94F5F3939D9E4DF8212000AE683744`

## 13. Research conclusion

The requested below-`J=8` theorem was **not constructed**.

What is proved is a sharper linear theorem-interface/no-go:

1. normalized Gauss/root-number summation exactly reconstructs the principal-centered reciprocal kernel;
2. proportional equality has no independent one-copy linear main to remove;
3. a prescribed-`J` literal slope fibre can be singleton, with `D_n=0` but nonzero physical linear contribution;
4. even after quotienting all linear-invisible directions, the apparent `1/n` quadratic saving is paid back exactly by the root-number dual norm;
5. positive repair restores the `J=8` threshold;
6. any actual improvement below `J=8` must be a new cross-slope/cross-modulus signed arithmetic covariance theorem.

No prescribed-window `J<=7` component is newly proved `o(N/log N)` by G673.

Goldbach remains OPEN.

## 14. Pre-freeze validation

Before freezing `RESULT.md`:

- task-owned `check_g673.py`: PASS;
- owned files were exactly `RESULT.md`, `TRACE.md`, `check_g673.py`;
- scoped `git status -- outputs/G673` showed only the new task-owned directory;
- UTF-8 replacement-character count: 0;
- no trailing-whitespace/space-before-tab findings in no-index `git diff --check` probes;
- Local Shell `secret_scan` over `outputs/G673/*`: 0 findings.

The nonzero exit status of the combined no-index whitespace probe was only the normal `git diff --no-index` "files differ" status; no whitespace-error lines were emitted.
