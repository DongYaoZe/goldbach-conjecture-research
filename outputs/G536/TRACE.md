# G536 TRACE — M2 proper primitive-projector correction attack

Date: 2026-08-31  
Durable child: `goldbach-g536-260831`  
Logical session: `s_3a52cca1d553367772faf9ba`  
Run: `r_6cff450ff5009d641a4213d5`

Owned write scope: `outputs/G536/` only. No Lean/lake. No push.

## T00 — task, protocol, durable binding

Read `tasks/G536.md` and `00_RESEARCH_PROTOCOL.md` before substantive work. Exact durable record was located in the LWS registry and bound successfully:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g536-260831 --session-id s_3a52cca1d553367772faf9ba
```

Task target: attack the signed proper primitive-projector correction, retaining `1/phi(m)`, reciprocal modulus `q/m`, semiprime product, material frequency, fixed adversarial `N`, and `mu(q)`.

## T01 — independent coordinate derivation before sibling comparison

Before opening G517 RESULT/TRACE, re-derived the exact full-vs-primitive Gauss identity.

For squarefree `r`, primitive Gauss orthogonality gives

```text
K_r(A,B)/phi(r)
 = sum_{t|r} phi(t)^(-1) e_{r/t}(B inverse(tA)).
```

For physical squarefree `q=rs`, insert this into the linear conductor-lift sum and change variables `q=s d t`, `m=s t`. The lift-weight transform is

```text
L_omega(q;a,b)
 = mu(q) sum_{m|q} [sum_{s|m} omega(s)mu(s)]/phi(m)
   * e_{q/m}(b inverse(ma)).
```

Hence all lifts recover the physical `m=1` kernel, while all `s>1` lifts equal the negative `m>1` proper projector. This independent derivation was reported into the durable session before G517 was opened.

## T02 — post-derivation project cross-check

Read Parent Routes201, 204, 206, 218, 225, 227, then G517/G463/G478. The independent formula agrees exactly with G517's cross-lift theorem and Route225 equation (225.4).

G517 also supplies the exact hostile atom

```text
q=3p, s=3:
L = -1/2 e_p(b inverse(3a)) - 1/[2(p-1)].
```

This confirms that a fixed quotient is constant-strength and that the nonprimitive target has no primitive `m=1` face.

## T03 — first estimates: trivial and direct reciprocal literature

For dyadic `m~M`, `d~Q/M`, the absolute incidence envelope is

```text
C_abs(M) << (Q/M) * H * U * N^o(1)
         = Q^2 H^2 M^-1 N^o(1).
```

Thus `M` above `H` by sufficient logarithms is already arbitrary-log negligible. This alone leaves all small quotient blocks.

Re-read G423/G406 source ledgers. Direct Fouvry–Shparlinski, Shparlinski two-prime fixed-modulus, Bourgain–Garaev, Baker/Irving, Bettin–Chandee/Wright and complete-Kloosterman interfaces do not delete a fixed quotient; a fixed cofactor changes no `N` exponent.

## T04 — new quotient-block character compression

Key improvement: do **not** freeze individual `m` and triangle-sum them. Group `v=m u` over the whole dyadic `m~M` block first.

The coefficient

```text
c_M(v) = sum_{m u=v, m~M, u=p1p2~U} mu(m)/phi(m) c(u)
```

has

```text
sum_v |c_M(v)|^2 << (U/M) N^o(1).
```

Reason: representation multiplicity is divisor-bounded and

```text
sum_{m~M} 1/phi(m)^2 << M^-1 N^o(1).
```

Expand the reciprocal phase modulo `d` into all characters. With `D=Q/M`:

```text
H-energy << (D^2+H)H N^o(1)
V-energy << (D^2+MU)(U/M) N^o(1).
```

For `M<=H log^K N`,

```text
MU/D^2 = M^3 H/Q <= H^4/Q * log^(3K)N.
```

At beta=7/12, `H^4/Q=N^-1/6`; below the endpoint the margin is larger. Thus `D^2` dominates both energies with a fixed power margin.

The normalized Gauss coefficient contributes `D^-1/2+o(1)`. Cauchy then yields

```text
C(M)
 << D^-1/2 * (D^2 H)^1/2 * (D^2 U/M)^1/2
 = D^(3/2) sqrt(HU/M)
 = Q^2 H / M^2 * N^o(1).
```

This is the central G536 component theorem.

## T05 — global m-tail assembly

After the Route125 `H^-1` prefactor, the new block bound is

```text
physical C(M) << N M^-2 N^o(1).
```

Choose `B=B(A)` beyond all fixed logarithmic localizer costs. Dyadically sum this for

```text
log^B N < M <= H log^K N.
```

The `M^-2` dyadic tail is arbitrary-log small. For `M>=H log^K N`, the direct absolute bound is arbitrary-log small. Pick `K` large enough that the two regimes overlap.

Conclusion:

```text
all literal proper projector quotients m>log^B N
are O_A(Q^2 H log^-A N) before normalization.
```

This is a direct projector-variable compression; it is stronger in anatomy than Route206's lift compression, whose truncated divisor selector can still touch large `m` with a small divisor.

## T06 — fixed/polylog survivor

For fixed `m0`, the new estimate is only a constant fraction of the critical `Q^2H` scale. Summing all `m<=Y` in one positive energy also gives no asymptotic gain because the reciprocal-square totient mass is dominated by the first fixed quotients.

The hostile `N=2^k`, `m=3`, `q=3p` family remains. On prime `p`, `mu(3p)=+1` is constant. Thus neither coefficient decay, projector rank nor random `mu(q)` can be the complete cancellation source.

Conductor reciprocity was checked:

```text
e_d(b inverse(ma))
 = e_q(b inverse(a)) * e_m(-b inverse(a) inverse(d)), q=dm.
```

The small-m phase is not independently summable; it reconstructs the original lower-modulus phase together with the physical q-phase.

## T07 — exact checker

Created `outputs/G536/CHECKER.py`. It independently checks:

- nonprimitive lift sum = negative proper projector on squarefree composite moduli;
- exact `q=3p,s=3` atom;
- M2 exponent identities `H^4/Q` and the direct-FS comparison margins.

The checker is finite algebra/exponent verification, not an analytic proof of the large-sieve estimate.

## T08 — final theorem statement

Proved component:

```text
for every A there is B(A) such that m>log^B N
in the proper projector is arbitrary-log negligible.
```

Open remainder:

```text
2 <= m <= log^B N,
```
with all exact signs, material `h`, semiprime product, and fixed target retained. An arbitrary-log theorem for this small-m aggregate would delete all nonprimitive `s>1` lifts by G517/Route225, but not the primitive face.

No whole M2 deletion and no Goldbach closure.

Freeze/hash/scope/completion evidence is appended only in TRACE after RESULT is frozen; RESULT will not be modified after hashing.

## T09 — freeze/hash/scope validation

Final checker output:

```text
ALL G536 EXACT CHECKS PASSED
projector reassembly checks: 603
max complex error: 2.222e-16
large-sieve block identity: D=Q/M, U=QH => D^(3/2)*sqrt(HU/M)=Q^2 H/M^2
dangerous fixed atom: q=3p,s=3 has leading coefficient 1/2
```

`RESULT.md` was frozen read-only at SHA-256

`1a56250153968047fea47fb3564ed60ff1c9ba6a0631aff4a5e7cca37876c48d`.

The digest is stored in `RESULT.sha256` and was recomputed successfully after freezing. Scoped `git diff --check -- outputs/G536` is clean; scoped status contains only the new `outputs/G536/` tree. Simple secret scan returned `NO_FINDINGS`. No Lean/lake command was run. No push/reset/rebase/clean was performed.

## T10 — durable completion

`lws child-complete` succeeded for `goldbach-g536-260831` with:

- durable status: `completed`;
- completion ref: `sha256:1a56250153968047fea47fb3564ed60ff1c9ba6a0631aff4a5e7cca37876c48d`;
- generation: `0`;
- protocol revision: `1`;
- legacy state: `COMPLETED`.

Frozen `RESULT.md` was not modified after hashing.
