# G719 TRACE — hostile audit of M1 two-circle/Burgess near-miss

Date: 2026-08-31
Durable child: `goldbach-g719-260831`
Logical session: `s_cc827b5690def20b48e96452`

## T00 — protocol and task

Started a fresh Local Shell MCP logical session in Goal mode.

Read first:

- `tasks/G719.md`, SHA-256 `8b2e86ea39a9023288300b45aea169d101d080e78b5c7a2b113dd46eeb2c92a2`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task is not STRICT BLIND. Frozen G710/Route364 may be audited. Unfinished siblings, if any, are not needed.

Requirements retained throughout:

- fixed adversarial even `N`;
- no target averaging;
- preserve physical Möbius/kappa/root-number/centered-semiprime signs until positivity;
- primary-source audit for positive external theorems;
- writes only under `outputs/G719`;
- no Lean/lake and no push;
- freeze/hash/scope/secret/durable completion.

## T01 — durable bind

Bound session to

`goldbach-g719-260831`

with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g719-260831 --session-id s_cc827b5690def20b48e96452
```

Bind succeeded.

## T02 — frozen G710 and maintained M1 inputs

Verified `outputs/G710/RESULT.md` is read-only and matches its sidecar hash:

`9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`.

Read:

- G710 RESULT/TRACE/CHECKER;
- candidate Route364;
- hostile-certified Routes248, 277, 289, 304, 343;
- G585 corroboration of near-full primitive-conductor/top-face geometry.

Maintained scales:

```text
Q=N^(1/2)
A=Q/K=N^(1/2-kappa)
R=Q K^(-o(1))
K_R=K^(1-o(1))
trivial centered scale = A R K^2 N^o(1)
kappa<=1/12 on compact strict M1 cells
```

Hard packet has large row separation, low shared physical/conductor gcd, huge lcm, cross units, no shared semiprime prime, exact common-k/common-u one-count structure, true centered semiprime coefficients and exterior Möbius pair.

## T03 — primary Burgess source

Read directly:

D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2.

Hashes:

```text
PDF  6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f
TXT  fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d
```

The introduction states the standard estimate for a fixed nonprincipal character `chi mod q`:

```text
sum_{N<n<=N+H} chi(n)
 << H^(1-1/r) q^((r+1)/(4r^2)+eps)
```

provided either `q` is cube-free or `r<=3`.

Important source-interface facts:

1. the character and modulus are fixed across the interval;
2. squarefree product modulus is cube-free, so the estimate applies to every nonprincipal product character modulo that modulus, even if imprimitive;
3. the paper's mean-value theorem still keeps one fixed primitive character/modulus and does not average a family of varying moduli.

## T04 — proper ambient reconstruction of G710's two deltas

G710 writes

```text
q_j=q0+a0 j
B_j=B0+c0 j
a0 B0-q0 c0=N0
```

and two equations

```text
E_i=a0 b_i-q_i r0-N0=0.
```

Hostile wording repair: `b_i` and `r0` must be treated as independent ambient variables at this stage. If one has already substituted

```text
b_i=B_i+q_i k
r0=c0+a0 k
```

then the equations are identities and the two-circle integral is tautological.

Since

```text
a0 B_i-q_i c0=N0,
```

we have

```text
E_i=a0(b_i-B_i)-q_i(r0-c0).
```

On `(a0,q_i)=1`, `E_i=0` implies

```text
b_i=B_i+q_i k_i
r0=c0+a0 k_i.
```

The same `r0` forces `k_1=k_2`, so the two deltas exactly reconstruct the common-k physical line.

Status: proved exact lemma.

## T05 — determinant after one circle direction

Set `Delta=j2-j1`. Then

```text
q2-q1=a0 Delta.
```

The difference delta `E1-E2=0` gives

```text
b2-b1=r0 Delta.
```

On this surface,

```text
q2 b1-q1 b2-N0 Delta = Delta E1.
```

Hence the determinant equality is exactly the remaining delta.

Hostile repair to G710 wording:

- collapsing one circle direction does not by itself make the remaining determinant detector flat;
- before `E1=0`, a determinant detector is simply another representation of the still-live second delta;
- flatness begins only after the equality being detected is already imposed.

Status: proved exact lemma.

## T06 — exact tautology map

For a unit packet,

```text
D_i = 1/phi(q_i) sum_{chi_i mod q_i} chi_i(a0 b_i N0^{-1}).
```

If `E_i=0`, then `a0 b_i == N0 mod q_i`, so **every summand** equals `1`.

Correct state table:

```text
no E_i imposed: D1,D2 may be analytic
only E1-E2 imposed: D1,D2 generally still nontrivial
E1 imposed: D1 flat; D2 may remain live
both E1,E2 imposed: D1,D2 both termwise flat
exact determinant imposed: Route343/G694 determinant-cofactor detector flat
```

Thus the reusable guardrail is equation-specific, not “any one circle collapsed means all characters are flat”.

## T07 — exact fresh character-pair map

Fix squarefree physical moduli `q1,q2`, put

```text
g=(q1,q2)
L=lcm(q1,q2).
```

The product map on character groups

```text
X(q1) x X(q2) -> X(L)
(chi1,chi2) -> chi1 chi2
```

is surjective with exact kernel cardinality

```text
phi(g).
```

Reason: on primes exclusive to one modulus the target local character fixes that slot; on common primes choose one character freely and force the other.

Therefore

```text
phi(q1)phi(q2)=phi(g)phi(L).
```

For squarefree `d`, the number of primitive characters of conductor `d` is

```text
phi*(d)=prod_{p|d}(p-2).
```

Hence product-character conductor `d|L` occurs for exactly

```text
phi(g) phi*(d)
```

pairs.

The checker independently verifies this on `q1=15,q2=35,L=105`.

Status: proved lemma.

## T08 — resonant family

Principal product character:

```text
pair count = phi(g)
normalized mass = 1/phi(L).
```

Kernel characters are principal on exclusive prime factors and inverse to each other on the common gcd. Summing them imposes `b1==b2 mod g`, which is automatic on the exact physical two-delta support.

Low product conductor `d<=D` has normalized mass

```text
M(D)=1/phi(L) sum_{d|L,d<=D} phi*(d).
```

Elementary bounds:

```text
phi*(d)<=d
sum_{d|L,d<=D} phi*(d)<=D tau(L)
L/phi(L)<=tau(L)     (squarefree L)
```

so

```text
M(D)<= (D/L) tau(L)^2.
```

With `D=L K^(-rho)` and fixed `rho>0`,

```text
M(D)<=K^(-rho) N^o(1).
```

Thus fixed-power low product-conductor modes are independently deletable at the maintained trivial envelope.

Important source clarification: nonprincipal low-conductor characters are not Burgess exceptions. The only true source-side resonance is principal product character. Low conductor is useful because of family-mass sparsity.

## T09 — formal fixed-modulus Burgess ledger including character counts

At fixed `q1,q2`, squarefree `L=lcm(q1,q2)`, Burgess applies uniformly to every nonprincipal product character.

Normalized pair count causes no extra power:

```text
1/(phi(q1)phi(q2)) sum_pairs |S_product|
 <= max_nonprincipal |S_product|.
```

At

```text
A=N^(1/2-kappa), L=N^(1+o(1))/g,
```

`r=3` gives relative size

```text
A^(-1/3) L^(1/9)
 = N^(-1/18+kappa/3+o(1)) g^(-1/9).
```

At `kappa=1/12` this is

```text
N^(-1/36+o(1)) g^(-1/9).
```

`r=2` gives endpoint `N^(-1/48+o(1))g^(-3/16)`.

Principal CRT density is `A/phi(L)=A/L N^o(1)`. Therefore the formal `r=3` nonprincipal error/principal-density ratio is

```text
N^(35/36+o(1)) g^(-10/9).
```

So G710's sparse-selector mismatch survives the exact family-count audit.

Status: source-correct formal fixed-modulus calculation.

## T10 — decisive physical attachment failure

Actual affine geometry also has

```text
q2-q1=a0 Delta.
```

A fixed detector character pair fixes `q1,q2`. Therefore physical `a0` values satisfy

```text
a0 | (q2-q1)
Delta=(q2-q1)/a0.
```

Hence the fixed-character physical `a0` support has at most

```text
tau(|q2-q1|)=N^o(1)
```

points. It is not a consecutive interval of length `A`.

If instead `a0` varies over length `A`, then `q_i`, `L`, and the product character vary with `a0`, outside Heath-Brown's source theorem.

This is the core repair to G710: its `N^-1/36` is correct if an A-long fixed-character mode existed, but no such mode is exhibited by the actual affine packet.

### Fixed primitive product character grouping

Under G710's own near-full product-conductor hypothesis `C=N^(1-o(1))`:

- inducing cofactor `L/C=N^o(1)`;
- number of lcm lifts is subpower;
- squarefree q-pair factorizations for fixed L are at most `3^omega(L)=N^o(1)`;
- each fixed q pair has divisor-many `a0`.

Therefore one fixed near-full product character occurs on only `N^o(1)` physical `a0` states, still no Burgess interval.

Status: physical source attachment refuted/repaired.

## T11 — inherited primitive-character resonance

Route248's original top-face conductor family is distinct from the fresh detector characters.

For near-full squarefree primitive conductors `d1,d2`, put `h=(d1,d2)`. Exclusive primes cannot cancel in a product of primitive characters. Cancellation divisor `c` satisfies `c|h`, so

```text
C_product=[d1,d2]/c >= d1 d2/h^2.
```

On Route277's low-overlap survivor

```text
h<K^gamma
d_i=Q K^(-o(1)),
```

hence

```text
C_product >= N K^(-2gamma-o(1)).
```

If `C_product<=N K^(-rho)`, then `h>=K^(rho/2-o(1))`, a Route277-deletable high-overlap state.

Principal inherited product requires essentially equal near-full conductors and is absent on the live off-diagonal low-overlap core.

Thus inherited-character resonance is also lower-dimensional. But Route248 has already scalarized those primitive characters; they cannot be silently reused after the positive conductor projection.

## T12 — net audit verdict

Passed:

- two-circle/common-k algebra;
- determinant-collapse identity;
- on-shell detector flatness;
- primary Burgess formula;
- formal fixed-modulus endpoint exponents;
- no raw character-family-count loss;
- sparse-selector gap.

Repaired:

- two-circle equations must live on an ambient unparameterized `(b1,b2,r0)` sum;
- one-circle collapse does not make the still-live delta detector tautological;
- low conductor is not a Burgess exceptional family, except at the principal product;
- most importantly, no A-long fixed-character `a0` interval occurs physically.

New positive component:

- product-character modes of conductor `<=L K^(-rho)` have normalized mass `<=K^(-rho)N^o(1)` and are independently deletable.

Live wall:

- high-product-conductor, varying-modulus affine covariance with both physical deltas and all four arithmetic structures retained.

M1 OPEN. Goldbach OPEN.

## T13 — checker

Created and ran `outputs/G719/CHECKER.py`.

Output persisted in `CHECKER.txt`:

```text
CHECK=PASS
two_delta_common_k=PASS
product_character_map_kernel_phi_g= 4
product_character_target_count_phi_L= 48
principal_product_pair_count= 4
burgess_relative_r2= -1/48 r3= -1/36
burgess_vs_principal_gap_r3= 35/36
fixed_q_pair_a0_fibre_bound=tau(q2-q1)=N^o(1)
```

Finite diagnostics only.

## T14 — source ledger

Exact source hashes are preserved in `outputs/G719/SOURCE_HASHES.txt`.

No external theorem beyond Heath-Brown Burgess is used positively. Character/conductor counts and affine identities are proved internally.

## T15 — finalization checklist

Before durable completion:

1. re-read RESULT and TRACE;
2. rerun checker;
3. verify source hashes have not drifted;
4. validate only `outputs/G719` was written;
5. run trailing-whitespace and `git diff --check` gates;
6. secret-scan task output;
7. freeze RESULT read-only;
8. write `RESULT.sha256` from frozen bytes;
9. append frozen hash/completion evidence to TRACE only;
10. durable-complete `goldbach-g719-260831`;
11. finish Goal/session.

## T16 — frozen RESULT / final validation

Final pre-completion gates passed:

- checker replay: PASS;
- controlling source hashes: no drift;
- task directory contains only task-owned G719 artifacts;
- trailing whitespace findings: 0;
- scoped `git diff --check -- outputs/G719`: clean;
- task-scoped secret scan: no findings;
- `RESULT.md` frozen read-only;
- frozen RESULT SHA-256: `e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d`;
- `RESULT.sha256` written from the frozen bytes;
- no Lean/lake; no push/reset/rebase/clean.

The frozen RESULT is not modified after this point.

## T17 — durable completion

`lws child-complete` succeeded for `goldbach-g719-260831`:

- durable status: `completed`;
- completion ref: `file:outputs/G719/RESULT.md#sha256=e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d`;
- generation: `0`;
- protocol revision: `1`;
- legacy state: `COMPLETED`.

The frozen RESULT was not modified by completion.
