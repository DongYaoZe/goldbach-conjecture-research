# G228 TRACE — pre-Cauchy boundary-coefficient summation order

Date: 2026-08-30
Durable child: `goldbach-g228-260830`
Logical session: `s_72091ea5fa35fc712ff07c2e`

## 0. Scope and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G228.md` before research. This child studies the Route102 boundary coefficient
\[
M_R(m)=\sum_{d\mid m,\ d\le R}\mu(d),\qquad
Q_R(n)=-\sum_{m\mid n,\ m>1}M_R(m)\Lambda(n/m),
\]
with `R=exp((log log(3N))^3)`, and the fixed-N kernels
\[
K_{PP}(N)=\sum_{m_1,m_2>1}M_R(m_1)M_R(m_2)
 \sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s),
\]
\[
K_{PM}(N)=\sum_{m>1}M_R(m)\sum_{mr+y=N}\Lambda(r)\mu(y).
\]
No Lean/lake. No push. All writes are confined to `outputs/G228/`.

## 1. Project sources independently read

Read in full or at the cited theorem/derivation locations:

- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`.
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`.
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`.
- `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`.
- `synthesis/PARENT_ROUTE_103_MR_first_moment_reduced_AP_candidate.md`.
- `synthesis/PARENT_ROUTE_104_QR_sign_no_go.md`.
- `outputs/G153/RESULT.md`, `outputs/G183/RESULT.md`, `outputs/G195/RESULT.md`,
  `outputs/G197/RESULT.md`, `outputs/G219/RESULT.md`, `outputs/G220/RESULT.md`.

Key certified inputs retained:

1. Route102 exact algebra: if
   \[
   A_R(n):=(\mu_{\le R}*\log)(n)=(M_R*\Lambda)(n),
   \]
   where `*` here is Dirichlet convolution, then
   \[
   A_R=\Lambda-Q_R,\qquad A_R-\Lambda=-Q_R.
   \]
2. G219/Route100: the low-a prime packet
   \[
   P_R(N):=\sum_{d\le R}\mu(d)\sum_{t<N/d}\log t\,\Lambda(N-dt)
   =\mathfrak S(N)N+O_A(NL^{-A}),
   \]
   and the low-low packet with the Route086 centered atom is
   `mathfrak S(N)N+O_A(NL^{-A})`; its centered `d=1` atom is only
   `O(mathfrak S R^2 L)`, hence the ordinary double-log low-low packet has
   the same asymptotic.
3. G219 directly checked Murty--Vatwani Prop. 3; this child also extracted the
   statement from the cached primary PDF. It is an all-residue maximal
   Bombieri--Vinogradov theorem for `mu` through
   `q<=x^(1/2)/(log x)^B`, with arbitrary fixed logarithmic saving.
4. G183/G195: Maynard III gives a genuine factorable reduced product-AP
   corridor, but the theorem controls a centered congruence distribution,
   not a condition that the quotient after division by the modulus is also
   prime.
5. G197: the nonfactorable complement of that modulus corridor has positive
   density; factorability alone cannot cover the shell.
6. G220: absolute parity mass is too large; cancellation must occur before
   absolute values.

## 2. Primary theorem interfaces checked

### 2.1 Murty--Vatwani

Direct `pdftotext` extraction from `literature/murty_vatwani_chowla.pdf`
verified Proposition 3: for every `A>0` some `B(A)>0` gives an all-residue,
maximal-in-y mean estimate for Mobius progression sums through the classical
root range. This is exactly the input needed below after the complete
`1*Lambda=log` regrouping in `K_PM`.

### 2.2 Maynard III

Read `outputs/G127/sources/maynard_III/Uniform.tex` around
`prpstn:Zhang` and its proof. The theorem sums centered product-progression
discrepancies over a factorized modulus family; the residue is fixed/reduced.
The G195 exponent inequalities are source-faithful. Importantly, a congruence
`uv == N (mod q)` does not encode that `(N-uv)/q` is prime.

### 2.3 Fouvry--Radziwill

Read `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex` around
Corollary 1.1 and the main dispersion theorem. It treats multiplicative
convolutions in a fixed residue class, with one Siegel--Walfisz sequence, and
can pass slightly beyond the square-root modulus range in unbalanced regimes.
It still does not attach a von-Mangoldt weight to the quotient
`(N-mn)/q`.

### 2.4 Runbo Li v6

Read `main.tex` directly from `literature/runbo_li_2602.20917v6.tar`.
Theorem 1.1-type bilinear modulus result controls prime AP discrepancy with
factorable divisor-bounded modulus weights (e.g. conditions
`Q1^2 Q2 < x^(1-eps)` and `Q1^7 Q2^12 < x^(4-eps)` in the displayed theorem).
Again the prime is the AP variable, not an additional prime quotient of a
product congruence.

### 2.5 Yang and Wright

Read the Yang primary source from `outputs/G191/sources/yang_2608.13299.tar`:
its convolution-type BV theorem uses well-factorable modulus weights and
controls `l p == a (mod qd)` discrepancies. Read the Wright primary source
`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`: it improves
unbalanced-convolution/Kloosterman interfaces, but remains a product
progression theorem with a fixed residue and a Siegel--Walfisz input. Neither
theorem supplies a second prime condition on the quotient.

## 3. New exact boundary algebra

Use `\oplus` below for additive convolution at the fixed integer `N`:
\[
(f\oplus g)(N):=\sum_{x+y=N}f(x)g(y).
\]
Define
\[
A_R:=\mu_{\le R}*\log=M_R*\Lambda=\Lambda-Q_R.
\]
Since `M_R(1)=1`, the restriction `m>1` in the Route102 kernels is exactly
\[
\sum_{m\mid n,m>1}M_R(m)\Lambda(n/m)=A_R(n)-\Lambda(n)=-Q_R(n).
\]
This gives, without estimates,
\[
\boxed{K_{PP}=(A_R-\Lambda)\oplus(A_R-\Lambda)}
\]
and
\[
\boxed{K_{PM}=(A_R-\Lambda)\oplus\mu}.
\]
Therefore
\[
\boxed{K_{PP}=A_R\oplus A_R-2\Lambda\oplus A_R+\Lambda\oplus\Lambda},
\tag{G228.1}
\]
\[
\boxed{K_{PM}=A_R\oplus\mu-\Lambda\oplus\mu}.
\tag{G228.2}
\]
These identities isolate the exact codimension-one `m=1` faces created when
one completes the short-divisor sum to use `1*Lambda=log`.

## 4. The theorem-compatible enlarged packets

Expanding `A_R` gives
\[
(A_R\oplus\mu)(N)
=\sum_{d\le R}\mu(d)\sum_{dt+y=N}\log t\,\mu(y).
\tag{G228.3}
\]
For each fixed `d`, `y == N (mod d)` and the modulus is `d<=R`, far inside
the Mobius-BV range. Murty--Vatwani therefore gives
\[
\boxed{A_R\oplus\mu=O_A(NL^{-A}).}
\tag{G228.4}
\]
This is precisely Route100's low-a Mobius packet, now reached directly from
the one-short-divisor expansion of the Route102 boundary kernel.

Similarly,
\[
(\Lambda\oplus A_R)(N)=P_R(N)
=\mathfrak S(N)N+O_A(NL^{-A}).
\tag{G228.5}
\]
Moreover
\[
(A_R\oplus A_R)(N)
=\sum_{d,e\le R}\mu(d)\mu(e)
  \sum_{dt+eu=N}\log t\log u.
\tag{G228.6}
\]
This is the ordinary double-log part of Route100's low-low overlap. G219's
centered `u=1` atom is `O(\mathfrak S R^2L)`, hence
\[
\boxed{A_R\oplus A_R=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{G228.7}
\]

Combining (G228.1)--(G228.7) gives the two decisive reductions
\[
\boxed{
K_{PP}(N)=r_\Lambda(N)-\mathfrak S(N)N+O_A(NL^{-A}),
}
\tag{G228.8}
\]
where `r_Lambda=Lambda\oplus Lambda`, and
\[
\boxed{
K_{PM}(N)=-(\Lambda\oplus\mu)(N)+O_A(NL^{-A}).
}
\tag{G228.9}
\]
Thus the pre-Cauchy regrouping succeeds on the enlarged packets but exposes,
rather than removes, two critical reflected boundary correlations.

## 5. GCD / nonprimitive bookkeeping for the legal regrouping

Consider the PP one-side complete regrouping. Expanding
`M_R(m_1)=sum_{d|m_1,d<=R}mu(d)` and writing `m_1=d k`, summing all `k>=1`
against `Lambda(r)` produces `t=kr` with coefficient
`sum_{kr=t}Lambda(r)=log t`. The equation becomes
\[
dt+m_2s=N.
\]
For fixed `d,m_2`, put `g=(d,m_2)`. There are no solutions unless `g|N`.
After division, the prime `s` lies in
\[
(m_2/g)s\equiv N/g\pmod{d/g}.
\]
The modulus `d/g<=R` is fixed before the prime sum and is always in the
classical BV/Siegel--Walfisz range. Since `(m_2/g,d/g)=1`, the class is
reduced exactly when `(N/g,d/g)=1`. If it is nonreduced, any **genuine
prime** in the class must divide `(N/g,d/g)`, hence is `<=d/g<=R`; on every
macroscopic genuine-prime dyadic box that sector is empty. Proper prime powers
with base dividing `d/g` may remain and are retained inside G219's full
von-Mangoldt low-boundary estimate rather than discarded cellwise. Thus there
is no hidden illegal large modulus in the complete regrouping.

For PM, after complete regrouping one has simply `dt+y=N`; Murty--Vatwani
already maximizes over all residues, so no reduced-residue hypothesis is
needed.

## 6. Why dyadic partitioning does not remove the boundary face

The crucial point is that the legal smoothing uses the complete identity
\[
\sum_{k\mid t}\Lambda(t/k)=\log t.
\]
The target restriction `m=dk>1` deletes exactly the single pair `d=k=1`.
At `d=1`, summing only `k>=2` gives instead
\[
\sum_{k\mid t,k\ge2}\Lambda(t/k)=\log t-\Lambda(t).
\tag{G228.10}
\]
Hence any dyadic partition of `k>=2`, after all dyadic boxes are recombined,
reconstructs `log-Lambda`, not `log`. The missing `k=1` box is exactly the
reflected prime face in (G228.8)--(G228.9).

At the level of an individual dyadic `k` box the coefficient is
\[
L_K(t)=\sum_{k\mid t,k\asymp K}\Lambda(t/k),
\]
a genuine divisor-prime convolution rather than a smooth logarithm. Current
Maynard/FR/Runbo-Li/Yang product-progression theorems may estimate centered
congruence distribution of such products in appropriate factorable or
unbalanced ranges, but in the fixed-N equation the remaining quotient is
still required to be prime (PP) or Mobius-weighted (PM). Dropping that
quotient condition changes the kernel. Keeping it recreates the same
reflected correlation.

## 7. Current interpretation

- There is a **fully legal pre-Cauchy summation order** after adjoining the
  `m=1` face: the modulus is the short divisor `d<=R`, and all gcd/nonprimitive
  sectors are explicit.
- The enlarged PM packet is killed by Mobius BV.
- The enlarged PP packets needed in inclusion-exclusion are exactly the
  already-certified Route100 low-boundary prime/low-low packets.
- The target kernels differ from those packets by critical `m=1` faces.
- A bound `K_PP=o(N/log N)` strong enough for the intended closure would imply
  `r_Lambda(N)=mathfrak S(N)N+o(N/log N)`, i.e. essentially the binary
  Goldbach asymptotic at this fixed `N`; it is therefore not a consequence of
  the currently cited distribution theorems.
- A bound `K_PM=o(N/log N)` would require the corresponding fixed reflected
  prime--Mobius cancellation `Lambda\oplus mu=o(N/log N)` up to the already
  negligible low-boundary packet; no cited theorem supplies this.

Goldbach remains open.
## 8. Fixed-share exponent audit of all natural one-expansion orientations

To make the no-go finite rather than rhetorical, place the PP kernel in a
fixed-share dyadic box
\[
m_1\asymp N^\alpha,\quad m_2\asymp N^\beta,\quad
r\asymp N^{1-\alpha},\quad s\asymp N^{1-\beta},
\]
with both additive summands bounded away from 0 and N. Expand
`m_1=d k`, `d<=R=N^{o(1)}`, hence `k=N^{\alpha+o(1)}`.

### Orientation PP-r: try to sum `r` as the AP prime

Modulo `m_2/g`, `g=(m_1,m_2)`, one has a formally admissible prime modulus of
size `N^{\beta-v_g}` and prime length `N^{1-\alpha}`. Ignoring the gcd
exponent, classical BV would demand
\[
\boxed{\alpha+2\beta<1.}
\tag{G228.11}
\]
But the exact equality also requires
\[
s=(N-m_1r)/m_2
\]
to be prime. Prime BV estimates the progression of `r`; it does not attach
`Lambda` to this quotient. Freezing `s` instead removes the AP sum. Thus even
inside (G228.11) the actual PP box is not a one-prime BV packet.

### Orientation PP-s: reflect the roles

Classical BV would formally require
\[
\boxed{2\alpha+\beta<1,}
\tag{G228.12}
\]
but the quotient `r=(N-m_2s)/m_1` must still be prime. The same mismatch
remains. On the diagonal, either elementary root-range condition gives only
`t<1/3`; more importantly, satisfying it still does not remove the second
prime condition.

### Orientation PP-product: use a current convolution theorem before completing k

The product `kr` has length scale
\[
K\cdot P=N^{\alpha}N^{1-\alpha}=N^{1+o(1)}.
\]
Modulo `m_2` the congruence is
\[
d(kr)\equiv N\pmod{m_2}.
\]
Maynard/FR/Runbo-Li/Yang can control centered distribution of such a product
in portions of the factorable/unbalanced modulus range. However the exact
fixed-N kernel additionally requires
\[
s=(N-dkr)/m_2
\]
to be prime. This quotient-prime requirement is absent from all checked
product-AP theorem statements. The reflected product orientation
`m_2s mod dk` leaves the quotient `r` prime instead. Therefore those theorems
can control a relaxed congruence packet, not the PP kernel.

### Orientation PP-complete: sum every k first

Now `sum_{kr=t}Lambda(r)=log t`, the second-prime quotient disappears, and the
remaining live prime sees only the subpower modulus `d/(d,m_2)<=R`. This is
the unique orientation among the above that actually matches a standard
one-prime progression theorem without dropping a condition. It controls the
enlarged packet `A_R\oplus(A_R-Lambda)`, but includes the forbidden
`d=k=1` face. Removing that face gives exactly `P_R-r_Lambda`, hence restores
(G228.8).

### PM-direct orientation

On a box `m~N^alpha`, `r~N^(1-alpha)`, `y~N`, Mobius BV would formally allow
modulus `m` only through `alpha<1/2` (up to logarithmic margin). Yet the terms
sample the progression `y==N (mod m)` with the extra condition that
`(N-y)/m` is prime. The maximal Mobius-BV theorem does not include that
prime-quotient weight. Thus the root-range inequality by itself is not a
legal estimate of `K_PM`.

### PM-complete orientation

After `m=dk` and the complete `k,r` convolution, `dt+y=N` and the modulus is
just `d<=R`. Murty--Vatwani applies with all residues and arbitrary log
saving. Again this is the enlarged `A_R\oplus mu` packet; removing the
single `d=k=1` face leaves `-Lambda\oplus mu` as in (G228.9).

These orientations exhaust the natural choices after expanding exactly one
short Mobius divisor sum: keep either prime live, package one multiplicative
pair for a product-progression theorem, or complete the pair to `log`.
Only the last choice removes the reflected quotient condition, and it does so
at the exact cost of the `m=1` face.

## 9. Dyadic no-escape statement

Let `{I_j}` be any disjoint dyadic partition of the integers `k>=2`. On one
box define
\[
L_j(t)=\sum_{k\mid t,\ k\in I_j}\Lambda(t/k).
\]
The individual `L_j` may be attacked by Type-I/II or unbalanced-convolution
methods when their length exponents fit those theorems. But exactly
\[
\sum_jL_j(t)=\log t-\Lambda(t).
\]
Therefore a proof that recombines **all** dyadic `k>=2` boxes must still
account for the `-Lambda(t)` face. Omitting boxes loses part of the target;
including `k=1` changes the target to the enlarged packet. This is an exact
finite-family obstruction, independent of the detailed exponent frontier of
Maynard, Li, Yang, Wright, or FR.

No theorem-controlled positive-density sector of the **actual fixed-N PP or
PM kernel** was certified by this exercise. What is fully theorem-controlled
is the enlarged complete-k packet. The distinction matters: current
product-AP theorems control relaxed congruence discrepancies, whereas the
actual fixed-N sectors still contain the reflected quotient prime/Mobius
condition.

## 10. Reconciliation with concurrent G221--G227

The concurrent child results were read before finalization.

- G221's exact two-toggle cutoff-crossing boundaryization is compatible with
  (G228.8)--(G228.9): it compresses internal divisor parity to cutoff
  crossings but explicitly does not estimate the complete boundary
  convolution. G228 identifies the `m=1` reflected faces that remain when one
  instead tries the complete-short-divisor/BV ordering.
- G225 repairs Route102's `M_R` prime recursion (`p||m` or radicalization) and
  emphasizes that every `Lambda` kernel includes proper prime powers. G228
  does not use the faulty recursion. In Section 5 above, the nonprimitive
  macroscopic **genuine-prime** sector is empty. Proper prime powers with base
  `p<=R` can remain and must not be discarded cellwise: their coupling to the
  outer `m_2` sum can have multiplicity. The G219 low-boundary theorem is
  formulated with the full von-Mangoldt weight and already retains these terms,
  so the enlarged-packet estimate needs no illegal prime-power deletion. This is
  the required repair to the shorthand "prime" wording.
- G226 proves `sum M_R^2 >> X`, reinforcing why the complete signed regrouping
  must occur before Cauchy/absolute values.
- G227 strengthens the reduced-AP first moment but gives an explicit
  nonprimitive counterexample for raw `M_R` progressions. G228 does not use a
  nonprimitive `M_R` AP estimate. In the PP complete-k orientation, after
  dividing by `g=(d,m_2)`, the live-prime class modulo `d/g` is either reduced
  or supported on a small-base prime-power endpoint already separated above.
  In PM, Murty--Vatwani allows all residues.

## 11. Relation to the literal centered `y>R` Route102 packet

The task's `K_PM` is the unrestricted-y kernel. Route102's centered term uses
`y>R`. The difference is harmless at the present scale. For `y<=R`,
\[
\left|\sum_{m>1,mr=N-y}M_R(m)\Lambda(r)\right|
=|A_R(N-y)-\Lambda(N-y)|
\le \tau(N-y)\log N=N^{o(1)}.
\]
Summing over `y<=R=N^{o(1)}` remains `N^{o(1)}`. Hence the literal centered
kernel satisfies the parallel reduction
\[
K_{PM}^{y>R}(N)
=-\sum_{r+y=N,\ y>R}\Lambda(r)\mu(y)
+O_A(NL^{-A}).
\tag{G228.13}
\]

## 12. Strength of the PP obstruction

From (G228.8), any estimate of the intended strength
\[
K_{PP}(N)=o(N/\log N)
\]
would yield
\[
r_\Lambda(N)=\mathfrak S(N)N+o(N/\log N).
\]
Proper prime-power pairs contribute only `O(N^{1/2+o(1)})`, while the even-N
singular series is positive. Thus this is already strong enough to imply the
binary Goldbach asymptotic, hence Goldbach for all sufficiently large even
`N` after the standard finite remainder. In this precise sense, a complete
PP estimate after the G228 reduction is not a merely technical BV corollary;
it is essentially the target theorem itself.

For PM, (G228.9)/(G228.13) identifies the missing statement as fixed-N
prime--Mobius reflection cancellation. The checked sources contain no theorem
of the required pointwise strength for this correlation.

## 13. Final verification

- Re-ran check_boundary_identities.py: PASS: 294 (R,N) cases.
- Initial diagnostic-output encoding check found only that PowerShell Tee-Object
  had written check_boundary_identities.txt in a Windows Unicode encoding;
  the file was rewritten as UTF-8. TRACE.md and RESULT.md were unaffected.
- Final UTF-8 read check passes for all five child artifacts.
- No literal escape corruption remains in TRACE.md or RESULT.md.
- RESULT.md SHA-256:
  $hash.
- The same hash is preserved in outputs/G228/RESULT.sha256 and was verified
  byte-for-byte against the current RESULT.md.
- No Lean/lake command was run. No Git push was performed.
- Workspace writes made by this child are confined to outputs/G228/; the
  required durable LWS registry bind/completion operations occur in the LWS
  supervisor repository, not in the Goldbach workspace.

## 14. Durable completion

The first `child-complete` attempt was blocked by a stale child-spawn record in
`WINDOW_BOUND`. Safe `child-spawn-reconcile` moved it to
`RECONCILE_REQUIRED` with the explicit instruction not to replay open/send.
Read-only UI Automation then established that the exact LWS-owned HWND
`2559748` had already transitioned to a real conversation titled
`Goldbach Research Task`, URL
`https://chatgpt.com/c/6a932dd6-bf40-83e8-9d21-e1457f730077`; ChatGPT had
canonicalized away the project-prefixed route, which is why automatic
project-id reconciliation could not certify it. The exact existing
conversation was adopted as worker `worker_d85c4d2c66da`; the spawn record was
terminalized through the public LWS registry model with provenance metadata
and `prompt_replayed=false`. No prompt was resent.

Final LWS `child-complete` succeeded:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- generation: `1`;
- protocol revision: `4`;
- completion ref:
  `sha256:20fd7b15670d2fb62246e5874516b564ad26130a2cda8f8c9e785da2719dcb96`.
