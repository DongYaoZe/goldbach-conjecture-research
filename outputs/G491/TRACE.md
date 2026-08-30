# G491 TRACE — hostile interface audit of M2 polylog lift compression

Date: 2026-08-30
Durable child: `goldbach-g491-260830`
Logical session: `s_11e8bebebd628063574be7f9`
Owned write scope: `outputs/G491` only.

## 0. Protocol and source ledger

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G491.md`;
- `outputs/G478/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_206_M2_polylog_lift_compression.md`;
- `outputs/G448/RESULT.md`;
- `synthesis/PARENT_ROUTE_194_hostile_certified_repaired_M2_conductor_critical.md`;
- `synthesis/PARENT_ROUTE_190_M2_joint_Gauss_character_critical_target.md`;
- `outputs/G418/RESULT.md` for the exact Route125 tensor-localizer interface;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md` for the physical Poisson provenance;
- cached Vaughan large-sieve source statement used by G478/G450.

Verified hashes:

- G478 RESULT:
  `32872271aa0c800f0f235fdca054a255a14185d0fbb452a62cbf7affd07dfcd7`;
- G448 RESULT:
  `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`;
- Route194:
  `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`;
- G418 RESULT:
  `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`;
- Route206:
  `28e1e8d7fa5815556769f9b3b59bf5545ef13860ad085e07a457daefcf802896`.

No Lean/lake. No push/reset/clean. Fixed adversarial `N` throughout.

---

## 1. Hostile verdict

**PASS after a boundary wording repair.**

The core G478 block estimate

\[
\mathfrak G(S)
\ll Q^2H S^{-2}(\log N)^C
\tag{T1.1}
\]

is valid for the exact separated Route125 M2 localizer class provided the lift block lies with a **fixed support margin** inside the lift-diagonal regime. The literal hypothesis is not merely the symbolic inequality `S^2H<Q`; one needs

\[
\boxed{C_{\rm supp}S^2H<Q}
\tag{T1.2}
\]

for a fixed constant determined by the dyadic support widths, equivalently a fixed multiplicative/power margin from the transition.

This repair does **not** affect the polylog compression. A cleaner integrated proof chooses once and for all any fixed

\[
0<\delta_0<5/12
\]

(for example `delta_0=1/3`) and splits:

1. `L^B<s<Q^{delta_0}`: use G478, now with a uniform fixed power margin in (T1.2);
2. `s>=Q^{delta_0}`: use G448's already-proved fixed-power conductor deletion.

This removes any need to appeal vaguely to “`s=N^{o(1)}` eventually lies in the first regime”. It also avoids the true boundary `S=Q^{1-beta}` completely.

Thus, for the legal normalized localizer class and fixed target `N`, the parent-facing compression to

\[
1\le s\le (\log N)^B
\]

survives hostile audit.

The conclusion is a **component reduction**, not a whole-M2 deletion. The primitive face `s=1` and fixed small lifts remain critical.

Goldbach remains **OPEN**.

---

## 2. Exact conductor coefficient and induced-character multiplicity

On the primitive numerator layer `(Nh,q)=1`, Route194/G448 gives for squarefree

\[
q=rs,
\qquad(r,s)=1,
\]

and `chi mod q` induced by primitive `chi* mod r`,

\[
\tau_q(\chi;Nh)
=
\mu(s)\chi^*(s)\overline{\chi^*(Nh)}\tau_r(\chi^*).
\tag{T2.1}
\]

Since

\[
\mu(q)=\mu(r)\mu(s),
\]

the two lift Möbius signs cancel exactly:

\[
\boxed{
\mu(q)\tau_q(\chi;Nh)
=
\mu(r)\chi^*(s)\overline{\chi^*(Nh)}\tau_r(\chi^*).
}
\tag{T2.2}
\]

After dividing by `phi(q)=phi(r)phi(s)`, the exact lift coefficient is therefore

\[
\boxed{\chi^*(s)/\phi(s),}
\tag{T2.3}
\]

with no surviving `mu(s)`.

### Multiplicity audit

There is no hidden conductor-lift multiplicity. Every Dirichlet character modulo a squarefree `q` has a unique primitive conductor `r|q`; after `r` is fixed, the lift quotient is uniquely

\[
s=q/r.
\]

Conversely a primitive `chi* mod r` has exactly one induced character modulo `q=rs` with conductor `r`: the canonical extension by zero off the units of `q`.

The finite checker verifies the counting identity

\[
\sum_{r|q}\varphi^*(r)=\varphi(q)
\]

for every squarefree `q<300`, where `phi*(r)` is the number of primitive characters of conductor `r`.

Thus no factor `tau(q)`, `phi(s)`, or number-of-inductions factor is missing from G478.

---

## 3. Prime-box coprimality with the lift

The exact conductor expression contains

\[
P_{i,\chi^*}^{(s)}
=
\sum_{p\asymp P_i\atop(p,s)=1}w_i(p)\chi^*(p).
\tag{T3.1}
\]

G478 replaces this by `P_{i,chi*}` in its lift-diagonal range. This is legal with a fixed support margin.

In Q-scale,

\[
P_i=Q^{\beta+o(1)},
\qquad
4/7<\beta<7/12.
\]

Choose for instance `delta_0=1/3`. Then throughout `S<=Q^{delta_0}`,

\[
\frac S{P_i}
\le Q^{1/3-4/7+o(1)}
=Q^{-5/21+o(1)}.
\tag{T3.2}
\]

Hence, for sufficiently large `N`, every prime in either legal dyadic prime box is strictly larger than every possible prime divisor of an `s~S` lift. Therefore

\[
\boxed{P_{i,\chi^*}^{(s)}=P_{i,\chi^*}}
\tag{T3.3}
\]

uniformly for the entire G478 side of the fixed handoff.

This remains true for arbitrary legal separated prime localizers because the support widths are fixed constants and the separation in (T3.2) is a fixed power.

---

## 4. Exact lift × h energy and the strict boundary

For fixed primitive conductor `r`, define the exact lift-frequency polynomial

\[
L_{r,\chi}
=
\sum_{s\asymp S}^{sf,(s,r)=1}
\frac{W_r(s)\chi(s)}{\phi(s)}
\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)}.
\tag{T4.1}
\]

The complex coefficients `W_r(s)` and `a_h` may be arbitrary legal separated Route125 localizers within their fixed polylog norm budget.

Summing over all characters modulo `r` gives the exact congruence

\[
s_1h_2\equiv s_2h_1\pmod r.
\tag{T4.2}
\]

There is a fixed support constant `C_supp` such that

\[
|s_1h_2-s_2h_1|
\le C_{\rm supp}SH.
\tag{T4.3}
\]

Since `r~Q/S`, literal equality follows only if

\[
C_{\rm supp}SH<r,
\]

i.e.

\[
\boxed{C'_{\rm supp}S^2H<Q.}
\tag{T4.4}
\]

This is the required repair to a bare statement `S^2H<Q`.

Once (T4.4) holds, (T4.2) becomes

\[
s_1h_2=s_2h_1.
\]

The retained exact conditions

\[
(s_i,h_i)=1
\]

make both fractions `s_i/h_i` reduced and hence force

\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\tag{T4.5}
\]

The energy is therefore purely diagonal for **arbitrary complex legal localizer coefficients**; no positivity or sign assumption is required.

### Why the polylog proof has huge margin

Take `delta_0=1/3`. Since

\[
H=Q^{2\beta-1+o(1)}
\]

and `beta<7/12`, for `S<=Q^{1/3}`

\[
S^2H
\le
Q^{2/3+1/6+o(1)}
=
Q^{5/6+o(1)}.
\tag{T4.6}
\]

Thus

\[
S^2H/Q\le Q^{-1/6+o(1)},
\]

which absorbs every fixed dyadic support constant. The hostile-certified compression need never approach the actual first-regime transition.

---

## 5. Inverse-phi square mass

The diagonal energy contains

\[
\sum_{s\asymp S}\frac1{\phi(s)^2}.
\]

G478's bound

\[
\boxed{
\sum_{s\asymp S}\frac1{\phi(s)^2}\ll S^{-1}
}
\tag{T5.1}
\]

is correct.

A complete proof: define

\[
g(n)=\left(\frac n{\phi(n)}\right)^2.
\]

For every prime power `p^k`, `k>=1`,

\[
g(p^k)=\left(1-\frac1p\right)^{-2}=1+a_p,
\]

where

\[
a_p=\frac{2p-1}{(p-1)^2}=O(1/p).
\]

Thus

\[
g(n)=\sum_{d|n}a(d)
\]

with `a` multiplicative and supported on squarefree `d`, and

\[
\sum_d\frac{|a(d)|}{d}
=
\prod_p\left(1+\frac{|a_p|}{p}\right)<\infty
\]

because `a_p/p=O(p^{-2})`. Hence

\[
\sum_{n\le X}g(n)\ll X.
\]

On `s~S`, `phi(s)^{-2}=g(s)s^{-2}`, which proves (T5.1).

The exact restrictions `s` squarefree, `(s,r)=1`, and `rs~Q` only reduce this positive mass. `CHECKER.py` also performs a finite dyadic sanity check.

---

## 6. Primitive large-sieve weights and Cauchy ledger

The cached Vaughan Theorem 4 states the primitive-character multiplicative large sieve in the exact form

\[
\boxed{
\sum_{r\le R}\frac r{\phi(r)}
\sum_{\chi\bmod r}^{*}
\left|\sum_n c_n\chi(n)\right|^2
\ll
(U+R^2)\sum_n|c_n|^2.
}
\tag{T6.1}
\]

For

\[
D_\chi=P_{1,\chi}P_{2,\chi}
=
\sum_{n\asymp U}c_n\chi(n),
\]

the ordered semiprime representation gives

\[
\sum_n|c_n|^2\ll U L^C.
\tag{T6.2}
\]

The diagonal lift energy gives

\[
\sum_{r\asymp R_c}\frac r{\phi(r)}
\sum_{\chi}^{*}|L_{r,\chi}|^2
\ll
R_c^2\frac HS L^C.
\tag{T6.3}
\]

From (T6.1), since `r~R_c`,

\[
\sum_{r\asymp R_c}\frac1{\phi(r)}
\sum_{\chi}^{*}|D_\chi|^2
\ll
R_c^{-1}(R_c^2+U)U L^C.
\tag{T6.4}
\]

The exact Gauss magnitude for primitive `chi` is

\[
|\tau_r(\chi)|=\sqrt r,
\]

and the coefficient in the moment is `sqrt(r)/phi(r)`. G478 splits it exactly as

\[
\frac{\sqrt r}{\phi(r)}
=
\left(\frac r{\phi(r)}\right)^{1/2}
\left(\frac1{\phi(r)}\right)^{1/2}.
\tag{T6.5}
\]

Thus Cauchy with (T6.3) and (T6.4) contains no missing `R_c`, conductor multiplicity, or `phi` factor:

\[
\mathfrak G(S)
\ll
\left(R_c^2\frac HS\right)^{1/2}
\left(R_c^{-1}(R_c^2+U)U\right)^{1/2}L^C.
\tag{T6.6}
\]

In the fixed-margin first regime `R_c^2>=U`, with

\[
R_c=Q/S,
\qquad
U=QH,
\]
this is exactly

\[
\boxed{
\mathfrak G(S)\ll Q^2H S^{-2}L^C.
}
\tag{T6.7}
\]

The checker verifies this exponent identity independently.

---

## 7. Legal Route125 localizers

G418 gives the precise theorem interface: the transformed compact-box weight has normalized derivatives bounded by fixed polylogarithmic powers and admits a tensor Fourier/Mellin expansion into a `L^{C_tens}`-controlled superposition of one-variable weights in

\[
q,h,p_1,p_2,
\]

with arbitrary-power small truncation error.

After `q=rs`, a separated q-weight becomes for fixed `r` an arbitrary bounded complex coefficient

\[
W_r(s)=w_q(rs).
\]

The h-weight remains a one-variable coefficient `a_h`, while the prime weights remain one-variable prime coefficients. Because the lift energy is literally diagonal, arbitrary complex phases in `W_r(s)` and `a_h` disappear into absolute squares. The semiprime large sieve is equally uniform in arbitrary coefficient sequences with the prescribed `L^2` norm.

Therefore G478 is uniform over the **legal normalized Route125 localizer class**.

The bookkeeping exponent should be written

\[
C_*=C_*(\text{fixed localizer norm class}),
\]

and the tail threshold should technically be

\[
B=B(A,C_*).
\]

Route206's notation `B(A)` is harmless only because the Route125 localizer norm class is fixed once and for all. It would not be uniform over arbitrarily rescaled or unbounded localizers, which are not legal inputs.

---

## 8. Route125 H^{-1} restoration

The physical M2 block in G418 is

\[
\mathcal B
=
H^{-1}\,\mathfrak G
\tag{T8.1}
\]

up to the fixed polylog tensor/logarithmic factors already included in `C_*`.

Therefore (T6.7) gives

\[
\mathcal B(S)
\ll
H^{-1}Q^2H S^{-2}L^{C_*}
=
\boxed{N S^{-2}L^{C_*}},
\tag{T8.2}
\]

because `Q^2=N`.

There is no extra h-family cardinality to restore: the complete material-frequency h-polynomial was already inside the character energy before Cauchy. This is exactly why freezing an individual frequency would be the wrong ledger.

---

## 9. Polylog tail and the clean G448 handoff

Let `L=log N` and fix any desired final exponent `A>0`. Choose

\[
B>\frac{A+C_*}{2}.
\tag{T9.1}
\]

Now fix once and for all

\[
\boxed{\delta_0=1/3.}
\tag{T9.2}
\]

This lies safely below `5/12`, the uniform G448 large-lift threshold.

### 9.1 G478 range: `L^B<s<Q^{1/3}`

Dyadically summing (T8.2), the geometric `S^{-2}` tail gives

\[
\sum_{L^B\lesssim S<Q^{1/3}}
\mathcal B(S)
\ll
N L^{C_*-2B}
\ll_A NL^{-A}.
\tag{T9.3}
\]

No factor equal to the number of literal lifts is restored: each block estimate already sums the entire lift family in that block before Cauchy.

### 9.2 G448 range: `s>=Q^{1/3}`

G448 proves for every fixed `delta<5/12`

\[
\mathcal B_{s\ge Q^\delta}
\ll
N^{1-3\delta/4+o(1)}.
\]

At `delta=1/3`,

\[
\mathcal B_{s\ge Q^{1/3}}
\ll
N^{3/4+o(1)},
\tag{T9.4}
\]

which is smaller than `NL^{-A}` for every fixed `A`.

Thus the **entire nonprincipal lift tail**

\[
\boxed{s>L^B}
\]

is arbitrary-log negligible after combining G478 and G448. This is a fully quantitative statement; no nonuniform interpretation of `s=N^{o(1)}` is needed.

### 9.3 Transition boundary

The actual G448 first-regime boundary is

\[
S=Q^{1-\beta},
\qquad S^2H=Q.
\]

G491 does **not** extend the G478 diagonal estimate to that boundary. The fixed handoff at `Q^{1/3}` occurs far earlier and G448 takes over, so there is no gap and no need to decide the equality case.

This is the recommended repaired Route206 formulation.

---

## 10. Principal, zero, and nonprimitive-numerator terms

### Principal character

The original principal character has primitive conductor `r=1`, so it is not contained in the G478 near-primitive block `r~Q/S` with `S<=Q^{1/3}`. G448 already proves

\[
H^{-1}\mathfrak G_{\rm princ}
\ll
QH N^{o(1)}
=
N^{\beta+o(1)},
\qquad
\beta<7/12,
\tag{T10.1}
\]

a fixed-power saving. It may therefore be removed separately before applying Route206.

### Poisson zero mode

The Route190/418 M2 joint character moment is the **material nonzero-frequency component** with `h~H`. The Route125 Poisson zero mode is a distinct component and is not compressed by G478. The `H^{-1}` normalization in (T8.1) belongs to the material-frequency block. Route206 must not be promoted as a theorem about the zero mode or the whole original two-Möbius expression.

### Nonprimitive numerator `(Nh,q)>1`

G448's general induced Gauss formula contains the Ramanujan factor `c_s(Nh)`, so the primitive-layer lift cancellation cannot be transferred blindly across numerator gcd layers. G418/Route190 already descends those layers and proves them fixed-power smaller; G478 correctly attaches only to the unique critical primitive numerator layer `(Nh,q)=1`.

Hence no zero/principal/gcd term is silently absorbed into the new lift-diagonal theorem.

---

## 11. Fixed adversarial target N

On the critical layer `(Nh,q)=1`,

\[
(N,r)=1.
\]

The target appears in G478 only through the inherited character phase

\[
\overline{\chi^*(N)},
\]

which has modulus one. Every estimate is performed for the fixed target; no sum, mean square, or exceptional-set argument over `N` is used.

The constants are uniform in `N` once the legal localizer class, the final requested `A`, and the fixed handoff `delta_0` are chosen.

---

## 12. Final hostile classification

- exact lift coefficient `chi*(s)/phi(s)`: **PASS**;
- surviving lift Möbius sign `mu(s)`: **NO; cancels exactly**;
- induced-character multiplicity: **PASS; unique conductor/lift, no hidden factor**;
- prime-box coprimality removal in G478 range: **PASS with fixed support margin**;
- retained `(h,s)=1`: **PASS and essential for pure diagonal**;
- bare condition `S^2H<Q` up to the boundary: **REPAIR REQUIRED**;
- fixed-margin condition `C_supp S^2H<Q`: **PASS**;
- `sum_{s~S}phi(s)^(-2)<<S^(-1)`: **PASS**;
- primitive large-sieve weight / Cauchy conversion: **PASS**;
- dyadic conductor/lift family count: **PASS; no missing literal-s count**;
- Route125 `H^-1`: **PASS**;
- arbitrary legal normalized localizers: **PASS, with `B` depending on the fixed localizer norm exponent**;
- fixed adversarial `N`: **PASS; no target averaging**;
- principal character: **separately power-deleted by G448**;
- Poisson zero mode: **outside Route206 component**;
- G478-to-G448 handoff: **PASS via any fixed `delta_0<5/12`, e.g. 1/3**;
- global nonprincipal lift compression to `s<=log^B N`: **HOSTILE PASS**;
- primitive `s=1` face deleted: **NO**;
- whole M2 deleted: **NO**;
- Goldbach conjecture: **OPEN**.
## 13. Freeze record

- RESULT frozen read-only at: 2026-08-30T23:31:39+08:00
- RESULT SHA-256: `9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e`
- Final exact checker and strict UTF-8 validation immediately before freeze: PASS.
