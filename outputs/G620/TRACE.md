# G620 TRACE — blind hostile duplicate of the fully aligned H4 outer E/L pole

Date: 2026-08-31
Durable child: `goldbach-g620-260831`
Logical session: `s_178177bf7dfcefb70f560637`

## 0. Scope and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G620.md` first. Started a new Local Shell logical session in Goal mode and bound

`goldbach-g620-260831 -> s_178177bf7dfcefb70f560637`.

Constraints obeyed:

- only `outputs/G620/` is written;
- no Lean/lake;
- no push;
- fixed adversarial target throughout;
- physical `mu(u)mu(g)` signs retained before any positive norm;
- finite computations treated as diagnostics only;
- Goldbach remains open.

## 1. Strict-blind chronology

The G620 blindness fence prohibited reading `outputs/G613`, Route282, Route286, or syntheses derived from them before a provisional result was frozen.

### Pre-freeze material actually read

- hostile-certified Route261;
- hostile-certified Route279;
- earlier H4 context needed only to recover the physical outer `mu(u)` coefficient and the `q=Bu`, `C-Bun` coordinate (Routes232, 246, 250, 251; all pre-Route280);
- primary Guo exceptional-modulus source;
- primary KMT source TeX.

No G613/Route282/Route286 content was opened before the freeze.

### Blind provisional freeze

`outputs/G620/PROVISIONAL.md` was written before any prohibited comparison and then set read-only with Windows file attributes.

Frozen SHA-256:

`99b52a3f76306a885047619de065b0a578a1d240ad4c2d504e89f8ce93b0d440`.

The blind provisional already contained:

1. the finite target-sharing / moving `mu(v)chi(v)` factorization;
2. the bare `1/L(s,chi)` pole for every frozen target-sharing pattern;
3. a nonzero finite local factor at the exceptional zero;
4. the repaired primitive-real mod-4/mod-8 phase table;
5. exact squarefree-g, coherent-alignment, and `(M,g)=1` local conditions;
6. the explicit warning that this is not a complete localized H4 asymptotic.

Only after this file was read-only were G613, Route282, and Route286 opened.

## 2. Source ledger

Positive-input hashes:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G620 task: `65ab6f74a4f22a03db6345bd1e11417336f04dce338c1cb377befc88630e3105`
- Route261: `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`
- Route279: `6f1a88dfaf51df7e77e266726d46306a42236dd3f77ba430709cf36a7e1277dc`
- Guo `09_exceptional_modulus.tex`: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`
- KMT `mainthms.tex`: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`
- KMT `multiplicative.tex`: `e40aabffe29a72de54ee4c898b803c13fd4cde0f2bee7cc973d0022fe3bd19f0`
- KMT `linnik.tex`: `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`

Post-freeze comparison hashes:

- G613 RESULT: `7bea6a0e6a1a9e202a3fe1cc8fe24750075afa3316d916b9001b9d3b8ecd46bd`
- Route282: `eee8212466d6e7e68e3cb9ddfa38054a5d95d7d86861d5d721b5378e0a84729f`
- Route286: `7eb6ea1543173eba55b63534f50c895723dd402667707cf55f8997bf0d57ab2c`

Diagnostic source:

- `check_g620.py`: `e61ac5c84227aaa75900ba32506f7cca026c40e2b284ef286f55f06936ca699a`

Primary-source facts used positively:

- Guo's source organizes all relevant calls around at most one exceptional primitive real conductor and performs gcd reduction before the exceptional target test.
- KMT's source retains a possible real-character main and explicitly records the possible exceptional zero as real and simple, attached to a real nonprincipal character.
- No unverified fixed-shift or corrected/withdrawn theorem is used for a positive H4 conclusion.

## 3. Blind derivation

Use the Route261 row

`g=(Bu,C)`, `Bu=ga`, `C=gc`, `M=c-an`, `(a,c)=1`.

Route261 leaves the physical scalar `mu(g) g^{-i tau}` and exact masks `mu^2(g)` and `(M,g)=1`; the H4 outer coefficient supplies an additional `mu(u)`.

Route279's repaired coherent condition is

`Q_* = q0/(q0,2) | c`.

On the full-conductor unit layer, direct CRT plus the primitive real mod-4/mod-8 tables gives a pointwise phase

`chi(c-an) = epsilon_chi(a,c) chi(n)`

with `|epsilon_chi|=1`, and its moving slope dependence is `epsilon_chi(a,c)=eta_chi(c)chi(a)`.

### 3.1 Independent 2-adic table

The blind derivation found:

- conductor 4: relative phase `-1` at `c=0 mod4`, `+1` at `c=2 mod4`;
- `chi_8=(2/.)`: `+1` at `c=0 mod8`, `-1` at `c=4 mod8`;
- `chi_-8=(-2/.)`: `-1` at `c=0 mod8`, `+1` at `c=4 mod8`.

Thus the repaired `r_g=2` collar remains unit-size coherent rather than disappearing.

### 3.2 Target-sharing split

For squarefree `u`, split

`u=h v`, `h=(u,rad(C))`, `(v,C)=1`.

Then `g=(Bh,C)=g_h` is independent of `v`, and `a=(Bh/g_h)v`. Because coherent conductor primes lie in the target and `v` is target-coprime, `chi(v)` is a unit. Exact complete multiplicativity gives

`physical bare coefficient = A_tau(h) mu(v)chi(v)`

with `|A_tau(h)|=1` on every admissible target-sharing row.

Therefore the moving Dirichlet series is exactly

`sum_(v,C)=1 mu(v)chi(v)v^{-s} = L(s,chi)^{-1} prod_(p|C)(1-chi(p)p^{-s})^{-1}`.

### 3.3 Blind provisional nonvanishing

Before comparison, G620 froze the weaker rowwise statement: every fixed admissible target-sharing pattern has a nonzero finite local factor at `beta0` and therefore a genuine reciprocal-`L` pole.

## 4. Post-freeze comparison and strengthening

After the blind freeze, G613 and Route282 were read.

They agree with the blind core on the stronger branch `q0|c`: same `u=h v` split, same moving `mu(v)chi(v)` sequence, same `E/L` pole, and the same finite-factor nonvanishing mechanism.

Route282 explicitly says G613 does not cover the whole Route279 `r_g=2` collar. This revealed the useful strengthening already implicit in the blind G620 calculation.

### 4.1 Full finite target-sharing sum

Instead of freezing one `h`, sum every admissible `h|rad(C)`. The admissibility conditions are prime-local and the coefficient is a product of local unit phases. Hence the finite `h`-sum factors over `p|C`. Each nonempty local factor is either one monomial or

`z0 + z1 p^{-s}`, with `|z0|=|z1|=1`.

At the real exceptional zero `beta0>0`,

`|z0+z1 p^{-beta0}| >= 1-p^{-beta0} > 0`.

The material phase `p^{-i tau}` and the repaired 2-adic sign flip only alter the unit `z1`; they cannot change this inequality. Therefore the **complete** finite target-sharing factor is nonzero at `beta0`, not merely each frozen row.

This proves the outer `E/L` obstruction on the entire hostile-certified Route279 coherent branch `q0/(q0,2)|c`, including `r_g=2`.

## 5. Exact local anatomy

Let

`b=v_p(B)`, `d=v_p(C)`, `e=v_p(u) in {0,1}`, `r=v_p(g)=min(b+e,d)`.

### Squarefree-g

Exact gate: `r<=1`.

For a fixed local `e`, failure is equivalent to `d>=2` and `b+e>=2`.

### Repaired coherent conductor primes

For `p|Q_*`, let `lambda=v_p(Q_*)>=1`. Coherence plus squarefree `g` is exactly

`b+e<=1` and `b+e<=d-lambda`.

The local branch is empty iff `b>=2` or `b>d-lambda`.

The `p|u` local choice survives iff `b=0` and `d>=lambda+1`.

For odd conductor primes `lambda=1`. For the even primitive-real part `lambda=nu-1`; imposing the stronger `q0|c` instead replaces it by `nu`, reproducing the G613 criterion.

### `(M,g)=1`

When `v_p(g)=1`:

1. if `d>=2`, then `p|M` iff `p|n`;
2. if `d=1` and `b+e>=2`, the local mask is automatic;
3. if `d=1` and `b+e=1`, then `p|M` iff `n=c/a mod p`.

These finite masks can couple the moving outer residue to the inner `n`, so the bare pole cannot simply be promoted to a localized asymptotic.

The primitive full-conductor exceptional channel also lies on `(n,q0)=1`.

## 6. Diagnostics

The persisted checker verifies:

```text
TWO_ADIC_PHASE_TABLE_PASS
LOCAL_M_GCD_TABLE_PASS
REPAIRED_PADIC_CRITERION_PASS
FINITE_COLLAR_q0=4_tested=2139_minabs=0.359668686289
FINITE_COLLAR_q0=8_tested=1071_minabs=0.388192586192
FINITE_COLLAR_q0=8_tested=1071_minabs=0.295670184893
ALL_G620_DIAGNOSTICS_PASSED
```

The finite collar stress test varies small `B,C`, both primitive real mod-8 characters, conductor 4, and sample real `tau`. It is diagnostic only; the proof of finite-factor nonvanishing is the local triangle inequality above.

## 7. Scope guardrail

The final claim is structural:

- G613/Route282 strong `q0|c` outer E/L pole: independent blind PASS;
- extension to the full repaired Route279 `q0/(q0,2)|c` coherent collar: proved strengthening;
- complete localized H4 exceptional-main asymptotic: NOT proved;
- whole H4 deletion: NOT proved;
- Goldbach: OPEN.

The actual H4 exceptional contribution still carries `(M,g)=1`, physical ratio/factor localizers, inner matched poles, progression normalization, endpoints, and material-frequency integration. A future theorem must retain and control the explicit exceptional main rather than center it away.

## 8. Pre-freeze text integrity repair

During final RESULT drafting, a transport-layer string escape produced two textual artifacts (`u=hv` rendered as `\\nu=hv`, and one `\\varepsilon` became a vertical-tab-prefixed token). Both were detected before RESULT freeze, repaired without changing mathematical content, and followed by a control-character and trailing-whitespace scan returning clean.

## 9. Final validation ledger

- final checker rerun: PASS; `ALL_G620_DIAGNOSTICS_PASSED`.
- `RESULT.md` frozen read-only before durable completion.
- frozen RESULT SHA-256: `fab2b437da716f3a1ef97b8b4e47f930ba8893c209d163d4d875eb51dcc4c230`.
- `RESULT.sha256` sidecar matches exactly.
- `PROVISIONAL.md` remains read-only with blind-freeze SHA-256 `99b52a3f76306a885047619de065b0a578a1d240ad4c2d504e89f8ce93b0d440`.
- control-character scan: clean after the documented pre-freeze repair.
- trailing-whitespace scan: clean.
- `git diff --check -- outputs/G620`: clean.
- scoped `git status --short -- outputs/G620`: only the G620-owned untracked directory.
- secret scan on `outputs/G620/*`: no findings.
- no unresolved child-spawn fence existed (`child-spawn-status` returned `[]`).
- durable child `goldbach-g620-260831` completed successfully with completion ref `sha256:fab2b437da716f3a1ef97b8b4e47f930ba8893c209d163d4d875eb51dcc4c230`.
- durable completion state: `completed`; generation `0`; protocol revision `1`; legacy state `COMPLETED`.
- no Lean/lake and no push.
