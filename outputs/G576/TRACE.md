# G576 TRACE — hostile audit of G563 factor-size and nonunit-overlap reductions

Date: 2026-08-31  
Durable child: `goldbach-g576-260831`  
Logical session: `s_1b66014658d677fd7a29f612`

## 0. Durable setup / scope

A fresh Local Shell logical session was started in Goal mode.

The first legacy-pattern binding attempt used `goldbach-g576-260830` and was rejected by LWS as an unknown dispatch. I did not create a substitute record. I inspected the current per-user durable LWS registry and found the actual wave23 child:

- parent `goldbach-wave23-260831`;
- child `goldbach-g576-260831`;
- child key `G576`.

The current child was then bound successfully to `s_1b66014658d677fd7a29f612`.

All deliberate project writes are under `outputs/G576`. No Lean/lake command was run. No push was performed. The Goldbach target `N` is fixed and adversarial throughout.

## 1. Task / protocol

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G576.md`, SHA-256 `8F7C6074F8CD2EA0A77597675967DB2A9FBEC97495132D129DB29AAD2C9EC666`.

G576 asks for an independent algebra/exponent audit of G563's claims about:

1. exact strict-M1 sizes of `P/K^2` and `T1/K^2` on the whole hostile polytope;
2. one-incidence statements after opening either prime factor;
3. target-forced deletion of `(q_j,L_jk)>1`, including `ell|a`/`ell∤a` and all gcd fibers;
4. exact mean-square comparison with the diagonal.

The scalar Möbius-BDH discussion is context only and must not be used as the proof.

## 2. Required project ancestry

Read before G563 endpoint arithmetic:

- Route244, SHA-256 `02BCCFC0D6D082E06C55A4E7AD0DEBE6159D787E2C27CC91BC4F44001C4FE6D1`;
- G513 RESULT, SHA-256 `C7EE4DB874A8F0065CB7AFB6451ED00255FAF8E5DA09D8602E2ECF405BB41065`;
- G549 RESULT, SHA-256 `4F2038A59BC0C364CAC8F5D8AC2AF47FF9CC9D3B3F44A5E0B0D83FF6092A4DB3`;
- G560 RESULT, SHA-256 `0328C4CE3030C1B6D6717D94553CA39A7745D7C96142E6FEF66DA15BB93194E9`.

G513 stated the hostile face used in some later calculations, but the G576 task requires the whole M1 polytope. To make those constraints explicit I also read Route162, SHA-256 `F59E827CE58928B8C8F1CD55132967BEEEED5D185DB73386BAACCD4CC1757A5D`.

Only after independently solving the polytope endpoint problem did I read:

- `tasks/G563.md`, SHA-256 `FB5570F9B99616F8750543BFBEF322030F67F1582D08FD6F549BA372510C53A4`;
- G563 RESULT, SHA-256 `584A9B3E454E69F7D3DEFA759B10C93EE956BCBA56C5F4DC1D016CA558A6BD36`;
- G563 TRACE, SHA-256 `57B5113656DA09D3E42AEBE9BE8ABE9072AF6E8FF5C2D4897ECD4D1FA8B0C0BF`.

Thus G563's endpoint arithmetic was not assumed during the independent calculation.

## 3. Whole M1 polytope reconstruction

Variables:

`P=N^tau`, `T_i=N^sigma_i`, `K=N^kappa`.

Exact constraints:

- `4/7 < beta < 7/12`;
- `m_-:=2-3 beta < tau < m_+:=4 beta-2`;
- `0<sigma_2<=sigma_1<=a_*:=3 beta-3/2`;
- `tau+sigma_1+sigma_2=beta`;
- `kappa=tau+sigma_1-1/2`.

No equality `sigma_1=a_*-epsilon` is imposed. This is the full three-prime M1 hostile polytope relevant to the task.

## 4. Independent exact factor-size calculation

Directly:

`log_N(P/K^2)=1-tau-2 sigma_1`,

`log_N(T1/K^2)=1-2 tau-sigma_1`.

I derived the exact identities

`1-tau-2sigma_1`
`=1/6 + 10(7/12-beta) + (m_+-tau) + 2(a_*-sigma_1)`,

and

`1-2tau-sigma_1`
`=1/12 + 11(7/12-beta) + 2(m_+-tau) + (a_*-sigma_1)`.

These immediately give the closure infima `1/6`, `1/12`, and strict compact-cell margins.

A separate exact rational vertex enumerator found four feasible closure vertices. The simultaneous hostile vertex is

`(beta,tau,sigma1,sigma2,kappa)=(7/12,1/3,1/4,0,1/12)`.

At that point the two linear forms equal exactly `1/6`, `1/12`.

This independently confirms G563's numerical constants while replacing its special-face derivation with a whole-polytope proof.

## 5. Useful scale identities

With `A=Q/K`, `Q=N^(1/2)` and `K=PT1/Q`, exact algebra gives

`A/P=T1/K^2`,

`A/T1=P/K^2`.

Therefore either physical prime `ell in {p,t1}` satisfies `A/ell=N^c` with a fixed positive `c` on any compact strict cell. This is important for the later `ell|a` count: `O(A/ell+1)` is genuinely `O(A/ell)` at fixed-power scale.

Also `kappa<1/12` yields `A/K=Q/K^2>N^(1/3+eta)` on compact strict cells.

## 6. Exact affine form and row incidence

On the primitive high-R face:

`q_j=q_0+a j`,

`r_k=c+a k`,

`L_jk=B_0+q_0 k+c j+a j k=B_j+q_j k=C_k+r_k j`.

If an opened physical prime `ell|L_jk` and `(q_j,L_jk)=1`, then `(ell,q_j)=1`. For fixed `(a,c,j,ell)`, the congruence in `k` is one residue class modulo `ell`. Since `ell>K^2>K`, at most one physical `k` occurs.

This part of the G563 sparsity claim passes literally.

## 7. Hostile repair of the column claim

For fixed `(a,c,k,ell)`, the congruence is

`C_k+r_k j=0 mod ell`.

Hence unique `j` requires `ell∤r_k`.

I constructed an exact finite witness showing `ell>K^2` alone is insufficient:

- `a=3`, `r=11`, `N=22`;
- `q_0=1`, `b_0=11`;
- `Kbox=3`, `ell=11>Kbox^2=9`;
- `q_j=1+3j`, `L_j=11+11j`.

For multiple `j`, `ell|L_j` while `ell∤q_j`. Thus the unit condition with respect to `q,L` does not rescue unconditional one-`j` uniqueness.

The exact reason is `ell|r`. In general, if `ell|r_k,L_jk`, then `aL-q r=N` forces `ell|N`.

On `(a,r)=1`, for a fixed target prime:

- if `ell|a`, coprimality `(a,c)=1` prevents `ell|r_k`;
- if `ell∤a`, `ell|r_k` chooses one `k mod ell`, hence at most one physical `k`.

Therefore the correction is a single target-forced exceptional column per `(a,c,ell)`, not a generic long progression. The structural no-long-AP conclusion survives.

## 8. Primitive nonunit overlap

If `ell|q_j` and `ell|L_jk`, then `ell|N` exactly.

Because each physical prime window is a fixed positive power of `N`, there are only `O(1)` candidate target primes.

For one target prime:

### `ell∤a`

`q_0+a j=0 mod ell` gives at most one physical `j`, because `ell>K`. Across the `AR` outer `(a,c,k)` states this contributes

`M <= AR N^o`.

### `ell|a`

There are `O(A/ell)` choices of `a`. Paying the entire length-K inner sum squared gives

`M <= (A/ell) R K^2 N^o`.

Since `ell/K^2` has a fixed positive-power margin, this is `<= AR N^{-eta}`.

Therefore

`M_nonunit,e=1 << AR N^o`.

The diagonal is `ARK`, so this is below diagonal by `1/K`; on fixed-power K cells it is fixed-power negligible.

Internal `p=t1` is not deleted unless it also creates the q-L overlap. Proper q prime powers vanish on Möbius support.

## 9. Gcd-fiber restoration from G560

For `e=(a,r)`:

`a=e a0`, `r=e r0`, `N=e N0`, `(a0,r0)=1`.

G560 gives at top R:

- outer state count `AR/e^2`;
- j length `J_e=K e`;
- k length `K`;
- diagonal `D_e=ARK/e`;
- trivial second moment `ARK^2`.

The correct modular split after descent is `ell|a0` versus `ell∤a0`. Splitting by physical `a` alone is not stable if `ell|e`.

Choose fixed cell margins `d,g>0` with

`min(P,T1)>=K^2 N^d`,

`A/K>=N^g`.

Choose `theta<min(d/4,g/4)`.

### Small e <= N^theta, ell∤a0

Since `ell>K e`, at most one j. Thus

`M_e <= AR/e^2`.

Relative to `D_e`, ratio is `1/(K e)`.

### Small e <= N^theta, ell|a0

Counting reduced a0 multiples and paying all `(Ke)` j values gives

`M_e <= AR K^2/ell + A K^3 e`.

Relative to `D_e=ARK/e`, the ratios are

`eK/ell <= N^(theta-d+o(1))`,

`K e^2/A = e^2/(A/K) <= N^(2theta-g+o(1))`.

Both are fixed-power small.

### Large e > N^theta

The whole physical e-layer already carries the deterministic Route244/G560 factor `1/e <= N^-theta`. No separate nonunit moment theorem is needed there.

This restores the component deletion through every gcd layer without silently paying an e-family polynomial cost.

## 10. Scope of fixed-power language

The primitive `ell∤a` mean square is `AR`, compared with diagonal `ARK`. Thus it is below diagonal by `1/K` exactly.

If `K=N^kappa` with kappa bounded below, this is a fixed N-power saving. If K is only subpower, the same algebraic below-diagonal statement remains true but is not automatically `N^-eta`.

G576 therefore preserves the phrase "fixed-power negligible" only for fixed-power K cells. Subpower/boundary K requires a separate logarithmic collar treatment and is not promoted here.

## 11. Scalar Möbius BDH

Per task instruction, scalar Möbius BDH was reassessed only as context.

No external BDH theorem is used in any positive G576 deduction. The component certification depends only on exact M1 exponent geometry, affine determinant identities, target divisibility and certified gcd-family counts.

G563's contextual statement remains a near-miss: scalarizing the semiprime coefficient does not presently supply the missing fixed K-power for the full high-R mean square. G576 neither strengthens nor relies on that literature comparison.

## 12. Exact checker

Created:

- `outputs/G576/checker.py`;
- `outputs/G576/checker.txt`.

Current output:

```text
full M1 polytope vertices: 4
inf log_N(P/K^2)=1/6: PASS
inf log_N(T1/K^2)=1/12: PASS
exact compact-cell margin identities: PASS
A/P=T1/K^2 and A/T1=P/K^2: PASS
literal one-j claim needs target-forced r-overlap split: REPAIR WITNESS PASS
row one-k unit-face claim: PASS
gcd e-layer outer/diagonal/trivial count algebra: PASS
common q-L prime is target-forced on every gcd fiber: PASS
```

The checker is diagnostic exact arithmetic only.

## 13. Final verdict

**PASS WITH REQUIRED REPAIRS / STRUCTURAL STRENGTHENING.**

- G563's factor-size constants are correct, but replace the one-face proof with the full-polytope identities.
- one-k row sparsity passes;
- unqualified one-j column sparsity requires the `ell|r_k,N` target-forced split;
- primitive q-L nonunit overlap estimate passes;
- gcd-family restoration passes after using reduced `a0` and the small-e/large-e split;
- the full high-R affine dispersion theorem remains open.

M1 remains OPEN. Goldbach remains OPEN.

## 14. Freeze / completion gates

Final mathematical RESULT was frozen after checker/diff/secret validation.

- RESULT SHA-256: `ab2546013a3b4fa0a6a23f3a67309aa2ad9bf42e67f0877b5590ed47f5cb4764`;
- checker: PASS;
- scoped `git diff --check -- outputs/G576`: PASS;
- strict UTF-8 / no NUL / no U+FFFD: PASS;
- secret scan: zero findings;
- intended final owned set: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`, `checker.txt`;
- no Lean/lake; no push.

The durable child is completed using this exact RESULT hash after the final read-only/scope recheck.
