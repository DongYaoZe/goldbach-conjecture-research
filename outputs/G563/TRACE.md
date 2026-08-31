# G563 TRACE — direct M1 high-R affine weighted-Möbius/semiprime dispersion attack

Date: 2026-08-31  
Durable child: `goldbach-g563-260831`  
Logical session: `s_fb3fa1d156506bf2465de377`

## Protocol / durable state

The first attempted legacy-style durable id `goldbach-g563-260830` was not registered.  The current dispatch id `goldbach-g563-260831` was then bound successfully to the fresh logical session.  Goal mode was used throughout.

Task SHA-256:
`fb5570f9b99616f8750543bfbef322030f67f1582d08fd6f549ba372510c53a4`.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

No blindness fence was present in G563.  No Lean/lake command was run.  No push was performed.  All project writes are under `outputs/G563`.

Goldbach remains OPEN.

## Local sources read independently

- Route239: `synthesis/PARENT_ROUTE_239_wave21_direct_attack_frontier.md`, SHA-256 `5d48e9b9ceb25998c5d3b66f643799fb53b82e032aa773f21b16cd88cd094ba3`.
- G549 RESULT, SHA-256 `4f2038a59bc0c364cac8f5d8ac2af47ff9cc9d3b3f44a5e0b0d83ff6092a4db3`.
- G549 TRACE, SHA-256 `7045ca69868f94f9a59be6c84c778b5b27f8c4761f83c666d0dd9c7caa85f186`.
- G514 RESULT, SHA-256 `3aae7cb86f0c85bcd28249205529c1bdaa50a2babacdade41e0d89230d279bb6`.
- G533 RESULT, SHA-256 `e6f8c0c2ac49a9360ae519d1eb8dca4a7ee4589abb7d59a432299657d832a1c3`.
- G513 RESULT, SHA-256 `c7ee4db874a8f0065cb7afb6451ed00255faf8e5da09d8602e2ecf405bb41065`.

The exact strict-M1 geometry used below is inherited from G513/G514 and not redefined heuristically.

## External literature/source checks

G563 independently checked the following source interfaces on the current web/primary records.

1. **C. Hooley, BDH III (1975)**, J. London Math. Soc. (2) 10, 249–256, DOI `10.1112/jlms/s2-10.2.249`.
   The paper contains the Möbius analogue of the BDH/Montgomery–Hooley variance.  The classical displayed remainder is logarithmic-strength relative to the ambient `x^2` scale; at modulus cutoff `x/K` it does not by itself give a fixed `K` power.

2. **R. C. Vaughan (1998), general-sequence variance II**.
   Harper's 2025 paper reproduces the theorem and its error terms: under generalized Criterion U and `sum|a_n|^2<<x`, the theorem applies when the modulus cutoff exceeds `sqrt(x) log(2x)`.  Our geometric cutoff `A=Q/K>Q^(5/6+eta)` is safely inside the range, but the generic quantitative errors do not automatically yield `K^{-delta}`.

3. **A. J. Harper, arXiv:2412.19644 / JLMS 2025**, Theorem 1 and introduction.
   Checked as a modern source for general BDH assumptions and the Vaughan formula.  The theorem is for one fixed sequence satisfying progression/nonconcentration/sparsity or integer-like hypotheses; it is not a black box for the `a,c,k`-dependent `beta_K(L_{j,k})` family.

4. **Klurman–Mangerel–Teräväinen, arXiv:1909.12280 / PLMS 2023**, Theorems 1.5 and 1.6.
   Theorem 1.5 gives variance bounds for a fixed bounded multiplicative function for typical moduli outside a nearly power-saving exceptional set; the hybrid theorem adds simultaneous short-interval/AP averaging.  At progression length `K`, the theorem's admissible small parameter is logarithmic in `K`, not `K^{-delta}`.

5. **J. D. Lichtman, arXiv:2009.08969 / QJM 2022**, Theorem 1.3.
   Averaged Möbius correlations against fixed prime tuples achieve logarithmic-type quantitative savings.  This is not a fixed `K`-power theorem for the determinant-constrained two-semiprime packet.

6. **Matomäki–Radziwiłł–Shao–Tao–Teräväinen, arXiv:2411.05770**, almost-all short-interval higher uniformity.
   Checked as a possible route through `mu`, `Lambda`, or `d_k` short-interval uniformity.  No literal theorem interface was found for a prime-window semiprime coefficient evaluated on two coupled affine forms with the same fixed-target determinant.

No external theorem was promoted beyond its checked hypotheses.

---

## T01. Restore the exact high-R two-dimensional packet

G549 has
\[
A=Q/K,
\qquad R\asymp Q,
\qquad ab-qr=N,
\]
with
\[
a\asymp A,
\quad q,r\asymp Q,
\quad b\asymp QK.
\]
On `(a,r)=1`, write
\[
r=c+ka,
\qquad (c,a)=1,
\qquad k\asymp K.
\]
Then `q_0c=-N mod a`,
\[
q_j=q_0+aj,
\qquad j\asymp K,
\]
and
\[
B_j=(N+q_jc)/a=B_0+cj.
\]
The exact second affine form is
\[
L_{j,k}=B_j+q_jk
=B_0+q_0k+cj+ajk.
\]
This makes the top packet a true `K x K` object before squaring.

For `j_2=j_1+Delta`,
\[
q_2B_1-q_1B_2=NDelta.
\]
Since the `q_1q_2k` terms cancel,
\[
q_2L_{j_1,k}-q_1L_{j_2,k}=NDelta
\]
for every `k`.  Thus the determinant is fixed along the full second short average.

Opening `L_i=p_i t_i` gives exactly
\[
q_2p_1t_1-q_1p_2t_1'=NDelta
\]
and
\[
p_2t_1'-p_1t_1=Delta r.
\]
These constraints were retained; no arbitrary-coefficient compression was used in the attack.

---

## T02. Strict-M1 factor-size calculation

G513 gives
\[
4/7<beta<7/12,
\quad tau=log_N P\in(2-3beta,4beta-2),
\]
\[
sigma_1=log_N T_1=3beta-3/2-epsilon,
\quad kappa=log_N K=tau+3beta-2-epsilon.
\]

Compute
\[
tau-2kappa=4-6beta-tau+2epsilon.
\]
Using `tau<4beta-2`,
\[
tau-2kappa>6-10beta+2epsilon>1/6
\]
on a compact strict cell.  Therefore `P/K^2 >= N^(1/6+eta)`.

Likewise
\[
sigma_1-2kappa=5/2-3beta-2tau+epsilon
>13/2-11beta+epsilon>1/12,
\]
so `T_1/K^2 >= N^(1/12+eta)`.

The task-owned exact-rational check printed:

```text
P/K^2 lower boundary exponent: 1/6
T1/K^2 lower boundary exponent: 1/12
P/K lower boundary: 1/4 T1/K lower boundary: 1/6
G563 strict-M1 factor-vs-K^2 exponent checks: PASS
```

This sharpened the G549 observation `T_1>K`: both true prime factors dominate even the box area `K^2` by fixed powers.

---

## T03. Test one-prime opening

From `p|L_{j,k}` and `(p,a)=1`, fixing `(a,c,j,p)` gives one residue class `k mod p`.  Since `p>K`, the physical interval contains at most one `k`.  Fixing `(a,c,k,p)` similarly gives at most one `j`.

Equivalently,
\[
q_jr_k=-N\pmod p.
\]
Thus the opened prime produces a short modular-hyperbola incidence in a `K x K` box with `p>>K^2`.

The same applies to `t_1`.  This is not a long AP theorem interface.  Standard incomplete completion has individual-modulus square-root error about `p^(1/2)`, which exceeds `K` on the hostile geometry.  No fixed `K` gain was obtained.

Conclusion: **one-prime opening is a negative structural test, not a successful proof route.**

---

## T04. Delete the nonunit q–semiprime overlap

If a true semiprime factor `ell in {p,t_1}` divides both `q_j` and `L_{j,k}`, then from
\[
aL_{j,k}-q_jr_k=N
\]
one gets `ell|N` exactly.

Each prime window is a fixed positive power of `N`, so the fixed adversarial `N` has only `O(1)` prime divisors in that window.

For `ell not| a`, the progression `q_0+aj=0 mod ell` has at most one physical `j` because `ell>K`.

For `ell|a`, the number of outer `a` is reduced to `O(A/ell+1)`.  Paying all `K` inner terms gives
\[
(A/ell) R K^2 N^{o(1)}.
\]
Because `ell>>K^2 N^eta`, this is `<<AR N^{-eta+o(1)}`.

The first case contributes `<<AR N^{o(1)}` after the `O(1)` target-prime choices.  Hence
\[
M_{(q,L)>1}<<AR N^{o(1)}.
\]
This is fixed-power below diagonal on a strict fixed-power M1 cell.

The internal `p=t_1` prime-square subfamily is not deleted unless it also lies in this nonunit overlap.  It remains part of the unit beta coefficient.

---

## T05. Test scalar Möbius BDH quantitatively

On `(a,N)=1`, `c -> q_0(c)` permutes reduced residue classes mod `a`.  Replacing the true semiprime coefficient by a scalar yields
\[
M_scalar=lambda^2 K V_mu(Q,A),
\]
with
\[
V_mu(Q,A)=sum_{a~A}sum_{u(a)}^* |sum_{q~Q,q=u(a)}mu(q)|^2.
\]

Trivial variance: `AQK`.  Diagonal variance: `AQ`.  Since `R~Q`, any bound
\[
V_mu<<AQ K^(1-delta)
\]
would already suffice for the target scalar component.

### Source-strength audit

- Hooley's Möbius BDH formula has a logarithmic-strength `Q^2 log^{-B}Q` remainder in this translation.  At `A=Q/K`, diagonal `AQ=Q^2/K` is smaller by a fixed power; the remainder does not imply a `K^{-delta}` saving.
- Vaughan's general-sequence theorem is geometrically legal because `A>Q^(5/6+eta)>sqrt(Q)log Q`, but the generic Criterion-U errors do not automatically beat a fixed power `K`.
- KMT Theorem 1.5 gives per-modulus variance of scale `epsilon QK`; its admissible epsilon is at best logarithmic in the short progression length, not `K^{-delta}`.

Therefore even scalar fixed-depth power-strength Möbius BDH is a **near miss, not certified**.

This quantitative correction was made before freezing RESULT; no diagonal-scale scalar theorem is claimed.

---

## T06. Center the true semiprime coefficient and isolate two successor gates

For any profile scalar `lambda_K`, write exactly
\[
beta_K=lambda_K+beta_K^circ.
\]
No smallness is assumed.

A complete proof can be obtained from two independent fixed-power gates:

1. scalar fixed-depth Möbius BDH
   \[
   V_mu(Q,A)<<AQ K^(1-delta_0);
   \]
2. centered weighted mean square
   \[
   sum_{a,c,k}|sum_j mu(q_j) beta_K^circ(L_{j,k})|^2
   << AR K^(2-delta_1).
   \]

For the centered piece, opening the square gives
\[
C_{a,c}(j_1,j_2)=sum_k beta_K^circ(L_{j_1,k}) beta_K^circ(L_{j_2,k})W,
\]
with determinant `N Delta` fixed across `k`.

A sufficient stronger covariance target is
\[
sum_{a,c}sum_{j_1!=j_2}|C_{a,c}(j_1,j_2)|
<<A^2K^(3-delta).
\]
The actually needed target is weaker because the signs `mu(q_1)mu(q_2)` may be retained.

This is the cleanest G563 successor theorem interface found.

---

## T07. Test averaged short-AP / shift technology

The relation `q_2-q_1=Delta a` reorganizes the Möbius pair into shifted correlations with shifts `h=Delta a`, while the semiprime pair remains constrained by
\[
q_2L_1-q_1L_2=NDelta.
\]

Checked literature gives either:
- almost-all modulus/short-interval variance for the fixed multiplicative sequence, or
- averaged Chowla / Möbius–prime correlations with qualitative or logarithmic savings, or
- short-interval higher uniformity for `mu`, `Lambda`, and divisor functions.

No checked statement gives a fixed power of the short parameter `K` for the coupled prime-window semiprime packet.  The true coefficient therefore cannot be removed by a source-legal black box at present.

---

## T08. Guardrails preserved

- Fixed adversarial `N`; no target averaging.
- `Delta=0` diagonal retained.
- `(q,L)>1` target-forced layer explicitly deleted, not silently omitted.
- `mu(q)=0` proper-prime-power layer noted.
- internal semiprime prime-square `p=t_1` retained.
- `(a,r)>1` remains an inherited target-divisor descent; no whole-family restoration claimed.
- `(a,N)>1` not fed into the primitive residue permutation.
- no equality collar promoted; all power inequalities are compact strict-M1 statements.
- no principal character or zero mode manually discarded.
- complete `k` and prime family counts retained in the exact packet.

## Final status

G563 produced:
- one exact stronger factor-size lemma;
- one fixed-power negligible nonunit component;
- a source-level quantitative no-go for existing scalar/weighted Möbius BDH at fixed `K` power;
- an exact two-gate successor theorem target for the unit centered semiprime packet.

It did **not** prove `M_R << ARK^(2-delta)` for the full top quotient.

M1 remains OPEN.  Goldbach remains OPEN.
