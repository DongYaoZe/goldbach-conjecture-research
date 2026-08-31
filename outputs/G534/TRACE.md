# G534 TRACE — M2 h-Poisson nonresonant incidence attack

Date: 2026-08-31
Durable child: `goldbach-g534-260831`
Logical session: `s_9f5d3f999b92403454471206`
Run: `r_02fbf316fd09e43d0747b86f`

## T00 — startup / task recovery / binding

Started a new Local Shell MCP durable logical session in Goal mode and a five-step plan. `tasks/G534.md` contains the same embedded-NUL/UTF-8-BOM pathology seen in some recent packets, so the normal text reader classified it as binary. I decoded its bytes read-only as UTF-8 and did not modify the task packet.

Recovered task goal:

- start from hostile-certified G493/G515;
- attack the exact nonresonant incidence `p|Nr-kd(d+qr)`;
- retain both Möbius factors and short `r,k` families;
- seek an additional `H N^eta` energy gain over `P Q H L^2`, or an equivalent removal of the final `sqrt(H)`;
- test alternative divisor switching, polynomial prime-divisor distribution, shifted Möbius, bilinear/spectral incidence, joint `q/r/k` averaging;
- keep `F=0` separate because it is already power-small.

The durable child record already existed as `goldbach-g534-260831`. This was confirmed when a defensive `child-create` probe was rejected with `child_task_id already exists without this dispatch contract`. The existing child was then bound successfully:

```text
goldbach-g534-260831 session=s_9f5d3f999b92403454471206
```

No Lean/lake. No push. All G534 writes are confined to `outputs/G534`.

## T01 — certified proof base

Read directly:

- G493 RESULT/TRACE;
- G515 RESULT/TRACE;
- G516 RESULT/TRACE as the closest earlier attack on the same incidence;
- Route225 current M2 incidence/proper-projector frontier;
- G473 RESULT for the already-completed Pascadi normalization audit.

Source hashes:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
E7016B79FFBE4CB49512553E8C0D0D6369502F2D45C01EC22CB75ED136F5737D  tasks/G534.md
190070563F96A7A44C7508088FE54B576E0339BFDAE746D64EC697E37AEEFA20  outputs/G493/RESULT.md
E3A68DECB760D42152112703C3E78C6CBE381B463EC562ECDC7C60B558A9EFAC  outputs/G493/TRACE.md
012C64B242DF9609F96BC184C511EEC8DE9B02EFABD838F6C5AEE9013782E6F8  outputs/G515/RESULT.md
C1AEF600968EBFF3AABF76CF4206E1DE449FBC9A9ED3926C5A7C19B9F4B55B88  outputs/G515/TRACE.md
CE944884070BA63EA88E339DC58AB37466D4286EEC625DC6B195DA2AE51A0CFF  outputs/G516/RESULT.md
95FB0049BD849BA6565EA4CCA14A64525910E0EDD5635FB9BE4082D0439B1766  outputs/G473/RESULT.md
971EDAED58C2C0F6637CD5D6500F9B44E090A73644613CE5E50680AB3A52276B  synthesis/PARENT_ROUTE_225_M2_incidence_proper_projector_and_mixed_variance_frontier.md
```

Inherited exact geometry:

```text
4/7 < beta < 7/12
Q=N^(1/2)
P=N^(beta/2)
H=N^(beta-1/2)
L=Q/P=P/H
P^2=QH
P=HL
Q=PL
```

Inherited live nonresonant object:

```text
F = N r - k d(d+qr) != 0
p | F
p,q ~ P prime
d ~ Q
0<|r|,|k| << L
coefficient mu(d) mu(d+qr)
weight H * What(Hk/p)
```

G493/G515 absolute energy: `P Q H L^2 N^o(1)`.
Required new energy bound: `P Q L^2 N^(-eta)`.
F=0: power-small after G515 refinement, so not reopened.

## T02 — dyadic local pruning

Let `|r|~R`, `|k|~K`. The same proof as G493 gives, for F!=0,

```text
E(R,K) << P Q H R K N^o(1).
```

Thus any box with

```text
R K <= L^2/(H N^eta)
```

already satisfies the desired `P Q L^2 N^(-eta+o(1))` scale.

This removes a large low-product region. A live box must satisfy `RK` at least about `L^2/H`; since each factor is at most L, each live direction is at least about `L/H` up to strict margin.

This is a genuine partial deletion and was retained in RESULT.

## T03 — exact common-prime compression

Define

```text
u=qk
v=qr.
```

Multiplying the incidence by q modulo p gives exactly

```text
qF = Nv - u d(d+v)
p | F  <=>  p | Nv-u d(d+v)
```

because p and q are distinct prime variables on the primitive packet. The signed coefficient becomes

```text
mu(d) mu(d+v).
```

Thus q is removed from both the shifted Möbius factor and the polynomial incidence.

What remembers q is the joint divisibility

```text
q | u, q | v, q~P,
k=u/q, r=v/q.
```

Uniqueness guardrail: `|u|,|v| << qL N^eps = Q N^eps`, while `P^2/Q=H`. On a compact M2 strip choose eps below the fixed exponent of H. Then `|u|,|v|<P^2`. Two distinct primes q1,q2~P cannot both divide a nonzero u and v because q1 q2 >= P^2.

A finite dependency-free Python guardrail checked the corresponding elementary uniqueness statement for several small P values and all tested u below P^2. The proof is the product-size argument above, not the finite test.

Interpretation: G534 turns `(q,r,k)` into a `(u,v)` box with a unique large-common-prime projector plus a second prime-divisor projector in p. Ambient power count is unchanged, so no free H gain appears.

## T04 — complete one-variable switch ledger

I tested every obvious variable rather than only p.

### p
Fix q,d,r,k; nonzero F has N^o(1) primes p~P. Count `H P Q L^2`.

### q
Modulo p,

```text
r(N-kdq)=kd^2.
```

For fixed p,d,r,k, q occupies one residue modulo p because kdr is a unit. Since q and p have comparable dyadic lengths, O(1) candidates. Count `H P Q L^2`.

### d
For fixed p,q,r,k,

```text
k d^2+kqr d-Nr = 0 mod p.
```

At most two residue roots, each with Q/P=L physical lifts. Count `H P^2 L^3 = H P Q L^2`.

### r
For fixed p,q,d,k, the coefficient N-kdq cannot vanish on a solution: if it did, the equation would force kd^2=0 mod p, contradicting unit support. Hence one residue r mod p, and since L<p at most one physical r. Count `H P^2 Q L`, which is H times worse because P/L=H.

### k
D=d(d+qr) is a p-unit, so k is unique modulo p; short interval gives at most one. Same `H P^2 Q L`, H worse.

Conclusion: p/q/d tie at the G493 scale; r/k are H worse. There is no second independent single-variable switch that can manufacture the missing H.

## T05 — quotient/factor-pair switch

On F!=0 set `F=pt`, e=d+qr. Then

```text
qpt=N(e-d)-kqde.
```

Multiplying by kq and rearranging gives the exact identity

```text
(N-kqd)(N+kqe)=N^2+k p q^2 t.
```

Finite random-integer checks (10,000 cases for the underlying algebra, including all cases where p|F in the random sample) passed.

The quotient range is

```text
T ~ NL/P = N/H = Q L^2.
```

Fixing p,q,k,t makes the RHS fixed and factor-pair multiplicity N^o(1), but the family count is

```text
H * P^2 * L * (N/H) = P^2 L N,
```

which is Q times the current G493 bound. This exact identity is therefore structurally interesting but quantitatively a no-go.

## T06 — zero additive mode and generic bilinear benchmark

Additive detection:

```text
1_{kD=Nr mod p}=(1/p) sum_{a mod p} e_p(a(kD-Nr)).
```

On a separated nonzero h packet, the a=0 k-sum is

```text
(H/p) sum_k What(Hk/p) = sum_n W(np/H)=sum_n W(nL).
```

For compact dyadic W supported away from 0, this is exactly zero for sufficiently large L. Under an equivalent Schwartz implementation it is arbitrary-power small. Hence no principal additive main term was dropped.

For a!=0, G516's exact Fourier reversal applies and recovers the physical G475 h-reciprocal packet.

For an optimistic local bilinear benchmark, with p,q,d,a fixed the phase in r,k is

```text
e_p(a q d r k + a d^2 k - a N r).
```

Standard arbitrary-coefficient bilinear orthogonality gives at best `L sqrt(P)` against `L^2`, hence saving `L/sqrt(P)`.

Write H=P^theta, L=P^ell with

```text
theta=2-1/beta in (1/4,2/7)
ell=1/beta-1=1-theta.
```

Then

```text
L/sqrt(P)=P^(1/2-theta) < P^theta=H
```

because `2theta-1/2>0` in the strict strip. A rational checker evaluated 1,999 interior beta cells and verified the exact inequalities, with the deficit tending to zero only as beta approaches the excluded 4/7 endpoint.

This is an optimistic no-go: actual restoration over nonzero additive frequencies is no better.

## T07 — current literature audit (fresh as of 2026-08-31)

Fresh web checks were used only to verify present theorem interfaces; no web statement is treated as a proof of a new G534 estimate.

1. Tao--Teravainen, `Quantitative correlations and some problems on prime factors of consecutive integers`, arXiv:2512.01739 (v2 Apr 2026): abstract states the general quantitative two-point multiplicative correlation has a small power of logarithm saving. This is not a fixed N-power H and does not include G534's two varying prime projectors.
2. Helfgott--Radziwill, `Expansion, divisibility and parity`, arXiv:2103.06853: divisibility graph spectral theorem has the prime-range condition `log H <= (log N)^(1/2-eps)` (notation of that paper). G534 has p,q=P=N^(beta/2), so this range does not apply. IAS descriptions of Pilatte's extension report log-power improvements, still not an N-power H gain.
3. Pascadi, `Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums`, arXiv:2511.08445, GAFA published 21 Aug 2026: real power savings for complete Kloosterman bilinear forms, up to c^(-1/12) in favorable balanced composite settings. The G534 sparse-incidence coordinate has no complete Kloosterman sum, and G516 additive completion reverses to G475. G473 already performed the inherited normalization audit and found no recovered sqrt(H).
4. Blomer--Pascadi, arXiv:2607.24311: genuine fixed-modulus Kloosterman improvement, same completion-interface mismatch.
5. Dong--Robles--Zeindler, arXiv:2601.00292: current metadata includes the authors' note that a missed L^2 factor invalidates the claimed improved bound. It is not used.
6. Banks--Shparlinski 2026: retained as prior G516 evidence that multivariable Möbius estimates do not presently solve the binary analogue.
7. Blomer's publication page lists a preprint `Pair correlation for modular inverses`, but no theorem statement/public arXiv entry was available through the checked index; it is not used as an input.

Literature conclusion: no current theorem in the requested families supplies the exact H N^eta signed gain.

## T08 — computational guardrails

A dependency-free Python script, run ephemerally and not persisted in outputs/G534, verified:

- 1,999 exact rational beta cells:
  - theta+ell=1;
  - 1/4<theta<2/7;
  - 5/7<ell<3/4;
  - ell-1/2<theta;
  - theta-(ell-1/2)=2theta-1/2>0;
  - P/L=H exponent identity.
- 10,000 random exact integer instances of
  `qF = Nv-u d(d+v)`.
- all sampled divisible cases of the quotient factorization
  `(N-kqd)(N+kqe)=N^2+kpq^2t`.
- finite large-common-prime uniqueness below P^2.

These checks are guardrails only. The displayed algebraic arguments are the proofs.

## T09 — claim classification

Proved in G534:

1. local dyadic absolute bound and low-product deletion;
2. exact u,v common-prime compression;
3. uniqueness of the large q projector on strict support;
4. complete one-variable switch ledger;
5. quotient/factor-pair identity and its Q-loss count;
6. additive zero-mode harmlessness;
7. generic r,k bilinear exponent no-go.

Not proved:

- H N^eta cancellation on the high-high survivor;
- diagonal-sized primitive M2 energy;
- primitive M2 deletion;
- H5 deletion;
- Goldbach.

## T10 — freeze intent

G534 will leave only:

- `outputs/G534/RESULT.md`
- `outputs/G534/TRACE.md`
- `outputs/G534/RESULT.sha256`

RESULT will be frozen read-only after validation, then hashed and durable-completed. TRACE may receive final freeze/completion metadata after RESULT is frozen; RESULT itself will not be modified afterward.

## T11 — frozen RESULT / durable completion

Frozen RESULT SHA-256:

`770BFD37CDF06CFB632CA1CA88EDD19A9B3765D5778B485C0B475B3428C59A69`

`RESULT.md` is read-only and is not modified after freeze. `RESULT.sha256` records the same digest.

Durable completion succeeded:

```json
{
  "child_task_id": "goldbach-g534-260831",
  "durable_task_status": "completed",
  "completion_ref": "outputs/G534/RESULT.md#sha256=770BFD37CDF06CFB632CA1CA88EDD19A9B3765D5778B485C0B475B3428C59A69",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

A final scope/hash/UTF-8/whitespace/secret/read-only validation follows after this append.
