# G636 TRACE — blind hostile duplicate of integrated H4 h_tau(1) face deletion

Date: 2026-08-31
Durable child: `goldbach-g636-260831`
Logical session: `s_60938513efeb001b36019f37`
Owned write scope: `outputs/G636/` only.
No Lean/lake. No push.

## T00 — task, protocol, durable binding

Read `tasks/G636.md` and `00_RESEARCH_PROTOCOL.md` first. The task requires a strict blind duplicate of G629 before a provisional freeze.

Bound the durable child successfully:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g636-260831 --session-id s_60938513efeb001b36019f37
```

The binding returned:

`goldbach-g636-260831 session=s_60938513efeb001b36019f37`.

Created a Goal plan with four stages: source/blind setup, independent derivation + target comparison, child-owned artifacts, and freeze/hash/scope/durable completion.

## T01 — strict blind source set

Before the provisional freeze, did **not** read G629, Route294, Route298, or target-derived synthesis.

Read only the allowed hostile-certified ancestry and pre-target exact physical ratio-Fourier definitions:

- Routes261, 278, 287;
- Routes250/251 as earlier hostile-certified H4 coordinate context;
- G552 for the exact physical factor cell and ratio-Mellin interface;
- G567 for `P_1^(tau)=Lambda_tau*h_tau`;
- G595 for the exact Fourier convention and punctured central/tail architecture;
- G609 for the repaired mixed `(m,z)` seminorm/one-count ledger;
- G612 for the pointwise tau-gauge warning and target-gcd anatomy.

No target result was opened during this stage.

## T02 — independent physical-coordinate derivation

Start on a surviving Route261 heavy row:

```text
q = g a,
C = g c,
m_phys = C-qn = g M,
(a,c)=1.
```

On the nonzero branch Route261 gives

```text
P_q^(tau)(gM)
 = mu(g) g^(-i tau) P_1^(tau)(M)
```

with the exact squarefree/coprimality indicators retained. In factor variables this is

```text
E_phys = g E',
k E' = M.
```

For one physical factor cell set

```text
m_phys = k E_phys,
z_phys = log(k/E_phys),
F_{xi,m_phys}(z_phys) = cell profile,
```

with Fourier convention

```text
Fhat(tau) = (2pi)^(-1) int F(z)e^(-i tau z) dz,
F(z) = int Fhat(tau)e^(i tau z) dtau.
```

Now use the exact primitive divisor identity (equivalently the reindexed `Lambda_tau*h_tau` convolution)

```text
P_1^(tau)(M)
 = sum_{r|M} mu(r) log(M/r) (M/r^2)^(i tau).
```

Therefore the **full physical integrated cell** is exactly

```text
I_cell(gM)
 = mu(g) sum_{r|M} mu(r) log(M/r)
   F_{xi,gM}( log(M/(g r^2)) ).
```

Because `(M,g)=1` on the Route261 surviving branch, `mu(g)mu(r)=mu(gr)`. Solving

```text
k E_phys = gM,
k/E_phys = M/(g r^2)
```

gives uniquely

```text
k = M/r,
E_phys = g r.
```

Hence the ratio-Fourier integral really reconstructs the original physical divisor lattice, but the primitive convolution divisor `r` maps to the original divisor

```text
E_phys = g r,
```
not to `E_phys=r` unless `g=1`.

### h_tau(1) face

The pointwise `h_tau(1)=1` term is

```text
Lambda(M) M^(i tau).
```

After the Route261 phase and the actual physical Fourier integral it becomes exactly

```text
mu(g) Lambda(M) F_{xi,gM}( log(M/g) ).
```

The evaluation point solves

```text
k E_phys = gM,
k/E_phys = M/g,
```

hence

```text
k=M,
E_phys=g.
```

Equivalently, in the primitive post-collapse divisor coordinate,

```text
E' = 1.
```

This was the central blind discovery.

## T03 — support exclusion on maintained balanced hard Type II

Route278/287 maintained hard Type-II notation uses the **post-collapse primitive divisor** (usually renamed `E`) on a dyadic support

```text
E' ~ E0,
E0 > Y^(1/2) log^(-B) N
```

on the strict hard side of the root-minus-log Type-I gate. Since Y is macroscopic, the compact support is disjoint from `E'=1` for all sufficiently large N.

Thus the full-line integrated h1 face is **exactly zero cellwise**. In original physical variables this says the cell support is disjoint from the boundary state `E_phys=g`.

This uses no Möbius cancellation and no cross-cell cancellation.

## T04 — direct central/tail restoration for h1

The actual maintained theorem uses only the punctured band

```text
L^(-J) <= |tau| <= L^D.
```

Do not infer the h1 middle-band estimate merely from the full-projector Route278 error; bound the h1 omitted pieces directly.

From G609's hostile-certified mixed localizer ledger,

```text
|Fhat_{xi,m}(tau)| <= L^C0,
|Fhat_{xi,m}(tau)| <= L^CR (1+|tau|)^(-R)
```

for fixed seminorm orders, uniformly in the physical product variable and outer state.

The h1 amplitude has only `Lambda(M)<=log M`, while `g^(-i tau)` has modulus one. The exact physical one-count restoration is fixed-polylog.

Hence the central window contributes

```text
<< XY L^(C*-J)
```

(up to one harmless log from Lambda), so choose J with enough spare logarithms.

The far tail contributes

```text
<< XY L^(C_R+1-D(R-1)+C*)
```

for fixed large R,D.

Thus both are `O_A(XY L^-A)` for every requested A. Since the full-line hard-cell h1 face is exactly zero,

```text
h1_punctured = -h1_central - h1_tail
             = O_A(XY L^-A).
```

This proves the integrated punctured-band component deletion independently.

## T05 — target-gcd descent compatibility

Route287 begins from the primitive row

```text
k E' + a n = c
```

and defines

```text
d=(E',c),
e=(k,c/d).
```

The integrated h1 state has `E'=1`, so `d=1`. The second gcd `e` may be nontrivial, but the descendant divisor remains `E_1=1`; target-gcd descent cannot turn this boundary state into a balanced root-scale Type-II state.

Therefore the h1 deletion is upstream of and independent of the post-descent `d/e` gate.

## T06 — blind provisional freeze

Wrote `outputs/G636/PROVISIONAL.md` before opening G629 or its derived routes.

Frozen read-only SHA-256:

`dc54a3a6efd75a3cee99e34bf0c7f5e83f0da23f610d770bf01be1b81c3e616e`.

Stored in `PROVISIONAL.sha256` and recomputed after freezing.

Only after this point was the blindness fence lifted.

## T07 — post-freeze comparison with G629 / Route294 / Route298

Opened G629 RESULT/TRACE and Route294/298 after the provisional was frozen.

### Core comparison: PASS

G629 independently proves in the normalized primitive coordinate

```text
int Fhat_m(tau) P_1^(tau)(m) dtau
 = sum_{r|m} mu(r)log(m/r) F_m(log(m/r^2)).
```

and identifies its h1 term as `Lambda(m)F_m(log m)`, hence primitive divisor `E'=1`. This agrees exactly with the blind G636 derivation after setting `g=1` / working post-collapse.

The balanced hard-cell support exclusion and the direct central/tail restoration also agree.

### Repair 1 — original physical divisor coordinate

G629/Route294 repeatedly describe this as the **physical divisor state `E=1`**. That wording is safe only after the Route261 primitive collapse has renamed `E'` as `E`.

In the original pre-collapse H4 divisor variable the exact statement is

```text
h_tau(1) -> E_phys = g = (Bu,C).
```

More generally

```text
primitive convolution divisor r -> E_phys = g r.
```

On the clean `g=1` branch the two formulations coincide. The component deletion survives; the parent statement needs the coordinate repair.

### Repair 2 — post-descent Type-I re-entry status

G629 Section 1.1 accepts the `d/e` Möbius-BV gate unconditionally using bare Möbius progression BV. Hostile-certified Route287, which G636 is instructed to treat as the maintained starting point, later repairs this: every descendant carries

```text
mu(n2) 1_(n2,c)=1,
```

and the printed theorem does not state the needed target-uniform sieved-Möbius BV estimate. Thus the post-descent `d/e` gate is **conditional**, not maintained unconditional input.

This does not affect the h1 deletion, which uses only the pre-descent hard Type-II support `E'>>1` plus exact Fourier integration.

## T08 — diagnostic finite checker

Created `outputs/G636/CHECKER.py`.

It verifies for finite `g,M,r` states that

```text
k=M/r,
E_phys=g r,
k E_phys=gM,
log(k/E_phys)=log(M/(g r^2)),
```

and in particular the h1 state `r=1` gives `E_phys=g`. It also checks that the primitive h1 divisor `E'=1` always has first target gcd `d=(E',c)=1`.

Output:

```text
PASS physical projection / gcd checks=6754
h_tau(1): primitive E'=1, original physical E=g
```

Finite diagnostics are not used as proof.

## T09 — final classification before freeze

Hostile duplicate verdict:

```text
PASS CORE / REPAIR PARENT WORDING AND FRONTIER ATTACHMENT.
```

Promotable core:

```text
On every maintained balanced hard Type-II physical cell,
the full integrated h_tau(1) face is exactly absent;
after central/tail restoration its punctured-band contribution is
O_A(XY log^-A N).
```

Required parent repair:

```text
primitive E'=1 <=> original physical E=(Bu,C), not universally E_phys=1.
```

Required frontier repair:

```text
do not re-promote G629's unconditional post-descent d/e BV gate;
Route287 keeps it conditional.
```

No whole H4 claim. Goldbach remains OPEN.

Freeze/hash/scope/completion evidence is appended only after RESULT is frozen; RESULT will not be modified after hashing.

## T10 — freeze/hash/scope validation

`RESULT.md` was frozen read-only and will not be modified after this point.

Final RESULT SHA-256:

`ab818f409c2fd1bb44c55da46d943a223059c57734b255d95b7379e895bf32e4`.

The digest was persisted in `RESULT.sha256` and recomputed successfully after freezing. `PROVISIONAL.md` remains read-only at SHA-256 `dc54a3a6efd75a3cee99e34bf0c7f5e83f0da23f610d770bf01be1b81c3e616e`.

Scoped `git diff --check -- outputs/G636` is clean. Scoped Git status shows only the new `outputs/G636/` tree. The child-owned tree contains exactly `CHECKER.py`, `PROVISIONAL.md`, `PROVISIONAL.sha256`, `RESULT.md`, `RESULT.sha256`, `SOURCE_AUDIT.md`, and `TRACE.md`. Secret scan returned no findings.

No Lean/lake command was run. No push/reset/rebase/clean was performed.

## T11 — durable completion

`lws child-complete` succeeded for `goldbach-g636-260831` with completion ref

`sha256:ab818f409c2fd1bb44c55da46d943a223059c57734b255d95b7379e895bf32e4`.

Durable status: `completed`.

Frozen `RESULT.md` was not modified after hashing.
