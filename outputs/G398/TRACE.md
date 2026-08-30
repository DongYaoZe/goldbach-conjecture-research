# G398 TRACE — blind hostile duplicate of H4 complementary-modulus collar deletion

Date: 2026-08-30
Durable child: `goldbach-g398-260830`
Logical session: `s_120d45dcb4b24b4f82e8e556`
Run: `r_15adbf9dc3ab542c57a21c3d`

## Protocol / blind discipline

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G398.md` first. G398 explicitly forbids reading `outputs/G374/RESULT.md` or `TRACE.md` before freezing a provisional derivation. That restriction was obeyed.

Before any G374 access, independently read:
- `synthesis/PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`;
- `synthesis/PARENT_ROUTE_144_derivative_pivotal_collar_partial_deletion.md`;
- `outputs/G344/RESULT.md` and `TRACE.md`;
- `outputs/G295/RESULT.md` for the exact pivotal and Route127 starting algebra;
- primary `literature/murty_vatwani_chowla.pdf`, especially printed pp.114--115.

No Lean/lake. No push.

## Primary-source input

Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018):
- printed p.114 states the classical small-modulus estimate, uniformly for `q <= (log x)^K` and all residue classes `a`,
  `sum_{n<=x, n=a mod q} mu(n) = O_K(x exp(-c_K sqrt(log x)))`;
- printed p.115, Proposition 3, gives the all-residue maximal Möbius Bombieri--Vinogradov theorem already inherited by Route127.

## Blind provisional derivation

The independent derivation was frozen as `PROVISIONAL.md` before opening G374.

Frozen provisional SHA-256:
`A529AE2DDCB058C728DB28F6EA5BA931B490BBCCCB3F265E16C5173817003677`

`PROVISIONAL.md` was then marked read-only.

Key provisional conclusions:
1. after `g=(d,m)`, raw `D=d/g` is not automatically the invertible v-modulus;
2. with `A=p^e h`, `c=(D,A)`, `D0=D/c`, and after the forced target gcd `r=(D0,N/(gc))`, the exact reduced complementary modulus is `E=(D0/r)`;
3. after also freezing `s=(g/(g,A/c), v/r)`, the exact Route127 actual modulus is `GE`, so the Type-II projector becomes an interval cut;
4. the normalized cancellation variable lies in one reduced class mod `E`, with coprimality exclusions supported on primes dividing `pN`;
5. the small-modulus theorem plus an exact finite-Euler-factor expansion and Rankin tail yields arbitrary-log-in-N cancellation when the free normalized length exceeds `exp(C (loglog N)^2)` and `E <= (log X)^K`;
6. after a `rs <= sqrt(V)` / compressed-tail split and complete family restoration, a sufficient original-collar threshold is `V >= exp(C_{A,K}(loglog N)^2)` with exact source-facing modulus condition `E <= (log V)^K` (hence in particular `D <= (log V)^K`);
7. this extends far below `sqrt(R)`, since `log R=(loglog N)^3`;
8. the present source does not give arbitrary-log-in-N saving for `log V=o((loglog N)^2)`.

## Finite exact checker

`CHECKER.py` is a stdlib-only finite algebra checker. Before G374 access it verified 79,235 exact tuples and checked simultaneously:
- the `g,D,n` decomposition and `(D,n)=1`;
- forced `c|N/g`;
- forced `r|v` and reduced congruence modulo `E`;
- the `s` normalization and all coprimalities;
- normalized linear equation;
- exact identity `d/(d,q)=GE`.

Output:
`PASS normalized tuples 79235`

Checker SHA-256:
`DD71EA6BDF2E93DAB2B53D3EE6F8B460A80F7BA8112D2683DE8B5D856D0CCB54`

## Next step

Only after the above provisional file was frozen and hashed: read G374 RESULT/TRACE, compare line-by-line at the theorem-interface level, attack any discrepancies, then write final frozen `RESULT.md`.


## Post-freeze G374 comparison

After `PROVISIONAL.md` was frozen read-only and hashed, `outputs/G374/RESULT.md` and `TRACE.md` were read.

G374 RESULT SHA-256:
`83409B618CA4A55BEB9EB448F3CA927F7DB42F10364B1919FDDAFC0E3B5B7AF7`

G374 TRACE SHA-256:
`9197EBF16BCC7BF184C7A1BF71B97770DD196DA07E00426903D1E6A22090C5F1`

The comparison found:

1. G374's raw complementary-modulus statement is explicitly restricted to `(d,q)=1`. In that sector the blind G398 normalization has `c=r=1`, hence `E=D`; therefore G374's congruence modulo `D` is exact.
2. The G374 `(v,p)=1` recurrence, small-modulus p.114 input, Abel treatment of `log k`, physical-q interval cuts and reciprocal family ledger are consistent with the independent derivation.
3. G374's universal threshold `exp((loglog N)^(5/2))` is sufficient but not source-minimal. Per requested final saving `A` and fixed modulus exponent `K`, the source-facing scale is `exp(C_{A,K}(loglog N)^2)`. A single threshold independent of `A` may be any `exp((loglog N)^(2+epsilon))`, epsilon>0 fixed.
4. Outside `(d,q)=1`, the raw D statement is false, but G374 does not claim it. G398's exact normalization gives the smaller reduced modulus `E` and proves a broader candidate deletion after restoring the extra gcd layers.
5. G374's separate `e>=2` short-collar deletion is outside G398's narrow assignment and is not used as an input to the complementary-modulus result.

## Exact broader normalization

With `A=p^e h`, `g=(d,m)`, `d=gD`, `m=gn`, define

`c=(D,A)`, `D0=D/c`, `A0=A/c`, `N1=N/(gc)`,
`r=(D0,N1)`, `D0=rE`, `N1=rN2`, `v=rw`,
`a=(g,A0)`, `g=aG0`, `s=(G0,w)`, `w=su`, `G=G0/s`.

Then every nonzero tuple satisfies

`E k + A0 n s u = N2`,

`u` lies in one reduced residue class modulo `E`, `(u,G0 r p)=1`, and exactly

`d/(d,q)=G E`.

`CHECKER.py` verified this on 79,235 exact finite tuples.

The Route127 Type-II gate is therefore a monotone lower interval endpoint in `u` once these gcd layers are fixed.

## Small-modulus finite-prime-deletion lemma

For `H=G0 r p`, `(E,H)=1`, use

`mu(n) 1_(n,H)=1 = (mu * rho_H)(n)`

with `rho_H` supported on the semigroup generated by primes of `H`. Split the semigroup factor at `sqrt(X)`. For the small half, apply Murty--Vatwani p.114 to ordinary Möbius progression sums. For the large half, apply Rankin with `eta=1/log(2L)`. Since all primes of `G0 r` divide fixed `N` and there is only one extra pivotal prime `p`, the relevant Euler products are only powers of `log L`.

Hence for fixed `J,K`, if

`X >= exp(C_{J,K}(log L)^2)` and `E <= (log X)^K`,

then every interval sum in one residue class modulo E with `(u,H)=1` is `O(X L^{-J})`.

## Full family restoration

For dyadic original `v~V`, the normalized free length is `X~V/(rs)`.

- If `rs<=sqrt(V)`, then `X>=sqrt(V)` and the small-modulus lemma applies when `log V >= C(log L)^2`.
- If `rs>sqrt(V)`, trivial summation combined with a Rankin tail over the `g,r,s` divisor states gives `V^{-1/(2 log(2L))}(log L)^O(1)`, again arbitrary-log small at the same threshold order.

The forced c-family costs `tau(A)`, the reduced E-family costs `(log V)^K`, and

`sum_{p<=R} log p sum_{e>=1} sum_{P+(h)<=R} tau(p^e h)/(p^e h) << (log R)^3`.

Including dyadic V blocks, all outer costs are fixed powers of `loglog N`.

Thus the broader G398 candidate is:

For every fixed final A,K there is C_{A,K} such that all Route127 pivotal Type-II tuples with

`V >= exp(C_{A,K}(loglog N)^2)`

and exact reduced complementary modulus

`E = [D/(D,p^e h)] / gcd(D/(D,p^e h), N/(g(D,p^e h))) <= (log V)^K`

contribute `O_{A,K}(N log^{-A} N)`.

The simpler sufficient condition `D <= (log V)^K` follows from `E|D`.

## Source hashes

- `tasks/G398.md`: `A5F49B852C149F51EFF76EDA9522B906308EAC46D1ACEFD7490BAA8F0F2AF032`
- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- Route127: `82F91B3CD33BB7124FFC5DD26D953FA45B71B61FCE7AF0D5E12D474DB5C8AC0F`
- Route144: `C1B4217B5A67D83B69166ED75B34A144E3E35918C2EE5C9C2930E7AAB9E7FD5F`
- G344 RESULT: `7F0B93A0B7D4DFC2788527E2224CA0F4A4F1C37E0170C4700548E658CC0CA4F4`
- G295 RESULT: `F782990CC2737D41C8CAF3034BA816DE6B9E6FA4610528F9D52F75DA00F74E29`
- Murty--Vatwani PDF: `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`

## Pre-freeze final verdict

- G374 coprime complementary-modulus collar lemma: hostile-certified by independent G398 derivation.
- Raw D outside `(d,q)=1`: not the correct theorem-facing modulus; use E.
- Exact general E-normalization and `d/(d,q)=GE`: proved and finite-checked.
- Parameter-sensitive lower scale: `exp(C_{A,K}(loglog N)^2)`.
- Universal convenient scale: any `exp((loglog N)^(2+epsilon))`; G374's `5/2` is valid.
- `sqrt(R)` is not a stopping barrier.
- Present mechanism does not reach `log V=o((loglog N)^2)` with arbitrary-log-in-N saving.
- Broader noncoprime E-version is new to G398 and should receive another independent hostile pass before parent promotion.
- H4 remains open. Goldbach remains OPEN.


## Frozen RESULT / write-scope validation

`RESULT.md` was frozen read-only after the final mathematical write.

Final RESULT SHA-256:
`4B1F414CBFCF852D96592A04517A869C9E626B2697A99A67FC58984C3D94A721`

Validation immediately before durable completion:
- `python outputs/G398/CHECKER.py` -> `PASS normalized tuples 79235`;
- `PROVISIONAL.md` remains frozen read-only at SHA-256 `A529AE2DDCB058C728DB28F6EA5BA931B490BBCCCB3F265E16C5173817003677`;
- `RESULT.md` is read-only;
- owned directory contains `CHECKER.py`, `PROVISIONAL.md`, `RESULT.md`, `TRACE.md` only;
- `git status --short -- outputs/G398` reports only `?? outputs/G398/`;
- `git diff --check -- outputs/G398` is clean;
- no Lean/lake command was used;
- no push was performed;
- no project file outside `outputs/G398` was written.

Durable completion evidence is appended below after the LWS completion command returns.


## Durable completion

LWS completion succeeded:
- `child_task_id`: `goldbach-g398-260830`
- `durable_task_status`: `completed`
- `completion_ref`: `sha256:4B1F414CBFCF852D96592A04517A869C9E626B2697A99A67FC58984C3D94A721`
- `generation`: `0`
- `protocol_revision`: `1`
- `legacy_task_state`: `COMPLETED`
- pre-completion `child-spawn-status`: `[]`, so no spawn reconciliation or browser replay was needed.

Goldbach remains OPEN.
