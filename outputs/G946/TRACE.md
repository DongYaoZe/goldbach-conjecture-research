# G946 TRACE — physical determinant-slice restriction theorem attempt

Date: 2026-09-01  
Task: `tasks/G946.md`  
Durable session: `s_e1a5c9c8fe5e2a5f0875771c`

## T01 — task and protocol gate

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G946.md` first.

Guardrails retained:

- one fixed adversarial sufficiently large even Goldbach target;
- target averaging comparison-only;
- exact physical one-count and Mobius/kappa/root-number/sign chronology;
- no sign reuse after positivity;
- external theorems only if primary/current source is read positively;
- no Lean/lake;
- no push;
- writes only under `outputs/G946`;
- self-contained RESULT/TRACE, diagnostics, freeze/hash/scope/secret/durable completion.

Started/resumed durable logical session `s_e1a5c9c8fe5e2a5f0875771c` and installed a Goal plan.

## T02 — frozen dependency gate

Directly read and hash-checked:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
70b43d56f72639e87bc206a9b294da23acea9ec8a94edc37dddfe69d28f4bc2b  tasks/G946.md
c7357c9ca7913102f26e1dcc4796ed1646c02e45d66518d7cb6dfaa37e789c49  outputs/G884/RESULT.md
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449  outputs/G885/RESULT.md
```

All four project RESULT inputs were read-only and their stored `RESULT.sha256` values matched.

G884 supplies the ambient-box codimension-loss warning and asks for a physical determinant-slice theorem.

G836 supplies the exact C4 coordinates

```text
s = sigma_pq + p q (u-t)
z = zeta_pq  + alpha beta p q (t+u).
```

G647 supplies the equivalent reversed-order fixed-target affine determinant geometry

```text
E' q_E - E q_E' = c2 r
```

and an inherited audit showing no currently attached fixed-target growing-coefficient affine-Mobius theorem.

G885 supplies the warning that positive Gram geometry alone is not arithmetic cancellation and should follow, not precede, sign-preserving centering.

## T03 — remove the ambient coefficient box entirely

Consider the fixed determinant equation

```text
a2*b1 - a1*b2 = D.
```

Put `g=gcd(a1,a2)`.  Necessarily `g|D`.

Choose Bezout coefficients `x,y` with

```text
a1*x + a2*y = g.
```

Then one solution is

```text
b10 = y*D/g
b20 = -x*D/g.
```

Subtracting two solutions gives

```text
a2*(b1-b10) = a1*(b2-b20).
```

Since `a1/g` and `a2/g` are coprime, every solution is uniquely

```text
(b1,b2)=(b10,b20)+t*(a1/g,a2/g).
```

This proves that one fixed determinant slice is intrinsically a one-dimensional lattice fiber after fixing slopes.  No ambient `H^4 -> H^3` restriction is necessary.

Status: `proved_lemma`.

## T04 — specialize the slice to literal C4 coordinates

Frozen G836 gives

```text
s = sigma + p*q*(u-t).
```

Fixing `s` forces

```text
h=(s-sigma)/(p*q)
u=t+h.
```

if the congruence is legal; otherwise the slice is empty.

Thus every physical `(t,u)` pair belongs to exactly one determinant/difference slice.  On equal intervals of length `J`, the unmasked slice length is `J-|h|` for `|h|<J`.

This is stronger than a codimension count: it is a one-count-preserving exact physical parameterization.

Status: `proved_lemma`.

## T05 — derive the physical-mass restriction inequality

For each literal physical tuple `x`, write its complete complex contribution as

```text
z_x = epsilon_x * w_x
w_x = |z_x| >= 0
|epsilon_x| <= 1.
```

All Mobius/kappa/root-number/orientation/Fourier phases remain inside `epsilon_x` up to this point.

Group by determinant slice `h`:

```text
M_h = sum_{pi(x)=h} w_x
C_h = sum_{pi(x)=h} z_x
M   = sum_h M_h.
```

Weighted Cauchy gives exactly

```text
|sum_x z_x|^2 <= M * Q_phys
Q_phys = sum_h |C_h|^2 / M_h.
```

A second within-slice Cauchy gives

```text
|C_h|^2 <= M_h^2
```

and hence

```text
Q_phys <= M.
```

No ambient coefficient-box cardinality appears.

This is the requested normalization repair.

Status: `proved_lemma`.

## T06 — exact fixed-log theorem target

The desired aggregate saving follows immediately from

```text
Q_phys <= M * (log N)^(-2 delta)
```

for some fixed `delta>0`, because then

```text
|sum_x z_x| <= M * (log N)^(-delta).
```

This is a physical determinant-slice second-moment theorem with zero ambient-box Cauchy loss.

G946 does not prove this energy deficit.

Status: `OPEN / sharp successor`.

## T07 — coherent saturation no-go

Set all physical phases equal to `1`.  Then on every slice

```text
C_h=M_h,
```

so

```text
Q_phys = sum_h M_h = M
```

and the restriction inequality is saturated.

Deleting a central small-determinant band does not change this conclusion on the surviving slices.  Therefore large determinant / slice geometry alone cannot create any fixed negative logarithm.

This does not claim the true Mobius packet is coherent; it proves that a geometry-only restriction theorem cannot be the missing input.

Status: `proved no-go for geometry-only gain`.

## T08 — literal C4 arithmetic on one slice

Write

```text
F(t)=mu(A_t) mu(C_t)
G(u)=mu(B_u) mu(D_u).
```

On `u=t+h`, the determinant-slice correlation is

```text
C_h = sum_t F(t) G(t+h) K_phys_h(t).
```

Expanding `|C_h|^2` gives two copies of the four physical Mobius signs, hence generically an eight-Mobius fixed-target off-diagonal correlation in `(t,t',h)`.

This is chronologically legal because the signs are not reused after the square is formed; they live inside that one second moment.

Status: `proved exact expansion`.

## T09 — diagonal accounting

In the unweighted `J x J` model, a slice has length

```text
n_h=J-|h|.
```

The `t=t'` diagonal contribution to `|C_h|^2/n_h` is `1` when all four arguments are on squarefree support and unit weights are used.  Summing over `O(J)` slices gives only `O(J)` diagonal mass, whereas the full physical pair mass is `J^2`.

Thus the direct physical second moment is not blocked by its diagonal.  The genuinely hard part is the off-diagonal eight-sign covariance.

This is an important distinction from the coherent comparison sequence, where the off-diagonal terms align and saturate `Q_phys=M`.

## T10 — literature posture

No external theorem is used positively for a G946 saving.

Frozen G647 is used only as inherited evidence/comparison for existing primary-source theorem mismatches.  G946 does not re-promote those external claims or assert an impossibility theorem about future literature.

Therefore no new web/source theorem attachment is required for the proved G946 lemmas.

## T11 — diagnostics

Created `outputs/G946/checker.py` and ran it successfully.

Final output:

```text
PASS determinant-slice one-dimensional fiber parameterization cases=3934
PASS C4 fixed-determinant slices are exact u=t+h fibers pairs=31609
PASS physical-mass restriction inequality; coherent data saturate the trivial bound
PASS macroscopic-determinant deletion alone gives no restriction-energy saving
PASS literal slice second moment expands to the expected eight-sign correlation
ALL_G946_DIAGNOSTIC_CHECKS_PASSED
```

Finite checks are diagnostic only; all promoted claims have direct proofs in RESULT.

## T12 — final theorem target

The successor theorem is the physical normalized energy deficit

```text
Q_phys(d,e) << M(d,e) * L^(-2 delta)
```

uniformly at the fixed adversarial target, or an exact aggregate version over the hard outer states with the same physical normalization.

A more structured version may first subtract an explicit coherent slice main term, prove that main term cancels using still-unspent outer physical signs, and only then apply a positive Gram/restriction theorem to the centered remainder.

This route removes G884's ambient half-power loss but does not yet supply arithmetic cancellation.

## T13 — status before freeze

Mathematical verdict:

```text
NEW exact determinant-fiber parameterization: PROVED
NEW physical-mass restriction inequality: PROVED
ambient-box half-power loss: REMOVED by direct disintegration
fixed-log physical energy deficit: OPEN
H4: OPEN
binary Goldbach: OPEN
```

Final freeze/hash/scope/secret/durable completion is recorded after validation.  RESULT is not to be edited after freeze.

## T14 — final freeze and completion checks

`RESULT.md` was frozen read-only and hashed as

```text
7092ebf126929be91074d7061a58f717dcef5b1e0d154b4dd3d7bdb94bdb16f6  RESULT.md
```

`RESULT.sha256` was written with that digest.  Post-write diagnostics, `git diff --check -- outputs/G946`, read-only verification, hash re-verification, and secret scan were required before durable completion.

Final mathematical status remains unchanged: the physical restriction normalization is proved, the fixed-log energy deficit is open, H4 is open, and binary Goldbach is open.
