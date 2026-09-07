# G931 RESULT — a genuine gcd-level relative-trace kernel exists, but current PBK/reciprocity does not give the missing log

Date: 2026-09-01 (+08:00)

## Verdict

\[
\boxed{\textbf{A SOURCE-LEGAL NON-DIAGONAL LEVEL-PAIR KERNEL IS CONSTRUCTED, BUT NO FIXED LOG GAIN FOLLOWS FROM CURRENT THEOREMS.}}
\]

Starting from frozen/hash-valid G872 and G828, G931 makes the phrase “cross-level relative trace” concrete.  For the classical squarefree level selector at level `d`, let `P_d` denote the adelic orthogonal projection onto the `K_0(d)`-fixed subspace.  Hu--Petrow--Young’s published generalized PBK paper identifies the normalized classical local test

\[
f_{\le 1,p}=\nu(p)1_{ZK_0(p)}
\]

with the orthogonal projection onto `V^{K_0(p)}`, while the unramified test `1_{ZK_p}` projects onto `V^{K_p}`.  Because

\[
V^{K_p}\subset V^{K_0(p)},
\]

the local projections are nested.  Hence for squarefree levels

\[
\boxed{P_{d_1}P_{d_2}=P_{(d_1,d_2)}.}
\tag{0.1}
\]

This yields a genuine non-diagonal level-pair kernel before positivity.  For any common-ambient packet `X_d`,

\[
\boxed{
\left\|\sum_{d\in\mathcal D}\mu(d)c_dP_dX_d\right\|^2
=
\sum_{d_1,d_2\in\mathcal D}
\mu(d_1)\mu(d_2)c_{d_1}\overline{c_{d_2}}
\left\langle X_{d_1},P_{(d_1,d_2)}X_{d_2}\right\rangle .
}
\tag{0.2}
\]

Thus G872’s required `d_1 != d_2` interaction is not merely hypothetical: the canonical classical PBK projectors create it, and the pair interaction is exactly controlled by the gcd level.

The decisive limitation is equally exact.  The overlap `P_(d1,d2)` contains only the **shared old spectrum**: any automorphic representation contributing to it has finite conductor dividing `(d1,d2)`.  In particular, exact-conductor `d_1` and exact-conductor `d_2` new spectrum cannot couple when `d_1 != d_2`; if `(d_1,d_2)=1`, the cross term sees only globally unramified finite components.

That restriction does not itself prove a saving.  The actual G872/G828 vector

\[
B_d^\circ(C_d^{-1}b)
\]

changes with `d` in its modulus, reduced-residue centering, semiprime convolution, target permutation, and Fourier index set.  Projector geometry alone gives no cancellation for arbitrary `d`-dependent vectors.  Indeed, if `X` lies in the common unramified subspace and one artificially chooses `X_d=\mu(d)X`, then `P_dX=X` for every `d` and the signed aggregate in (0.2) becomes the unsigned sum.  Therefore **no theorem depending only on the projector identity and positive Hilbert norms can force a logarithmic saving uniformly in the level-dependent vectors**.  Any gain must use the special arithmetic structure of the physical centered semiprime vectors.

The strongest current arbitrary-coefficient Kloosterman theorem does not repair this.  Blomer--Pascadi, arXiv:2607.24311v1 (27 July 2026), Theorem 5.5, applied to the hardest G828 additive cell

\[
A\asymp d,\qquad M=H=d^{\eta+o(1)},\qquad N=A\asymp d,
\qquad \frac17<\eta<\frac16,
\tag{0.3}
\]

has in its general factor `H(M,N,d)` the component

\[
\left(
\frac{N^2}{d^2}
+
\frac{N^{1/2}M(d+N^2)}{d^{5/2}}
\right)^{1/16}
\asymp
(1+d^\eta)^{1/16}
\asymp d^{\eta/16},
\tag{0.4}
\]

so that theorem is not power-saving on the full additive cell.  Their Theorem 5.7 has the neutral term

\[
\frac{N^{1/2}}{d^{1/2}}=1,
\tag{0.5}
\]

and therefore also supplies no negative power, hence no automatic fixed negative logarithm, for arbitrary `B_d^\circ` at `A\asymp d`.  This is a source-level obstruction, not an extrapolation from an older theorem.

Humphries--Yang’s current spectral reciprocity is also not the needed theorem: its regularized reciprocity treats Rankin--Selberg moments for a fixed conductor family and fixed automorphic input, with Hecke-amplifier ideals varying.  It does not provide a moving-squarefree-level operator estimate for the modulus-dependent physical vectors `B_d^\circ`.

Therefore G931 does **not** prove G872-RT and does **not** close M2.  It sharpens G872 in two ways:

1. the required non-diagonal object is now explicit and source-legal — the **gcd-level shared-old kernel** (0.2);
2. the remaining theorem is no longer “find some cross-level PBK”.  It must prove cancellation for the **actual semiprime-dependent vectors inside the shared-old gcd kernel**, especially the `A\asymp d` additive cell where current arbitrary-vector Kloosterman bounds are neutral.

A suitable successor theorem is stated in Section 10 below.

M2 remains **OPEN**.  Binary Goldbach remains **OPEN**.

---

## 1. Evidence gate and fixed-target chronology

G931 works throughout at one fixed adversarial sufficiently large even target `N`.  No target average is used positively.

The positive project inputs are frozen/read-only and hash-valid:

- G872 RESULT SHA-256:
  `b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876`.
- G828 RESULT SHA-256:
  `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`.

No unfinished sibling result is used positively.

The physical G872 coefficient is retained in the exact order

\[
\frac{\mu(v)\mu(d)}{\phi(v)}
\times
(\text{lift / kappa / root-number / localizer coefficient})
\times
\mathcal T_d^\circ(C_{v,d,s,\lambda}).
\tag{1.1}
\]

No sign is reused after a positive norm.  The clean mandatory test is the inherited top slice `v=1`, where the physical coefficient is literally `mu(d)`.

The first and second physical primes occur once each in `B_d^circ`; the construction below changes only the level/spectral coordinates and does not introduce another prime copy.

**Classification:** frozen exact inputs + exact operator algebra.

---

## 2. The exact G872/G828 cell being coupled

On one fixed legal descendant/tensor cell, G872 inherits the centered pretrace

\[
\mathfrak R^\circ
=
\sum_{v,d,s,\lambda}^{\rm hard}
\frac{\mu(v)\mu(d)}{\phi(v)}
\alpha_{v,d,s,\lambda}
\mathcal T_{d,v,s,\lambda}^\circ(C_{v,d,s,\lambda}),
\tag{2.1}
\]

with

\[
\mathcal T_d^\circ(C)
=
\frac1d\sum_{b\bmod d}
B_d^\circ(C^{-1}b)
\sum_{h\asymp H\atop(h,s)=1}a_hS(h,b;d).
\tag{2.2}
\]

Here

\[
B_d(a)=\sum_{p_1,p_2\asymp P}b_1(p_1)b_2(p_2)e_d(-ap_1p_2),
\tag{2.3}
\]

and `B_d^circ` is the exact G828 reduced-residue-centered version.  Its additive Parseval norm is

\[
\sum_{a\bmod d}|B_d^\circ(a)|^2=dV_d,
\tag{2.4}
\]

where

\[
V_d=\frac1{\phi(d)}\sum_{\chi\bmod d\atop\chi\neq\chi_0}
|P_1(\chi)P_2(\chi)|^2.
\tag{2.5}
\]

At the hard balanced scale

\[
P^2=dH,\qquad d=Q^{1-o(1)},\qquad H=Q^\eta,
\qquad \frac17<\eta<\frac16.
\tag{2.6}
\]

G828 isolates the geometric modulus `c=d` by level-`d` Kuznetsov and obtains

\[
|\mathcal T_d^\circ(C)|
\ll L^{O(1)}\sqrt{dH\,V_d}.
\tag{2.7}
\]

G872 proved that a subsequent direct-sum positive norm is exactly blind to `mu(d)`.  G931 therefore does not repeat that route; it identifies the canonical common-ambient overlap of the level projectors before positivity.

---

## 3. HPY classical projector and the gcd product identity

Primary source used positively:

Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma **14** (2026), e27, DOI `10.1017/fms.2026.10176`, published online 24 February 2026.

The final published source states that

\[
f_{\le c,p}=\nu(p^c)1_{ZK_0(p^c)}
\tag{3.1}
\]

acts as the orthogonal projection onto `V_pi^{K_0(p^c)}`.  For `c=0`, the unramified test `1_{ZK_p}` projects onto `V_pi^{K_p}`.

For the squarefree levels in G872 define locally

\[
P_{p,0}:V\to V^{K_p},\qquad
P_{p,1}:V\to V^{K_0(p)}.
\tag{3.2}
\]

Since `K_0(p) subset K_p`,

\[
V^{K_p}\subset V^{K_0(p)}.
\tag{3.3}
\]

For orthogonal projections onto nested closed subspaces,

\[
P_{p,0}P_{p,1}=P_{p,1}P_{p,0}=P_{p,0},
\qquad
P_{p,j}^2=P_{p,j}.
\tag{3.4}
\]

Let

\[
P_d=\bigotimes_{p\mid d}P_{p,1}
\bigotimes_{p\nmid d}P_{p,0}
\tag{3.5}
\]

on the finite adelic part (with the fixed archimedean cell suppressed).  Prime by prime:

- if `p|d1` and `p|d2`, the product is `P_{p,1}`;
- if `p` divides exactly one of `d1,d2`, the product is `P_{p,0}`;
- if `p` divides neither, the product is `P_{p,0}`.

Therefore

\[
\boxed{P_{d_1}P_{d_2}=P_{(d_1,d_2)}}
\tag{3.6}
\]

for all squarefree `d1,d2`.

Equivalently, if `f_d` denotes the corresponding normalized classical finite-adelic test, then at the operator level the convolution overlap is the gcd projector.  A finite signed sum of such tests need not itself be a pure tensor, but the pretrace/PBK identity is linear and each pure-tensor summand is source-legal; no unsupported “new test function theorem” is needed for (3.6).

**Classification:** proved lemma from HPY’s published projection statement + elementary Hilbert-space algebra.

---

## 4. The concrete non-diagonal gcd-level kernel

Let `D` be one finite hard squarefree level cell and let `X_d` denote any packet placed in the common adelic automorphic Hilbert space before the final positive norm.  Put

\[
X_\mu:=\sum_{d\in D}\mu(d)c_dP_dX_d,
\tag{4.1}
\]

where `c_d` includes only the physical coefficients still legal at this stage.  Then

\[
\begin{aligned}
\|X_\mu\|^2
&=\sum_{d_1,d_2}\mu(d_1)\mu(d_2)c_{d_1}\overline{c_{d_2}}
\langle P_{d_1}X_{d_1},P_{d_2}X_{d_2}\rangle\\
&=\sum_{d_1,d_2}\mu(d_1)\mu(d_2)c_{d_1}\overline{c_{d_2}}
\boxed{\langle X_{d_1},P_{(d_1,d_2)}X_{d_2}\rangle}.
\end{aligned}
\tag{4.2}
\]

Define

\[
\boxed{
\mathcal C(d_1,d_2;X)
:=\langle X_{d_1},P_{(d_1,d_2)}X_{d_2}\rangle .
}
\tag{4.3}
\]

This is the promised **source-legal non-diagonal level-pair kernel**.  It is generally nonzero for `d1 != d2`, and it is created before the positive quadratic norm, so the physical signs `mu(d1)mu(d2)` remain present in (4.2).

For the two-sided G828 spectral pairing one may apply the same identity separately to the centered semiprime packet and the masked `h` packet on each finite spectral truncation.  The resulting quadratic kernel is a product of two gcd-overlaps.  This is the correct rigorous finite-cell meaning of the schematic G872 object

\[
\sum_{d_1,d_2}\mu(d_1)\mu(d_2)\mathcal C(d_1,d_2).
\tag{4.4}
\]

No target average is introduced.

**Classification:** proved Hilbert-space identity; this constructs the desired kernel but does not estimate it.

---

## 5. Exact support: only shared old spectrum survives

HPY’s final source also records that under the classical spectral assumption every representation appearing at level `N` has conductor dividing `N`.  Apply this with `N=(d1,d2)` to (3.6).

Hence

\[
P_{(d_1,d_2)}|_{\pi}=0
\qquad\text{unless}\qquad
q(\pi)\mid(d_1,d_2).
\tag{5.1}
\]

Consequences:

1. If `d1 != d2`, the exact-conductor `d1` new spectrum and exact-conductor `d2` new spectrum do not meet in the cross kernel.
2. If `(d1,d2)=1`, only representations unramified at every finite prime can survive.
3. More generally, the cross kernel is a **shared-oldclass kernel indexed by the gcd conductor**.

This is substantially more precise than the G872 statement that “some non-diagonal level kernel is needed.”  The canonical classical PBK kernel exists, but its entire off-diagonal spectral mass is forced through lower conductor.

This can be a useful reduction: a future theorem may organize the pair sum by

\[
g=(d_1,d_2)
\tag{5.2}
\]

and attack the actual physical vectors inside the much smaller conductor-`g` family.

It is not, by itself, a saving theorem.

---

## 6. Why shared-old support alone cannot force a logarithm

The projector algebra imposes support but does not control the `d`-dependence of the vectors.

Take any nonzero vector `X` in the globally unramified finite subspace, so that

\[
P_dX=X
\tag{6.1}
\]

for every squarefree `d`.  If an arbitrary family is allowed to choose

\[
X_d=\mu(d)X,
\tag{6.2}
\]

then

\[
\sum_d\mu(d)P_dX_d
=\sum_d X.
\tag{6.3}
\]

Thus no bound of the form

\[
\left\|\sum_d\mu(d)P_dX_d\right\|
\le L^{-\delta}
\left(\text{positive norm of the family }X_d\right)
\tag{6.4}
\]

can hold uniformly for arbitrary level-dependent vectors merely because of the gcd projector structure.

The physical G828 vectors are not arbitrary, which is exactly the opportunity left open.  Their special form is

\[
X_{d,A}(\pi)
\sim
\sum_{b\asymp A}B_d^\circ(C_d^{-1}b)\sqrt b\,\overline{\rho_\pi(b)},
\tag{6.5}
\]

with `B_d^circ` generated by a two-prime convolution.  Any successful theorem must use this semiprime origin, its centering, or a genuine correlation among different moduli.  Replacing (6.5) by an arbitrary vector loses the only remaining source of cancellation.

**Classification:** exact abstract counterexample / theorem-interface obstruction.

---

## 7. Latest Blomer--Pascadi theorem: the top additive cell is still neutral

Current primary source checked:

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 27 July 2026.

This is newer than the Pascadi 2025/2026 non-abelian paper used for comparison in G872 and gives the strongest audited arbitrary-coefficient all-modulus result in the critical square-root range.

For G828, split the additive Fourier variable into `b~A` cells.  The hardest interface for an arbitrary-vector Kloosterman theorem is the full top cell

\[
A\asymp d.
\tag{7.1}
\]

Use Blomer--Pascadi Theorem 5.5 with

\[
c=d,\qquad M=H=d^{\eta+o(1)},\qquad N=A\asymp d.
\tag{7.2}
\]

One component of their factor is

\[
\left(
\frac{N^2}{c^2}
+
\frac{N^{1/2}M(c+N^2)}{c^{5/2}}
\right)^{1/16}.
\tag{7.3}
\]

At (7.2),

\[
\frac{N^2}{c^2}\asymp1,
\qquad
\frac{N^{1/2}M(c+N^2)}{c^{5/2}}
\asymp d^\eta,
\tag{7.4}
\]

so (7.3) is

\[
\asymp d^{\eta/16}.
\tag{7.5}
\]

The first component of Theorem 5.5 is more favorable: its exponent is

\[
\frac{3\eta}{16}-\frac1{32},
\tag{7.6}
\]

which runs from `-1/224` at `eta=1/7` to `0` at `eta=1/6`.  But a theorem bound is controlled by the sum of all displayed components, and (7.5) is already non-saving.

Blomer--Pascadi Theorem 5.7 gives

\[
\|\alpha\|\|\beta\|d^{1+o(1)}
\left(
\frac{(MN)^{1/2}}{d^{3/4}}
+
\frac{N^{1/2}}{d^{1/2}}
+
\frac{M^{1/2}}{d^{1/4}}
\right),
\tag{7.7}
\]

and at `N=d` the middle term is exactly `1`.  Thus it is neutral against the complete-variable/Fourier scale.

After the G828 prefactor `1/d`, this reproduces at best the existing positive norm scale

\[
\|a_H\|_2\,\|B_{d,A}^\circ\|_2
\tag{7.8}
\]

on the top additive cell.  It does not manufacture a fixed negative logarithm.

This does **not** say Blomer--Pascadi is useless on all smaller `A` cells; it says the physical family contains an `A\asymp d` cell for which the current arbitrary-coefficient theorem does not close the route.  A new argument would have to prove that this cell has extra semiprime cancellation, or couple it across `d` before applying an arbitrary-vector norm.

**Classification:** source-derived no-go comparison; no theorem is misapplied positively.

---

## 8. Why Humphries--Yang reciprocity does not identify the gcd kernel estimate

Current primary source checked:

Peter Humphries and Liyang Yang, *Rankin--Selberg Subconvexity via Spectral Reciprocity*, arXiv:2606.11451v1, submitted June 2026.

Their regularized reciprocity (Theorem 3.5 in the source, followed by the explicit amplified specialization in Section 4) is a reciprocity for automorphic moments built from a fixed cuspidal input `pi'`, fixed conductor data, and carefully chosen local test vectors.  The Hecke amplifier varies auxiliary ideals `L`; it does not replace the fixed conductor family by the G872 dyadic set of rough squarefree physical levels.

The G931 kernel requires simultaneously

- `d~Q` moving through rough squarefree values;
- the physical `mu(d)` coefficient before positivity;
- `B_d^circ`, a different centered semiprime Fourier vector for every modulus;
- the fixed-target permutation `C_d`;
- the short masked `h` packet;
- and exact one-count/lift/kappa/root-number chronology.

No theorem in the current Humphries--Yang source is an operator norm for this data.  Summing their fixed-conductor theorem separately over `d` would return to a levelwise/direct-sum architecture and would not estimate (4.2).

**Classification:** current-source interface audit; no positive M2 estimate imported.

---

## 9. What was actually gained over G872

G872 proved an exact negative statement: separate level spectra followed by a positive direct-sum norm are sign-blind.  G931 now supplies the missing concrete positive architecture:

\[
\boxed{
\text{classical common-ambient PBK overlap}
\quad\Longrightarrow\quad
P_{d_1}P_{d_2}=P_{(d_1,d_2)}.
}
\tag{9.1}
\]

So there is a canonical non-diagonal level-pair kernel, and its support is known exactly.

This changes the research question from

> “Can one somehow build cross-level PBK interaction?”

into

> “Can one prove Möbius cancellation for the actual modulus-dependent centered semiprime vectors after projecting both levels to their shared-old conductor `(d1,d2)`?”

That is a narrower and more arithmetic problem.

The top `v=1` slice remains the mandatory test: no complementary `v` average can be invoked there, and the sign is literally `mu(d)`.

---

## 10. Sharp successor theorem target

The arbitrary-vector version is false by Section 6, so the next theorem must name the physical vectors.

Let `D` be one hard top-shell squarefree dyadic cell, let `A` be one G828 additive cell (including `A~d`), and let

\[
\mathcal U_{d,A}
\quad\text{and}\quad
\mathcal V_d
\tag{10.1}
\]

denote respectively the common-ambient spectral vectors generated by

\[
B_d^\circ(C_d^{-1}b),\ b\asymp A,
\qquad\text{and}\qquad
 a_h1_{(h,s)=1},\ h\asymp H,
\tag{10.2}
\]
with every inherited lift/descendant/root-number/localizer coefficient retained linearly.

Define the gcd-overlap pair kernel

\[
\mathcal G_A(d_1,d_2)
:=
\langle \mathcal U_{d_1,A},P_{(d_1,d_2)}\mathcal U_{d_2,A}\rangle
\cdot
\overline{
\langle \mathcal V_{d_1},P_{(d_1,d_2)}\mathcal V_{d_2}\rangle}.
\tag{10.3}
\]

A useful successor theorem must prove, after the exact declared normalizations and with enough room for the fixed restoration budget, a bound of the schematic form

\[
\boxed{
\sum_{d_1,d_2\in D}
\mu(d_1)\mu(d_2)c_{d_1}\overline{c_{d_2}}
\mathcal G_A(d_1,d_2)
\ll
L^{-2\delta}\,\mathcal Q_{A,\mathrm{diag}}
}
\tag{10.4}
\]

for some fixed `delta>0`, where `Q_{A,diag}` is the corresponding positive diagonal-scale quantity already paid by G828.  The theorem must be stated **only for the actual semiprime-generated `U_{d,A}` family (or a rigorously characterized class containing it)**; Section 6 rules out a comparable uniform claim for arbitrary vectors.

Together with a no-power-loss common-ambient duality step, (10.4) would imply the G872 linear target

\[
|\mathfrak R^\circ|
\ll Q^2H L^{-\delta'}
\tag{10.5}
\]

for some fixed `delta'>0`, and after the inherited Route125 factor `H^{-1}` would leave the desired negative logarithm at scale `Q^2`.

The most concrete subtarget is the pairwise-coprime sector

\[
(d_1,d_2)=1,
\tag{10.6}
\]

where `P_(d1,d2)=P_1`.  There the entire cross-level problem is reduced to correlations of the physical semiprime transforms against the fixed unramified spectrum.  Proving a log gain already on this sector without replacing `B_d^circ` by arbitrary vectors would be genuine progress.  The remaining `g>1` sectors could then be organized by the shared conductor `g`.

No theorem of the shape (10.4) was located or proved in G931.

**Classification:** precise open theorem target.

---

## 11. Diagnostics

`outputs/G931/CHECKER.py` performs finite/model diagnostics only.  It checks:

1. the nested squarefree projector identity in a tensor-product Boolean model;
2. the signed quadratic expansion with the gcd/intersection kernel;
3. the exact Blomer--Pascadi top-cell exponent arithmetic at `eta=1/7` and `eta=1/6`.

Recorded output:

```text
PASS squarefree nested projector identity trials=400
PASS signed gcd-kernel quadratic identity levels=63 error=2.274e-13
BP top-cell eta=1/7: first_exp=-1/224=-0.004464286, second_exp=1/112=+0.008928571, polya_neutral=0
BP top-cell eta=1/6: first_exp=0=+0.000000000, second_exp=1/96=+0.010416667, polya_neutral=0
PASS BP top-cell obstruction: general theorem has positive-loss component; Polya bound has neutral component
G931 DIAGNOSTICS PASS (finite/model checks are diagnostic only)
```

The mathematical projection proof is Section 3; the computation is not used as proof.

---

## 12. Primary/current source status and local hashes

### Hu--Petrow--Young 2026

Published final article: Forum of Mathematics, Sigma 14 (2026), e27, DOI `10.1017/fms.2026.10176`, published online 24 February 2026.  The final source explicitly states that the classical test is the orthogonal `K_0(p^c)` projector and gives the generalized PBK formula.  No current corrigendum/retraction affecting the statements used here was located on 2026-09-01.

Cached source archive SHA-256:

`C0EDE0297B3809642C49D5D328E3F885D278E14D5400B0A5BE16BD78C639FEB8`.

### Humphries--Yang 2026

arXiv:2606.11451v1, current source checked 2026-09-01.  Used only for theorem-interface comparison, not for a positive numerical estimate.

Cached source archive SHA-256:

`FA049570AA57426D352656C94CEB92E069E09A9B03A2ADC9A3F619849B59F7D1`.

### Blomer--Pascadi 2026

arXiv:2607.24311v1, submitted 27 July 2026; arXiv still lists v1 on 2026-09-01.  Theorem 5.5 and Theorem 5.7 were read from the current primary TeX.  Used for a hostile no-go comparison on the `A~d` cell.

Cached source archive SHA-256:

`8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`.

### Pascadi 2025/2026 comparison source

arXiv:2511.08445, cached as architecture/history comparison only; the newer Blomer--Pascadi theorem is used for the decisive current arbitrary-vector check.

Cached source archive SHA-256:

`22386753C9E4F43DDAA49B2E43CC97E33DBC4F5BF923A63600CA545BC54EC503`.

---

## 13. Claim ledger

| Claim | G931 status |
|---|---|
| G872 exact signed cross-level pretrace | **frozen/hash-valid input** |
| G828 centered level-`d` Kuznetsov packet | **frozen/hash-valid input** |
| fixed adversarial target `N` preserved | **YES** |
| physical `mu(v)mu(d)/phi(v)` chronology preserved | **YES** |
| HPY classical local test is an orthogonal `K_0(p^c)` projector | **PUBLISHED PRIMARY SOURCE** |
| squarefree projector product `P_d1 P_d2=P_gcd(d1,d2)` | **PROVED LEMMA** |
| genuine nonzero `d1 != d2` common-ambient kernel exists | **YES: gcd/shared-old kernel** |
| cross kernel can contain exact-conductor `d1` and `d2` newforms simultaneously | **NO** |
| off-diagonal support is conductor dividing `gcd(d1,d2)` | **PROVED from HPY projector/conductor structure** |
| projector geometry alone forces Mobius cancellation for arbitrary `d`-vectors | **REFUTED by aligned common-subspace example** |
| Blomer--Pascadi 2026 arbitrary-vector theorem saves on `M=H`, `N=A~d` | **NO; top-cell source calculation is neutral/worse** |
| Humphries--Yang current reciprocity is a moving-`d` semiprime-vector theorem | **NO LOCATED ATTACHMENT** |
| physical gcd-kernel estimate (10.4) | **OPEN THEOREM TARGET** |
| any fixed log gain for G872 proved | **NO** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — OPEN** |

---

## Parent-facing reusable statement

> **G931 signed relative-trace verdict.**  The G872 cross-level request admits a concrete source-legal PBK realization at the level-selector stage.  In the published Hu--Petrow--Young framework the normalized classical local level test is the orthogonal projection onto `K_0(p)`-fixed vectors.  Therefore for squarefree levels the common-ambient projectors satisfy the exact identity `P_d1 P_d2=P_gcd(d1,d2)`.  Squaring a signed common-ambient aggregate before positivity consequently produces the genuine non-diagonal kernel `sum mu(d1)mu(d2)<X_d1,P_gcd X_d2>`.  Its off-diagonal spectral support is exactly the shared old spectrum of conductor dividing `gcd(d1,d2)`; distinct exact-conductor new spectra do not couple.  This is a real advance over the abstract G872 requirement, but it does not itself give a saving because the physical centered semiprime vector `B_d^circ(C_d^{-1}b)` changes with the modulus.  Projector geometry cannot force cancellation for arbitrary such vectors (an aligned unramified-family counterexample is immediate).  The newest audited arbitrary-coefficient Kloosterman result, Blomer--Pascadi arXiv:2607.24311v1, is still neutral/worse on the unavoidable top additive cell `A~d`, `H=d^eta`, `1/7<eta<1/6`: Theorem 5.5 contains a factor `d^{eta/16}`, while their Polya-type Theorem 5.7 contains the neutral term `1`.  Humphries--Yang reciprocity is fixed-conductor Rankin--Selberg moment technology and does not supply the moving rough-level semiprime-vector norm.  The sharp successor is therefore a physical, not arbitrary-vector, Mobius covariance theorem for the gcd/shared-old kernel, with a fixed logarithmic gain.  G872-RT, M2, and binary Goldbach remain open.
