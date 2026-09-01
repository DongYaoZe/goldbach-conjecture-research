# G749 TRACE — hostile source/local audit of G743/G744 I30 pair normalization

Date: 2026-09-01  
Durable child: `goldbach-g749-260901`  
Logical session: `s_97b0022082679d9bc99e1210`  
Goal plan: `dd21829d62e04065993a0063063615e3`

## 0. Session / binding

Started a new durable Local Shell logical session before substantive work and bound it to the registered child:

```text
goldbach-g749-260901 session=s_97b0022082679d9bc99e1210
```

Goal mode was started with four steps: frozen/source verification; local normalization audit; exact global power target; sealing/completion.

No Lean/lake. No push. Only `outputs/G749` is writable.

## 1. Task and protocol

Read directly:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
97eaacd75170b5172450a55da51e392f9be13b26eb79f8f9cd7e9c2302b9a445  tasks/G749.md
```

Task is not STRICT BLIND. Frozen/hash-valid sibling evidence may therefore be audited directly.

Fixed adversarial even target retained throughout. No target averaging was introduced. No physical Möbius/kappa/root-number sign was reused after positive norm formation.

## 2. Frozen sibling verification

Checked `RESULT.sha256` and read-only attributes for G743/G744 before using them:

```text
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640  outputs/G744/RESULT.md
```

Both hashes matched their recorded files and both RESULT files were read-only.

Additional audited ancestry:

```text
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
```

## 3. Primary sources reopened directly

### DFI delta symbol via Assing--Blomer--Li

Primary TeX:

```text
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be  outputs/G616/sources/assing_blomer_li_2005.13915.tex
```

Re-read Lemma `lem4` around source lines 1060ff. It prints

`delta_{n=0}=sum_{q<<T^(1/2)} q^(-1) sum_{r mod q}^* e_q(rn) Delta_q(n)`

with derivative scale `T^(-1/2)|n|^(-j)`.

This confirms the common primitive residue, the `1/q` normalization, and `q<<P^(1/2)` for the coefficient-preserving shift equation of scale `T~P`.

### Drappeau generalized cusps / Kuznetsov / large sieve

Primary TeX:

```text
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

Directly checked:

- scaling matrix formula using `[q,w^2]`;
- singular cusp criterion `cond(chi)|q/(w,q/w)`;
- Kuznetsov/Petersson geometric factor `1/c` and Bessel argument `4*pi*sqrt(mn)/c`;
- spectral normalization `sqrt(mn) rho(m)rho(n)`;
- Proposition `prop:grand-crible`, with regular-spectrum factor `T^2+q0^(1/2) mu(a) N^(1+eps)` and `mu(a)=(w,q/w)/q`.

No withdrawn/corrected theorem used positively.

## 4. Local product-character audit

From G680/G684 one-side DFI phase:

`e_q(varrho s c)` reduces on a fixed valuation cell to `e_v(varrho eta c0)`, with `v=q/(q,sc)` and fixed unit `eta`.

Opening this phase in multiplicative characters gives exact coefficients

`A_v(chi;alpha)=bar chi(alpha) tau_v(chi)/phi(v)`.

Therefore plus and minus repaired packets carry characters of the same primitive DFI residue `r`, up to fixed units/conjugations. Their product is one character `psi` modulo a divisor of common `q`.

For `p^e||q`, primitive conductor `p^t`, studied

`R=(1/p^e) sum_{r mod p^e}^* bar psi(r)e_{p^e}(-dr)`.

For `t>0`, the lift-variable geometric progression forces `p^(e-t)|d`; primitive Gauss orthogonality kills the deeper layer; surviving layer is exactly `v_p(d)=e-t`, with `|R|^2=p^-t`.

For `t=0`, normalized Ramanujan sums give the usual layers `0`, `-1/p`, `1-1/p`.

CRT gives multiplicativity.

## 5. Independent finite diagnostic

Ran an independent temporary Python diagnostic (no project file written by the diagnostic) for representative primitive characters at `p=2,3,5,7`, `e<=4`.

Output:

```text
gauss selector cases 28324 maxerr 1.0047518372857667e-14
ledger bad 0
```

It checked the nonprincipal support/magnitude formula and the exponent identity

`(e-M_+)_+ +(e-M_-)_+ -2e = -min(e,M_+)-min(e,M_-)`.

Finite checks are diagnostic only; final claims use exact algebra.

## 6. Physical d-layer audit

Because the physical `d` range has length `P^(1+o(1))` and `q<=P^(1/2+o(1))`, elementary valuation counting is uniform.

For nonprincipal conductor `p^t`:

- surviving `d` layer density `p^-(e-t)`;
- squared transform size `p^-t`;
- product `p^-e`.

Principal Ramanujan layers likewise total `O(p^-e)`.

Important distinction retained: this is support/counting after exact common-`r` summation, not a claim that the opened energy `d`-sum freely diagonalizes `r,r'`. G744's warning about d-dependent spectral vectors therefore remains valid.

## 7. Generalized-cusp / Bessel audit

Re-read G684's exact one-count construction and checked it against Drappeau source formulas.

For primitive conductor `d_chi`:

- level `L_chi=S d_chi` is source-legal;
- `g_chi=(S,d_chi)`;
- `w_chi=d_chi/g_chi`;
- generalized modulus `S sqrt(w_chi)c0`;
- exact outside geometric factor `sqrt(w_chi)` from source `1/c`;
- index dilation `k->w_chi k`;
- Bessel argument unchanged identically.

No extra `w_chi`-fold term multiplicity is present in the exact Kloosterman one-count partition.

## 8. Hostile issue found: q-density is not a pointwise scalar

The count

`#{q~Q:v_p(q)=e} << Q/p^e`

is correct.

But G743's second `p^-e` is a density of the **q-family**, while the DFI `q` sum remains inside the final amplitude. If `q` is first split by a positive Cauchy step, a top dyadic block can cost `Q=P^(1/2+o(1))`. The primary sources/frozen ancestry do not independently provide a free q-orthogonality theorem for the repaired pair packet.

Therefore the local identity

`p^(r_++r_--2e)=p^-min(e,M_+)-min(e,M_-)`

is correct when the q-density is realized inside the same coherent/weighted-q estimate, but the stronger global wording `E_raw,cell << P^6/D_cell` is not certified as an already separated positive pair-Gram norm.

Safe repair: future theorem must keep common `q,r,d,k`, or prove an equivalent weighted-q estimate before positive q separation.

This is exactly compatible with G744's proposed theorem shape, which keeps common q.

## 9. G744 algebra audit

Independently checked:

1. common-k tensor columns have Gram `A circ B`;
2. PSD factorization gives
   `||A circ B|| <= min(||A|| max diag B, ||B|| max diag A)`;
3. after fixing all transform variables, the DFI pair coefficient matrix is a sum of `phi(q)` rank-one outer products, hence rank `<=phi(q)`;
4. this is a fiber rank only, not a global rank after integrating transform parameters.

No flaw found in these algebraic claims.

## 10. Exact global power target

Maintained hostile physical ledger:

`E_raw=P^(6+o(1))`, target `P^(11/2-2delta+o(1))`.

Thus worst-cell pair theorem must gain

`P^(1/2+2delta-o(1))`.

If a dyadic q-channel `Q=P^(alpha+o(1))` yields a genuine full gain `Q`, residual required gain is

`P^(1/2+2delta-alpha-o(1))`.

At top `Q=P^(1/2+o(1))`, residual is `P^(2delta-o(1))`.

A sufficient combined common-k frame-gap condition is

`Q * max(B_+/D_+, B_-/D_-) >= P^(1/2+2delta-o(1))`.

No audited theorem proves it for Route344 repaired packets.

## 11. Final classification before sealing

- G743 local product-character / p-adic compensation: **PASS**.
- G743 source cusp/level/Bessel normalization: **PASS**.
- G743 dyadic q-cell counting: **PASS as counting**.
- G743 global claim that common `r,d` alone removes every fixed positive post-spectral norm debt: **REPAIR; common q or equivalent q theorem also required**.
- G744 common-k Schur lemma: **PASS**.
- G744 fixed-transform-fiber rank: **PASS**.
- Absolute successor target: **P^(11/2-2delta+o(1)) energy**.
- Worst missing gain: **P^(1/2+2delta)**.
- After ideal top-q gain: **still P^(2delta)**.
- I30: **OPEN**.
- Goldbach: **OPEN**.

## 12. Final sealing and durable completion

Final sealing completed successfully:

- `RESULT.md` was marked read-only before hashing.
- Frozen RESULT SHA-256:
  `1A150AABD4804FFFDC9FFD9AFCE9293651C549837EFB04D79C263C23DA75BA1C`.
- `RESULT.sha256` records exactly that hash.
- `git status --short -- outputs/G749` showed only the new G749 output directory.
- `git diff --check -- outputs/G749` returned clean.
- Secret scan over `outputs/G749/**` returned zero findings.
- Official LWS durable completion succeeded:

```json
{
  "child_task_id": "goldbach-g749-260901",
  "durable_task_status": "completed",
  "completion_ref": "sha256:1A150AABD4804FFFDC9FFD9AFCE9293651C549837EFB04D79C263C23DA75BA1C:outputs/G749/RESULT.md",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

No Lean/lake command was run. No push was performed. `RESULT.md` remained frozen after durable completion. Goldbach remains OPEN.
