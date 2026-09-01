# G872 RESULT — signed cross-level trace requires a genuinely non-diagonal level kernel; direct-sum PBK is sign-blind

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g872-260901`  
Logical session: `s_05874ee45e976d2466f5965b`

## Verdict

\[
\boxed{\textbf{EXACT CROSS-LEVEL PRETRACE TARGET CONSTRUCTED; CURRENT PBK / SPECTRAL-RECIPROCITY BLACK BOX DOES NOT PROVE THE MISSING LOG.}}
\]

G872 starts from the frozen G828 level-\(d\) spectral packet and keeps the physical G790/G795 shell coefficient **before any positive direct-sum norm**.  If

\[
r=vd,\qquad (v,d)=1,\qquad r\ \text{squarefree},
\]

then the exact shell coefficient is

\[
\boxed{\frac{\mu(r)}{\phi(v)}
      =\frac{\mu(v)\mu(d)}{\phi(v)}.}
\tag{0.1}
\]

On one legal fixed lift/descendant/tensor cell, after removing G828's explicit Ramanujan baseline, the centered hard packet is therefore a signed level sum of the form

\[
\boxed{
\mathfrak R^\circ
 =\sum_{v,d,s,\lambda}^{\rm hard}
   \frac{\mu(v)\mu(d)}{\phi(v)}
   \alpha_{v,d,s,\lambda}
   \mathcal T_{d,v,s,\lambda}^\circ(C_{v,d,s,\lambda}),
}
\tag{0.2}
\]

where `lambda` denotes the already-certified target/numerator/coprimality/one-count cell labels, `alpha` contains the retained physical lift/kappa/root-number/localizer factors, and

\[
\mathcal T_d^\circ(C)
 =\sum_{h\asymp H\atop(h,s)=1}a_h
   \sum_{p_1,p_2\asymp P}b_1(p_1)b_2(p_2)
   e_d\!\left(C h\overline{p_1p_2}\right)
   -\text{(G828 Ramanujan baseline)}.
\tag{0.3}
\]

At the balanced hard scale

\[
P^2=dH,\qquad d=Q^{1-o(1)},
\tag{0.4}
\]

G828 gives an exact level-\(d\) Kuznetsov representation and the positive bound

\[
|\mathcal T_d^\circ(C)|
\ll L^{O(1)}\sqrt{dH\,V_d},
\tag{0.5}
\]

with `V_d` the centered semiprime residue variance.  The per-level route then asks for the still-open diagonal-scale estimate `V_d << P^2 L^{O(1)}`.

G872 asks whether the physical signs in (0.2), especially `mu(d)`, can avoid this per-level positive variance.  The answer is now sharply separated into a **proved obstruction** and a **precise new theorem target**.

### Main proved obstruction

If one first applies G828 separately at every level and regards the spectral sides as the Hilbert direct sum

\[
\mathscr H=\bigoplus_d\mathscr H_d,
\tag{0.6}
\]

then multiplication by the squarefree level sign

\[
U_\mu:(x_d)_d\longmapsto(\mu(d)x_d)_d
\tag{0.7}
\]

is unitary.  Therefore every estimate obtained only from positive direct-sum quadratic norms satisfies

\[
\|U_\mu x\|_{\mathscr H}=\|x\|_{\mathscr H}
\tag{0.8}
\]

and is **exactly blind to `mu(d)`**.  The same is true of `mu(v)` after a positive direct-sum separation in `v`.

Consequently:

\[
\boxed{
\text{levelwise Kuznetsov/PBK}
\;\longrightarrow\;
\text{positive spectral large sieve}
\;\longrightarrow\;
\text{Cauchy over }d
}
\tag{0.9}
\]

cannot exploit the physical cross-level Möbius sign, regardless of how sharp the individual positive large sieve is.  This is an exact Hilbert-space statement, not a heuristic about randomness.

### What a successful theorem must contain

A genuinely useful signed cross-level trace must create **off-diagonal level interaction** before positivity.  Schematically, after a common trace/relative-trace realization, the square of the signed functional must contain

\[
\boxed{
\sum_{d_1,d_2}
\mu(d_1)\mu(d_2)
\mathcal C(d_1,d_2),
}
\tag{0.10}
\]

with a nontrivial kernel for `d1 != d2`.  A trace that is diagonal in the level label reduces to (0.8) and gives no cross-level saving.

G872 therefore formulates the sharp successor theorem:

> **Signed rough-level M2 relative-trace theorem (G872-RT).**  For every legal compact M2 cell, fixed adversarial even `N`, and the exact G790/G795 hard shell family in (0.2), keep `mu(vd)`, `1/phi(v)`, the inducing lift and `(h,s)=1` mask, both physical primes, all one-count descendants, and the kappa/root-number coefficient linear through the level sum.  Before any positive direct-sum norm, prove a fixed logarithmic saving over the raw critical scale:
> \[
> \boxed{
> |\mathfrak R^\circ|
> \ll Q^2H\,L^{-\delta}
> }
> \tag{0.11}
> \]
> for some fixed `delta>0` after the declared cell normalization (or with enough fixed logarithmic margin to pay the inherited restoration budget).  Equivalently, after the Route125 physical factor `H^{-1}`, obtain `Q^2 L^{-delta}`.

A theorem of this shape would bypass the pointwise requirement `V_d << P^2 L^{O(1)}`.  G872 does **not** prove (0.11).

The strongest current conclusion is therefore:

\[
\boxed{\textbf{G828's cross-level alternative is mathematically well posed, but the needed non-diagonal relative-trace estimate remains OPEN.}}
\]

M2 remains **OPEN**.  Binary Goldbach remains **OPEN**.

---

## 1. Dependency gate and evidence chronology

The G872 dispatch explicitly warned that G824 and G830 were unfinished siblings and were not frozen evidence unless they became frozen/hash-valid before this child used them.

At the G872 dependency gate:

- **G828** was frozen/read-only and hash-valid:
  `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`.
- **G824** had become frozen/read-only and hash-valid:
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.
  It is therefore legal comparison evidence in G872.
- **G830** remained writable and had no `RESULT.sha256`; its read-time RESULT hash was
  `87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`.
  G872 does not use any G830-only statement positively.
- G870/G871 had no output directory at the gate and were not used.

G824 is useful only as a guardrail: its direct joint Bettin--Chandee/Wright route still leaves the hardest top shell, in particular the `v=1` face.  Thus a G872 theorem cannot rely on averaging the projector complement `v`; even the primitive top-level family already requires a signed level mechanism.

No unfinished sibling is promoted in this result.

---

## 2. Exact physical cross-level packet

Frozen G790/G795 give, for odd squarefree primitive conductor `r`,

\[
\mathcal K_r(u)
=\mu(r)\sum_{d\mid r}\frac1{\phi(r/d)}
 e_d\!\left(\overline{r/d}\,\bar u\right).
\tag{2.1}
\]

Put

\[
v=r/d.
\tag{2.2}
\]

On the exact physical M2 unit support, G795 rewrites each term as

\[
 e_d\!\left(\bar v\,\bar u\right)
 =e_d\!\left(Nh\overline{s v p_1p_2}\right)
 =e_d\!\left(C_{v,d,s,N}h\overline{p_1p_2}\right),
\tag{2.3}
\]

with

\[
C_{v,d,s,N}\equiv N\overline{s v}\pmod d,
\qquad (C_{v,d,s,N},d)=1.
\tag{2.4}
\]

The exact shell coefficient is

\[
\frac{\mu(r)}{\phi(v)}.
\tag{2.5}
\]

Since `r=vd` is squarefree, `(v,d)=1`, hence

\[
\mu(r)=\mu(v)\mu(d),
\tag{2.6}
\]

which proves (0.1).

The inducing lift, exact mask `(h,s)=1`, target descendants and external Route125/kappa/root-number coefficient are not absorbed into a generic arbitrary sequence.  They remain literal linear labels/weights until the stage where a theorem is invoked.

The G828 Ramanujan baseline is evaluated linearly and is power-small.  Hence a cross-level theorem only has to act on the centered packet `T_d^circ`, not on the large uniform unit vector.

**Classification:** frozen exact input + elementary squarefree factorization.

---

## 3. Exact cross-level pretrace before any spectral positivity

G828's finite Kloosterman completion is

\[
 e_d(m\bar u)
 =\frac1d\sum_{b\bmod d}S(m,b;d)e_d(-bu).
\tag{3.1}
\]

Let `B_d^circ` be its centered semiprime additive Fourier vector.  Then one centered cell is exactly

\[
\boxed{
\mathcal T_d^\circ(C)
=\frac1d\sum_{b\bmod d}
 B_d^\circ(C^{-1}b)
 \sum_{h\asymp H\atop(h,s)=1}a_h S(h,b;d).
}
\tag{3.2}
\]

Therefore the whole signed hard family has the exact geometric pretrace form

\[
\boxed{
\begin{aligned}
\mathfrak R^\circ
={}&\sum_{v,d,s,\lambda}^{\rm hard}
\frac{\mu(v)\mu(d)}{\phi(v)}
\alpha_{v,d,s,\lambda}\frac1d\\
&\times\sum_{b\bmod d}
B_{d,v,s,\lambda}^\circ(C_{v,d,s,\lambda}^{-1}b)
\sum_{h\asymp H\atop(h,s)=1}
a_{v,d,s,\lambda}(h)S(h,b;d).
\end{aligned}}
\tag{3.3}
\]

This is the requested **signed cross-level pretrace object**.  It is pointwise in the fixed target `N`; there is no target average.

A successful PBK/Kuznetsov/relative-trace theorem must accept (3.3), or a rigorously equivalent common-level/adelic realization, without first replacing the coefficient in front of each level by its absolute value.

**Classification:** proved exact reduction from frozen G828.

---

## 4. Completion followed by exact `b`-summation is an algebraic loop

The Kloosterman completion does not itself create cross-level cancellation.  If one expands

\[
B_d(b)=\sum_{p_1,p_2}b_1(p_1)b_2(p_2)e_d(-bp_1p_2)
\]

and then performs the complete `b mod d` sum in (3.2), (3.1) inverts exactly and returns

\[
e_d(Ch\overline{p_1p_2}).
\tag{4.1}
\]

Thus any cross-level construction which treats the full auxiliary additive vector algebraically but introduces no new estimate simply returns to the original G790/G795 reciprocal packet.

This is the spectral analogue of the G822 no-double-count rule: completion and uncompletion are inverse coordinate changes.  A saving can appear only from a theorem that exploits additional structure **before** the auxiliary vector is either fully inverted or put into a positive norm.

`CHECKER.py` verifies this exact inverse identity on 200 finite prime/composite squarefree cases.  The finite computation is diagnostic only; (3.1) is the proof.

**Classification:** proved exact loop/no-free-gain lemma.

---

## 5. Direct-sum sign-blindness theorem

### Theorem 5.1 — diagonal spectral positivity cannot use `mu(d)`

Let `D` be any finite set of squarefree levels and let `H_d` be arbitrary Hilbert spaces.  Put

\[
\mathscr H=\bigoplus_{d\in D}\mathscr H_d.
\]

Define

\[
U_\mu((x_d)_d)=(\mu(d)x_d)_d.
\]

Then `U_mu` is unitary:

\[
\|U_\mu x\|_{\mathscr H}^2
=\sum_d|\mu(d)|^2\|x_d\|_d^2
=\sum_d\|x_d\|_d^2.
\tag{5.1}
\]

Consequently, for arbitrary `x_d,y_d`,

\[
\left|
\sum_d\mu(d)\langle x_d,y_d\rangle_d
\right|
\le
\left(\sum_d\|x_d\|_d^2\right)^{1/2}
\left(\sum_d\|y_d\|_d^2\right)^{1/2},
\tag{5.2}
\]

and the right side is identical to the bound obtained with every `mu(d)` replaced by `+1`.

The statement remains true if each level has several holomorphic/Maaß/Eisenstein blocks, or if positive local weights are inserted into the Hilbert norm.  It also remains true for the `mu(v)` factor once `v` is placed in a separate positive direct sum.

### Application to G828

G828 constructs one spectral Hilbert packet `H_d` at each level `d`.  If one applies its regular/exceptional spectral large sieve at each level and then performs Cauchy over the direct sum of levels, one has exactly the situation of Theorem 5.1.  Therefore the cross-level `mu(d)` is spent without gain.

This proves a rigorous guardrail:

\[
\boxed{
\textbf{No improvement of a purely positive, level-diagonal large sieve can by itself realize the G872 strategy.}
}
\tag{5.3}
\]

The needed theorem must change the operator, not merely sharpen its diagonal norm.

**Classification:** new proved lemma.

---

## 6. What “cross-level relative trace” must mean literally

The phrase cannot mean merely “sum the individual Kuznetsov formulas over `d`.”  That operation still leaves mutually orthogonal labeled spectral spaces and Theorem 5.1 applies.

A genuine G872 construction needs a common kernel in which two different physical levels interact before positivity.  At the quadratic level it must produce a form

\[
\mathcal Q
=\sum_{d_1,d_2}
\mu(d_1)\mu(d_2)
\mathcal C(d_1,d_2),
\tag{6.1}
\]

where

\[
\mathcal C(d_1,d_2)\not\equiv0
\qquad(d_1\ne d_2)
\tag{6.2}
\]

and the physical `h,p1,p2`, lift, mask and descendant coordinates remain coupled to the same cross kernel.

Possible realizations include, in principle:

1. a common adelic relative trace with a rough varying-conductor geometric test;
2. a controlled lift of the separate level spectra into common ambient representations with explicit cross-level old/new projectors;
3. a spectral-reciprocity identity that dualizes the level variable into a genuinely summed arithmetic variable before Cauchy;
4. a direct theorem for the geometric pretrace (3.3).

G872 proves none of these analytic estimates.  Equation (6.1) is a **necessary structural feature** for any argument claiming to exploit `mu(d)` through a positive quadratic stage.

---

## 7. Why ordinary varying-modulus Kuznetsov does not directly attach

One might try to avoid the direct sum by using a single lower-level Kuznetsov formula whose geometric modulus `c` varies, identifying `c=d`.  At a schematic level, an ordinary Kuznetsov geometric side has a scalar transform weight depending smoothly on

\[
\frac{4\pi\sqrt{mn}}c.
\tag{7.1}
\]

The exact G872 coefficient of `S(h,b;d)/d` in (3.3) is much more arithmetic:

- `mu(d)` is a rough squarefree level sign;
- the additive index set itself is `b mod d`;
- `B_d^circ` is a **different centered semiprime Fourier vector at each modulus `d`**;
- `C_{v,d,s,N}` is a `d`-dependent target/lift permutation;
- `(h,s)=1` and the exact one-count descendants remain physical;
- the complementary shell factor `mu(v)/phi(v)` is correlated with `vd~Q`.

Thus the coefficient is not a fixed pair of `m,n` sequences times an admissible scalar smooth modulus weight.  Standard varying-modulus Kuznetsov does not accept (3.3) as a black-box instance.

If `B_d^circ` is expanded and the complete `b` variable eliminated so that the dependence becomes simpler, Section 4 shows that one exactly reconstructs the original reciprocal phase.  Hence there is no free escape through an ordinary modulus-sum recoding.

**Classification:** exact interface mismatch; not an impossibility theorem for a new rough-level trace formula.

---

## 8. HPY generalized PBK: important architecture, but not G872-RT

The current published Hu--Petrow--Young generalized PGL(2) PBK framework is highly relevant because it constructs relative-trace/PBK formulae with specified nonarchimedean local components and includes local newform projectors.  Its published spectral assumption is expressed through pure-tensor local test data; its first application is an optimal large sieve for the automorphic families generated by that framework.

This does **not** by itself instantiate (3.3).

The distinction is structural:

1. G872 has a squarefree level `d` ranging through a full hard dyadic family, so the set of primes contributing the sign `mu(d)` moves with `d`.
2. The physical coefficient is not only the local scalar sign.  It also contains the modulus-dependent global vector `B_d^circ`, the target/lift permutation and the `vd~Q` shell correlation.
3. A local newform projector at prescribed places is not an identity equating the physical weight `mu(d)` over all varying absolute levels with an automorphic old/new inclusion-exclusion weight.
4. Applying the HPY large sieve after placing the resulting families in a positive direct sum falls back under Theorem 5.1 unless the trace formula itself creates cross-level off-diagonal terms.

Therefore HPY supplies strong evidence that sophisticated local projectors can be built into a PBK formula, but its published theorem is not a proof of G872-RT.

No HPY theorem is used positively to claim a numerical M2 saving here.

**Classification:** current-source architecture comparison / no black-box attachment.

---

## 9. Newform-projector temptation and the top-shell test

Because

\[
\mu(vd)=\mu(v)\mu(d),
\]

it is tempting to call `mu(d)` a newform-projector sign.  That identification is not justified.

An automorphic newspace projector is a spectral projector inside a specified ambient representation/level architecture.  The G872 sign is a **physical arithmetic coefficient attached to the varying Kloosterman modulus/primitive-projector shell**.  Equality of the signs on squarefree integers does not prove equality of the corresponding operators or local normalization factors.

The frozen G824 comparison makes the guardrail even sharper.  Its direct joint estimates leave the top shell `v=1`.  On that slice

\[
r=d,
\qquad
\frac{\mu(r)}{\phi(v)}=\mu(d),
\tag{9.1}
\]

so no complementary projector average exists at all.  A successful cross-level theorem must already control

\[
\boxed{
\sum_{d\asymp Q}^{sf}\mu(d)\,
\mathcal T_d^\circ(C_d)
}
\tag{9.2}
\]

with the physical `h,p1,p2` packet retained.  This top-slice test should be mandatory for any proposed PBK/newform shortcut.

**Classification:** exact necessary test; no projector identification claimed.

---

## 10. Why ordinary Mertens cancellation in the level variable is not attached

The scalar estimate for

\[
\sum_{d\le X}\mu(d)
\]

cannot be transferred by partial summation to (9.2).  The coefficient multiplying `mu(d)` is not a slowly varying scalar function of a real variable `d`.  Changing `d` changes

- the residue group,
- the reciprocal phase denominator,
- the complete additive vector `B_d^circ`,
- the automorphic level and spectrum,
- and the exact target permutation.

No bounded-variation or derivative estimate in the level variable is available that would make scalar Mertens cancellation applicable.  Treating the remaining packet by absolute values first would again erase the sign.

G872 therefore does not credit any Mertens saving to the physical level sum.

---

## 11. Humphries--Yang spectral reciprocity comparison

The 2026 Humphries--Yang work on Rankin--Selberg subconvexity develops explicit GL(2) x GL(2) spectral reciprocity with conductor and local-test-vector control.  This is substantially closer in spirit to the phrase “cross-level relative trace” than an ordinary one-level large sieve.

However the current stated result concerns Rankin--Selberg central values/moments for specified automorphic input representations and their dual spectral expansions.  G872 requires an operator estimate uniform over the physical rough family (3.3), with

- a moving squarefree level `d~Q`,
- the external `mu(d)` sign,
- the `v` shell and lift correlation,
- a `d`-dependent centered semiprime Fourier vector,
- the short physical `h` coefficient with exact mask,
- and both primes retained as the same one-count physical pair.

No current theorem statement located in the audit gives this moving-family operator norm.  Thus Humphries--Yang is methodologically relevant but not a black-box proof of (0.11).

No theorem from it is used positively for an M2 numerical estimate.

---

## 12. Relation to older product-spectrum audits

The structural conclusion is consistent with frozen G649/G680/G697/G702/G713 from the independent I30 spectral program:

- a one-spectrum positive large sieve can be perfectly sharp and still miss a covariance that lives before spectral separation;
- Pascadi--Thorner's two-moving positive-semidefinite Rankin--Selberg domination does not by itself supply a power-saving norm for the product Gram kernel;
- product-GL2 spectral reciprocity is relevant, but the theorem must match the actual moving family and local vectors rather than only share the same vocabulary.

G872 is simpler than the I30 two-spectrum problem in one respect: it has one G828 spectrum per physical level.  But its difficulty is orthogonal: **the needed sign lives between levels**, and direct-sum orthogonality makes that sign invisible.

This is why the correct successor object is “non-diagonal in level,” not merely “stronger spectral large sieve.”

---

## 13. Conditional closure statement

Let the inherited fixed-polylogarithmic tensor/lift/descendant restoration budget be `L^C` on a compact M2 cell.  Suppose a theorem of G872-RT type proves, for some fixed `delta>C` (or equivalently states the bound with arbitrary prescribed fixed logarithmic saving),

\[
|\mathfrak R^\circ|
\ll Q^2H L^{-\delta}.
\tag{13.1}
\]

Then restoring the fixed cell family and the Route125 factor `H^{-1}` gives

\[
\ll Q^2L^{-(\delta-C)},
\tag{13.2}
\]

which supplies the missing negative logarithm on this hard M2 packet.  The G828 Ramanujan baseline is already separately power-small, so it does not re-enter the estimate.

This implication is rigorous given the inherited normalization.  The unproved input is precisely (13.1).

**Classification:** conditional reduction / theorem target, not a proved analytic estimate.

---

## 14. Diagnostics

`outputs/G872/CHECKER.py` records finite diagnostics for the exact algebra.  It verifies:

1. finite Kloosterman completion followed by complete additive summation returns the reciprocal phase;
2. multiplication by `mu(d)` preserves every direct-sum `l2` norm exactly;
3. `mu(vd)/phi(v)=mu(v)mu(d)/phi(v)` on coprime squarefree shell states;
4. reduced-residue centering has exact zero total mass.

Recorded output:

```text
PASS completion-uncompletion cases=200 maxerr=7.448e-16
PASS direct-sum Mobius-unitary invariance trials=200
PASS shell sign factorization cases=599
PASS reduced-residue centering cases=5 maxerr=1.776e-15
G872 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)
```

The computations are diagnostic only.  The direct-sum theorem and finite Fourier inversion are proved algebraically above.

---

## 15. Claim ledger

| Claim | G872 status |
|---|---|
| G828 centered level-`d` spectralization | **frozen/hash-valid input** |
| G824 comparison allowed at dependency gate | **YES; became frozen/hash-valid before use** |
| G830 positive use | **NO; remained provisional/unfrozen** |
| exact cross-level shell sign `mu(vd)/phi(v)=mu(v)mu(d)/phi(v)` | **PROVED / inherited-compatible** |
| exact signed geometric pretrace (3.3) | **PROVED REDUCTION** |
| completion/uncompletion gives an independent saving | **NO; exact algebraic loop** |
| positive level-direct-sum Cauchy can exploit `mu(d)` | **REFUTED by unitary invariance** |
| stronger per-level positive PBK large sieve alone solves cross-level route | **NO** |
| a successful signed trace must contain genuine `d1 != d2` coupling before positivity | **PROVED NECESSARY STRUCTURAL CONDITION** |
| HPY 2026 generalized PBK is current and supports flexible local projectors | **CURRENT LITERATURE / architecture only** |
| HPY published theorem supplies G872 rough varying-level semiprime estimate | **NO LOCATED BLACK-BOX THEOREM** |
| Humphries--Yang 2026 supplies explicit GL2 x GL2 spectral reciprocity | **CURRENT LITERATURE / architecture only** |
| current Humphries--Yang theorem is G872-RT | **NO LOCATED MATCH** |
| scalar Mertens cancellation attaches directly to the level packet | **NO** |
| top slice `v=1` still requires signed `mu(d)` level theorem | **YES / necessary test** |
| signed rough-level theorem (0.11) | **OPEN THEOREM TARGET** |
| M2 closed | **NO** |
| binary Goldbach | **OPEN** |

---

## 16. Primary/current source status

No new external analytic theorem is used **positively** to prove a numerical saving in G872.  The only positive spectral estimate imported into the reduction is the already-frozen/source-audited G828 result.

For theorem-shape/current-status comparison, G872 checked on 2026-09-01:

- Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, published online 24 Feb 2026, DOI `10.1017/fms.2026.10176`.  The publisher record confirms specified nonarchimedean local components, newform projectors and an optimal large-sieve application for the resulting automorphic families.
- Peter Humphries, Liyang Yang, *Rankin--Selberg Subconvexity via Spectral Reciprocity*, arXiv:2606.11451v1 (June 2026).  The current author/arXiv records describe explicit GL2 x GL2 spectral reciprocity with conductor and local-test-vector control.

Neither source is promoted to a theorem about (3.3); both are used only to audit architecture compatibility.

---

## Parent-facing reusable statement

> **G872 cross-level verdict.**  On the frozen G828/G795 hard packet, write the primitive shell as `r=vd`.  The exact cross-level coefficient is `mu(r)/phi(v)=mu(v)mu(d)/phi(v)`, and after G828's linear Ramanujan-baseline removal the whole hard family has the exact pretrace `sum_{v,d} mu(v)mu(d)/phi(v) * d^{-1} sum_b B_d^circ(C^{-1}b) sum_h a_h S(h,b;d)`, with fixed adversarial `N`, `(h,s)=1`, both primes and all one-count descendants retained.  The key new theorem is negative but exact: after separate level-`d` spectralization, multiplication by `mu(d)` is a unitary diagonal operator on the Hilbert direct sum of the level spectra.  Hence any proof that uses only positive per-level spectral norms and then Cauchy/large-sieve positivity over levels is exactly sign-blind and cannot exploit the physical Möbius coefficient, no matter how sharp the diagonal large sieve is.  Completion followed by exact summation of the auxiliary additive vector simply inverts back to the original reciprocal phase, so it supplies no second saving.  A genuine signed relative trace must instead create nonzero `d1 != d2` cross-level kernels before positivity and prove a fixed logarithmic saving for the raw `Q^2 H` aggregate.  The published HPY generalized one-PGL2 PBK framework and current Humphries--Yang GL2 x GL2 spectral reciprocity are methodologically relevant, but no audited theorem statement accepts the rough varying squarefree levels together with the modulus-dependent centered semiprime Fourier vector and the full physical lift/mask/one-count packet.  Frozen G824 also leaves the `v=1` top shell, so projector-complement averaging cannot evade this test.  The exact signed theorem target is now sharp, but it remains open; M2 and Goldbach remain open.
