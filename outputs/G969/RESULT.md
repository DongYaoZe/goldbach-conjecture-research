# G969 RESULT — rigorous Bellman closure and threshold bounds for iterated legal Buchstab actions

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N` throughout.  
Goldbach status: **OPEN**.

## Executive verdict

G969 turns the sign-safe iterative Buchstab idea into a mathematically well-defined Bellman object, but it also identifies a missing compactness/attachment gate that prevents reporting a fake fully optimized decimal threshold.

The main conclusions are:

1. The correct iterative object is a **signed interval-certificate Bellman operator** on exact physical states. It is monotone in the information order and preserves validity and one-count.
2. For an infinite/continuous action family, the ordinary depth sequence written heuristically in G905 need not itself be a fixed point merely because its upper bounds decrease and lower bounds increase. The rigorous closure is the **least Bellman fixed point above the initial certificate**, obtained on the complete lattice of valid interval certificates (equivalently by closure under all finite legal proof trees, or by transfinite iteration if needed). This repairs the limiting definition.
3. At every fixed exposed-prime depth, the current Lichtman source constraints reduce to a finite union of linear polytopes, so a finite-depth Bellman problem is in principle interval-computable. What is still missing for a genuine full-depth number is a uniform tail theorem and a complete leaf-to-source attachment over all depths.
4. For the **currently repaired descendant action class**—that is, actions obtained by exact refinement of the G851/G856 repaired rows without introducing a new first-stage row on the parity core—the frozen G902 support obstruction is Bellman-invariant. No descendant action can touch the physical band
   \[
   \rho\le \frac{21}{50}.
   \]
   This gives a nontrivial rigorous lower bound for the limiting restricted exponent.
5. Define `a_core` by
   \[
   4\left(
   \log\frac{21}{29}+\frac{50}{29}
   -\log(a_{\rm core}-1)-a_{\rm core}
   \right)=1.9728.
   \]
   The dependency-free directed checker certifies
   \[
   \boxed{1.5345306833081<a_{\rm core}<1.5345306833082.}
   \]
   Any Bellman closure made only from descendants of the currently repaired rows has limiting threshold
   \[
   a_{\rm Bell}^{\rm rep}\ge a_{\rm core}.
   \]
6. Frozen/project-verified G856 is always an admissible retained certificate, hence
   \[
   a_{\rm Bell}^{\rm rep}\le a_*<1.7510558012.
   \]
   Therefore the rigorous promotion-grade Bellman interval is
   \[
   \boxed{
   1.5345306833081
   <a_{\rm Bell}^{\rm rep}
   <1.7510558012.
   }
   \]
   The lower endpoint is a genuine source-cone/core obstruction, not a numerical guess; the upper endpoint is a genuine theorem certificate, not an optimization heuristic.
7. Frozen G898 contains an internally proved but not independently hostile-certified second action with root below `1.7510557132`; if that action later passes its duplicate gate, Bellman monotonicity immediately improves the upper endpoint to
   \[
   a_{\rm Bell}^{\rm rep}<1.7510557132.
   \]
   G901 reports a stronger candidate theorem at `1.7510548`, but its independent duplicate/source audit tasks G957/G958 were still absent at the G969 dependency gate, so G969 does not use G901 positively.
8. The true Bellman optimum over **every conceivable new adaptation of the current distribution theorems** is not yet certified by this project. A new row acting directly on the `rho<=21/50` core would leave the repaired-descendant action class and can evade the lower bound above. Thus the number in item 6 is a rigorous bound for the current repaired Bellman architecture, not a universal lower bound on all future sieve ideas.

In short: G969 rigorously defines the limiting dynamic program, proves its monotonicity/fixed-point structure, computes a nontrivial strict numerical bracket for the current repaired action class, and isolates exactly what theorem is still needed before a much narrower limiting threshold can honestly be reported.

**Goldbach remains OPEN.**

---

## 1. Evidence gate

The following frozen/hash-valid project inputs were independently re-hashed before use:

- G856, SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`: repaired one-Buchstab theorem and project-verified root
  \[
  1.7510558011<a_*<1.7510558012;
  \]
- G898, SHA-256 `546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0`: frozen internally proved second correction, explicitly still pending independent hostile duplication;
- G902, SHA-256 `ba8852ca0285e9e0ee40897bbc1b33ba16919f9b10b084052381f951b9a1d5f5`: exact signed perturbation cone and repaired-source core obstruction `rho<=21/50`;
- G905, SHA-256 `bd7879f220adf1d10f744c2fa6badeb1d44d105a35c2cad832c75a1cd816263f`: sign-aware Bellman architecture and multi-exposed source-interface diagnostics.

All four `RESULT.md` files were read-only and matched their stored hashes at the G969 gate.

The parallel tasks G957--G968 had task packets but **no output directories** at the dependency gate. In particular the intended strict-blind duplicate/source audit of G901, the full two-prime optimization, and the third-Buchstab task were unavailable. None is used positively here.

G901 is read only as provisional context because Route425 explicitly records it as a candidate pending hostile duplication. Its proposed `1.7510548` theorem is not an input to the strict G969 bracket.

---

## 2. Primary/current source gate

### 2.1 Lichtman

Primary source read directly:

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

Local primary TeX:

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`.

The directly inspected Proposition-5.2 interface has three modulus blocks `Q_1,Q_2,Q_3` and, writing the medium arithmetic length as `N`, imposes the principal inequalities

\[
Q_1<Nx^{-\varepsilon},
\]

\[
N^2Q_2Q_3^2<x^{1-8\varepsilon},
\]

\[
a^\theta NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon},
\]

\[
(NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon},
\]

with a supremum over growing residues `0<|a|<x^(1+eps)`. This is the primary-source origin of the finite linear source polytopes used below.

A fresh current-status lookup on 2026-09-01 found the arXiv record active; no withdrawal/correction replacing the source version used here was surfaced.

### 2.2 Runbo Li

Primary published source:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), nos. 1--2 (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Theorem 1.1 gives the fixed-target comparison theorem

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}.
\]

Fresh publication/status checks still found the 2026 journal article. G969 uses `1.9728` only as the published literature comparison level, retaining G806's warning that the project's hostile audit did not independently interval-certify every final decimal integration inside Li's paper.

No target averaging is substituted anywhere in G969.

---

## 3. Exact state space

Let `v` be a physical state. It records enough information to reconstruct a once-counted subset of the original bad-semiprime population, including:

- the outer semiprime exponent cell;
- exposed Buchstab primes in physical order;
- current sifting cutoff;
- exact branch/switch history;
- all coprimality/local support data needed by a source theorem;
- the outer sign with which this state enters the terminal coefficient.

Write its actual nonnegative count as

\[
X_v\ge0.
\]

A certificate is an interval

\[
0\le L_v\le X_v\le U_v.
\tag{3.1}
\]

The physical signed terminal upper envelope has the form

\[
\mathcal K(L,U)
=K_{\rm core}
+\sum_{\epsilon_v=+1}w_vU_v
-\sum_{\epsilon_v=-1}w_vL_v,
\qquad w_v\ge0.
\tag{3.2}
\]

This automatically enforces the correct sign role:

- positive physical leaves need upper certificates;
- negative physical leaves need lower certificates.

No sign erased by a discrepancy norm is present in the state space unless the source theorem itself retained it.

---

## 4. General sign-aware action

A legal action is an exact disjoint identity, possibly after an exact switch, followed by source-valid terminal bounds. Abstractly write one exact identity as

\[
X_v=B_{\mathfrak a}
+\sum_j c_{\mathfrak a j}X_{w_j},
\tag{4.1}
\]

where the coefficients are real with finite total variation and, in the physical Buchstab cases, are usually `+1` or `-1`.

Suppose `B_a` itself has a valid interval `[L_B,U_B]`. Given child intervals, interval arithmetic gives

\[
L_{\mathfrak a}
=L_B
+\sum_{c_j\ge0}c_jL_{w_j}
+\sum_{c_j<0}c_jU_{w_j},
\tag{4.2}
\]

\[
U_{\mathfrak a}
=U_B
+\sum_{c_j\ge0}c_jU_{w_j}
+\sum_{c_j<0}c_jL_{w_j}.
\tag{4.3}
\]

For the ordinary Buchstab identity

\[
X_v(z_2)=X_v(z_1)-\sum_pX_{v,p}(p),
\]

(4.2)--(4.3) reduce to exactly the G905 rules

\[
U(z_2)\le U(z_1)-\sum_pL_{v,p},
\qquad
L(z_2)\ge L(z_1)-\sum_pU_{v,p}.
\]

Thus (4.2)--(4.3) are not a new heuristic; they are the complete interval form of the physical sign chronology.

---

## 5. Bellman operator

Order certificate families by **information content**:

\[
(L,U)\preceq (L',U')
\quad\Longleftrightarrow\quad
L_v\le L'_v\le X_v\le U'_v\le U_v
\quad\forall v.
\tag{5.1}
\]

For an action library `A`, define

\[
T_{\mathfrak A}(L,U)_v
=
\left(
\max\left\{L_v,\sup_{\mathfrak a\in\mathfrak A_v}L_{\mathfrak a}\right\},
\min\left\{U_v,\inf_{\mathfrak a\in\mathfrak A_v}U_{\mathfrak a}\right\}
\right).
\tag{5.2}
\]

The old certificate is explicitly retained. Invalid source actions are not members of `A_v`.

### Theorem G969.1 — validity and monotonicity

For every legal action library,

1. `T_A` maps valid certificates to valid certificates;
2. it is inflationary in information order,
   \[
   (L,U)\preceq T_A(L,U);
   \]
3. it is monotone,
   \[
   (L,U)\preceq(L',U')
   \Longrightarrow
   T_A(L,U)\preceq T_A(L',U');
   \]
4. consequently the signed coefficient envelope cannot increase when the certificate tightens:
   \[
   \mathcal K(T_A(L,U))\le\mathcal K(L,U).
   \tag{5.3}
   \]

#### Proof

Every candidate interval (4.2)--(4.3) contains the same actual physical value `X_v`, because it is obtained from an exact identity and valid intervals with the correct sign reversal. Intersecting valid intervals by taking the maximum lower endpoint and minimum upper endpoint therefore remains valid. This proves (1) and (2).

If every child interval is tightened, a positive coefficient in (4.1) raises its lower contribution and lowers its upper contribution, while a negative coefficient uses the opposite endpoint and has the same information-tightening effect. Hence every action interval tightens monotonically, proving (3). Formula (3.2) then gives (4): positive leaves use decreasing `U`, negative leaves use increasing `L`. □

This proves the dynamic-programming monotonicity requested by G969 without assigning any false sign to a second Buchstab child.

---

## 6. Rigorous fixed point: repair to the naive `m -> infinity` limit

G905 defined decreasing upper sequences and increasing lower sequences and then wrote their ordinary limits. Those limits are valid, but for an **infinite action family** one extra logical step is required before calling the limit a Bellman fixed point:

\[
\lim_m\inf_{\mathfrak a}F_m(\mathfrak a)
\stackrel{?}{=}
\inf_{\mathfrak a}\lim_mF_m(\mathfrak a),
\tag{6.1}
\]

and similarly for suprema. Equality is not automatic for an arbitrary noncompact action family.

G969 repairs this as follows.

### Theorem G969.2 — Bellman closure exists

Fix the true physical vector `(X_v)`. The family of all valid interval certificates containing that vector is a complete lattice under the information order (5.1): arbitrary joins are formed by raising lower endpoints to their suprema and lowering upper endpoints to their infima; validity is preserved because every interval contains `X_v`.

Since `T_A` is monotone, the Knaster--Tarski theorem gives a complete lattice of fixed points. In particular there is a **least fixed point above the initial source certificate**. Denote it

\[
(L^*_{\mathfrak A},U^*_{\mathfrak A}).
\tag{6.2}
\]

This is the rigorous Bellman closure.

Equivalently, it is the closure of the initial certificate under all finite legal proof trees, followed—if the action library is not omega-continuous—by the necessary order-theoretic closure. No assertion that countably many naive iterations are sufficient is needed.

For finite/compact action sets with continuous finite-variation kernels, the usual monotone iteration is omega-continuous and the ordinary limit is the fixed point. For the **full all-depth Buchstab library**, G969 has not proved the uniform compactness/tail condition needed to reduce (6.2) to a single ordinary `m -> infinity` calculation.

**Classification:** proved order-theoretic repair.

---

## 7. Library inclusion monotonicity

If

\[
\mathfrak A\subseteq\mathfrak B,
\]

then `B` has every action available to `A` plus possibly more. Therefore

\[
L^*_{\mathfrak B}\ge L^*_{\mathfrak A},
\qquad
U^*_{\mathfrak B}\le U^*_{\mathfrak A},
\]

and

\[
\boxed{
K^*_{\mathfrak B}(a)\le K^*_{\mathfrak A}(a).
}
\tag{7.1}
\]

Thus every newly hostile-certified source action can only improve the Bellman upper coefficient. This is the rigorous reason that a later successful audit of G898 or G901 would immediately sharpen the G969 upper endpoint without recomputing older cells.

There is a second monotonicity. If `a_2>a_1`, then

\[
B_{a_2}(N)\subseteq B_{a_1}(N).
\]

Any valid fixed-target upper proof for `B_{a_1}` also bounds `B_{a_2}` after discarding nonnegative states. Hence the optimal Bellman coefficient may be chosen nonincreasing in `a`. The threshold

\[
a_{\mathfrak A}
:=\inf\{a>1:K^*_{\mathfrak A}(a)<1.9728\}
\tag{7.2}
\]

is therefore well-defined as an infimum even if the coefficient has source-endpoint discontinuities.

---

## 8. Why every fixed depth is computable

Expose `k` Buchstab primes with logarithmic exponents

\[
s_1>\cdots>s_k>0.
\]

For each assignment of those primes among the primary-source modulus factors `Q_1,Q_2,Q_3`, introduce the residual well-factorable exponents in the remaining factors. The four principal Lichtman inequalities read linearly in the logarithmic exponents. Therefore for fixed `k` the legal set is a finite union of linear polytopes: at most `3^k` explicit-prime assignments, each cut out by finitely many affine inequalities.

After a fixed source-epsilon shrink, each bounded cell is compact. The standard linear-sieve functions are continuous on compact subintervals away from their finitely many delay breakpoints, and the breakpoints can be partitioned explicitly. Consequently:

> **Finite-depth computability theorem.** For any fixed maximum exposure depth `k`, fixed compact `a`-interval, and fixed source shrink, the Bellman coefficient can be enclosed to arbitrary prescribed rational error by finite polytope subdivision plus interval evaluation of the sieve-function kernels.

This is a constructive statement: no stochastic optimization or unproved smoothness is needed.

What is not supplied by current frozen evidence is a **uniform all-depth tail modulus** controlling the contribution of histories whose final exposed prime becomes very small. Without such a theorem, taking `k -> infinity` numerically and reporting the last grid value as the “limiting threshold” would not be rigorous.

---

## 9. Repaired-source core is Bellman invariant

Frozen G902 proves an exact source-cone obstruction for the currently repaired rows. Put

\[
\rho=\frac{\log r}{\log(rq)}.
\]

Every repaired G851/G856 bad-set row is supported only on

\[
\rho>\frac{21}{50}.
\tag{9.1}
\]

Equivalently the untouched core is

\[
\mathscr C_{\rm core}
=\{rq:r\le q^{21/29}\},
\qquad
\rho\le\frac{21}{50}.
\tag{9.2}
\]

An exact Buchstab refinement or exact switch of a physical parent does not change its already-frozen outer `rho` cell; it partitions that parent. Therefore every descendant of a repaired row still satisfies (9.1). By induction on finite proof trees, no repaired descendant action has support on (9.2). The Tarski closure cannot change this support fact.

Hence on the core the repaired-descendant Bellman operator has no improving action and retains the initial switched baseline coefficient.

This is the key lower-bound invariant.

A genuinely new first-stage theorem that directly places a legal signed/upper row on `rho<=21/50` would leave this action class and can evade the invariant. G969 does not claim otherwise.

---

## 10. Core coefficient floor

The frozen switched baseline coefficient is

\[
K_0(a)=4(2-a-\log(a-1)).
\]

In `rho` coordinates this is exactly

\[
K_0(a)
=4\int_{\tau(a)}^{1/2}
\frac{d\rho}{\rho(1-\rho)^2},
\qquad
\tau(a)=\frac{a-1}{a}.
\tag{10.1}
\]

For `tau(a)<21/50`, the untouched core alone therefore contributes at least

\[
K_{\rm core}(a)
=4\int_{\tau(a)}^{21/50}
\frac{d\rho}{\rho(1-\rho)^2}.
\tag{10.2}
\]

The antiderivative is

\[
\log\frac{\rho}{1-\rho}+\frac1{1-\rho}.
\]

Since

\[
\frac{21/50}{29/50}=\frac{21}{29},
\qquad
\frac1{1-21/50}=\frac{50}{29},
\]

and

\[
\frac{\tau(a)}{1-\tau(a)}=a-1,
\qquad
\frac1{1-\tau(a)}=a,
\]

we obtain the exact formula

\[
\boxed{
K_{\rm core}(a)
=4\left(
\log\frac{21}{29}+\frac{50}{29}
-\log(a-1)-a
\right).
}
\tag{10.3}
\]

It is strictly decreasing because

\[
K'_{\rm core}(a)
=-4\left(1+\frac1{a-1}\right)<0.
\tag{10.4}
\]

It tends to `+infinity` as `a -> 1+` and vanishes at `a=50/29`. Thus there is a unique `a_core` satisfying

\[
K_{\rm core}(a_{\rm core})=1.9728.
\tag{10.5}
\]

`checker.py`, using only Python's standard-library `Decimal` and directed sign evaluation, proves

\[
K_{\rm core}(1.5345306833081)-1.9728
>5.29\times10^{-13},
\]

\[
K_{\rm core}(1.5345306833082)-1.9728
<-6.18\times10^{-13}.
\]

Therefore

\[
\boxed{
1.5345306833081<a_{\rm core}<1.5345306833082.
}
\tag{10.6}
\]

The complementary `rho>21/50` physical count is nonnegative and every valid Bellman upper certificate for it is nonnegative. Hence if `a<=a_core`, the untouched core already costs at least the entire `1.9728` comparison budget. No repaired-descendant Bellman proof can obtain a strict coefficient below `1.9728` there.

Thus

\[
\boxed{
a_{\rm Bell}^{\rm rep}\ge a_{\rm core}.}
\tag{10.7}
\]

This is a method-specific but rigorous lower bound, substantially stronger than the tautological `a>1` bound.

---

## 11. Rigorous upper bound from the retained certificate

Frozen G856 supplies a valid repaired certificate with unique crossing

\[
1.7510558011<a_*<1.7510558012.
\]

The Bellman operator always retains the old certificate as an option. Hence

\[
K^*_{\rm Bell}(a)\le K_{856}(a),
\]

so

\[
\boxed{
a_{\rm Bell}^{\rm rep}\le a_*<1.7510558012.}
\tag{11.1}
\]

Combining (10.6)--(11.1), the strict promotion-grade numerical bracket is

\[
\boxed{
1.5345306833081
<a_{\rm Bell}^{\rm rep}
<1.7510558012.
}
\tag{11.2}
\]

This is deliberately a broad interval. Narrowing it rigorously requires more attached actions, not more floating-point optimization.

---

## 12. Audit-pending upper improvements

### 12.1 Frozen G898

G898 is frozen/hash-valid and internally derives a second legal correction with root

\[
1.7510557131<a_2<1.7510557132.
\]

However G898's own status is “candidate improvement pending independent duplicate”, and the intended hostile duplicate G963 had not returned at the G969 gate. Therefore G969 does not use it in (11.2).

If its source/sign attachment is later hostile-certified, library inclusion monotonicity (7.1) gives immediately

\[
\boxed{a_{\rm Bell}^{\rm rep}<1.7510557132.}
\tag{12.1}
\]

### 12.2 G901

G901 reports the stronger candidate theorem

\[
a=1.7510548,
\]

using a source-legal two-prime safe triangle and an interval-certified positive margin. Route425 explicitly keeps it unpromoted pending independent hostile duplication. At the G969 gate the corresponding G957/G958 outputs did not exist.

Therefore `1.7510548` is not used as a strict G969 bound. If G901 survives its duplicate/source gate, the Bellman upper endpoint automatically becomes at most that value.

---

## 13. Current source-level geometry diagnostic

The currently audited large-residue source budget in the repaired Lichtman family reaches

\[
\Theta_{\max}=\frac{153}{256}=0.59765625
\]

on the relevant first-branch anatomy. A direct dimension-one lower-sieve certificate for a first exposed prime `s` requires

\[
\frac{\Theta_{\max}-s}{s}>2,
\]

so formally

\[
s<\frac{51}{256}.
\]

Combining only this **direct one-layer** condition with the unchanged outer geometry `s>1-2rho` gives

\[
\rho>\frac{205}{512},
\qquad
 a>\frac{512}{307}=1.667752442996\ldots.
\tag{13.1}
\]

G969 stresses that (13.1) is **not** a global lower bound on the Bellman threshold. A deeper upper/lower recurrence or a double-sieve/switch action can improve a parent even when its direct lower-sieve `f` value is zero. Equation (13.1) is only a useful source-budget diagnostic.

This distinction prevents an incorrect argument that would turn a one-layer support wall into a global Bellman impossibility theorem.

---

## 14. Why the exact full limiting number is still open

The primary-source inequalities are explicit enough to solve every fixed-depth optimization. The obstruction is now precise and has two parts.

### 14.1 Attachment completeness

For every legal polytope cell and every sign role, one needs an exact theorem assigning the physical leaf to the correct source sequence with:

- the right fixed/growing residue;
- exact coprimality;
- correct well-factorable coefficient class;
- correct prime ordering and one-count;
- the correct upper or lower role after the outer Buchstab sign;
- all source-epsilon losses uniform on the cell.

An exponent-polytope inclusion by itself is not enough.

### 14.2 All-depth tail compactness

Let the last exposed prime exponent tend to zero while the number of Buchstab generations grows. A rigorous full optimization needs an explicit function `omega(eta)->0` such that all histories whose terminal exponent is below `eta` alter the normalized coefficient by at most `omega(eta)`, uniformly on the target `a`-interval being optimized.

No frozen result supplies such a tail theorem for the full current action library.

Without 14.1 and 14.2, a large finite grid is an experiment, not a proof of the limiting Bellman value.

---

## 15. Minimal successor theorem

The shortest theorem that would make the full G969 program numerically executable is:

> **Uniform attached-Bellman tail theorem.** Fix a compact interval `I` inside the admissible restricted-Goldbach range. For every `eta>0`, partition every repaired physical bad-semiprime state with exposed-prime exponents at least `eta` into finitely many source-compatible polytope cells, and attach to every legal Bellman action the exact Lichtman/Runbo-Li upper/lower source theorem with uniform `o(1)`. Prove furthermore that the total coefficient effect of all legal histories whose next exposed exponent is `<eta` is bounded by an explicit `omega_I(eta)->0`.

Given this theorem, finite polytope interval dynamic programming at cutoff `eta` would produce certified lower/upper bounds separated by `omega_I(eta)`, and letting `eta->0` would compute the true repaired-source Bellman threshold.

A separate theorem placing a legal signed/upper row directly on `rho<=21/50` would be needed to evade the core lower bound (10.7).

---

## 16. One-count and sign audit

- `N` remains fixed and adversarial.
- Every state represents a disjoint physical subset with its original outer sign.
- A Buchstab child with the opposite sign is bounded with the opposite endpoint exactly as in (4.2)--(4.3).
- No Möbius/Heath--Brown/root-number sign erased by an absolute discrepancy estimate is reused.
- The Bellman operator intersects certificates for the same physical state; it never adds two “improvements” coming from alternative proofs of the same population.
- Action-library enlargement takes a min/max over alternative certificates, not a sum of nominal savings. This is the exact no-double-count firewall.
- The repaired-core lower bound uses a disjoint physical `rho` band and therefore cannot be cancelled by a valid negative upper certificate on another positive population.
- G898/G901 candidate actions are kept epistemically separate from the strict G856/G902/G905 inputs.

---

## 17. Claim ledger

### `proved_lemma`

- sign-aware interval action formulas (4.2)--(4.3);
- Bellman validity/information monotonicity and coefficient monotonicity;
- Tarski least-fixed-point definition of the rigorous Bellman closure;
- action-library inclusion monotonicity;
- finite-depth source-polytope interval computability;
- repaired-core support invariance under descendant Bellman actions;
- exact core-floor formula (10.3), monotonicity and unique crossing;
- strict interval certificate (10.6);
- rigorous repaired-descendant Bellman bracket (11.2).

### `project_verified / frozen input`

- G856 repaired one-layer theorem and root bracket;
- G902 `rho<=21/50` current-row core obstruction;
- G905 physical sign chronology and source-interface framework.

### `literature`

- Lichtman Proposition-5.2 large-residue three-block distribution theorem;
- Runbo Li published fixed-target `1.9728` theorem, with G806's numerical-certification caveat retained.

### `audit-pending / not used in strict bracket`

- G898 second-correction root `<1.7510557132`;
- G901 candidate Proposition `(1+1.7510548)`.

### `open`

- full hostile attachment of every source-polytope Bellman action;
- a uniform all-depth tail theorem;
- the exact repaired-source Bellman fixed-point threshold;
- any new first-stage row acting on the `rho<=21/50` core;
- binary Goldbach.

---

## Final conclusion

The iterated Buchstab problem is now a genuine dynamic program rather than an informal sequence of subtractive corrections. The rigorous object is the least sign-aware Bellman fixed point on valid physical interval certificates. Every finite-depth source-polytope truncation is computable, but a full numerical fixed point still needs an attachment-complete action graph and a uniform small-prime tail bound.

For the currently repaired descendant action class, the parity/source core is invariant, yielding the new rigorous lower bound

\[
1.5345306833081<a_{\rm core}.
\]

The retained project-verified G856 certificate gives the upper bound

\[
a_{\rm Bell}^{\rm rep}<1.7510558012.
\]

Hence the honest current Bellman threshold satisfies

\[
\boxed{
1.5345306833081
<a_{\rm Bell}^{\rm rep}
<1.7510558012.
}
\]

This interval can and should be narrowed by source-attached finite-depth Bellman calculations, but no exact “limiting optimum” decimal is certified yet.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
