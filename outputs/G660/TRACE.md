# G660 TRACE — H4 auxiliary-conductor uniqueness-window audit

Date: 2026-08-31
Durable child: `goldbach-g660-260831`
Logical session: `s_9c52ea95fdb3a660cacaec9a`

## T0. Scope and verdict target

Task: attack only Route303's first source gap: restore the exact `(M,g)=1` mask in the aligned H4 row

\[
M=c-an,\qquad g=(Bu,C),\qquad (a,c)=1,
\]

and classify every auxiliary twist of the inherited primitive real exceptional character `chi` of conductor `q0`. The issue is whether all resulting primitive conductors lie in one common Guo/KMT/Landau--Page uniqueness window.

No blind/duplicate fence is stated in `tasks/G660.md`. No sibling output is needed. No target averaging is used. Fixed adversarial even `N` throughout.

Pre-write baseline: `outputs/G660` absent.

## T1. Source ledger

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G660.md`, SHA-256 `9c0f948eff1f69a40bf8158abbdf85d87a5c69ff1c880e52111f43e81ec87e1f`;
- Route303, SHA-256 `10796c83044e52dfa91f70e966692242e80f1bd3a3306e3f4c3c44257bed0ec5`;
- G639 RESULT, SHA-256 `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`;
- G596 RESULT, SHA-256 `3a71e0842c8cb1e529e17d09f20fc9d003ae103b8625b6919bbf18fb883d8bf6`;
- G499 RESULT, SHA-256 `dbcaa04a41b1c8bc25c872ce8a3a4f715ea7a1054554cdc75b210771dce7b9a6`;
- G610 RESULT, SHA-256 `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`.

Primary/source manuscripts read directly:

1. Guo exceptional-modulus source `outputs/G610/sources/guo_exceptional_modulus.tex`, SHA-256 `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`.
2. KMT Linnik source `outputs/G610/sources/kmt_linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.
3. KMT main theorem source `outputs/G610/sources/kmt_mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

The positive uniqueness statements below use only the source window actually printed/proved in the Guo/KMT ancestry. No enlarged uniqueness theorem is silently assumed.

## T2. Exact inherited exceptional window

Guo's KMT main-term lemma assumes moduli

\[
q\le \mathcal Q_R:=e^{R^\rho}R^2.
\]

Its global-exceptional-conductor lemma states that there is at most one primitive real character of conductor

\[
q_0\le \mathcal Q_R
\]
whose main term can survive the KMT calls in the outer family. The only real zeros capable of producing such a main term lie in the uniform bad-zero strip

\[
\theta>1-C R^{-\kappa},\qquad \kappa:=\gamma-200a.
\tag{660.1}
\]

The source's Landau--Page inclusion is explicitly

\[
R^{-\kappa}\log \mathcal Q_R
\ll R^{-(\kappa-\rho)}\to0.
\tag{660.2}
\]

Thus the *reason* one character works globally is not merely that `q0` is small: **all relevant primitive conductors are bounded by one cutoff whose logarithm is `o(R^kappa)`**.

This is the exact comparison G660 must preserve after restoring the H4 mask.

## T3. H4 coherent exceptional arithmetic

Route303 works on the complete coherent exceptional branch with residual conductor

\[
r_g=\frac{q_0}{(q_0,c)}\in\{1,2\}.
\tag{660.3}
\]

Hence every odd prime divisor of `q0` divides `c`. If the `2`-part of `q0` is `2^nu`, `nu in {2,3}`, then in either coherent state the integer `c` is even. Consequently:

> **Any odd prime `p` with `p\nmid c` is automatically coprime to `q0`.**

This removes all odd local conductor-overlap ambiguity from the genuinely dangerous mask primes.

The physical H4 anatomy supplies

\[
g=(Bu,C),\qquad Bu=ga,\qquad C=gc,
\]

with squarefree `g` on the maintained Möbius support and `B,u=N^{o(1)}`. Therefore

\[
g\le Bu=N^{o(1)}.
\tag{660.4}
\]

No inherited source relation of the form `log g=o(R^kappa)` was found.

## T4. Prime-by-prime exact mask classification

Write

\[
1_{(M,g)=1}=\prod_{p\mid g}1_{p\nmid M},
\qquad M=c-an.
\tag{660.5}
\]

Because `(a,c)=1`, every `p|g` falls into exactly one of three classes.

### T4.1 `p|a`

Then `p\nmid c` and

\[
M\equiv c\not\equiv0\pmod p.
\]

So `p\nmid M` automatically. The local mask factor equals `1` and creates no character.

**Classification: proved exact / no auxiliary conductor.**

### T4.2 `p|c`

Then `p\nmid a` and

\[
p\mid M\iff p\mid n.
\]

Thus the local mask is exactly `1_{p\nmid n}`, the principal Dirichlet character modulo `p` on the n-variable. Multiplying `chi` by this principal local factor may enlarge an ambient modulus used to write the term, but it does **not** enlarge the primitive conductor of the twist. If `p|q0` it is already redundant on `chi`'s support.

**Classification: proved exact / primitive conductor remains `q0`.**

### T4.3 `p\nmid ac`: dangerous residue prime

For odd `p`, set

\[
r_p\equiv ca^{-1}\pmod p,\qquad r_p\in(\mathbb Z/p\mathbb Z)^*.
\]

Then

\[
p\mid M\iff n\equiv r_p\pmod p,
\]

and the residue indicator is exactly

\[
1_{n\equiv r_p(p)}
=\frac1{p-1}\sum_{\psi\bmod p}\overline{\psi(r_p)}\psi(n).
\tag{660.6}
\]

Every nonprincipal `psi mod p` is primitive of conductor `p`. On the coherent exceptional branch, an odd dangerous `p` is coprime to `q0`, so

\[
\boxed{\operatorname{cond}(\chi\psi)=q_0p}
\tag{660.7}
\]

for every nonprincipal local twist.

For `p=2`, dangerous means `a,c` are odd. Then

\[
2\mid M\iff n\text{ is odd},
\]

so `2\nmid M` forces `n=2n'`. If `q0` were even, coherence forces `2|c`, so this dangerous case cannot occur. Hence here `q0` is odd and

\[
\chi(2n')=\chi(2)\chi(n'),
\]

with unchanged conductor `q0`. There is no nonprincipal character modulo `2` and therefore no new 2-adic exceptional conductor.

**Classification: proved exact. Genuine conductor enlargement comes only from odd dangerous primes.**

## T5. Full product classification

Define the exact new-prime product on one physical row

\[
D_+(g,a,c;q_0)
:=\prod_{\substack{p\mid g\\p\text{ odd}\\p\nmid acq_0}}p.
\tag{660.8}
\]

On the Route303 coherent branch the condition `p\nmid q0` is redundant once `p` is odd and `p\nmid c`, but it is retained in the definition to make the source interface explicit.

Expanding (660.5), a term chooses at some dangerous primes the principal local character and at others a nonprincipal local character. Let `d` be the product of precisely the dangerous primes at which a nonprincipal character is chosen. Then

\[
d\mid D_+,
\]

and, because all these primes are coprime to `q0`, the tensor product `psi_d` is primitive modulo `d` and

\[
\boxed{\operatorname{cond}(\chi\psi_d)=q_0d.}
\tag{660.9}
\]

If principal local characters were also inserted at additional primes, the *ambient modulus* used to write that summand can be larger than `q0d`, but the primitive conductor relevant to Landau--Page remains exactly (660.9).

This is the complete primitive-conductor ledger. No unspecified `N^{o(1)}` family factor is hidden: the number of possible `d` is at most `tau(g)=N^{o(1)}`.

## T6. Which auxiliary twists can be exceptional?

The inherited `chi` is real. A Landau--Page exceptional zero can arise only for a primitive real character.

For odd prime `p`, the only nonprincipal real character modulo `p` is the quadratic/Legendre character. Since the dangerous primes are coprime, `chi psi_d` is real iff every selected nonprincipal local character is quadratic. Therefore, for each squarefree

\[
d\mid D_+,
\]

there is **at most one** potential new real exceptional direction, namely

\[
\chi_d:=\chi\left(\frac{\cdot}{d}\right),
\qquad
\operatorname{cond}(\chi_d)=q_0d.
\tag{660.10}
\]

All non-real choices of `psi_d` are not Siegel/Landau--Page exceptional directions. They still occur in the exact mask, but they are not competitors for the one near-1 real exceptional pole.

Thus the first Route303 source gap is much smaller than “all auxiliary characters”: it consists precisely of a divisor family of quadratic products `d|D_+`.

## T7. Exact safe and escaping sectors for the inherited window

Let

\[
\mathcal Q_R=e^{R^\rho}R^2.
\]

By (660.9), an auxiliary primitive conductor remains in the already-certified Guo window iff

\[
\boxed{q_0d\le \mathcal Q_R.}
\tag{660.11}
\]

Equivalently,

\[
\boxed{d\le \mathcal Q_R/q_0.}
\tag{660.12}
\]

### Safe sector

For every `d|D_+` satisfying (660.12), the Guo proof's Landau--Page uniqueness window applies literally. Because the original `chi` already occupies the possible exceptional direction, every distinct real auxiliary `chi_d`, `d>1`, is zero-free in the KMT bad-zero strip (660.1).

Hence:

> **Proved safe-window lemma.** After exact mask restoration, the original `chi` is the only near-1 exceptional direction among all auxiliary twists with `q0 d <= Q_R`.

This is source-legal and needs no new theorem.

### Escaping sector

The products not covered are exactly

\[
\boxed{d\mid D_+,\qquad d>\mathcal Q_R/q_0.}
\tag{660.13}
\]

For their quadratic choices, the new real primitive conductor is `q0d>Q_R`, so the inherited global-conductor lemma does not apply.

The current H4 bounds only give

\[
d\le D_+\le g\le Bu=N^{o(1)}.
\tag{660.14}
\]

This does **not** imply `q0d<=Q_R`, because `q0` itself is allowed anywhere up to `Q_R`; nor does one `N^{o(1)}` statement compare `d` to the independent super-parameter margin in (660.2).

A diagnostic inequality example makes the logical point: if an allowed exceptional conductor happened to satisfy `q0>Q_R/3`, then a dangerous prime `p=3` would already create an auxiliary conductor `3q0>Q_R`. This is not an assertion that such an exceptional zero exists; it is a proof that the inherited size hypotheses do not imply the desired embedding.

**Classification: source gap remains open on (660.13).**

## T8. Minimal enlarged-window condition/theorem

Put

\[
D_{\max}(R):=\sup_{\text{physical coherent H4 rows}}D_+(g,a,c;q_0)
\]

and the exact maximal primitive auxiliary conductor

\[
T_{\rm aux}(R):=q_0D_{\max}(R).
\tag{660.15}
\]

Guo's proof shows exactly what is needed to enlarge the Landau--Page window while preserving the same bad-zero strip (660.1): it is sufficient that

\[
\boxed{R^{-\kappa}\log T_{\rm aux}(R)\to0.}
\tag{660.16}
\]

Since `q0<=Q_R` and (660.2) already handles `log q0`, the genuinely new condition is simply

\[
\boxed{R^{-\kappa}\log D_{\max}(R)\to0,
\qquad \kappa=\gamma-200a.}
\tag{660.17}
\]

Under (660.17), the standard Landau--Page window at conductor cutoff `T_aux` contains the whole KMT bad-zero strip; because `chi` is already one primitive real character with the inherited near-1 zero, it is the unique exceptional direction for every auxiliary mask twist.

No certified H4 source currently proves (660.17). The available `D_max<=Bu=N^{o(1)}` is a statement relative to `N`, while (660.17) is a specific comparison with the independent Guo super-parameter `R`.

Equivalently, if one does not prove (660.17), the **minimal additional source theorem** needed is:

> For the cutoff `T_aux=q0 D_max`, among primitive real characters of conductor at most `T_aux`, at most one has a zero in the exact inherited strip `theta>1-C R^{-kappa}`.

This theorem is deliberately stated at `q0D_max`, not the cruder `Q_R D_max`.

## T9. Exact B/u/q0 structural information does not close the range

On dangerous odd primes `p|D_+`, one has simultaneously

\[
p\mid Bu,\qquad p\mid C,\qquad p\nmid a,c.
\]

Because `Bu=ga` and `C=gc` with squarefree `g`, such a `p` is an exact one-copy common prime absorbed into `g`. On the coherent branch it is coprime to `q0`. In the `r_g=1` state, `q0|c`, so `q0D_+|C`; in the `r_g=2` state one similarly has `q0D_+|2C`.

These are useful exact divisibility facts, but they are **upper bounds only by the macroscopic target scale**, not by `Q_R`. They do not imply (660.11) or (660.17).

Thus the exact `q0/B/u` anatomy sharpens the identity of the escaping products but does not currently recover uniqueness.

## T10. Finite exact diagnostics

A task-owned Local Shell Python diagnostic (temporary script outside the Goldbach workspace) checked the local congruence classification for squarefree `g<=210`, coprime `1<=a,c<=30`:

```text
local mask classification exact checks: 128205 PASS
{'a': 17744, 'c': 17744, 'danger_odd': 84665, 'danger_2': 8052}
```

It also checked sample safe/escape conductor partitions. These computations validate the elementary residue bookkeeping only; they do not prove any zero-free theorem.

## T11. Claim classification

- prime-by-prime mask trichotomy: **proved_lemma**;
- full primitive-conductor formula `cond(chi psi_d)=q0 d`: **proved_lemma** on the coherent H4 branch;
- dangerous odd primes coprime to `q0`: **proved_lemma** from `r_g in {1,2}`;
- only quadratic auxiliary products can create new real exceptional directions: **proved_lemma**;
- safe-window uniqueness for `q0d<=Q_R`: **literature-dependent proved application** of Guo/KMT/Landau--Page source window;
- uniqueness for escaping products `q0d>Q_R`: **open**;
- sufficiency of `R^{-kappa} log D_max ->0`: **proved source-interface lemma** from the same Landau--Page inclusion calculation;
- assertion that existing `N^{o(1)}` H4 bounds imply that condition: **refuted as an inference / not supplied by ancestry**;
- Route303 first source gap: **not closed, but reduced exactly to the escaping quadratic-product family**;
- H4: **OPEN**;
- Goldbach: **OPEN**.

No Lean/lake and no push were used.

## Finalization evidence

- `RESULT.md` was frozen read-only after the mathematical audit; no post-freeze mathematical edits were made.
- Frozen `RESULT.md` SHA-256: `d40a14fdc9e50ee7a18eaed5d1a9f85286b8dc67a0194860afc109f49fb0528d`.
- Freeze verification recomputed the same SHA-256 before and after setting the Windows read-only bit.
- Final checks below were performed only after the freeze: secret scan, write-scope validation, durable-child completion, and logical-session shutdown.
