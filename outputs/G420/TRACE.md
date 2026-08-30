# G420 TRACE — H4 populated large-E Möbius progression theorem search

Date: 2026-08-30
Role: research / theorem-interface search
Write scope: `outputs/G420/` only.

## Durable session

Fresh Goal-mode logical session: `s_85dc0f735837d35bc70f939f`.
Bound durable child: `goldbach-g420-260830`.

## Task / protocol

- `tasks/G420.md`, SHA-256 `29ddf1cc268158cb56d2ec3f1dbd6198b1e06966efb08a16c2c85bb12f105dea`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

No Lean/lake command. No push. No independent-duplicate sibling RESULT/TRACE was used.

## Project sources read independently

- Route171 `PARENT_ROUTE_171_hostile_certified_H4_reduced_E_collar.md`, SHA-256 `2bf22971fe80ed61bdd31caecd7dc89fb80f4ec83327c1be651b8c1bc1eaaaef` — hostile-certified reduced-E normalization and small-E collar.
- Route159, SHA-256 `d8901397d32dea5ffdba4382b872fe63ed442905cf11f51ec712ec36343516e9` — higher pivotal-prime-power deletion.
- Route163, SHA-256 `43218c3a03318ccef05663dcb135144d3d05df875f06e7e32d56fa709b7d02e6` — earlier coprime complementary-modulus collar.
- Route164, SHA-256 `01177a41e8a825d7fcf3eecad5129c4b50245daadd89cbc8e06b08e5101795ae` — provenance for reduced-E normalization before hostile promotion.
- Route165, SHA-256 `daf49a971590105b38a3770ee0ffbb9db52217554a250c0ecbc41f956b747f91` — prior H4/H5 map.
- Route168, SHA-256 `61432c9e2a3699c449a54ff4c12de47c996a3eb0988d512795e2cbb6002bd27c` — merged map.
- Route172, SHA-256 `3f063385fe5e3b10ce74299bc5dc0cfd8908f5058637687d9a65c59b232ae98d` — current Wave10 checklist; not used as a theorem.
- `outputs/G398/RESULT.md`, SHA-256 `4b1f414cbfcf852d96592a04517a869c9e626b2697a99a67fc58984c3d94a721` — cited provenance behind Route171, read only to reconstruct the exact normalized equation / outer-family ledger. G398 is not an independent duplicate of G420.

## Primary-source audit

### Murty–Vatwani / Siebert–Wolke Möbius BV

Local PDF: `literature/murty_vatwani_chowla.pdf`, SHA-256
`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.
Extracted text SHA-256
`3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

Murty–Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), Proposition 3, printed p.115, reproducing Siebert–Wolke Corollary 1:

for every fixed `A>0` there exists `B=B(A)>0` such that

`sum_{q<=x^(1/2)/(log x)^B} max_{a (mod q)} max_{y<=x} |sum_{n<=y,n=a (mod q)} mu(n)| <<_A x/(log x)^A`.

Crucial quantifiers for G420:
- the residue maximum is over **all** residue classes, not only primitive ones;
- the endpoint is maximal in `y`;
- the averaging variable is the modulus;
- the theorem is pointwise in every external target parameter, because the target only chooses the residue after the modulus and other normalized variables are frozen.

Original reference: H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341, Corollary 1, DOI 10.1007/BF01110168.

### Granville–Shao audit — not used in the positive proof

A. Granville and X. Shao, *Bombieri-Vinogradov for multiplicative functions, and beyond the x^{1/2}-barrier*, Adv. Math. 350 (2019), 304–358, arXiv:1703.06865v2.

Theorem 1.8, printed p.8, gives beyond-square-root L1 modulus averages for a **fixed integer residue** `a`, `1<=|a|<<Q`, and only `x/(log x)^(1-epsilon)` for a 1-Siegel-Walfisz function. This is not the G420 residue family: the normalized residue is `N2(A0 s u)^(-1) mod E`, which varies with `E`, and using the fixed integer target `N2` violates `|a|<<Q` in this subpower-modulus geometry. It also gives only a fixed power of `log x`, which would be `log X`, not `log N`, if applied to the short variable.

### Klurman–Mangerel–Teräväinen audit — not used in the positive proof

O. Klurman, A. P. Mangerel, J. Teräväinen, *Multiplicative functions in short arithmetic progressions*, Proc. Lond. Math. Soc. 127 (2023), 366–446, arXiv:1909.12280v5.

- Theorem 1.4 gives a variance statement for typical moduli outside a nearly power-saving exceptional set, but not a uniform bound in the one prescribed residue selected by a fixed adversarial target.
- Corollary 1.7 specializes the hybrid theorem to `mu`; it averages interval location and all reduced residues and allows a possible exceptional-modulus family. G420 requires one deterministic fixed-target residue and a fixed interval/prefix after normalization.
- Their §3.1.3 equation (11) records classical Barban–Davenport–Halberstam for `mu`, with `x^2/(log x)^A` scale. If applied with the **short** normalized length `x=X<=R`, this gives only fixed powers of `log X`, hence no `N`-strength saving.

These audits isolate the important change of averaging variable used below: apply the old all-residue maximal Möbius BV theorem to the long outer Möbius variable, not to the short collar variable.

## Route171 exact normalization

Use G398 notation, which matches the G420 packet after identifying the task's product `HJ` with the two forced factors `rs` below.

One pivotal tuple has

`q=p^e v h`, `A=p^e h`,
`g=(d,m)`, `d=gD`, `m=gn`.

Nonzero Möbius coefficients imply `g,D,n` are squarefree and pairwise coprime and

`mu(d)mu(m)=mu(D)mu(n)`.

The equation is

`D k + A n v = N0`, `N0=N/g`.

Put

`c=(D,A)`, `D=c D0`, `A=c A0`,
`r=(D0,N/(gc))`, `D0=rE`, `N2=N/(gcr)`, `v=r w`.

Then

`E k + A0 n w = N2`.

Next put

`a=(g,A0)`, `g=a G0`, `s=(G0,w)`, `w=s u`, `G=G0/s`.

The final normalized equation is

`E k + A0 n s u = N2`,

with

`d/(d,q)=G E`.

On a dyadic original pivotal block `v~V`, the free short length is

`X ~ V/(r s)`.

This is the task notation `X=V/(HJ)`.

The populated G420 sector is

`(log V)^K < E <= X`.

Because `v<=R`, every such `E` satisfies

`E<=X<=V<=R=exp((loglog(3N))^3)=N^o(1)`.

## New exact algebra: the long Möbius variable is also in one class mod E

G398 used the normalized equation to put `u` in one reduced class modulo `E`. G420 instead keeps the outer Möbius sign `mu(n)` and freezes `u`.

From

`E k + A0 n s u = N2`

and the exact coprimalities of the Route171 normalization,

`(E,A0 s u N2)=1`.

Therefore

`n = N2 (A0 s u)^(-1) (mod E)`.

This is again one **reduced** residue class modulo `E`.

Finite checker `outputs/G420/CHECKER.py` enumerates exact original tuples and verifies:
- the full normalization;
- `d/(d,q)=GE`;
- the previously used `u` residue class;
- the new symmetric `n` residue class.

Checker output:

`PASS normalized tuples 59643`.

This checker is finite algebra evidence only; cancellation is supplied by the cited Möbius-BV theorem.

## N-scale length of the retained n variable

For fixed normalized outer data and `u~X`, positivity places the permitted `n`-interval inside an initial segment of size `~N/(gAV)`. Define an ambient maximal-endpoint scale

`Y := C N/(g A V)`

with one fixed dyadic constant `C` large enough for every inherited endpoint. The actual interval may be shorter; Murty–Vatwani is maximal in the endpoint, so this does not weaken the argument. Since `v~V`, the physical derivative slope satisfies

`q=A v ~ A V <= Q_partial=N^o(1)`.

Split the target-gcd family at

`g <= N^(1/10)` and `g>N^(1/10)`.

On the first part,

`Y >= N^(9/10-o(1))`.

Hence for every fixed BV exponent `B`, uniformly for sufficiently large N,

`E<=R << Y^(1/2)/(log Y)^B`.

This is the decisive scale switch: the modulus `E`, which was large relative to powers of `log X`, is tiny relative to the square-root level of the long `N`-scale variable `n`.

## Finite-prime restrictions in n

Besides the reduced congruence, pairwise squarefreeness imposes a finite-prime restriction

`(n,H0)=1`

where, after freezing the normalized state, `H0` is supported on primes from the forced target-gcd factors (`g,c,r`; `E` itself is automatically coprime to the selected residue). In particular the relevant primes divide the fixed target, and `(E,H0)=1`.

Use the same exact semigroup identity certified in the Route171 provenance:

`mu(n) 1_(n,H0)=1 = (mu * rho_H0)(n)`, with `rho_H0(t)=1_{P^+(t)|rad(H0)}`.

The reciprocal semigroup mass is

`sum_t rho_H0(t)/t = prod_{l|H0}(1-1/l)^(-1) << log L`, `L=log N`.

Split `t<=Y^(1/4)` and `t>Y^(1/4)`.

### Small t

For `t<=Y^(1/4)`, the ordinary Möbius variable has length `Y/t>=Y^(3/4)`. Since `E<=R=N^o(1)`, for any fixed requested BV exponent the complete E-family is inside

`E <= (Y/t)^(1/2)/(log(Y/t))^B`.

Murty–Vatwani Proposition 3 therefore gives, for every fixed `A_BV`,

`sum_{E<=X} max_b max_z |sum_{j<=z, j=b (mod E)} mu(j)| << (Y/t) L^(-A_BV)`.

Any structural restrictions on admissible E only shrink this absolute modulus sum. The target-dependent residue is absorbed by `max_b`.

Summing the semigroup factors gives

`<< Y L^(-A_BV) log L`.

The weight

`log k = log((N2-A0 n s u)/E)`

is monotone on each physical interval and has endpoint size plus total variation `O(L)`. Smooth/dyadic cutoffs have fixed total variation. Abel summation therefore gives, for fixed `u` and frozen outer normalized state,

`sum_{E<=X} |weighted n-progression| << Y L^(1-A_BV) log L`.

### Large t

Take `eta=1/log(2L)`. Rankin gives

`sum_{t>Y^(1/4)} rho_H0(t)/t <= Y^(-eta/4) (log L)^O(1)`.

Because `Y>=N^(9/10-o(1))`, this is

`exp(-c L/log L)` times a fixed power of `log L`.

Even paying the entire subpower `u,E` ranges absolutely (`X,E<=R=exp(O((log L)^3))`) leaves an arbitrary-log-small contribution. Thus the finite-prime deletion does not spoil the N-scale BV saving.

## Sum over u and restoration of all outer families

There are `O(X)` admissible `u` before exploiting its Möbius sign. Hence the small-t main bound becomes

`X Y L^(1-A_BV) log L`

and, since

`X~V/(rs)`, `Y~N/(gAV)`,

this is, up to a harmless absolute dyadic constant,

`N/(g A r s) * L^(1-A_BV) log L`.

Now restore the hostile-certified Route171/G398 ledgers:

1. pivotal/smooth representation, including the nonunique `p,e,h` choices and forced `c` multiplicity:

`sum_{p<=R}(log p) sum_{e>=1} sum_{P^+(h)<=R} tau(p^e h)/(p^e h) << (log R)^3`;

2. target-gcd reciprocal layers:

`sum admissible 1/(g r s) << (log L)^O(1)`

by the same target-divisor Euler/Rankin ledger used in Route171;

3. finite-prime semigroup: one extra `<<log L` reciprocal mass;

4. dyadic `V` and any E-band decomposition: `O(log R)` each, but the E modulus count itself is already absorbed by BV and need not be paid;

5. Abel/log weights: `O(L)` already displayed.

Because `log R=(log L)^3`, all restoration outside the displayed `L^(1-A_BV)` is a fixed power of `log L`. For any desired final `S`, take `A_BV` fixed and sufficiently larger than `S`. Then the complete `g<=N^(1/10)` populated sector is

`O_S(N L^(-S))`.

## Large target-gcd tail

For `g>N^(1/10)`, no cancellation theorem is needed. The normalized right side has size `N/g`; all physical q/pivotal variables and the populated `E,u` ranges are subpower. A direct divisor-counting bound gives

`<< N L * N^o(1) sum_{g|N,g>N^(1/10)} 1/g`

and

`sum_{g|N,g>N^(1/10)}1/g <= tau(N) N^(-1/10)=N^(-1/10+o(1))`.

Thus the entire large-g tail is

`N^(9/10+o(1))`,

which is `O_S(NL^(-S))` for every fixed S.

This tail estimate is deliberately crude; its fixed power saving permits all subpower representation multiplicities to be paid absolutely.

## Candidate theorem obtained by G420

Combining the long-n BV sector and the large-g trivial tail yields the following internally proved candidate:

For every fixed `S>0`, the complete Route171 normalized H4 contribution from **all populated reduced-modulus states**

`1<=E<=X=V/(HJ)`

is `O_S(N(log N)^(-S))`, pointwise for every sufficiently large fixed adversarial even N, after the already-certified Route127 high-q tail and Route171 normalization.

In particular the entire assigned large-E populated region

`(log V)^K < E <= X`

is deleted. The old Route171 `E<=(log V)^K` theorem becomes redundant on populated states, though it remains an independent certified theorem and its normalization is essential here.

This is a new positive mechanism and must receive an independent hostile duplicate before parent promotion.

## What remains

G420 does **not** touch:
- sparse/compressed `E>X` states, where E may be much larger than R and need not lie inside the long-n BV range;
- any sector in which the Route171 normalized equation is unavailable;
- the exact e=1 complete-packet theorem as a whole;
- Goldbach.

The natural next H4 target after hostile duplication of G420 is therefore the `E>X` sparse/compressed family (the separate G422-style task) and the exact signed e=1 complete packet.

Goldbach remains OPEN.

## Freeze checkpoint

`RESULT.md` was finalized and frozen read-only after the hostile-style reread.

Frozen RESULT SHA-256:
`b209e3af2cd77df041e8bc0bd1e3ecaa38cc98795b4d6f45b473263d4773e6d6`.

A matching `RESULT.sha256` sidecar was created. Final write-scope/hash/checker/security validation follows below.
