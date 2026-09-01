# G832 TRACE — strict-blind replay of physical primitive-g support deletion

Date: 2026-09-01  
Durable session: `s_d32aa74f7ba831d6f17b61ac`

## 0. Protocol / blindness

Started a durable Local Shell session and Goal plan for G832.

Read before freeze:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G832.md`;
- frozen certified `outputs/G755/RESULT.md` and `RESULT.sha256`;
- frozen pre-G783 ancestor `outputs/G705/RESULT.md` and `RESULT.sha256`.

Did **not** read G783, its task, RESULT, TRACE, checker, or any synthesis known to reveal its conclusion before deriving and freezing the G832 RESULT.

No Lean/lake. No push. No destructive operation. All writes confined to `outputs/G832`.

No new external theorem was invoked positively.

## 1. Starting coordinate

From G705/G755 restored the physical coordinate

`u=h v`, `h=(u,rad C)`, `(v,C)=1`, `z=h v n`,

with `u`, `v`, `h`, and every nonzero `n` squarefree. G755 gives squarefree primitive-g support

`h=e a`, `g=d e`, `d=(B,C)`, `e|P_perp`, `a|S`.

The G755 fixed-z coefficient retains the exact physical localizer by zero extension.

## 2. New physical target-prime observation

For every `p|C`, `p` cannot divide `v`. Therefore

`v_p(z)=1_{p|h}+1_{p|n}`.

This gives an exact physical target-prime trichotomy:

- valuation 0: p is in neither h nor n;
- valuation 1: p is in exactly one of h,n;
- valuation 2: p is in both h,n;
- valuation >=3: impossible.

Equivalently, if `Z1` and `Z2` are the singleton/doubled target supports, then targetwise `Z2|h|Z1 Z2`, and the target part of `n` is `Z2*(Z1/(h/Z2))`.

This was the key missing physical restriction on the arithmetic G755 divisor cube.

## 3. Primewise intersection with G755

Partitioned `rad C` into:

- `P_perp`: C-only primes;
- `S`: shared primes with `v_p(C)=1`;
- `J`: shared primes with `v_p(C)>=2`.

Derived:

1. `p|J` cannot divide z on a nonzero primitive row. Since squarefree d forces `v_p(B)=1`, any `p|z` makes both C and Bz divisible by `p^2`, so the primitive mask fails.
2. For `p|P_perp` with `v_p(z)=2`, physicality forces `p|e`.
3. Such a doubled C-only prime is zero if `p|q0`, because after dividing by the single p in e the character argument still contains p.
4. If the doubled C-only prime is nonconductor, primitive support survives exactly when `v_p(C)=1`; if `v_p(C)>=2`, `v_p(C-Bz)>=2`.
5. A conductor C-only singleton is forced into e.
6. A nonconductor C-only singleton is optional in e exactly when `v_p(C-Bz)=1`; if the reflected valuation is >=2 it is forced out of e, not a whole-z zero.

Defined:

`D(z)` = doubled nonconductor C-only primes with exact C-valuation one;

`T(z)` = singleton nonconductor C-only primes with exact reflected valuation one;

`e0(z)=e_q(z) D(z)`.

Proved exact physical primitive-g support

`e=e0(z) f`, `f|T(z)`

on the physically base-admissible z states.

On those states, G755's `K(z)` factors as `K(z)=D(z)T(z)`, but D is forced. Thus the genuine physical primitive-g cube has size `tau(T)`, not `tau(K)`.

## 4. Shared-simple physical cube

For `p|S`, g is independent of whether p enters h. Physical target multiplicity gives:

`A2(z)=prod_{p|S, v_p(z)=2} p` forced into `a`;

`A1(z)=prod_{p|S, v_p(z)=1} p` optional.

Hence exactly

`a=A2(z) b`, `b|A1(z)`.

The character-unit base gate also gives the explicit zero sector `(z,rad(d,q0))>1`.

## 5. Exact reduced coefficient

With `H0=e0 A2`, `g0=d e0`, derived

`C(z) = base_scalar(z) * sum_{f|T} mu(f) chi(f) f^(1-beta0) * sum_{b|A1} A_tilde_{H0 f b}(z/(H0 f b))`.

All original physical selectors remain in the zero-extended amplitude. No sign was reused after positivity; no positivity was introduced.

This is a strict structural support reduction but supplies no aggregate analytic estimate.

## 6. Walsh normal form

On the optional singleton cubes `T` and `A1`, set

`alpha_p=-chi(p) p^(1-beta0)` for `p|T`.

For arbitrary complex localizer array `A(x,y)` on subset variables `x subset T`, `y subset A1`, derived the normalized Walsh identity

`S = sum_{U,V} Ahat(U,V) prod_{p|T}(1+(-1)^{1_{p in U}} alpha_p) prod_{p|A1}(1+(-1)^{1_{p in V}})`.

The A1 product vanishes for every `V != empty`. Therefore all Walsh modes nontrivial in a shared-singleton direction are exactly invisible.

For a primitive-g singleton `p|T`, p is a q0-unit and beta0<1, hence `|alpha_p|=p^(1-beta0)>1`; neither `1+alpha_p` nor `1-alpha_p` vanishes. So there is no free exact Walsh deletion on the true primitive-g singleton cube.

## 7. Diagnostics

Created `check_g832.py` and `check_g832.txt`.

The checker directly enumerates the G755 arithmetic `(e,a)` states and intersects them with the physical condition `v_p(z/(ea))<=1` for every p|C. It compares that direct set to the predicted factorization

`e=e0 f`, `f|T`, `a=A2 b`, `b|A1`.

Final output:

```text
support factorization PASS 272016 cases 30808 nonempty
Walsh normal form PASS 300 trials
G832 STRICT-BLIND DIAGNOSTIC PASS
```

The Walsh test used arbitrary complex stand-in localizer values, so the identity is not an artifact of positivity.

Finite checks are diagnostic only.

## 8. Blind conclusion before freeze

Strict-blind conclusion:

- physical squarefree factorization deletes arithmetic ghost states from G755's `f|K` cube;
- doubled free target primes are forced, not optional;
- only singleton eligible nonconductor C-only primes form the true primitive-g cube T;
- shared-simple doubled primes are forced and singleton primes form the only a-cube;
- all nonzero shared-singleton Walsh modes vanish exactly, while no primitive-g singleton Walsh multiplier vanishes;
- no arbitrary-log short exceptional deletion follows.

`RESULT.md` was written self-contained from this blind derivation. G783 remained unread at this point.

## 9. Freeze / unblind chronology

The blind `RESULT.md` was frozen read-only before any G783 file was opened.

Frozen SHA-256:

`bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6`.

After that freeze, read `outputs/G783/RESULT.md`, its hash file, and `tasks/G783.md`. G783's observed RESULT SHA-256 was

`0a0718de2f05077ff85e43e54620b6cf780ed633c83172ccf01b74ebdb4407f8`,

matching its `RESULT.sha256`.

Wrote the unblinded comparison separately to `POSTFREEZE_COMPARE.md`; the frozen G832 RESULT was not modified.

Post-freeze comparison verdict: **STRICT-BLIND CORE REPLICATION PASS**.

Core identity of notation on populated physical support:

`D(z)=K2(z)` and `T(z)=K1(z)`.

Both G832 and G783 independently obtain the exact optional primitive-g prime multiplier

`-chi(p) p^(1-beta0)`

and conclude that no coefficient-free Walsh deletion controls the remaining singleton cube.

G832 additionally isolates deep-shared and shared-conductor local zero sectors and exposes the shared-singleton Walsh zero modes. G783 additionally states global cubefreeness for all primes, gives a deterministic average `tau(K1)` envelope, and proves the mean-square Walsh-multiplier identity showing no uniform Fourier contraction.

No post-freeze comparison changed the mathematical conclusion. H4 and Goldbach remain open.

## 10. Final closeout

Final frozen RESULT hash check after unblinding:

`bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6`, matching `RESULT.sha256`.

`RESULT.md` remained read-only.

Final persisted checker rerun:

```text
support factorization PASS 272016 cases 30808 nonempty
Walsh normal form PASS 300 trials
G832 STRICT-BLIND DIAGNOSTIC PASS
```

Scope check shows all G832-created files under `outputs/G832` only:

- `check_g832.py`
- `check_g832.txt`
- `POSTFREEZE_COMPARE.md`
- `RESULT.md`
- `RESULT.sha256`
- `TRACE.md`

`git diff --check -- outputs/G832` returned clean. `git status --short -- outputs/G832` shows only the child-owned untracked directory.

Post-comparison `secret_scan(outputs/G832/**)` returned no findings before this final TRACE append. A final secret scan is rerun after this append; no G832 file is modified after that scan.
