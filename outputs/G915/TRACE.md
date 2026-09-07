# G915 TRACE — hostile audit of G865 centered Stage-A A1 saving

Date: 2026-09-01  
Logical Local Shell session: `s_aa67de204a0961936efbb979`  
Write scope: `outputs/G915` only

## Assignment

Task: `tasks/G915.md`.

Objective: hostile-audit frozen G865 against G819/G820/G864, checking the actual Poisson coefficient, centered Euler modes, resonant recombination, the claimed `H^{-1/20}` gain, restoration, sign/one-count chronology, and fixed-adversarial-`N` uniformity. Required verdict: PASS/REPAIR/FAIL.

No Lean/lake. No push. No target averaging.

## Dependency gate

Frozen required inputs were rehashed and sidecars/read-only attributes checked before positive use:

```text
4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  outputs/G819/RESULT.md
09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc  outputs/G820/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8  outputs/G865/RESULT.md
```

Additional frozen ancestry used where needed:

```text
5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0  outputs/G688/RESULT.md
4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8  outputs/G703/RESULT.md
7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd  outputs/G674/RESULT.md
b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611  outputs/G706/RESULT.md
```

Protocol/task hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
a9760536afa03b79a8294e6943e19c99aeff0f465c1fa8a554ad5be75f62c1ba  tasks/G915.md
```

No unfinished sibling result was used positively. `outputs/G916` did not exist at the mathematical conclusion gate.

## T1 — exact target extracted from G865

G865 claims, on a fixed compact strict U1 equality cell,

```text
A1 << Q0 P L^-4 H^(-1/20+o(1)) + Q0 P L^(-4-A)
```

with

```text
Q0=N^(1/2), P=N^beta, H=N^(beta-1/2), 9/16<beta<7/12.
```

The claimed mechanism is not zero mean of the unrestricted Poisson material sum. It is relative equidistribution of divisibility restrictions against that same slow material sum, followed by exact recombination of primitive/local Euler states.

The hostile audit therefore split into five gates:

1. actual coefficient/BV;
2. one-prime and full Euler constant projection;
3. the size-truncated divisor recombination;
4. physical tails/restoration;
5. fixed-N power/log conversion.

## T2 — actual Poisson coefficient independently rederived

For one smooth progression packet,

`f ≡ r (mod q)` and `W(f/F)`.

Direct progression Poisson gives

```text
sum_{f≡r(q)} W(f/F)
 = (F/q) sum_h hat W(hF/q) e(hr/q).
```

Thus, after extracting the standard prefactor,

```text
c_h = hat W(h/H_q), H_q=q/F.
```

On a fixed strict packet `H_q/H` lies in a compact interval. After fixing bounded `e`, orientation and one G819 projective/residual state, the true sequence is

```text
f(a)=hat W(sigma e a/H_q) U(a/H,...).
```

The sampled transform and normalized projective factor both vary on scale `H`; hence

```text
sup |f| + sum |f(a+1)-f(a)| <= L^C.
```

This validates the critical G865 coefficient-specific regularity premise. G864's one-sided Archimedean main may be nonzero; G865 never needs it to vanish.

Status: PASS.

## T3 — Abel divisibility discrepancy

For

```text
b_a = 1_{m|a} - 1/m
```

all partial sums are bounded. Abel summation gives

```text
sum_{m|a} f(a) = m^-1 sum_a f(a) + O(||f||_BV).
```

The fixed residue class modulo bounded conditioned `q0` version is valid for `(m,q0)=1`; primes in `q0` are treated as fixed local states.

The diagnostic checker independently tests finite slowly varying examples.

Status: PASS.

## T4 — local primitive Euler mean

For one unconditioned odd `p` not dividing `c`, on the primitive material residue domain `(a1,a2) != (0,0) mod p`, set

```text
lambda_p=1/(p-2)
g_p=p(p-2)/(p-1)^2.
```

The mean of

```text
(1+lambda_p 1_{p|a1})(1+lambda_p 1_{p|a2})
```

is

```text
1 + 2 lambda_p/(p+1).
```

Exact multiplication gives

```text
g_p * (1 + 2 lambda_p/(p+1)) = p^2/(p^2-1).
```

This matches frozen G688/G703/G820 exactly. `p|c`, parity, and already-conditioned local primes are fixed/omitted consistently.

Status: PASS.

## T5 — exact full divisor representation

For the finite low-prime material multiplier,

```text
F_z(a)=sum_{d|a, odd sf, p|d => p<=z} lambda(d)
lambda(d)=prod_{p|d} 1/(p-2).
```

Opening `(a1,a2)=1` gives

```text
S_z = G_z sum_{d0,d1,d2}
      mu(d0) lambda(d1) lambda(d2)
      F_f(lcm(d0,d1)) F_g(lcm(d0,d2)).
```

The primitive baseline is

```text
T = sum_{d0} mu(d0) F_f(d0)F_g(d0).
```

If every divisibility sum is replaced by its uniform main **before an artificial size cutoff**, the coefficient is an Euler product and exact one-prime multiplication from T4 yields

```text
S_z^main = A_{E,z}(c) T^main.
```

This is the valid resonant recombination statement.

## T6 — hostile failure found in G865

G865 first imposes

```text
d0,d1,d2 <= D, D=H^(1/10),
```

then says the resulting scalar factors prime by prime and is exactly `A_{E,z}(c)`.

This is false because an integer size box in the divisor variables is not a product set in low-prime coordinates.

Task-owned exact rational counterexample:

- low primes `{3,5}`;
- `D=5`;
- omit product divisor `15`.

The checker obtains

```text
truncated normalized = 1.1383344240837696
exact Euler constant = 1.171875
```

and proves inequality exactly with rational arithmetic.

When `D=15`, all divisors of the two-prime product are restored and exact factorization returns.

Status of G865 literal statement: FAIL.

This triggered a repair analysis rather than immediate theorem rejection.

## T7 — repair of the deterministic cutoff mismatch

Let `C_inf,B_inf` denote the full uniform-main coefficients and `C_D,B_D` the size-truncated coefficients. Exact full factorization gives

```text
G_z C_inf = A_{E,z}(c) B_inf.
```

Hence

```text
G_z C_D - A_{E,z}(c) B_D
 = -G_z(C_inf-C_D) + A_{E,z}(c)(B_inf-B_D).
```

Primitive coefficient tail:

```text
|B_inf-B_D| <= sum_{d0>D} d0^-2 << D^-1.
```

For a local `d1>D` tail use

```text
[d0,d1] >= sqrt(d0 d1), [d0,d2] >= d0,
lambda(d) <= tau_3(d)/d.
```

Then

```text
sum d0^-3/2
sum_{d1>D} lambda(d1)d1^-1/2
sum_{d2|P(z)} lambda(d2)
<< D^-1/2 L^C.
```

The last factor is only fixed-log large: crudely

```text
prod_{p<=z}(1+1/(p-2)) << z^3,
```

using `1/(p-2)<=3/p` and the ordinary harmonic sum. The `d2` tail is symmetric. The `d0>D` part costs `D^-1 L^C` because both lcms are at least `d0`.

Thus the missing coefficient comparison is

```text
|G_z C_D - A_{E,z}(c)B_D| << D^-1/2 L^C.
```

With `D=H^(1/10)` this is exactly `H^-1/20 L^C`.

Status: new proved REPAIR lemma.

## T8 — Abel insertion errors

For small divisor states, write `B=L^C` for the BV bound and `F,G=O(HB)` for unrestricted side sums.

One Abel error contains an lcm denominator on the other side. The elementary bound

```text
sum_{d0<=D} 1/[d0,d] << tau(d) log D / d
```

and `lambda(d)<=tau_3(d)/d` give one-error mass `O(HL^C)`, i.e. relative `H^-1L^C`.

The double-error term has no lcm main denominators but only one free `d0` count:

```text
O(D L^C)
```

relative to `H^2`, hence `H^-19/10 L^C`.

G865's Abel-error ledger is therefore safe.

## T9 — physical primitive and local-divisor tails

After the centered main has been identified, positivity may be used on tails.

Primitive tail:

```text
sum_{d0>D}(H/d0+1)^2
 << H^2/D + H log H,
```

relative `D^-1L^C + H^-1L^C`.

One local divisor tail:

```text
sum_a |f(a)| sum_{d>D,d|a}lambda(d)
 << H L^C D^-1/2 + L^(C+3),
```

relative `D^-1/2L^C + H^-1L^C` after restoring the other side.

Thus the actual physical tail and the new deterministic coefficient mismatch bind at the same `D^-1/2` scale.

## T10 — residual/hard local factors

G820's exact singular multiplier also contains `F(n)F(r1)F(r2)`. G865 suppresses them in the displayed material calculation.

On the prime-residual packet,

```text
F(n)=1+O(P^-1), F(ri)=1+O(R^-1), R=H^2,
```

unless the corresponding prime is already conditioned away exactly.

Adding `P^-1+R^-1` to the relative ledger is fixed-power smaller than `H^-1/20`.

Status: minor presentation REPAIR, theorem unaffected.

## T11 — restoration and sign chronology

Frozen G819 gives fixed-polylogarithmic projective seminorm mass and arbitrary-log smooth tails. The local repaired bound is uniform in each fixed projective/residual/local state because all normalized coordinates stay on compact strict sets and the BV constant is `L^{O(1)}`.

After acquiring `H^-1/20`, projective/residual/dyadic restoration may be taken positively at only fixed-log cost. The inherited residual diagonal is independently fixed-power small.

One-count/sign audit:

- actual `c_h` remains complex through the centered comparison;
- primitive `mu(d0)` is used algebraically in the main and discarded only for its positive tail;
- no residual-prime Möbius saving is credited;
- root-number/kappa phases are not reused after inherited reassembly;
- no target averaging occurs.

Status: PASS.

## T12 — Euler tail and fixed-N power

Frozen G674 gives on a fixed compact normalized cell

```text
|log(S_E/S_{E,<=z})|
 <= 2K log N/(z log z) + 8/(z-1).
```

For `z=L^(1+eta)` the relative tail is

```text
O(L^-eta/loglog N).
```

It is an Euler/divisor bookkeeping estimate, not a requirement to form the enormous primorial as one analytic modulus.

The repaired local/family bound is therefore

```text
A1 << Q0 P L^(-4+C)
      (H^-1/20 + H^-1/10 + H^-1 + R^-1 + P^-1)
     + Q0 P L^-4 L^-eta/loglog N
     + Q0 P L^-M.
```

On a fixed compact strict cell, `beta` has fixed positive distance from `9/16`; therefore `H` is a fixed positive power of `N` and `H^-1/20+o(1)` beats every fixed log. Choose `eta,M` beyond the fixed restoration cost.

The final saving exponent is fixed by the cell/decomposition and should not be written `delta_N`.

Status: PASS with notation repair.

## T13 — final mathematical verdict

G865 as literally written contains a false exact truncation statement, so a plain PASS is inappropriate.

The false statement has a rigorous same-scale repair. No stronger error than the already claimed `H^-1/20` is introduced. The physical coefficient, local means, tails, restoration, sign chronology and fixed-N uniformity otherwise survive hostile checking.

Final verdict:

```text
G865 proof text: REPAIR
A1 theorem: PASS AFTER REPAIR
binding relative error: H^-1/20 L^O(1)
A0: OPEN
Stage A/U1: OPEN
Goldbach: OPEN
```

## Diagnostics

Created `outputs/G915/checker.py`.

Current output:

```text
PASS one-prime primitive centered mean
PASS full finite divisor coefficient = Euler constant x primitive baseline
PASS hostile counterexample: integer-size truncation is not exact Euler factorization
  truncated normalized= 1.1383344240837696  exact= 1.171875
PASS exactness returns after all finite product divisors are restored
PASS Abel progression discrepancy diagnostics
PASS repaired tail hierarchy D^-1 <= D^-1/2
checks=PASS (diagnostic only)
```

Finite checks are diagnostic only; the repair is proved symbolically in RESULT/TRACE.

## Finalization completed

Mechanical acceptance was completed after continuation:

- `python outputs/G915/checker.py`: PASS, including the exact truncation counterexample and repaired-tail diagnostics;
- scoped `git status --short -- outputs/G915`: only the child-owned `outputs/G915/` tree is untracked;
- `git diff --check -- outputs/G915`: PASS;
- Local Shell secret scan on `outputs/G915/**/*`: zero findings;
- `RESULT.md` frozen read-only;
- final `RESULT.md` SHA-256:
  `961f9c6d6e919a7e8e73e5b6007982a353bf27da354c66909faa77934abb3bb3`;
- `RESULT.sha256` written and matched exactly.

The local LWS registry initially contained a task record for `goldbach-g915-260901` without a child-dispatch contract. An attempted retrospective `child-create` therefore correctly refused with `child_task_id already exists without this dispatch contract`; no duplicate child was created. The existing task was then bound to logical session `s_aa67de204a0961936efbb979`, and

```text
python -m lws child-complete goldbach-g915-260901 \
  --completion-ref sha256:961f9c6d6e919a7e8e73e5b6007982a353bf27da354c66909faa77934abb3bb3 \
  --json
```

returned

```text
durable_task_status = completed
legacy_task_state = COMPLETED
generation = 0
protocol_revision = 1
```

Thus the authoritative existing G915 durable task is complete with the immutable RESULT hash. No Lean/lake, no push, no target averaging.
