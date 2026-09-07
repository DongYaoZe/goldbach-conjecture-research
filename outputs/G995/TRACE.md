# G995 TRACE — character/moment route to the M2 sampling matrix

Date: 2026-09-01  
Durable child: `goldbach-g995-260901`  
Logical session: `s_7327c419e465a6805b929f15`

## T0 — task / protocol / session

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G995.md`, SHA-256 `5f8c8a4f4150af1132080b70b00cf95c285fc5d5f0f562452da7a24bdf2f9b13`.

Started fresh Local Shell logical session `s_7327c419e465a6805b929f15`, Goal plan `967dd5b60d8d44b1bacd3f706f20ea5e`, and bound durable child `goldbach-g995-260901`.

Constraints enforced:

- one fixed adversarial sufficiently large even `N`;
- no target averaging;
- physical one-count and sign chronology retained;
- no reuse of Mobius/kappa/root-number signs after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G995`.

G995 is not a STRICT BLIND task.

## T1 — frozen dependency gate

Checked positive project dependencies read-only/hash-valid:

- G828 `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- G867 `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G869 `408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`;
- G871 `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`;
- G878 `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`;
- G933 `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- G935 `36dc6b386a97d7f48af3612be56a996730c7e6a9f02ea40f7d989709311c14a2`;
- G936 `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`.

G934 had a matching sidecar but its RESULT remained writable, so it was comparison-only and not used as positive proof evidence.

## T2 — exact G933 starting packet

Used G933's hard-level definitions

`A_d(x)=sum_{h,p1} a_h b1(p1) e_d(C_d h inv(p1) x)`,

`E_d=sum_{h,p1}|a_h b1(p1)|^2`,

`M_d=sum_{p2}|A_d(inv(p2))|^2`.

G933 exact split:

`M_d=n2 E_d + D_d`.

Its full-second-log target is

`M_d << d E_d / log^2 P`.

The density main `n2 E_d` is already power-smaller; the obstruction is the centered discrepancy.

## T3 — unit-group recentering

Set `G_d=(Z/dZ)^x`, `q=phi(d)`,

`U_d=sum_{x in G_d}|A_d(x)|^2`,

`nu_d(x)=1_{inverse p2 samples}(x)-n2/q`.

Derived exactly

`M_d=(n2/q)U_d + D_d^x`,

`D_d-D_d^x=n2(U_d/q-E_d)`.

Using complete additive Parseval `sum_{x mod d}|A_d(x)|^2=dE_d`, obtained

`|D_d-D_d^x| <= n2(1+d/q)E_d`.

At `n2~P/log P`, this is power-small compared with `dE_d/log^2 P` because the ratio is `P log P/d * d^o(1)=d^(beta-1+o(1))`.

This permits exact multiplicative Fourier analysis without claiming the nonunit part separately negligible.

## T4 — shifted-character matrix

Defined

`B_d(chi)=sum_{x in G_d} A_d(x) conj(chi(x))`,

so

`A_d(x)=q^-1 sum_chi B_d(chi) chi(x)`.

For

`nuhat_d(rho)=sum_x nu_d(x) conj(rho(x))`,

principal `rho=1` vanishes and for `rho!=1`

`nuhat_d(rho)=sum_{p2} rho(p2)=P2(rho)`.

Defining

`K_d(rho)=sum_chi B_d(chi) conj(B_d(rho chi))`,

finite-group orthogonality gives exactly

`D_d^x=q^-2 sum_{rho!=1} P2(rho) K_d(rho)`.

This is the central G995 translation. The physical second prime remains one-count and linear.

## T5 — exact Hilbert-Schmidt identities

Directly derived

`K_d(rho)=q sum_{x in G_d}|A_d(x)|^2 rho(x)`.

If

`W_d^x=sum_x (|A_d(x)|^2-U_d/q)^2`,

then character Parseval gives

`sum_{rho!=1}|K_d(rho)|^2=q^3 W_d^x`.

Distinct inverse-prime samples give

`sum_{rho!=1}|P2(rho)|^2=q n2-n2^2`.

Hence

`|D_d^x|^2 <= (n2-n2^2/q) W_d^x`.

Therefore

`W_d^x << d^2 E_d^2 / [(n2-n2^2/q) log^4 P]`

is sufficient for the full second G933 logarithm. This is the exact multiplicative Hilbert-Schmidt counterpart of G933's centered additive fourth-moment theorem.

## T6 — unit-layer Gauss factorization

The sampling matrix identity itself needs only `A_d|G_d`. To expose standard moment candidates, restricted to the inherited unit h-layer after exact gcd descent.

With

`Gamma_d(chi)=sum_{y in G_d} e_d(y) conj(chi(y))`,

`H(chi)=sum_h a_h chi(h)`,

`P1^-(chi)=sum_p1 b1(p1) conj(chi(p1))`,

multiplicative Fourier inversion gives

`B_d(chi)=Gamma_d(chi) chi(C_d) H(chi) P1^-(chi)`.

Nonunit h descendants are not silently folded into this formula; they retain their exact reduced-modulus descent.

The corresponding linear reciprocal packet is

`S_d=q^-1 sum_chi Gamma_d(chi)chi(C_d)H(chi)P1^-(chi)P2^-(chi)`.

Also exactly

`sum_chi |Gamma_d(chi)|^2=q^2`.

## T7 — sixth-moment scale audit

Defined

`M6=q^-1 sum_chi |H(chi)|^2 |P1(chi)|^2 |P2(chi)|^2`.

Cauchy gives

`|S_d|^2 <= q M6`.

At diagonal strength

`M6 << A2 B1 B2 L^O`,

with `A2~H`, `B_i~P/log P`, this gives

`|S_d| << P^2/log P`,

using `dH=P^2`.

Thus ordinary diagonal-strength mixed sixth moments reproduce only the already-known one-density-log shell estimate. A second log would require an additional `log^-2 P` below diagonal in M6, a new covariance theorem rather than a diagonal moment theorem.

## T8 — fourth-moment no-go

On the prime-modulus unit top slice, nonprincipal Gauss factors have magnitude `sqrt(d)`. Holder `(2,4,4)` yields

`|S_d| << sqrt(d) A2^(1/2) M4_1^(1/4) M4_2^(1/4)`.

Diagonal `M4_i~B_i^2` again gives `P^2/log P`.

To obtain `P^2/log^2P`, the symmetric case would require

`M4 << B^2/log^2P`.

Frozen G878 proves instead the exact lower floor

`M4 >= (1-o(1)) B^2`

for nondegenerate symmetric physical prime cells. Therefore the separated positive fourth-moment route is uniformly impossible for the second G933 log.

The same ledger holds for the joint semiprime cross-fourth `V_d`: diagonal strength gives one log, while the second-log requirement would force `V_d << B1B2/log^2P`; frozen G871's symmetric lower floor rules this out uniformly.

## T9 — interpretation of higher positive moments

At diagonal strength, a prime `L^{2k}` norm contributes after taking the `2k`-th root only the square root of the prime counting density. Two physical prime packets therefore supply one total `1/log P`, irrespective of whether the positive marginal moment is fourth, sixth, or higher.

Extra conjugate copies created by Holder/TT* do not constitute new physical prime one-count factors. The missing second log must come from centered shifted covariance, not from counting diagonal prime density again.

## T10 — minimal successor

The literal character successor is

`|sum_{rho!=1} P2(rho) K_d(rho)| << q^2 d E_d log^(-2 delta)P`

for some fixed `delta>0`, with all physical masks and top-collar states retained. Full second density is `delta=1`.

A stronger sufficient positive form is the Hilbert-Schmidt bound in T5. Crucially, it excludes the principal shift `rho=1` before positivity and therefore is not blocked by the ordinary diagonal lower floors.

Substituting the unit-layer Gauss factorization shows that `K_d(rho)` is a shifted correlation between `H(chi)P1(chi)` and `H(rho chi)P1(rho chi)` with exact Gauss weights. Squaring it is eighth-order. Calling the target merely a same-character fourth or sixth moment obscures the essential shift-centering.

No frozen theorem proves this successor.

## T11 — literature discipline

No external theorem is used positively for the new G995 proof. All promoted statements are finite-group Fourier identities, frozen project inputs, or exact norm/exponent ledgers.

Frozen G936 is only cited for project-level context that its own primary-source raid found no black-box theorem for the preceding fixed-level fourth-moment/cross-level alternatives. G995 does not claim an independent exhaustive current-literature search; G996 is the dedicated source-raid sibling.

## T12 — finite diagnostics

Created `outputs/G995/CHECKER.py` and ran it successfully, writing `CHECKER.txt`.

Recorded output begins

`G995_CHARACTER_MATRIX_DIAGNOSTICS_PASS`

and verifies:

- additive Parseval;
- unit-group character reconstruction;
- additive/unit centering relation;
- shifted-character matrix identity;
- Hilbert-Schmidt autocorrelation identity;
- prime sample spectrum energy;
- endpoint fourth/sixth moment log ledger.

Finite checks are diagnostic only.

## T13 — pre-freeze classification

Promote:

- exact power-harmless unit recentering;
- exact shifted-character matrix identity;
- exact Hilbert-Schmidt sufficient theorem;
- exact unit-layer Gauss factorization;
- diagonal-strength sixth moment gives only one prime-density log;
- separate fourth and joint cross-fourth second-log routes are blocked by frozen diagonal floors;
- minimal survivor is a nonprincipal shifted-character covariance/restriction theorem.

Do not promote:

- the successor covariance theorem itself;
- a subdiagonal mixed sixth theorem;
- an exhaustive literature nonexistence statement;
- M2 deletion;
- binary Goldbach.

Final mathematical status before freeze: exact character-matrix reduction and sharp no-go for ordinary diagonal positive fourth/sixth moment closure. M2 and binary Goldbach remain OPEN.

## T14 — freeze, validation, durable completion

Final validation before freeze:

- `outputs/G995/CHECKER.py` reran with terminal line `G995_CHARACTER_MATRIX_DIAGNOSTICS_PASS`;
- control-character scan of RESULT/TRACE returned zero malformed control bytes;
- `git diff --check -- outputs/G995` returned clean;
- scope status showed only `outputs/G995/` as the child-owned untracked path;
- Local Shell secret scan on `outputs/G995/**` returned zero findings.

Final RESULT SHA-256:

`9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b`.

`RESULT.sha256` was written from the frozen bytes, `RESULT.md` was set read-only, and no RESULT edit occurred afterward.

LWS completion command used completion reference

`sha256:9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b`.

LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1, with the same completion reference.

No Lean/lake command was run. No push was performed. G995 is mathematically frozen and durably complete; M2 and binary Goldbach remain OPEN.
