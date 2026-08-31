# G706 TRACE — direct signed attack on U1 Stage-A constant projection X_c

Date: 2026-08-31  
Durable child: `goldbach-g706-260831`  
Logical session: `s_e8d6b0a2cb894c055266c014`

## T00 — protocol, session, scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G706.md` first.  Started a fresh Local Shell logical session, entered Goal mode, and bound

`goldbach-g706-260831`

to `s_e8d6b0a2cb894c055266c014`.

Task scope: attack, before positivity, the bounded-nonzero-`c` constant material projection

\[
X_c=\sum_{\omega:c_\omega=c}W_\omega\mathcal V_\omega
\]

left by hostile-certified Route342.  Fixed adversarial even `N` throughout.  No target averaging.  No Lean/lake.  No push.  All G706 writes are under `outputs/G706`.

G706 has no blind fence.

## T01 — project-source ledger

Read directly:

- `synthesis/PARENT_ROUTE_342_hostile_certified_U1_affine_arithmetic_centering.md`;
- `synthesis/PARENT_ROUTE_293_U1_prime_residual_affine_E2_covariance_target.md`;
- `synthesis/PARENT_ROUTE_316_hostile_certified_U1_affine_E2_singular_series_obstruction.md`;
- `synthesis/PARENT_ROUTE_335_hostile_certified_U1_linear_and_literal_diagonal_barriers.md`;
- `outputs/G646/RESULT.md`, `TRACE.md`;
- `outputs/G653/RESULT.md`;
- `outputs/G657/RESULT.md`;
- `outputs/G671/RESULT.md`;
- `outputs/G674/RESULT.md`;
- `outputs/G682/RESULT.md`;
- `outputs/G575/RESULT.md`;
- `outputs/G628/RESULT.md`;
- `outputs/G583/RESULT.md`, `TRACE.md`;
- `outputs/G550/RESULT.md`;
- `outputs/G528/RESULT.md`;
- `outputs/G673/RESULT.md`;
- `outputs/G675/RESULT.md`;
- `outputs/G688/RESULT.md` as a comparison/consistency source after independently isolating the constant-projection target.

No external theorem is used positively in the new G706 lemmas.  All promoted G706 mathematics is exact algebra/local averaging plus hostile-certified project geometry.

A current comparison-only web probe on 2026-08-31 included:

- Leon Chou, Summer Haag, Jake Huryn, Andrew Ledoan, **“The error term in counting prime pairs,”** *Journal of Number Theory* 278 (2026), 422–450, DOI `10.1016/j.jnt.2025.04.009` — relates prime-pair Hardy–Littlewood error to prime exponential-sum norms, but does not state the fixed-target growing-slope, physical-`c_h` weighted theorem needed here;
- classical linear-form prime literature surfaced by the same search, likewise not matching the exact fixed-target coefficient/one-count interface.

No literature result from this probe is used as a premise of the G706 proof.

## T02 — hostile-certified live geometry

At U1 equality,

\[
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\]

\[
R=H^2,\quad G=N^{3/2-2\beta},\quad RG=Q_0,\quad HRG=P,
\]

with compact strict `9/16<beta<7/12`.

Prime-residual states have

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime}.
\]

The exact bounded nonzero-shift incidence is

\[
h_2q_1-h_1q_2=kn,
\qquad n\asymp P\text{ prime},
\qquad0<|k|=O(1).
\]

Material gcd descent:

\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad(a_1,a_2)=1,
\qquad c=k/e\in\mathbb Z\setminus\{0\}.
\]

Hence only `O(1)` `(k,e,c)` possibilities occur on the compact packet.

For fixed residual primes,

\[
A=a_2r_1,\quad B=a_1r_2,\quad C=cn,
\]

and the giant-prime pair satisfies

\[
Ap_1-Bp_2=C,
\qquad(A,B)=1,
\qquad(AB,C)=1.
\]

## T03 — exact physical coefficient chronology

The one-copy pre-triangle packet has the schematic physical phase/weight

\[
\frac1H c_h\,\eta_n\,\mu(r)\,\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right).
\]

The later exact Gram pair is kept jointly as

\[
W_{12}
=c_{h_1}\overline{c_{h_2}}
\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)
\overline{w_n(h_2,r_2,p_2)},
\]

with all one-count, smooth, gcd, target and reciprocity couplings retained.

On prime residuals,

\[
\mu(r_1)\mu(r_2)=+1.
\]

The original residual-free U1 `kappa=mu*mu` coordinate contributes `kappa(1)=1`.  Root numbers are retained at the linear stage, where they exactly reassemble the reciprocal kernel; only in the quadratic Gram do normalized root numbers cancel against their conjugates.  No sign is reused after that positive stage.

## T04 — independent low-prime constant projection

For an odd unconditioned low prime `ell` and fixed bounded nonzero `c`:

- if `ell not| c`, average over primitive material residue pairs `(a1,a2) mod ell !=(0,0)`.  There are `2(ell-1)` one-zero states and `(ell-1)^2` two-unit states.  Using the exact affine local factors gives
  \[
  E\sigma_\ell=\ell^2/(\ell^2-1);
  \]
- if `ell|c`, `(AB,C)=1` forces both slopes units and
  \[
  \sigma_\ell=\ell/(\ell-1)
  \]
  identically;
- parity contributes the constant factor `2` in the maintained flat normalization.

Therefore for a finite unconditioned odd-prime set `P`, CRT yields

\[
\mathfrak A_{\mathcal P}(c)
=2
\prod_{\ell\in\mathcal P,\ell|c}\frac\ell{\ell-1}
\prod_{\ell\in\mathcal P,\ell\nmid c}\frac{\ell^2}{\ell^2-1}.
\]

Thus the finite Stage-A main contains

\[
\sum_c(\mathfrak A_{\mathcal P}(c)-1)X_c.
\]

The task-owned checker independently verifies these rational local averages.  This agrees with G688 after comparison.

## T05 — new exact reciprocal phase-collapse lemma

This is the main G706 advance.

One copy carries

\[
e_n(-Nh\bar q)e(Nh/(qn)),\qquad q=rp.
\]

Opening a covariance pair conjugates the second copy.

From

\[
h_2q_1-h_1q_2=kn
\]

we have modulo n

\[
h_2q_1\equiv h_1q_2,
\]

so, since both q_i are units modulo n,

\[
h_2\bar q_2\equiv h_1\bar q_1\pmod n.
\]

Therefore the modular phase product is exactly 1.

For the Archimedean phase,

\[
\frac{h_1}{q_1}-\frac{h_2}{q_2}
=-\frac{kn}{q_1q_2},
\]

hence

\[
\frac Nn\left(\frac{h_1}{q_1}-\frac{h_2}{q_2}\right)
=-\frac{Nk}{q_1q_2}.
\]

So the complete pair reciprocal phase is exactly

\[
\boxed{e(-Nk/(q_1q_2)).}
\]

It contains neither n nor h_i separately.

The checker verifies this in 28,460 finite exact incidence cases.

## T06 — slow target phase

On `q_i~Q_0=N^(1/2)`, the phase argument `Nk/(q1q2)` is order one for bounded k.

In the clean factor-two model `Q<=q_i<=2Q`, `N=Q^2`, its argument lies between `k/4` and `k` for positive k, total range `3k/4`.  Partial derivatives are `O_k(Q^-1)`, so normalized variation across each dyadic q-coordinate is `O_k(1)`.

Thus this phase is legally absorbable into the smooth coefficient by Abel/variation with constant cost.  It is not a high-frequency input from which a fixed logarithmic saving may be claimed for free.

The statement is deliberately narrow: bounded phases can still correlate with arithmetic signs.  The claim is only that frequency size supplies no automatic saving.

## T07 — material coefficient audit

The certified concrete material implementation provides

\[
|c_h|\ll(1+|h|/H)^{-12},
\]

\[
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1,
\]

and an arbitrary-log-small tail beyond `H(log N)^4`.

The maintained ancestry does not state an exact zero-mean identity for the actual `c_h`, nor multiplicative orthogonality on fixed-c fibres.  G646 explicitly records that only decay/weighted L1 control is certified for this purpose.

Even a hypothetical global identity `sum c_h=0` would not immediately kill X_c: G628 proves that after `(q1,q2,n,k)` is fixed, there is at most one material pair in the entire legal enlarged box.  The X_c sum therefore samples a moving h-pair as the outer state changes; it is not one common unweighted h-average.

Conclusion: using actual c_h requires a genuinely joint cross-state theorem.

## T08 — hard-prime / root-number / sign mechanisms

After T05:

- the hard-prime modular reciprocal phase is exactly trivial;
- the surviving Archimedean phase is independent of n;
- root-number summation cannot be reused after its exact reassembly/unitarity chronology;
- residual Mobius pair is +1;
- deterministic one-count is not an alternating factor.

So any n-average capable of saving a logarithm must act on the remaining physical coefficient/one-count/volume, not on a leftover reciprocal phase.

## T09 — cross-cell relations

The physical Gram swap

\[
(1,2)\leftrightarrow(2,1)
\]

sends

\[
k\to-k,\qquad c\to-c
\]

and conjugates the full joint physical cell.  The swapped archimedean volume is the same object with the two affine forms relabelled.  Hence on the complete oriented packet

\[
X_{-c}=\overline{X_c}.
\]

The surviving target phase also conjugates under k->-k.  Thus ±c produces `2 Re X_c`, not an exact zero.

Principal/uniform centering has already spent the unique uniform mode.  The k=0 geometric compensation is disjoint support.  No exact opposite physical component for X_c was found.

## T10 — theorem-interface result

The desired constant-mode theorem remains: for each bounded nonzero physical c, some fixed delta>0,

\[
|X_c|\ll Q_0P(\log N)^{-4-\delta}.
\]

G706 proves no such bound.

The exact T05 phase collapse sharpens what a future proof must exploit.  It must be a signed covariance across distinct material slopes/semiprime states/hard-prime states, with the physical c_h and one-count volume retained.  It cannot charge its gain to:

- an h progression after outer-state fixation;
- hard-prime reciprocal frequency;
- target reciprocal frequency;
- residual Mobius;
- root-number reuse;
- ±c antisymmetry;
- principal or zero-shift compensation.

A theorem only for centered nonconstant local modes remains insufficient because the constant material projection is separate.

## T11 — diagnostic checker

Created:

- `outputs/G706/check_g706.py`
- `outputs/G706/check_g706.txt`

Output:

```text
G706 CHECK PASS
constant local projections: PASS
exact reciprocal phase-collapse cases: 28460
incidence phase = exp(-2pi i N k/(q1 q2)): PASS
swap k->-k conjugation: PASS
dyadic target-phase total argument variation <= 3|k|/4: PASS
bounded c=k/e fibre count: PASS
```

Finite checks are diagnostic only.

## T12 — final classification before freeze

- constant material projection: proved directly;
- exact pair reciprocal phase collapse: new proved lemma;
- slow surviving target phase: proved scale lemma;
- c_h zero mean: none certified/found;
- ordinary h dispersion: unavailable after fibre rigidity;
- reciprocal hard-prime dispersion: exact phase has disappeared;
- opposite physical component: none found;
- X_c fixed-log bound: OPEN;
- Stage A: OPEN;
- U1 equality: OPEN;
- Goldbach: OPEN.

Final validation/freeze/hash/durable-completion record is appended below after those operations.

## T13 — final freeze / validation

- `outputs/G706/RESULT.md` frozen read-only.
- Frozen RESULT SHA-256:
  `B0BFA0D3D3ACD0F5D95F2DB67884E7FFFC25268BCCFC69C1589A6D49AF879611`.
- `outputs/G706/RESULT.sha256` contains the same digest.
- `outputs/G706/check_g706.py` reports `G706 CHECK PASS`.
- `git diff --check -- outputs/G706`: clean.
- task-local secret scan: no findings.
- child-owned file set before durable completion: `RESULT.md`, `TRACE.md`, `RESULT.sha256`, `check_g706.py`, `check_g706.txt`.
- no Lean/lake; no push.

Durable completion is performed against the frozen RESULT digest above.
