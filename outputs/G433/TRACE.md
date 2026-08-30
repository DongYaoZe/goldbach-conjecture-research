# G433 TRACE — H4 residual-n end-to-end integrator

Date: 2026-08-30
Durable child: goldbach-g433-260830
Logical session: s_699c7023d01e1b5ee9d6555d

## Protocol / source gate

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G433.md`.
- New Goal session bound successfully to `goldbach-g433-260830` before substantive work.
- Only `outputs/G433` is writable for this child. No Lean/lake, no push.
- Required accepted sources: hostile-certified Route159 and Route171, and G421.
- G420/G422 are frozen candidate results but their own RESULT verdicts require independent hostile duplication. G431/G432 are the designated blind hostile duplicates and were still active at first status check. Therefore no G420/G422 conclusion is promoted unconditionally until a frozen G431/G432 result is actually available.

## Source state read

### Route159 (hostile-certified)
Inside Route127 pivotal Type-II, raw slope `q=p^e v h`, `e>=1`, `R/p<v<=R`, `P^+(h)<=R`. For every fixed `delta>0`, the whole raw representation sector

`e>=2, v<=R^(1-delta)`

is `O_{A,delta}(N log^{-A}N)`. In particular the literal short collar `v<sqrt(R)` has only `e=1`, hence `p>sqrt(R)` and `R/p<v<sqrt(R)`.

### Route171 (hostile-certified)
On a nonzero Möbius tuple set

- `A=p^e h`, `q=Av`;
- `g=(d,m)`, `d=gD`, `m=gn`;
- `F=(D,A)`, `D=F D1`, `A=F A0`;
- `H=(D1,N/(gF))`, `D1=H E`, `v=H w`;
- after the second gcd normalization, `w=J u` and the forced factor `G` satisfies `d/(d,q)=G E`.

The exact normalized equation is of the form

`E k + A0 n J u = C`

and the free `u` scale on `v~V` is

`X ~ V/(H J)`.

The theorem-facing complementary modulus is `E`, not raw `D`. For each final saving `S` and fixed `K`, the complete exact family with

`V >= V_loc(S,K):=exp(C_{S,K}(loglog N)^2)` and `E <= (log V)^K`

is `O_{S,K}(N log^{-S}N)`.

### G421 (accepted by G433 packet)
For a fixed `epsilon>0`, let

`V_U=exp((loglog N)^(2+epsilon))`, eventually `V_U<sqrt(R)`.

The raw physical ultra sector

`e=1, p>sqrt(R), R/p<v<V_U`

depends only on raw pivotal variables and is stable under completing the full `(d,k)` convolution. After exact q-grouping it has coefficient `omega_U(q)`, and the complete packet is

`sum_q omega_U(q) sum_{m<N/q} mu(m) Lambda(N-qm)`.

G421 proves: high-q tail negligible; Route127 Type-I part negligible; all `(q,N)>1` completed slopes negligible; proper prime powers power-saving. It also proves the exact rank-one collapse

`omega_U*mu = a_U*(h_R*mu)`, `h_R*mu=mu 1_{P^->R}`,

so the remaining coprime genuine-prime packet is equivalently

`- sum_{y<N} mu(y) Lambda(N-y) W_U(y)`

for an explicit unique-pivot boundary selector `W_U`. This is open. No independent q-average remains after divisor completion.

### G420 frozen candidate
Frozen/read-only RESULT exists with SHA-256 `b209e3af2cd77df041e8bc0bd1e3ecaa38cc98795b4d6f45b473263d4773e6d6`; its own verdict is candidate_breakthrough pending hostile duplication. It claims residual-n BV deletion of every populated state

`E<=X`

by fixing `u` and applying all-residue maximal Möbius BV to the long `n` progression of ambient length

`Y ~ N/(g A V)`.

The exact key product ledger is

`X Y ~ N/(g A H J)`.

This is not promoted in G433 unless G431 returns a frozen hostile pass.

### G422 frozen candidate
Read-only RESULT SHA-256 computed as `5f55cf760bb94b13227981d975e10f238ffdd8d78652b8ecec9ac6a289358c11`; durable child is complete, but its own verdict says pending independent hostile duplication. It claims residual-n BV deletion in the compressed sector

`E>X, E <= Y^(1/2) L^(-C_S)`

for a fixed `C_S`, again using the exact selected E-family and the long `n` orientation. The finite-prime exclusion is removed by `mu 1_(n,B)=mu*rho_B`, `B=gFH`, and the radical Euler factor is paid jointly with reciprocal outer weight `1/(gAHJ)`.

This is not promoted in G433 unless G432 returns a frozen hostile pass.

## Exact coordinate ledger used by G433

Throughout

- `L=log N`, `R=exp((loglog(3N))^3)`;
- `q=p^e v h`, `A=p^e h`, dyadic `v~V`;
- `g=(d,m)`;
- reduced complementary modulus `E` is Route171's exact modulus;
- `X~V/(HJ)` is the normalized free-u length;
- `Y~N/(gAV)` is the residual-n ambient length;
- `XY~N/(gAHJ)`;
- actual Route127 progression modulus is `d/(d,q)=GE` for a forced gcd factor `G`.

The exact residual-n block has schematic signed form

`sum_O (log p) mu(F)mu(J) sum_{u~X}mu(u) sum_{E in S_u}mu(E)
   sum_{n in I_{E,u}, n=b_{E,u}(mod E), (n,gFH)=1} mu(n) W_{E,u}(n)`

where `S_u` retains squarefreeness, exact gcd identities, `q<=Q_partial`, and the Route127 Type-II gate. Crucially those E-selections do not depend on n, so an L1 modulus-average theorem may enlarge the selected E-family only after applying the theorem.

## Disjoint E-coordinate map

For fixed `delta>0`, final saving `S`, and local-modulus exponent `K`, use hierarchical precedence; each later cell is defined after removing all earlier cells.

### H4-A — higher pivotal prime-power body [CERTIFIED DEAD]

`e>=2` and `V<=R^(1-delta)`.

Deleted by Route159. In the literal short collar `V<sqrt(R)`, this removes every `e>=2` state.

Surviving `e>=2` states are confined to the top transition `V>R^(1-delta)` (for the chosen fixed delta), and are then classified by E exactly like e=1 states below.

### H4-B — local reduced-E collar [CERTIFIED DEAD]

After H4-A, states with

`V>=V_loc(S,K)` and `E<=(log V)^K`.

Deleted by Route171 in every gcd layer. This is the correct reduced-modulus statement; raw D must not replace E outside the coprime sector.

### H4-C — populated residual-n region [CANDIDATE G420]

After removing H4-A/B, states with

`E<=X`.

G420 claims `O_S(NL^-S)` for the whole exact selected family by residual-n BV. This cell is conditional until G431 returns a frozen hostile pass.

### H4-D — compressed but residual-square-root accessible [CANDIDATE G422]

After removing H4-A/B/C, states with

`X<E<=Y^(1/2)L^(-C_S)`.

The u progression is empty/singleton, but the n progression is still a legal modulus-E Möbius progression. G422 claims arbitrary-log deletion. Conditional until G432 returns a frozen hostile pass.

### H4-E — genuinely beyond residual square root [LIVE]

After removing H4-A/B and, only conditionally, H4-C/D, the first genuine two-orientation sparse region is

`E>max{X, Y^(1/2)L^(-C_S)}`.

Here the old u orientation is sparse because E>X and ordinary residual-n Möbius BV is beyond its square-root level. Generic positive large-sieve/Cauchy would lose the signed two-Möbius structure; divisor completion of an E-selected sector is forbidden absent stability.

If G420/G422 are not hostile-promoted, then H4-C/H4-D remain live candidate-deletion cells rather than certified dead cells.

## Physical e=1 ultra packet: transversal, not an extra E-cell

The G421 physical sector

`U={e=1, p>sqrt(R), R/p<v<V_U}`

is a raw-variable selection independent of `(d,m)`, so completing all d,k is legal. But `E` depends on `(d,m)`. Therefore intersections such as `U cap {E<=X}` or `U cap {E>sqrt(Y)L^-C}` are d,m-dependent sectors. One may NOT complete those E-sliced pieces into Lambda and then subtract them from G421's completed packet unless a separate stability identity is proved.

Consequently the honest bookkeeping is:

1. use the E-coordinate partition H4-A--E as the disjoint main map; and
2. treat G421 as a transversal structural no-go/alternative theorem interface on the whole physical U sector, not as an additional disjoint atom to be added to H4-A--E.

Equivalently, if one chooses to use G421 as an accounting atom, carve the whole U sector first, and apply the E-map only to its complement. This is disjoint but deliberately gives up any E-dependent deletion inside U unless sector-stability is separately proved.

## Old-route subsumption checks

### Route144
Route144 had `d` R-rough, `d|m`, and `V>=sqrt(R)`. Here `g=(d,m)=d`, hence `D=d/g=1`. Therefore `F=H=E=1` in the first Route171 normalization. Also `sqrt(R)=exp(0.5(loglog N)^3)` eventually exceeds every `exp(C(loglog N)^2)`. Thus Route144 lies in Route171's `E=1` local collar and is set-theoretically subsumed by hostile-certified Route171. It is not a separate live atom.

### Route163
In the coprime `(d,q)=1` sector, Route171's reduced modulus specializes to the raw complementary modulus (`E=D` after the exact normalization). Hence Route163's small-D collar is a specialization of Route171 and is fully subsumed. It is provenance, not a separate live atom.

### Route171 itself
Unconditional status at the start of G433: Route171 is still needed. If and only if both residual-n candidates obtain hostile certification, much/all of its local-E range is covered again by H4-C/D, but G433 will not declare Route171 globally obsolete without exact frozen duplicate evidence and a short-Y/large-g coverage check.

## Smallest theorem interface — provisional before G431/G432 return

The certified-only map leaves two representations of the obstruction:

- the exact normalized H4 residual outside Route159/171; and
- on the whole physical U sector, G421's completed prime--Möbius selector packet.

Do not splice the two by d,m-dependent E slicing.

A weakest honest hybrid sufficient theorem can be stated for one exact signed scalar obtained by carving U first:

`H4_rem(N) = U_live(N) + E_live,outside-U(N) = o(N)`,

where `U_live` is G421's coprime genuine-prime selector aggregate and `E_live,outside-U` is the exact Route171-normalized signed block outside H4-A/B and outside the raw physical U selection. No E-selected subpacket is completed to Lambda.

If G431 and G432 both hostile-certify G420/G422, the sharper E-oriented target becomes the single exact signed aggregate restricted to

`E>max{X,Y^(1/2)L^(-C_S)}`

(after Route159 and any already-certified local collar). That would be the smallest natural new theorem: a fixed-N signed beyond-square-root residual-n/product-congruence estimate, not pointwise-in-E cancellation and not a Lambda completion.
