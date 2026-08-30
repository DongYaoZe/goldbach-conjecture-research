# G366 TRACE — reopen Fouvry–Shparlinski/Vaughan before the residual sign is lost

Date: 2026-08-30  
Durable child: `goldbach-g366-260830`  
Logical session: `s_a212199e9456c41ac6e4132f`  
Active run: `r_8142e0354c6865d46ca698c3`

## T00 — durable session and LWS linkage repair

Started a new Local Shell durable logical session and a Goal-mode plan before substantive research.

The first required command

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g366-260830 --session-id s_a212199e9456c41ac6e4132f
```

failed with

```text
unknown child dispatch: goldbach-g366-260830
```

Read-only registry inspection showed that the parent had partially registered G361–G376 as standalone `QUEUED` tasks but G366 lacked both `worker_protocol_tasks` lineage and a `child_dispatches` row. Nearby G363 had already been repaired with metadata `repaired_partial_registration=true` under parent `goldbach-main-260828`.

For G366 I reproduced only that missing linkage:

- initialized worker-protocol lineage with the typed LWS API, parent/root `goldbach-main-260828`, child key `g366`;
- inserted the single missing dispatch row matching the persisted G366 child contract;
- did not open a browser, send/replay a prompt, adopt a conversation, or mutate any project file outside `outputs/G366`.

The repaired dispatch is

```text
dispatch_08eafc6a9c6f420f
```

with prompt SHA-256

```text
766748A54701B9F9D7A8B7F9E13F156280E582332BD1043B39012AADCBA94D8C
```

The required bind then succeeded:

```text
goldbach-g366-260830 session=s_a212199e9456c41ac6e4132f
```

No Lean/lake command and no push were used.

---

## T01 — protocol and task intake before sibling material

Read first:

- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G366.md`  
  SHA-256 `1EC61198CD755ABDFBE6034A1D6579F8CB5BA56BCEF28BD6A643B3C227F221A8`

Task target: reopen the proof of Fouvry–Shparlinski Theorem 3.3 rather than treating it as a prime-only black box; test whether Route139 `kappa(r)` can be inserted before the modulus maximum/absolute values and whether this produces a joint `p,r` theorem for `P<Q`.

The task is not labeled as an independent duplicate, so it does not impose a sibling RESULT/TRACE blackout. Nevertheless I did **not** read `outputs/G355/RESULT.md` or `TRACE.md`. The primary Fouvry–Shparlinski PDF happens to be cached under `outputs/G355/sources/`; only that source artifact was used.

Global constraints retained throughout:

- fixed even `N` is adversarial;
- no target/shift averaging substitution;
- preserve signs until theorem use legally allows absolute values;
- restore family counts in every displayed estimate;
- Route135 zero mode remains closed;
- DRZ arXiv:2601.00292 v1 is withdrawn/unusable and was not used;
- partial anatomy is not promoted to a whole-box theorem;
- Goldbach remains OPEN.

---

## T02 — relevant project chain read independently

Read:

1. `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`  
   SHA-256 `353B9BB5DB297026A632DFF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`

   Relevant point: the Route125 block is smoothly separated before gcd extraction/Poisson, so dyadic/Mellin separation of smooth amplitudes is part of the established theorem interface rather than an invented sharp-cutoff shortcut.

2. `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`  
   SHA-256 `024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153`

   Relevant point: zero frequency is already arbitrary-log small; at `A=N^(1/2)` the first off-zero exterior begins at `M=N^(10/19+o(1))`.

3. `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`  
   SHA-256 `096EEB94449089ADEC2FFC89EA3D6BB668AC3173B875E4A4B8CFD05FEF0D9284`

   Imported exact algebra:

   ```text
   kappa = mu*mu
   kappa(u) = -(2/log u) sum_{p|u} kappa(u/p) log p
   ```

   for squarefree `u>1`, after the cube-free squarepart decomposition. The lower peeled-prime component remains open in Route139.

4. `synthesis/PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md`  
   SHA-256 `4732DD05FD1855BC1EDE46A6A1ED5A10A8A992F1318A6E3B10FA56E6C453835B`

   Route143 applies Fouvry–Shparlinski to `p` after fixing `r`, then restores `r` absolutely. This is the exact normalization G366 reopens.

5. `synthesis/PARENT_ROUTE_146_joint_prime_kappa_residual_target.md`  
   SHA-256 `4EB7DB6D5BC2797A7943B3E6583C537F444C19FE9B583CE12BC1B755C3242853`

   Primitive squarefree lower-prime normalization:

   ```text
   Q=N^(1/2), P=N^tau<Q, R=N^(beta-tau)
   ```

   and theorem-facing target

   ```text
   sum_{q~Q} mu(q) sum_{r~R} kappa(r)
     sum_{p~P} (log p) W e_q(K_q overline{rp}).
   ```

No parent conclusion that the desired joint theorem exists was accepted without reconstructing the FS proof.

---

## T03 — primary source provenance

Primary source:

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314, DOI 10.4064/aa150-3-5.

Cached primary PDF:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256:

```text
DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF
```

The PDF was independently inspected at the theorem pages and extracted to temporary text for exact formula checking. Relevant printed pages:

- p.294: Lemma 2.3;
- p.295: Lemma 2.4 and its arbitrary coefficient sequence;
- pp.295–296: Corollary 2.6;
- p.296: Lemma 2.7;
- p.298: Vaughan identity decomposition (3.4);
- pp.301–303: Theorem 3.3 and complete proof.

Theorem 3.3 states

```text
sum_{q~Q} max_{(a,q)=1} |S_q(a;x)|
 <<_eps (Q^(13/10)x^(3/5)+Q^(13/12)x^(5/6))Q^eps,
1<=x<=Q^(3/2).
```

The averaging variable is `q`; there is no averaging over a Goldbach target or additive shift. Composite moduli are explicitly allowed.

---

## T04 — where the black-box residual loss actually happens

Route146's black-box use fixes `r` and writes

```text
e_q(K_q overline{rp}) = e_q((K_q overline r) overline p).
```

Fouvry–Shparlinski then permits a maximum over the primitive numerator. If this maximum is applied **before** summing `r`, the chain becomes

```text
sum_r kappa(r) T_q(K_q overline r)
   -> sum_r |kappa(r)| max_a |T_q(a)|.
```

The full `R` family has then been destroyed by triangle inequality. This identifies the loss as an interface decision made before the theorem, not a feature of the theorem's internal proof.

The task therefore reduces to asking whether the actual Vaughan proof has a coefficient slot in which `kappa(r)` may remain before this maximum is taken.

---

## T05 — the proof does have a legal coefficient slot

FS define on printed p.295 a double reciprocal sum

```text
S(a,q,beta,L,M,(M_l))
 = sum_{l<=L,(l,q)=1} |
     sum_{m<=M_l,(m,q)=1} beta_m e_q(a overline{lm}) |,
```

where `beta=(beta_m)` is an arbitrary finite complex sequence and the estimate depends on it only through `||beta||_infty`.

Lemma 2.4, with `L,M<=q`, gives three alternatives involving the Cayley reciprocal energies `J_L(q),J_M(q)`. Corollary 2.6 keeps only the final alternative after averaging `q`.

This immediately means that after Vaughan decomposition one may set, in a suitable orientation,

```text
beta_r = kappa(r) 1_{r~R}.
```

Since on squarefree support

```text
|kappa(r)|=2^omega(r)=tau(r)<<_eps r^eps,
```

the coefficient norm is admissible.

No target averaging has been inserted: the modulus maximum remains exactly the one in FS.

---

## T06 — derived symmetric modulus-average lemma

I did not stop at Corollary 2.6. Lemma 2.4's first alternative is symmetric in the two variables:

```text
S << ||beta||inf q^eps q^(1/8)L^(1/2)M^(1/2)
     J_L(q)^(1/8) J_M(q)^(1/8).
```

FS Lemma 2.3 gives

```text
sum_{q~Q} J_K(q) << (K^2 Q+K^4)K^eps.
```

Hölder gives

```text
sum_q J_L(q)^(1/8)J_M(q)^(1/8)
 <= Q^(3/4)(sum J_L)^(1/8)(sum J_M)^(1/8).
```

Expanding the two parentheses proves the internally derived bound

```text
sum_{q~Q} max_a S
 << ||beta||inf Q^eps [
 Q^(9/8)(LM)^(3/4)
 + Q L^(3/4) M
 + Q L M^(3/4)
 + Q^(7/8) L M ].
```

This is recorded as Lemma G366-A in RESULT. No theorem beyond the printed FS Lemmas 2.3–2.4 is used in its derivation.

---

## T07 — power normalization for the joint lower-prime cell

Use Q-powers:

```text
RP = Q^(1+h)
P  = Q^sigma
R  = Q^(1+h-sigma).
```

For Route146,

```text
h = 2 beta - 1
sigma = 2 tau.
```

The theorem target is a fixed-power saving from the trivial joint size `QRP=Q^(2+h)` down below `Q^2`; the Route125 prefactor/frequency normalization has already reduced the component comparison to this scale in the parent ledger.

The task regime `beta<13/24` is exactly

```text
h<1/12.
```

---

## T08 — Vaughan parameters and W1

Use standard Vaughan parameters

```text
U=Q^c,
V=Q^zeta
```

with a tiny fixed `zeta>0`. FS themselves use the same displayed decomposition (3.4) with different choices of `(U,V)` in §§3.2 and 3.5; only the later size choices change.

`W1`, with the residual retained but bounded trivially, has total family cost

```text
Q R U = Q^(2+h-sigma+c+o(1)).
```

It saves whenever

```text
c<sigma-h.
```

The final split below satisfies this with ample margin.

---

## T09 — W2/W3 direct joint use of `(m,r)`

For a dyadic Vaughan variable

```text
n~Q^ell,
```

the companion variable has length

```text
M0~P/Q^ell=Q^(sigma-ell).
```

Fix `n`, treat `(m,r)` as the two reciprocal variables in Lemma G366-A, put `beta_r=kappa(r)`, then triangle only over the `Q^ell` choices of `n`.

The four resulting exponents are

```text
D1 = 15/8 + 3h/4 + ell/4
D2 = 2    + h    - sigma/4 + ell/4
D3 = 7/4  + 3h/4 + sigma/4
D4 = 15/8 + h.
```

Thus direct W2/W3 saves when

```text
ell < (1-6h)/2,
ell < sigma-4h,
sigma < 1-3h,
h < 1/8.
```

The last condition is automatic in the intended `h<1/12` range.

W3's extra logarithm is removed by partial summation exactly as FS do on printed p.303.

---

## T10 — W4 grouped use of `t=rm`

For W4, keep the residual until after the Vaughan coefficient appears and set

```text
t=rm,
gamma_t=sum_{rm=t} kappa(r) beta_m.
```

Because FS give `|beta_m|<=tau(m)` and `|kappa(r)|<=tau(r)`, one has

```text
|gamma_t| <= d_4(t) <<_eps t^eps.
```

On a smooth dyadic rectangle, or after Mellin separation of the product cutoff, `gamma_t` is independent of the outer Vaughan variable. This qualification is essential: a raw sharp hyperbolic cutoff would otherwise make the set of admissible factorizations `t=rm` depend on the outer variable.

The combined variable length for `n~Q^ell` is

```text
T~RP/Q^ell=Q^(1+h-ell).
```

For `ell>h`, `T<Q`. Published Corollary 2.6 applied to `(n,t)` gives

```text
Q^(5/4)(RP)^(3/4)Q^(-ell/4)
+ Q(RP)^(3/4)Q^(ell/4),
```

with exponents

```text
G1 = 2   + 3h/4 - ell/4
G2 = 7/4 + 3h/4 + ell/4.
```

Hence grouped W4 saves exactly in the displayed sufficient interval

```text
3h < ell < 1-3h.
```

This is the strongest structural gain in the child: the residual is now inside one divisor-bounded coefficient sequence and is no longer restored as `R` independent summands.

---

## T11 — overlap condition and legal theorem window

W2 reaches `ell<=c+zeta`; W4 starts at `ell>c`. Ignoring the arbitrarily small fixed `zeta`, choose

```text
3h < c < min(sigma-4h, (1-6h)/2).
```

A choice exists when

```text
h<1/12,
7h<sigma,
sigma<1-3h.
```

Thus the joint collar is

```text
0<h<1/12,
7h<sigma<1-3h.
```

In N-exponents:

```text
1/2 < beta < 13/24,
7 beta - 7/2 < tau < 2 - 3 beta.
```

This is the theorem stated in RESULT, with fixed margins and smooth/separated weights.

At the old BC wall `beta=10/19`,

```text
h=1/19,
7/38 < tau < 8/19.
```

The test point `tau=1/4` is inside. A convenient split there is

```text
c=17/76,
```

and the smallest of the displayed Q-exponent margins is `5/304>0`. A dependency-free rational arithmetic check reproduced these margins.

---

## T12 — prime-power and `p|r` cleanups

Replacing a genuine prime sum by a `Lambda` sum adds proper prime powers. Their full `q,r` family count is

```text
Q R P^(1/2+o(1))
=Q^(2+h-sigma/2+o(1)),
```

which saves under `sigma>2h`, implied by `sigma>7h`.

Route139 squarefreeness also has `p not| r`. Extending the prime sum across `p|r` costs only

```text
Q R Q^o(1)=Q^(2+h-sigma+o(1)),
```

because summing `1/p` over a dyadic prime interval is bounded. This saves under `sigma>h`, again implied.

Thus neither cleanup reinstates a lost `R` factor at the target scale.

---

## T13 — exact limitations

The result is deliberately not a whole-box claim.

1. **Lower collar.** If `sigma<=7h`, the present direct Lemma-2.4 range and grouped Corollary-2.6 range need not overlap. This is an obstruction to this reopened proof, not a proof of impossibility for stronger use of Lemma 2.4 or another theorem.
2. **Upper collar.** If `sigma>=1-3h`, the second grouped Corollary-2.6 term may reach `Q^2`.
3. **Nonprimitive phases.** The theorem is scoped to `(K_q,q)=1`; a gcd descent changes the modulus and must be audited separately.
4. **Other Route139 anatomy.** Squarepart `v`, nontrivial gcd layers, `u=1`, and all-small-prime sectors are not recombined here.
5. **Smoothness.** Grouping `t=rm` is certified only after the smooth/dyadic separation explicitly assumed in the theorem. I do not silently treat a raw sharp hyperbola as an independent coefficient sequence.
6. **Fixed target.** The only average is over the FS modulus family `q~Q`; `N` is never averaged.
7. **DRZ.** arXiv:2601.00292 v1 is not used.
8. **Goldbach.** remains OPEN.

---

## T14 — finite/algebra sanity checks

A dependency-free Python calculation checked the exponent window and positive split margins at representative points.

At

```text
beta=10/19, tau=1/4:
h=1/19, sigma=1/2,
c=17/76,
```

all listed W1/direct/grouped margins are positive; the minimum is

```text
5/304 = 0.0164473684...
```

At representative interior points near `beta=8/15` and near `13/24`, the same fixed-margin inequalities were also positive when the point lay in `7h<sigma<1-3h`.

These calculations are only consistency checks; the proof is the exponent derivation from the printed FS estimates.

---

## T15 — claim ledger before freeze

Internally proved:

- exact location of the black-box `R` loss at `r`-freezing + numerator max;
- Lemma G366-A from FS Lemmas 2.3/2.4;
- divisor bound on the grouped coefficient `gamma_t`;
- direct W2/W3 and grouped W4 exponent ledgers;
- overlap window `h<1/12`, `7h<sigma<1-3h`;
- conversion to `beta,tau`, including the `beta=10/19,tau=1/4` cell;
- proper-prime-power and `p|r` errors are lower order in the stated window.

Literature-dependent:

- Fouvry–Shparlinski Lemmas 2.3, 2.4, Corollary 2.6, Lemma 2.7 and the exact Vaughan decomposition (3.4), all source-located above; equation (3.4) is printed p.298 and is reused with a different parameter choice in the proof of Theorem 3.3 on printed p.302.

Open/not claimed:

- full `P<Q` coverage;
- nonprimitive descent;
- complete squarepart/gcd/all-small-prime recombination;
- whole H5/Goldbach closure.

`RESULT.md` was then frozen after removing the temporary primary-source text extraction `_fs.txt`.

---

## T16 — frozen RESULT hash and scoped validation

Final frozen `RESULT.md` SHA-256:

```text
7514F0E1BD20F9E5E12DC01A5C4A0085B5A325BB499DC75FF68B99E439590022
```

Pre-freeze validation passed:

- `outputs/G366/` contains exactly `RESULT.md` and `TRACE.md`;
- strict UTF-8 decoding succeeds for both files and no U+FFFD replacement character occurs;
- `git diff --check -- outputs/G366` reports no whitespace errors;
- `secret_scan` reports no findings;
- scoped Git status shows only the task-owned untracked directory;
- no Lean/lake command and no push were used.

`RESULT.md` is frozen from this point onward.

---

## T17 — durable completion

The official LWS completion command succeeded directly; no child-spawn reconciliation or browser action was needed.

```text
child_task_id: goldbach-g366-260830
durable_task_status: completed
completion_ref: outputs/G366/RESULT.md#sha256=7514F0E1BD20F9E5E12DC01A5C4A0085B5A325BB499DC75FF68B99E439590022
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

The frozen `RESULT.md` was not modified during completion.
