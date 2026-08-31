# G698 TRACE — strict-blind hostile replay of H4 N-to-R synchronization

Date: 2026-08-31  
Durable child: `goldbach-g698-260831`  
Logical session: `s_6145f96ee76b81eff1584d48`

## 0. Protocol

Task packet `tasks/G698.md` required a strict-blind duplicate of the explicit H4 Goldbach-N / Guo-R scale synchronization and global Landau–Page conductor window.

Hard fence before `PROVISIONAL.md` freeze:

- do not read `outputs/G692`;
- do not read Route346;
- do not read Route352;
- do not read derivatives of those comparison sources.

Other hard constraints: fixed adversarial even N; no target averaging; preserve signs/one-count structure; no Lean/lake; no push; only writes under `outputs/G698`; primary-source audit for positive theorem uses; finite checks diagnostic only.

Exact durable id `goldbach-g698-260831` was bound to this logical session before substantive research.

## 1. Strict-blind inputs

Safe project ancestry read before provisional freeze:

- Route303 — exceptional bare third-direction no-cancellation;
- Route317 — exact auxiliary mask conductor ledger `cond(chi psi_d)=q0 d`;
- Route337 — exceptional conductor / finite-main frontier;
- Route345 — hostile-certified primitive two-Liouville shift `c2 s`;
- Route287 — hostile-certified target-gcd descent;
- G619 — strict macroscopic `Y=N^{delta+o(1)}`, large `de` deletion;
- G668 — primitive determinant / same-side gcd structure;
- G676 — physical `log Dmax <<_A (log log N)^4`, but prior missing N-R synchronization;
- G685 — strict-blind duplicate of primitive two-Liouville reduction.

Primary source read directly:

- Guo v3 `sections/09_exceptional_modulus.tex`;
- Guo v3 `sections/10_superpolylog_transfer.tex`;
- KMT primary source `multiplicative.tex` and surrounding source hits for Landau–Page/Siegel exceptional-character logic.

No forbidden comparison source was opened in this phase.

## 2. Independent Guo parameter reconstruction

Guo Section 10 gives, for any fixed `0<eta_G<1`,

`beta=5`, `rho=5 eta_G`, `gamma=(5/2)(1+eta_G)`, `a=(1-eta_G)/1000`,

and verifies

`gamma-200a-rho=(23/10)(1-eta_G)>0`.

Choose `eta_G=1/2`. Exact arithmetic:

- `beta=5`;
- `rho=5/2`;
- `gamma=15/4`;
- `a=1/2000`;
- `kappa=gamma-200a=73/20`;
- `kappa-rho=23/20`.

For fixed physical Goldbach N, set `x=N`, then Guo's source identity `log x=R^beta` forces

`R=(log N)^(1/5)`.

This is non-circular: N/source constants determine R before any exceptional q0 is selected.

## 3. Guo primary exceptional window

Guo Section 9 directly gives:

- global possible KMT primitive real exceptional conductor
  `q0 <= Q_R := exp(R^rho) R^2`;
- a surviving real main requires a real zero in a strip contained in
  `theta > 1 - C R^(-kappa)`;
- Guo's own LP inclusion uses
  `R^(-kappa) log Q_R ->0` because `rho<kappa`.

Its shift cap is

`H_R=exp(R^rho)=exp((log x)^eta_G)`.

The optimized source explicitly excludes eta_G=1.

## 4. Independent physical synchronization

G676 gives the exact physical bound

`log Dmax <<_A (log log N)^4`.

With `log N=R^5`,

`log log N = 5 log R + O(1)`

and therefore

`R^(-kappa) log Dmax << R^(-73/20)(log R)^4 ->0`.

Thus the old Route317/337 missing comparison is resolved once the Guo scale is explicitly normalized from N.

## 5. Independent enlarged cutoff

Blind derivation first chose the smooth deterministic envelope

`Q_plus = exp(R^(rho+a))`.

For every Route317 auxiliary real twist,

`cond(chi psi_d)=q0 d`, `d|D_+<=Dmax`.

Since

`log(q0 d) <= R^rho + 2 log R + O_A((log R)^4) < R^(rho+a)`

eventually, every auxiliary conductor is below Q_plus.

Exact exponent check:

- `rho+a=5001/2000`;
- `kappa-(rho+a)=2299/2000`.

Hence

`R^(-kappa) log Q_plus = R^(-2299/2000) ->0`.

If `c_LP` is the absolute Landau–Page constant, the exact theorem-facing inclusion is eventually

`C R^(-kappa) log Q_plus < c_LP`.

Thus all real zero candidates in Guo's bad strip and conductors below Q_plus lie in one Landau–Page uniqueness window.

Task-local `checker.py` verified the exact rational exponent identities. This was diagnostic only.

## 6. Independent literal Guo-shift audit

The strict macroscopic hard H4 packet has

`Y=N^(delta+o(1))`, fixed `delta>0`.

Target-gcd descent permits restriction to `de<Y^zeta` for arbitrary fixed `0<zeta<1` and gives

`k2 E1 + a n2 = c2`, `n2~Y/(de)`.

Positivity and `a>=1` imply

`c2 >= n2 >> Y^(1-zeta)`.

The primitive two-Liouville off-diagonal shift is `|c2 s|`, with nonzero integer `s`. Therefore

`|c2 s| >> N^(delta(1-zeta)+o(1))`.

Guo's shift cap at any fixed eta_G<1 is `exp((log N)^eta_G)=N^o(1)`. Thus the actual hard H4 primitive shift exceeds Guo's permissible shift range eventually.

Conclusion: synchronization is legal for exceptional-conductor bookkeeping, but the physical H4 correlation cannot be fed to Guo as a growing-shift theorem call.

## 7. Strict-blind freeze

Created `outputs/G698/PROVISIONAL.md`, then set it read-only before opening any forbidden comparison source.

Frozen SHA-256:

`A4B123936B6810D1A3E50221638B79ECEF2041E6EEFAA4B9076F79DD034A8787`.

The provisional is not modified after this point.

## 8. Unblinding and comparison

Only after the freeze, opened:

- `outputs/G692/RESULT.md`, SHA `6C1F1C7106436A39E5135BB1895F57CEEDF81BC9BD6110EFC64AB0E52AA2F128`;
- Route346, SHA `EDF2473301C35BFD326F5DCC0BC2E82BB02A17B65486007EA9A175B06367E85D`;
- Route352, SHA `909509A41346A1BC5331EAFC21483C479A6177207A40B59FA48DEB0186D2BFF0`.

Comparison results:

1. G692 independently found the same central synchronization `eta_G=1/2`, `x=N`, `R=(log N)^(1/5)` and the same exact Guo exponents.
2. G692's canonical physical cutoff is
   `T_N=(exp(R^rho)R^2) Q_partial`.
   This is adopted in final RESULT; the blind `Q_plus=exp(R^(rho+a))` is an eventual smooth umbrella containing T_N.
3. G692 independently proves literal H4 Guo-shift impossibility via a stronger original-heavy-target/base-range contradiction. This is consistent with the blind final-primitive-shift proof.
4. Route352 records Route349 as a candidate explicit synchronization requiring hostile source replay. G698 supplies that replay.
5. Route346 is unrelated U1 Stage-A work and has no bearing on G698.

### Important post-blind qualification

The blind provisional correctly states that, if the inherited Guo exceptional character exists, it occupies the unique enlarged LP direction and every distinct auxiliary real twist is nonexceptional.

However, if the old Guo conductor window contains no exceptional character, enlarging the conductor ceiling may expose at most one new auxiliary exceptional character. Landau–Page gives uniqueness, not emptiness. Final RESULT therefore defines one global enlarged-window label `chi_N^*`, if it exists.

This is the main repair relative to the frozen blind provisional.

## 9. Direct Landau–Page primary audit after unblinding

Directly inspected Ford–Maynard–Tao, *Chains of large gaps between primes*, Lemma 2.1 in

`outputs/G692/sources/landau_page/ford_maynard_tao_1511.04468.txt`.

The lemma states the required Landau–Page uniqueness: for primitive characters with modulus at most Q, zeros have the standard separation on the scale `1/log(Q(1+|t|))`, except possibly for one unique real quadratic character at t=0.

SHA-256:

`91CB1390B7C85026C973D27BF1CA890029E0C9D3B94EA05565F6295069398803`.

This directly validates the positive uniqueness application in final RESULT.

## 10. Final mathematical classification

Hostile PASS / repaired:

- explicit N-to-R scale normalization;
- physical Dmax synchronization;
- one canonical physical conductor cutoff `T_N`;
- smooth umbrella `Q_plus` with exact margin `2299/2000`;
- one Landau–Page uniqueness window for original + auxiliary real directions;
- literal Guo-shift attachment fails;
- Route349 receives hostile source PASS with empty-old-slot qualification.

Still open:

- coherent exceptional-main cancellation/size;
- finite short-v exceptional mains;
- localized third-pole extraction;
- ordinary primitive two-Liouville H4 packet;
- whole H4;
- Goldbach.

No target average or positive-norm sign reuse was introduced. No Lean/lake. No push.

## 11. Source hashes

Strict-blind source identities:

- protocol `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- G698 task `C6D3E77520AFA0E2B68166D06A209C720A68C73B5E2EE360ED41104DBA061D99`;
- Route303 `10796C83044E52DFA91F70E966692242E80F1BD3A3306E3F4C3C44257BED0EC5`;
- Route317 `402E7A1D85D78B09A54335A0984621649BF519318AC39885DE81608B7B419C81`;
- Route337 `343EDDB2BB3AE17D45630DE703C380BB3EE6CBB9D1BDE48DECB6CD435D414881`;
- Route345 `49C2F29C4A63A59A6E6C536C019226A400730E0078C98F7E3A7EAC686CDA04EF`;
- G619 `3D4AC2FFF7A1A21E1FDBAC6501EE77A0703079526CA140E4E468207510D5AC67`;
- G668 `B38C3D166C3A15A32529C789DDA56621F4BB6DBCD64EAD4BB66D91DB984E2318`;
- G676 `98775C672BF80C04A8BDE8805C387C5357D3788CDE61B69DA88B71CC5B7FBB3B`;
- G685 `B8E386CA3AD1C1644E97AA4CE9C7D4A1EF0B451792CBEE59B96F83B38B271963`;
- Guo Section 9 `698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`;
- Guo Section 10 `F3D38A68CD7C558AF5A8A55F5EE4FDC615243643B3D0274C0B9C81D9D9EB0D0D`;
- KMT multiplicative `E40AABFFE29A72DE54EE4C898B803C13FD4CDE0F2BEE7CC973D0022FE3BD19F0`.

Final RESULT identity and durable completion reference:

- `RESULT.md` SHA-256: `1F849F643F06A749B3C7E8348F337D3C4DB9A2AA2BE568397E33D793B4AC7565`.
- `RESULT.md` remained read-only after this hash and was not modified afterwards.
- durable completion ref: `file:outputs/G698/RESULT.md#sha256=1f849f643f06a749b3c7e8348f337d3c4db9a2aa2be568397e33d793b4ac7565`.
- LWS returned `durable_task_status: completed`, legacy state `COMPLETED`.
