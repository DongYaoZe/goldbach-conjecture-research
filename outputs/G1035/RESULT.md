# G1035 RESULT — outer determinant/one-count covariance theorem for A0

Date: 2026-09-03
Logical Local Shell session: `s_bd2fce3fd9df293dc24e6679`
Task: `G1035 - Outer determinant/one-count covariance theorem for A0`

## Executive verdict

\[
\boxed{\textbf{NO FIXED LOG FOUND FROM FINITE OUTER LAYERS OR FROM A SINGLE DETERMINANT FIBRE.}}
\]

G1035 attacks the exact G917/G1034 A0 scalar one stage before a new positive norm, with the bounded physical `(e,c)` layers, smooth cell `j`, determinant incidence, one-count, residual/giant-prime factorization and the actual Poisson coefficients still coherent.

The attack yields a sharper structural reduction.

1. After Stage A, the entire determinant/Poisson/reciprocal kernel is a fixed compact normalized operator. The sets of physical `e`, nonzero bounded `c`, and smooth cells `j` all have cardinality `O(1)`. A finite change of basis, finite covariance matrix, Hermitian pairing, or bounded-layer orthogonality can change constants only; it cannot by itself create an `N`-dependent factor `(log N)^(-delta)`.

2. Before Stage A, fixing the outer semiprimes `q_1,q_2`, the hard prime `n`, and bounded shift `k` leaves **at most one** admissible material pair `(h_1,h_2)` in the physical box. Thus no long determinant fibre survives in the material coordinate on which a second Poisson/large-sieve cancellation could act.

3. Reversing the order is the only place a genuinely long coordinate appears. With

\[
e=(h_1,h_2),\qquad h_i=e a_i,\qquad (a_1,a_2)=1,\qquad c=k/e\ne0,
\]

the exact determinant is

\[
\boxed{a_2q_1-a_1q_2=cn.}
\tag{1035.1}
\]

For fixed `(a_1,a_2,n,c)` every integer solution is

\[
\boxed{
q_1=q_1^{(0)}+a_1t,\qquad
q_2=q_2^{(0)}+a_2t,
}
\tag{1035.2}
\]

and every live nonzero-shift packet has `a_1 != a_2`. The physical conditions require both affine forms in (1035.2) to be **restricted E2 numbers**

\[
q_i=r_ip_i,\qquad r_i\asymp R\text{ prime},\qquad p_i\asymp G\text{ prime},
\]

with the exact one-count and local projectors. This is the only long outer coordinate left.

4. The four prime-density logarithms are already the natural density of the two restricted-E2 conditions. Therefore the missing factor is not another sieve density. It is precisely a **relative fixed-target covariance saving** for two unequal-slope restricted-E2 affine forms, with the actual physical coefficient retained.

5. The closest source checked, Natalie Evans, *Correlations of almost primes*, Math. Proc. Camb. Phil. Soc. 174 (2023), proves E2 correlation asymptotics for almost all additive shifts in a growing shift interval. That theorem does not supply the present statement: G1035 has one adversarial fixed target, growing unequal slopes `a_1,a_2`, a fixed determinant relation tied to `n`, and extra one-count/projector weights. No source-legal theorem located in the current search bridges those differences.

Hence the requested G1035 theorem is **not proved**. The sharpest new output is the exact outer-coordinate no-free-log diagnosis and a concrete successor theorem below.

The logically weakest direct closure remains the hostile-certified G1034 scalar target

\[
\boxed{
\left|
(\alpha_E-1)\mathcal M_1(N)
+
\alpha_E\sum_{\substack{d\in\mathcal D_N\\d>1}}
\frac{\mathcal M_d(N)}d
\right|
\ll Q_0P(\log N)^{-4-\delta}.
}
\tag{1035.A0}
\]

The analytically sharp earlier-stage successor identified by G1035 is:

> **G1035.OUT — fixed-target unequal-slope restricted-E2 outer covariance theorem.**  For one fixed sufficiently large adversarial even `N`, uniformly on every maintained strict prime-residual U1 cell and every physical bounded `(e,c,j)` state, retain the exact one-count, local/projective divisibility states, actual physical Poisson factors and reciprocal phase before any new positivity. Parametrize the determinant by (1035.2). Prove that the complete signed physical aggregate of the two restricted-E2 affine forms beats its natural `L^{-4}` covariance scale by a fixed logarithm; equivalently, after the exact principal/uniform term appropriate to the maintained centering is kept in the same formula rather than estimated separately,
> \[
> \boxed{
> |\mathcal C_{\rm out}^{\rm phys}(N)|
> \ll Q_0P(\log N)^{-4-\delta}
> }
> \tag{1035.OUT}
> \]
> for some fixed `delta>0`.
>
> The theorem may average over the internal outer variable `t` and over the physical prime/factor states belonging to this one target, but it may **not** average the Goldbach target `N`, replace the growing unequal slopes by an additive same-slope shift theorem, replace the physical one-count by an arbitrary product measure, or first split off the principal/identity resonance by absolute value.

No currently certified argument proves (1035.OUT).

\[
\boxed{\textbf{A0 OPEN. U1 OPEN. BINARY GOLDBACH OPEN.}}
\]

---

## 1. Dependency / provenance gate

G1035 is not STRICT BLIND.

Positive project inputs were independently checked as read-only with matching SHA-256 sidecars before use:

- G628 — prime-residual h-fibre rigidity and unequal-slope restricted-E2 reformulation:
  `ce135378d3e58026e3fbc154896fce87ae906166b6c1cf237b00bfdfb19b2773`.
- G917 — literal theorem-facing A0 scalar:
  `4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5`.
- G919 — joint-circle principal-resonance rigidity:
  `2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da`.
- G974 — normalized compact Stage-A determinant/spectral no-go:
  `3e025ea0dfd9508dc4530f0e25ff1b74fca7151eb1ffcecb767673954135430d`.
- G983 — actual-profile one-sided Mellin/rank-one no-go witness:
  `b6be3ceb68b55534c8dcdb04304331747acf30de120358cb4bfcdca995858e45`.
- G1033 — strict-blind reconstruction of the minimal nonzero-shift principal resonance:
  `323430a793a431fc8d9c29c67bea797c863ee198fb38b61c06ff76b6ce19078e`.
- G1034 — hostile Wave37 A0 synthesis and finite resonance normal form:
  `fd31b84a8c1a3462df9c14b1393af0c3291c071eefd794c6396b003caef5f8c0`.

G975, G976 and G977 were checked and found writable/no-sidecar at the G1035 gate. They are not used positively. Their ideas are already independently repaired/promoted where appropriate by frozen G1033/G1034.

No external analytic theorem is used positively to prove the new G1035 lemmas. The Evans paper is used only as a literature comparison and mismatch audit.

No target averaging is introduced. No Lean/lake. No push.

---

## 2. Exact A0 object kept coherent

Fix a sufficiently large adversarial even target `N` and a maintained compact strict prime-residual U1 equality cell. Put

\[
L=\log N,\qquad Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=P/Q_0,
\]

\[
R=H^2,\qquad G=Q_0/R,
\qquad \frac9{16}<\beta<\frac7{12}.
\tag{1035.3}
\]

Frozen G917 gives, for bounded `e` and nonzero bounded `c`,

\[
\mathcal X_{e,c}(N)
=
\sum_j
\int
\mathcal C_{j,1}(ea_1;r_1p_1)
\overline{\mathcal C_{j,2}(ea_2;r_2p_2)}
 e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
 d\nu^{\rm phys}_{j,e,c,N},
\tag{1035.4}
\]

on the exact shell

\[
\boxed{a_2r_1p_1-a_1r_2p_2=cn,}
\qquad (a_1,a_2)=1.
\tag{1035.5}
\]

The actual material coefficient is

\[
\boxed{
\mathcal C_i(h;q)=\frac{F_i}{q}\widehat W_i(hF_i/q).
}
\tag{1035.6}
\]

The complete literal constant channel is

\[
\boxed{
\mathcal A_0(N)
=
\sum_{(e,c)\in\mathcal K_N}
(\mathfrak A_E(c)-1)\mathcal X_{e,c}(N).
}
\tag{1035.7}
\]

The legal sign chronology is already exhausted exactly as in G917/G1033/G1034:

- original `kappa=mu*mu` contributes `kappa(1)=1`;
- prime-residual Möbius pair is `+1`;
- root number has reconstructed the reciprocal phase and then conjugate-paired;
- `c <-> -c` is Hermitian, not antisymmetric.

Therefore G1035 credits none of these as a new cancellation source.

---

## 3. New outer-kernel normal form

Frozen G974 proves the exact normalized scaling

\[
HRG=P,\qquad R^2G^2=N.
\tag{1035.8}
\]

Write on one compact cell

\[
a_i=Hx_i,\qquad r_i=Ry_i,\qquad p_i=Gz_i,\qquad n=Pu.
\tag{1035.9}
\]

Then the determinant becomes

\[
\boxed{x_2y_1z_1-x_1y_2z_2=cu,}
\tag{1035.10}
\]

and the reciprocal phase is

\[
\boxed{
e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
=
e\!\left(-\frac{ec}{y_1y_2z_1z_2}\right).
}
\tag{1035.11}
\]

If

\[
F_i=\frac{Q_0}{H}f_i^\#,
\]

then

\[
\mathcal C_i(ea_i;r_ip_i)
=\frac1H\,
\frac{f_i^\#}{y_iz_i}
\widehat W_i\!\left(
\frac{e x_i f_i^\#}{y_iz_i}
\right).
\tag{1035.12}
\]

Finally

\[
\delta(a_2r_1p_1-a_1r_2p_2-cn)\,dp_1dp_2
=
\frac{G^2}{P}
\delta(x_2y_1z_1-x_1y_2z_2-cu)\,dz_1dz_2.
\tag{1035.13}
\]

Hence, after extracting the already-known global scale factors, one may write each layer as

\[
\boxed{
\mathcal X_{e,c,j}(N)
=
\mathrm{Scale}_{N,j}
\int_{\Omega_{e,c,j}}
K_{e,c,j}(\xi)\,d\mu^{\rm out}_{N,e,c,j}(\xi),
}
\tag{1035.14}
\]

where:

- `Omega_{e,c,j}` is a fixed compact normalized domain;
- `K_{e,c,j}` is a fixed smooth complex kernel built from (1035.11)--(1035.13), the physical cutoffs and the displayed Poisson transforms;
- `d mu_out` is the exact discrete outer measure in `(a_1,a_2,r_1,r_2,n)` with one-count, primality and local/projective states retained;
- there is no remaining `N`-growing frequency inside `K`.

Equation (1035.14) is simply a reorganization of the frozen exact shell, not a new estimate.

The important new viewpoint is that **all `N`-dependence capable of producing a logarithmic saving is now forced into the outer arithmetic measure `mu_out`**. The normalized fibre kernel itself has no growing oscillatory resource.

---

## 4. Finite-layer no-log lemma

Let

\[
\mathcal I_N=\{(e,c,j): (e,c)\in\mathcal K_N,\ j\text{ a physical compact cell}\}.
\]

On the maintained cell decomposition,

\[
\boxed{\#\mathcal I_N=O(1).}
\tag{1035.15}
\]

The `e,c` family is bounded because `0<|k|=|ec|=O(1)`, and the smooth cell partition has fixed finite multiplicity.

### Lemma 1035.FIN

Suppose a proof step replaces the vector

\[
V_N=(\mathcal X_i(N))_{i\in\mathcal I_N}
\]

by any other basis `T_N V_N` where both `T_N` and `T_N^{-1}` have operator norms bounded by a fixed power of the cell constants and `dim V_N=O(1)`. Then this operation alone cannot improve an a priori bound of scale `S_N` to `S_N L^{-delta}` for any fixed `delta>0`.

**Proof.** Finite-dimensional norm equivalence gives

\[
C_1\|V_N\|\le \|T_NV_N\|\le C_2\|V_N\|
\]

with `C_1,C_2` independent of `N`. An `L^{-delta}` gain tends to zero with `N` and therefore cannot follow from such a bounded coordinate change alone. `QED`.

Consequences:

- G1034's divisor-resonance vector basis is useful bookkeeping but no source of a log by itself;
- summing bounded `c` or `e` states has only `O(1)` orthogonality capacity;
- `c <-> -c` merely replaces two coordinates by a real part;
- finite covariance-matrix diagonalization cannot be credited with an `N`-dependent saving unless one proves new arithmetic smallness of the resulting coordinate itself.

This is a strict structural no-go, not a claim that the actual scalar cannot cancel.

---

## 5. Bounded phase-variation lemma

On every fixed normalized compact subcell, the phase

\[
\phi_{e,c}(y_1,y_2,z_1,z_2)
=-\frac{ec}{y_1y_2z_1z_2}
\tag{1035.16}
\]

has derivatives bounded by a cell-dependent constant because all normalized variables stay away from zero and `e,c=O(1)`.

Therefore every physical compact cell can be partitioned into `O_{cell}(1)` subcells on which

\[
\operatorname{osc}(\phi_{e,c})<1/10.
\tag{1035.17}
\]

This partition count is independent of `N`.

Thus the reciprocal phase supplies only bounded-complexity sign variation after Stage A. It can change fixed constants and may participate in a genuinely arithmetic outer covariance, but it does not contain an increasing number of oscillations from which an `L^{-delta}` can be extracted by stationary phase, van der Corput, or repeated integration by parts.

This strengthens the practical meaning of G974's fixed-compact spectral no-go for the particular G1035 outer-layer proposal.

---

## 6. Determinant-fibre rigidity before Stage A

Frozen G628 proves that on the live prime-residual packet

\[
(q_1,q_2)=1.
\tag{1035.18}
\]

For fixed `q_1,q_2,n,k`, two material solutions to

\[
h_2q_1-h_1q_2=kn
\tag{1035.19}
\]

differ by

\[
(\Delta h_1,\Delta h_2)=(q_1t,q_2t).
\]

But the physical material range is

\[
|h_i|\ll H L^B,
\]

whereas `q_i~Q_0` and

\[
\frac{HL^B}{Q_0}=N^{\beta-1}L^B=o(1).
\]

Hence:

\[
\boxed{\text{fixed }(q_1,q_2,n,k)\Longrightarrow \text{at most one physical }(h_1,h_2).}
\tag{1035.20}
\]

This kills the most literal interpretation of “cancellation along the determinant fibre.” Once the outer semiprimes are frozen, the fibre is atomic.

No BDH, Poisson, large sieve or spectral theorem in the `h` variable has a long family left to average.

---

## 7. Reverse parametrization: the only long coordinate

Let

\[
e=(h_1,h_2),\qquad h_i=e a_i,\qquad (a_1,a_2)=1,\qquad k=ec.
\]

Then (1035.19) is (1035.1).

Fix `(a_1,a_2,n,c)` and one particular integer solution `(q_1^(0),q_2^(0))`. Since `(a_1,a_2)=1`, all integer solutions are exactly

\[
q_1=q_1^{(0)}+a_1t,
\qquad
q_2=q_2^{(0)}+a_2t,
\qquad t\in\mathbb Z.
\tag{1035.21}
\]

Indeed the homogeneous equation is

\[
a_2\Delta q_1-a_1\Delta q_2=0,
\]

so coprimality forces `(Delta q_1,Delta q_2)=(a_1t,a_2t)`.

The physical `q_i~Q_0` box gives a `t` interval of length

\[
T\asymp \frac{Q_0}{\max(|a_1|,|a_2|)}
\asymp \frac{Q_0}{H}
=\frac{N}{P},
\tag{1035.22}
\]

up to compact-cell constants.

This is genuinely long.

However the live nonzero-shift packet has unequal slopes. If `a_1=a_2`, coprimality gives `a_1=a_2=+/-1`, hence `h_i=O(1)`, while (1035.19) would equate an `O(Q_0)` left side with `kn~P=HQ_0`, impossible for large `N` because `H` is a positive power.

Therefore

\[
\boxed{a_1\ne a_2\quad\text{on every live G1035 outer affine packet}.}
\tag{1035.23}
\]

The one-count now asks simultaneously for

\[
L_1(t):=q_1^{(0)}+a_1t=r_1p_1,
\qquad
L_2(t):=q_2^{(0)}+a_2t=r_2p_2,
\tag{1035.24}
\]

with `r_i~R` prime and `p_i~G` prime, together with the exact physical local/projective restrictions.

Thus the G1035 outer covariance is a two-linear-form restricted-E2 problem with **growing unequal slopes** and additional fixed-target structure.

---

## 8. Why the natural scale is already L^-4

One restricted-E2 value with one factor in the residual-prime box and one in the giant-prime box has natural density of order

\[
\frac1{L^2}
\]

at the theorem-facing level: one logarithm for `r` and one for `p`.

The simultaneous pair in (1035.24) therefore has natural scale

\[
\boxed{L^{-4}.}
\tag{1035.25}
\]

This is exactly the already-maintained borderline scale in G628/G917/G1034.

Consequently:

- recounting prime densities cannot provide a fifth logarithm;
- a positive Selberg/large-sieve upper bound which merely reproduces the product density stops at the same scale;
- the desired `L^{-delta}` must be a **relative covariance saving** against the natural principal/uniform prediction.

In particular the missing resource is not “one more prime factor.” It is cancellation in the correlation of the two actual affine-E2 constraints under the same fixed target and one-count.

---

## 9. Why ordinary outer centering must remain inside the theorem

Frozen G919 proves a gauge rigidity:

\[
I-V=(I-MV)+(M-1)V.
\tag{1035.26}
\]

At the A0 stage, choosing `M=A_E(c)` merely moves the principal resonance between terms. If a proposed outer covariance theorem first replaces the exact principal/resonant states by their uniform CRT density, then takes absolute values of that main separately, it has already recreated the A0 obstruction.

Therefore the successor theorem cannot be phrased as

> prove the off-diagonal/discrepancy is tiny, and estimate the principal outer main separately.

The principal/uniform term must remain **signed in the same covariance formula** until the desired fixed logarithm has been obtained.

This is the outer-state analogue of the G919/G974 identity-orbit firewall.

---

## 10. Literature comparison: Evans does not attach

The current primary publication checked is:

Natalie Evans, *Correlations of almost primes*, Mathematical Proceedings of the Cambridge Philosophical Society 174 (2023), 301--344, DOI `10.1017/S0305004122000251`, first published online 9 June 2022.

Its main restricted-E2 correlation theorem gives an asymptotic for

\[
\sum_{X<m\le2X}1_{E_2'}(m)1_{E_2'}(m+h)
\]

for **almost all additive shifts** `|h|<=H` in a growing shift interval (with a restricted factor range). The general E2 theorem likewise holds for almost all shifts in a growing range.

This is valuable evidence that bilinear almost-prime correlations possess genuine cancellation, but it does not imply G1035.OUT.

The mismatches are structural:

1. **shift averaging:** Evans obtains almost-all `h`; G1035 fixes one adversarial Goldbach target and does not have permission to discard exceptional determinant shifts by averaging `N`;
2. **same-slope additive geometry:** Evans studies `m` and `m+h`; G1035 has `L_1(t)=q_1^(0)+a_1t`, `L_2(t)=q_2^(0)+a_2t` with `a_1!=a_2` and both slopes growing with `N`;
3. **fixed-target coupling:** the intercept difference is constrained by `cn` with `n~P` inside the same Goldbach packet;
4. **physical coefficient:** G1035 retains Poisson, reciprocal-phase, one-count and projector weights rather than the bare product of two E2 indicators;
5. **uniformity:** the desired saving must hold uniformly over the physical slope/target family, not for almost all free shifts.

Targeted searches for E2/almost-prime correlations and linear-form results did not locate a theorem with all five features. This is a negative literature audit, not a proof of impossibility.

No corrigendum, withdrawal, or replacement of the Evans article surfaced in the Cambridge journal page, the arXiv record, or targeted correction/withdrawal searches checked on 2026-09-03. The paper is not used as a positive premise in any G1035 proof step.

---

## 11. Sharp obstruction

The combined exact obstruction can be stated compactly.

### G1035 obstruction theorem

At the current A0 interface, every legal order of operations has the following complementarity:

- freeze outer semiprimes: the material determinant fibre has cardinality at most one;
- pass to Stage A: the determinant/Poisson/reciprocal kernel is a fixed compact operator with only bounded phase variation;
- aggregate bounded `e,c,j`: the layer space is finite-dimensional and has no `N`-growing orthogonality;
- freeze material slopes instead: a long `t` interval appears, but its arithmetic condition is simultaneous restricted-E2 primality on two unequal growing affine forms;
- apply positive prime/E2 upper bounds: the four logarithms are exactly the natural product density, and the missing term is the centered covariance relative to the principal prediction;
- split the principal prediction off by positivity: the principal/identity term reconstructs A0.

Therefore no currently certified single-coordinate or coefficient-blind architecture supplies the required fixed negative logarithm.

This is a no-free-log result for the present architectures, not an impossibility theorem for all future signed outer-covariance methods.

---

## 12. Weakest sufficient successor theorem

There are two equivalent levels.

### 12.1 Logically weakest direct theorem

The hostile-certified G1034 finite-resonance scalar (1035.A0) is still the weakest direct closure. It allows all possible cancellation across bounded `d,e,c,j` and outer states and asks only for the one final scalar.

### 12.2 Analytically sharp earlier-stage theorem

The useful concrete target is G1035.OUT.

A more explicit schematic form is the following. For each physical `(e,c,j,a_1,a_2,n)` let `I` be the permitted `t` interval in (1035.21), let `L_i(t)` be (1035.24), and let

\[
\Psi_{e,c,j,N}(t)
\]

denote **only the exact inherited physical coefficient**: one-count membership, local/projective state, actual Poisson factors, reciprocal phase and smooth cutoffs, with no arbitrary replacement.

Let `Main_{e,c,j,N}(t)` denote the exact principal/uniform term in the same maintained centering convention. Then a sufficient outer theorem is a bound of the form

\[
\boxed{
\left|
\sum_{e,c,j}
\sum_{a_1,a_2,n}
\sum_{t\in I}
\Psi_{e,c,j,N}(t)
\Big(
1_{E_2'(R,G)}(L_1(t))1_{E_2'(R,G)}(L_2(t))
-\operatorname{Main}_{e,c,j,N}(t)
\Big)
\right|
\ll Q_0P L^{-4-\delta},
}
\tag{1035.27}
\]

provided the displayed `Main` is the one which recombines exactly with the other signed principal states to the maintained A0 gauge; it may not be thrown away separately.

Equation (1035.27) is intentionally coefficient-specific. A theorem uniform over arbitrary bounded `Psi` is stronger than required and would discard the only remaining physical covariance structure.

No proof of (1035.27) is supplied by current project ancestry or the checked literature.

---

## 13. Diagnostics

`outputs/G1035/CHECKER.py` checks finite exact algebra only:

- the exponent identities `HRG=P`, `R^2G^2=N`, and `Q0/H=N/P`;
- invariance of the determinant under the affine parametrization `(q_1,q_2)->(q_1+a_1t,q_2+a_2t)`;
- uniqueness of the homogeneous material difference modulo `(q_1,q_2)`;
- the impossibility of equal slopes on representative asymptotic exponent ranges;
- bounded normalized reciprocal-phase variation on a fixed compact box.

These diagnostics do not prove the infinite covariance theorem.

---

## 14. Claim ledger

| Claim | G1035 status |
|---|---|
| literal G917 A0 formula | frozen input |
| finite principal resonance basis | frozen hostile-certified G1034 |
| normalized Stage-A shell is fixed compact | frozen G974 |
| fixed outer semiprimes leave at most one h-pair | frozen G628 |
| all determinant solutions for fixed `(a_1,a_2,n,c)` have affine form (1035.21) | **PROVED exact** |
| every live nonzero packet has unequal slopes | frozen G628 / rechecked exact |
| `t` interval length is `~Q0/H=N/P` | **PROVED scale identity** |
| finite `(e,c,j)` coordinate changes can create `L^-delta` by themselves | **NO; new finite-dimensional no-log lemma** |
| normalized reciprocal phase has a growing oscillation count | **NO; bounded-variation lemma** |
| determinant-fibre averaging in h can supply a log | **NO; fibre is atomic** |
| natural two restricted-E2 density is `L^-4` | inherited / exact density bookkeeping |
| an extra positive sieve recount supplies a fifth log | **NO in this architecture** |
| Evans almost-prime correlation theorem proves G1035.OUT | **NO; average-shift/slope/weight mismatch** |
| current source-legal fixed-target unequal-slope E2 covariance theorem found | **NO** |
| direct canonical A0 theorem (1035.A0) | **OPEN** |
| earlier outer covariance theorem (1035.OUT)/(1035.27) | **OPEN** |
| Stage-A A0 | **OPEN** |
| U1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G1035 does not produce the missing logarithm.

It does locate the only remaining place where such a logarithm can live. The finite physical `(e,c,j)` family has no growing orthogonality; the Stage-A determinant/Poisson/phase kernel is a fixed compact operator; and if the outer semiprimes are fixed, the material determinant fibre has at most one point. Reversing the determinant is the unique way to recover a long parameter:

\[
q_1=q_1^{(0)}+a_1t,
\qquad
q_2=q_2^{(0)}+a_2t,
\qquad a_1\ne a_2,
\]

with both `q_i` required to be once-counted restricted semiprimes `r_i p_i`. The product density of those two conditions is already `L^-4`, so the desired extra logarithm is exactly a **fixed-target unequal-slope restricted-E2 covariance saving**, with the principal term and actual physical coefficient kept signed until the end.

Average-additive-shift E2 correlation theorems do not attach to this fixed adversarial, growing-slope geometry. No current certified theorem proves the successor.

\[
\boxed{\textbf{A0 remains OPEN; Goldbach remains OPEN.}}
\]
