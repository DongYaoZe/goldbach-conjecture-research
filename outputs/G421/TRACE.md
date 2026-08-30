# G421 TRACE

Date: 2026-08-30
Durable child: `goldbach-g421-260830`
Logical session: `s_78b62b6c5c03ffefc6000e59`
Run: `r_57356bd7c437c406338c05ed`

## 1. Contract and binding

Task interpreted under the standard Goldbach child contract established by the project conversation:

- workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
- LWS repo: `D:\Documents\tools\localshell-web-supervisor`
- task packet: `tasks/G421.md`
- only write under `outputs/G421`
- no Lean/lake
- no push
- preserve `TRACE.md` + `RESULT.md`
- freeze/hash RESULT, validate write scope, durable-complete `goldbach-g421-260830`

Started NEW durable Goal-mode session:

- session: `s_78b62b6c5c03ffefc6000e59`
- run: `r_57356bd7c437c406338c05ed`

Bound successfully with:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g421-260830 --session-id s_78b62b6c5c03ffefc6000e59
```

## 2. Task/protocol hashes

- `tasks/G421.md`
  - SHA-256: `91aaf82871342d5e6fbef5d791985a127ef2ccaebd7a48ceb5d4c3cea1c8e8d3`
- `00_RESEARCH_PROTOCOL.md`
  - SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Task summary: attack the Route171/G409 physical `e=1` ultra-short complete packet, reconstruct `omega_U(q)` from nonunique `q=pvh` representations, preserve the signed q-family, test Fourier/circle, Möbius BV, q-dispersion, divisor completion and exact pivotal cancellation, prove a real subpacket theorem if possible, otherwise freeze the first exact no-go and the weakest aggregate theorem. Goldbach OPEN.

## 3. Project sources read

Read independently:

1. `synthesis/PARENT_ROUTE_171_hostile_certified_H4_reduced_E_collar.md`
   - SHA-256: `2bf22971fe80ed61bdd31caecd7dc89fb80f4ec83327c1be651b8c1bc1eaaaef`
2. `outputs/G409/RESULT.md`
   - SHA-256: `b9c056dafb5f4c380014795a66747ace7be9c6ac3d4808968167bfc396d6de2d`
3. `synthesis/PARENT_ROUTE_107_completion_faces_return_original_obstruction.md`
   - SHA-256: `babd84228c18aa7a5074b7babb2145b232e8f5dedc939b159db82fc4763909aa`
4. `synthesis/PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`
   - SHA-256: `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`
5. `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`
   - SHA-256: `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`
6. `synthesis/PARENT_ROUTE_123_actual_selector_first_log_moment_boundaryization_candidate.md`
   - SHA-256: `2e2695554de60a9cb3ca008c9dfdca848497d2954b2b099e3e712b6e3cab14d5`
7. `synthesis/PARENT_ROUTE_172_wave10_live_obstruction_map.md`
   - SHA-256: `3f063385fe5e3b10ce74299bc5dc0cfd8908f5058637687d9a65c59b232ae98d`

No independent-duplicate restriction in G421 forbids reading G409; G409 is explicitly named by the task.

## 4. Primary/external theorem checks

### 4.1 Murty--Vatwani / Siebert--Wolke Möbius BV

Independently checked the primary paper text for:

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123.

Relevant statement: Proposition 3, journal p.115, citing Corollary 1 of H. Siebert and D. Wolke.

Interface checked:

- for every `A>0`, some `B=B(A)`;
- moduli up to `x^(1/2)/(log x)^B`;
- maximum over **all** residue classes `a (mod q)`;
- maximum over partial endpoints `y<=x`;
- aggregate bound `<<_A x/(log x)^A`.

This is exactly the theorem used by Route127 after the actual-modulus normalization `d/(d,q)`.

### 4.2 Lichtman shifted-prime theorem

Checked Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, arXiv:2009.08969 / QJM 73 (2022), 729--757.

Relevant current interface:

- Theorem 1.1 averages **additive shifts** `h<=H` in `sum_{p<=X} mu(p+h)`;
- the source explicitly describes cancellation for each fixed shift as conjectural;
- higher-correlation statements likewise average Möbius shifts.

Conclusion: this does not attach to G421's divisor/dilation q-family. After exact `y=qm` recombination, the q-family collapses to one fixed-target multiplicative gap selector rather than a long additive-shift average.

A current web search on 2026-08-30 found no audited established theorem directly matching the exact G421 aggregate. This is recorded only as a literature audit, not a proof of nonexistence.

## 5. Independent reconstruction of the pivotal coefficient

Starting from Route118

```math
c_R(q)=1_{P^+(q)<=R}\sum_{s|q,\ s<=R}\mu(s),
```

fixed a prime `p|q` and split squarefree divisors `s` according to whether `p|s`. This gives exactly

```math
c_R(q)=\sum_{v|q,\ p\nmid v,\ R/p<v<=R}\mu(v).
```

Using

```math
\log q=\sum_{p|q}\sum_{e=1}^{\nu_p(q)}\log p
```

gives the exact raw representation

```math
c_R(q)\log q
=\sum_{p^e v h=q,\ R/p<v<=R}(\log p)\mu(v).
```

No pivotal uniqueness was assumed. The `e=1`, `v<V_*` physical coefficient is therefore

```math
omega_U(q)=1_{P^+(q)<=R}
\sum_{p|q,\ p>sqrt R}(log p)
\sum_{v|rad(q)/p,\ R/p<v<V_*}\mu(v).
```

The strict lower endpoint `R/p<v` and strict ultra upper endpoint `v<V_*` were preserved.

## 6. Exact checker A — full pivotal decomposition

Ran a dependency-free symbolic checker with toy `R=30`, all R-smooth `q<=500`. Logarithms were represented by prime basis coefficients, so the test was exact rather than floating-point.

Output:

```text
checked R-smooth q<= 500 failures []
```

This finite test verifies the coding of the decomposition, not the infinite proof (which is the divisor split above).

## 7. Reciprocal ledgers and high-q tail

Derived absolute bounds

```math
sum_q |omega_U(q)|/q << (log R)^2 log V_*,
```

and

```math
sum_q |omega_U(q)| tau(q)/q
<< (log R)^3 (log V_*)^2.
```

Used Rankin with `sigma=1/(2 log(2R))`:

```math
sum_{h>T, P^+(h)<=R} 1/h
<=T^{-sigma} prod_{p<=R}(1-p^{-1+sigma})^{-1}
<<T^{-sigma}(log R)^{O(1)}.
```

Since `pv<=R V_*` and

```math
Q_A=R exp(C_A log(2R) log L)=exp(O_A((loglog N)^4)),
```

the complete-packet high-q extension is `O_A(NL^{-A})` after taking `C_A` large.

This legally restores the full R-smooth h-semigroup required for the exact convolution identity below.

## 8. Type-I completion defect

Because the U-selection depends only on physical pivotal variables, the exact identity

```math
TypeII_U = complete_U - TypeI_U
```

is legal.

The Route127 actual-modulus proof applies with the new omega ledger: for fixed `(q,d)`, the theorem-facing modulus is `d/(d,q)`, and Murty--Vatwani Proposition 3 kills

```math
d/(d,q)<=sqrt(N/q)(log(N/q))^{-B}
```

with arbitrary logarithmic saving. No sector-instability defect occurs.

## 9. New proved subpacket theorem — noncoprime q

For

```math
S_q(N)=sum_{m<N/q} mu(m) Lambda(N-qm),
```

let `g=(q,N)>1`. Every `n=N-qm` is divisible by `g`.

- If `g` has at least two distinct prime divisors, `n` cannot be a prime power, so `Lambda(n)=0` and `S_q=0` exactly.
- If `rad(g)=r` is a single prime, nonzero terms force `n=r^j`; the total absolute von Mangoldt weight is at most `log N`, hence `|S_q|<=log N`.

Since `q<=Q_A=N^{o(1)}` and `|omega_U(q)|<=log q tau(q)=N^{o(1)}`, the whole `(q,N)>1` aggregate is `N^{o(1)}`, hence `O_A(NL^{-A})` for every fixed A.

This is a genuine positive theorem not assumed in Route171/G409.

## 10. Proper prime-power face

The total von Mangoldt mass on proper prime powers below N is `O(N^(1/2) log N)`. Multiplying by the subpower q-family and subpower coefficient maximum gives `N^(1/2+o(1))`.

Therefore the live complete packet may be restricted to:

- `(q,N)=1`;
- `N-qm` a genuine prime.

## 11. Exact rank-one divisor-fiber collapse

Defined

```math
h_R(h)=1_{P^+(h)<=R},
```

and

```math
a_U(u)=sum_{u=pv, R/p<v<V_*}(log p)mu(v).
```

Then exactly

```math
omega_U=a_U*h_R.
```

At prime powers, direct multiplicative calculation gives

```math
(h_R*mu)(t)=mu(t) 1_{P^-(t)>R}.
```

Thus with `eta_U=omega_U*mu`, after `y=qm`,

```math
sum_q omega_U(q) S_q(N)
=sum_{y<N} Lambda(N-y) eta_U(y),
```

and

```math
eta_U=a_U*(h_R*mu).
```

This is the exact rank-one collapse: q and m are divisor coordinates of one gap y, not two independent averaging variables.

## 12. Unique-pivot simplification

If `eta_U(y)!=0`, the factor supplied by `a_U` must equal the entire R-smooth part of y, because the complementary `(h_R*mu)` factor is R-rough. Since `a_U` is squarefree, y must be squarefree on all nonzero fibers.

Because `V_*<sqrt R`, two different primes `p_1,p_2>sqrt R` cannot both satisfy the ultra condition: `u/p_1>=p_2>V_*`.

Therefore the pivot is unique and

```math
eta_U(y)=-mu(y) log p
```

when the full R-smooth part is `u=pv` with `R/p<v<V_*`, and zero otherwise.

Hence the complete packet is exactly

```math
-sum_{y<N} mu(y) Lambda(N-y) W_U(y)
```

with a unique-pivot selector `W_U`.

This is the first exact no-go: full q completion returns a fixed-target prime--Möbius correlation rather than a new free average.

## 13. Exact checker B — omega*mu collapse and gcd theorem

Dependency-free toy checker:

- `R=30`
- `V_*=5<sqrt(30)`
- `y<=600`

Output:

```text
toy R,V,YMAX 30 5 600
nonzero omega count 104 nonzero eta count 10
eta collapse failures 0 []
single-pivot q=2p witnesses [(34, 17, {17: -1}), (38, 19, {19: -1}), (46, 23, {23: -1}), (58, 29, {29: -1})]
noncoprime pairs checked 600 failures []
```

The `q=2p` witnesses prove in the toy model that physical omega is not identically zero. In the infinite argument, a prime `R/2<p<R` and `v=2` gives the exact family `omega_U(2p)=-log p`, so universal pivotal cancellation is impossible.

## 14. Analytic mechanism audit

### Fourier/circle

Even granting arbitrary-log linear Fourier cancellation for the rough-Möbius inner sum, one gets at best a transform of size `N L^{-A}`. Pairing with the prime transform via its natural L1/Parseval norm costs `N^(1/2)`, producing `N^(3/2)L^{-A+O(1)}`. Fixed log powers cannot pay a missing `N^(1/2)`. A new bilinear theorem is required.

### Möbius BV after swapping

Expanding Lambda and fixing `(u,d)` puts the free Möbius variable in a residue class modulo `d/(d,u)`. Proposition 3 removes exactly the already-known square-root actual-modulus Type-I range; it does not cover the Type-II complement.

### q-dispersion / Cauchy

Cauchy creates second moments with diagonal `m_1=m_2` and off-diagonal two-prime linear forms. Discarding `mu(m_1)mu(m_2)` to use a positive BDH/sieve estimate destroys precisely the needed cancellation; the off-diagonal remains at its natural N^2 scale. The exact `y=qm` collapse explains why treating q as an independent free dimension is structurally misleading.

### Divisor completion

This is exact and strongest, but it gives the weighted fixed-target prime--Möbius correlation above. Filling complementary pivotal sectors recombines toward Route123's first derivative coefficient, and fuller completion is Route107-type no-free-lunch geometry.

### Exact pivotal cancellation

Partial cancellation is very strong after `omega*mu` (104 toy omega coefficients collapse to 10 eta fibers), but the exact `q=2p` family proves there is no universal annihilation.

## 15. Weakest remaining theorem

After the proved deletions, the exact remaining theorem target is the **single signed coprime aggregate**

```math
sum_{q<=Q_partial, (q,N)=1} omega_U(q)
sum_{m<N/q} mu(m)Lambda(N-qm)=o(N)
```

at the Route123 derivative scale.

Equivalent gap-selector form:

```math
sum_{y<N} mu(y)Lambda(N-y)W_U(y)=o(N).
```

This is strictly weaker than pointwise cancellation for every q, but it is still a genuine fixed-target prime--Möbius theorem not supplied by the audited literature.

## 16. Write-scope / tool guardrails

- No Lean/lake command was run.
- No push was performed.
- No shared synthesis/project file was edited.
- Only `outputs/G421/RESULT.md` and `outputs/G421/TRACE.md` are intended to remain after verification.
- Exact checker code was executed through Local Shell MCP temporary scripts and not persisted into the project output directory.

## 17. Final classification before freeze

- positive subpacket theorem: noncoprime physical q aggregate arbitrary-log negligible;
- proper prime powers: power-saving;
- exact omega reconstruction: proved;
- exact rank-one divisor collapse: proved;
- exact unique-pivot selector: proved;
- universal omega cancellation: refuted;
- standard Fourier/BV/positive-dispersion closure: no;
- residual aggregate: open;
- Goldbach: OPEN.

## 18. Freeze and durable completion

Frozen `RESULT.md` SHA-256:

`3AA64C6631DA4F4ADA4E954716DAB1186DFC5EFDECF841949E9915A9524658C1`

LWS accepted:

```text
child_task_id: goldbach-g421-260830
durable_task_status: completed
completion_ref: sha256:3aa64c6631da4f4ada4e954716dab1186dfc5efdecf841949e9915a9524658c1
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

`RESULT.md` was not modified after this hash was registered. Final TRACE hash is recorded by the final scope check.
