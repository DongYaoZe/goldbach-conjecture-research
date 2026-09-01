# G864 RESULT — actual Stage-A Poisson coefficient: exact formula, residue filtering, and the surviving one-sided Archimedean covariance

Date: 2026-09-01  
Task: G864 — Stage-A actual-material covariance / Poisson-coefficient route  
Status: **new exact coefficient reduction and Ramanujan-filter lemma; Stage-A fixed-log bound remains OPEN. Goldbach remains OPEN.**

## 0. Executive verdict

G819's envelope-only obstruction can be sharpened substantially once the actual physical Poisson coefficient is restored before positivity.

On one Route125 smooth `f`-cell, after the exact gcd split used in G273, write
\[
f\equiv r\pmod q,\qquad q\asymp Q,\qquad f\asymp F,
\]
with a compactly supported smooth normalized profile `W(f/F)`, and put
\[
H_q:=q/F.
\]
With the Fourier convention
\[
e(x)=e^{2\pi i x},\qquad \widehat W(\xi)=\int_{\mathbb R}W(t)e(-\xi t)\,dt,
\]
Poisson gives exactly
\[
\boxed{
\sum_{f\equiv r\;(q)}W(f/F)
=\frac{F}{q}\sum_{h\in\mathbb Z}
\widehat W(h/H_q)e(hr/q).
}
\tag{0.1}
\]
Thus, after extracting the usual `H_q^{-1}=F/q` prefactor, the actual material coefficient is
\[
\boxed{c_h=\widehat W(h/H_q)}
\tag{0.2}
\]
(up to the already-legal bounded smooth/Stieltjes superpositions used to separate the remaining amplitudes).  Equivalently, Pascadi's primary truncated-Poisson formula rewrites the same coefficient, after a frequency dyad and an auxiliary `u` separation, as
\[
\boxed{c_{j,u}(h)=\Psi_j(|h|/H_j)e(-\alpha_u h),\qquad
\alpha_u=uF/Q\asymp H^{-1}.}
\tag{0.3}
\]
This is the missing source-level information behind the G583/G706/G819 envelope.

The consequences are mixed.

1. **Full two-sided zero mean exists.**  Since every physical `f`-cell is supported away from `0`, Poisson summation in the reverse direction gives, for sufficiently large `H_q`,
   \[
   \boxed{\sum_{h\in\mathbb Z}\widehat W(h/H_q)
   =H_q\sum_{m\in\mathbb Z}W(H_qm)=0.}
   \tag{0.4}
   \]
   Hence the complete nonzero two-sided family satisfies
   \[
   \sum_{h\ne0}c_h=-c_0=-\widehat W(0).
   \tag{0.5}
   \]
   So G819's literal envelope witness `c_h=1` is not the physical coefficient.

2. **But (0.4) does not close Stage A.**  The U1 argument is localized into oriented/fixed-sign material cells.  On such a cell, with `h=\sigma e a`, `a>0`, bounded `e`, and a slow normalized Stage-A test `U(a/H,s)`, Euler/Poisson summation gives
   \[
   \boxed{
   H^{-1}\sum_{a>0}c_{\sigma ea}U(a/H,s)
   =\mathcal P_{\sigma,e,W}U(s)+O_A(H^{-1}L^{C_A}),
   }
   \tag{0.6}
   \]
   where
   \[
   \boxed{
   \mathcal P_{\sigma,e,W}U(s)
   :=\int_0^\infty \widehat W(\sigma e x)U(x,s)\,dx.
   }
   \tag{0.7}
   \]
   The functional (0.7) is generally nonzero and is of natural constant size.  Multiplication by the Stage-A shell/projective kernel varies on the **same normalized scale** `x=h/H`; therefore the bare global identity (0.4) cannot be reused as a zero mean against (0.16)--(0.17) of G819.

3. **Nonprincipal low-modulus material modes really do cancel.**  If `D<=L^B` and `b not congruent 0 (mod D)`, then for every fixed smooth compact Stage-A test `U`,
   \[
   \boxed{
   H^{-1}\sum_{a}c_{\sigma ea}U(a/H,s)e(ba/D)
   \ll_{A,B,U,W} (D/H)^A L^{C_A}.
   }
   \tag{0.8}
   \]
   Since `H=N^{\beta-1/2}` with `\beta>9/16`, this is fixed-power negligible for every polylogarithmic `D`.  The same statement applies to a zero-mean periodic/Ramanujan combination after Fourier expansion, provided an exact divisibility projector has not turned its nonzero frequency into a principal one.  Resonant divisor states must be returned to the constant-mode ledger rather than falsely declared canceled.

4. **The primitive-gcd restoration remains compatible.**  For `d|a` and `d=o(H)`,
   \[
   \boxed{
   H^{-1}\sum_{\substack{a>0\\d\mid a}}
   c_{\sigma ea}U(a/H,s)
   =\frac1d\mathcal P_{\sigma,e,W}U(s)
   +O_A\!\left(\frac{d}{H}L^{C_A}\right).
   }
   \tag{0.9}
   \]
   Thus the two material sides retain the already-certified `d^{-2}` positive-restoration geometry of G819.  The actual Poisson coefficient does not secretly supply an extra logarithm there.

5. **No Stage-A spectral theorem appears after this restoration.**  The reciprocal/Kloosterman phase has already collapsed on the physical determinant shell (frozen G706), and Stage A has already replaced the giant-prime incidence by an Archimedean volume (frozen G819).  The remaining coefficient-specific object is (0.7), not a Kloosterman or automorphic transform.  Pascadi's source shows that coefficients of the form (0.3) are useful inside a still-discrete determinant convolution, but applying such a spectral theorem here would require undoing the Stage-A passage and proving a new unsplit Stage-A/Stage-B theorem.  No existing theorem is imported as a positive closure.

**Bottom line.**  G864 removes one false possibility and one unnecessary generality.  The actual `c_h` kills genuine nonprincipal bounded/polylogarithmic residue frequencies, and the complete two-sided coefficient has an exact Poisson zero-mean identity.  But the physical oriented Stage-A A0 channel is a one-sided same-scale Archimedean pairing (0.7), which is not forced to vanish.  The remaining theorem is therefore narrower than G819: it is a signed covariance of finitely/low-complexity **resonant Archimedean material modes** with the residual-prime and one-count structure, not a theorem for arbitrary bounded `c_h` and not a generic Ramanujan-mode problem.

---

## 1. Dependency and chronology gate

The following positive project inputs were independently rehashed before use and match their frozen sidecars:

- G819: Stage-A continuous-shell/projective reduction;
- G706: exact reciprocal-phase collapse and Hermitian `c <-> -c` relation;
- G688: exact constant/nonconstant low-prime material projection;
- G583: concrete `C^12` Poisson/material normalization and weighted frequency tail;
- G273: exact Route125 logarithmic lift and legal Poisson-in-`f` geometry.

G824 was unfinished at G864 dispatch but is now frozen/hash-valid.  It was inspected only after the independent G864 coefficient derivation and is not needed as a premise.  G830 remains unfinished and is not used positively.

`outputs/G323/RESULT.md` is read-only but currently has **no `RESULT.sha256` sidecar**, so G864 does not treat it as frozen/hash-valid evidence and does not rely on its zero-mode claim.

No sign is reused after a positive norm.  Equations (0.1)--(0.9) are derived before positivity from the actual Poisson coefficient and ordinary Fourier/Poisson summation.  Fixed adversarial even `N` is maintained throughout.

---

## 2. Exact source formula for the physical coefficient

Start from the exact G273 gcd split
\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad N=gN_0,
\]
with `(a_0,m_0)=1`.  The smooth `f` variable satisfies
\[
f\equiv N_0\overline{m_0}\pmod{a_0}.
\tag{2.1}
\]
For one fixed smooth cell absorb all legal smooth `f`-dependence into a compact normalized function `W`; write `q=a_0`, `r=N_0\overline{m_0}` and `f=Ft`.  Ordinary Poisson summation in the progression gives
\[
\begin{aligned}
\sum_{f\equiv r\;(q)}W(f/F)
&=\frac1q\sum_{h\in\mathbb Z}
\widehat{(W(\cdot/F))}(h/q)e(hr/q)\\
&=\frac Fq\sum_{h\in\mathbb Z}
\widehat W(hF/q)e(hr/q).
\end{aligned}
\tag{2.2}
\]
Put `H_q=q/F`; this proves (0.1)--(0.2).

At U1 equality, the frozen scales give
\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=Q_0P/N=N^{\beta-1/2},
\tag{2.3}
\]
and the relevant Route125 `f`-length is `F\asymp N/P`, while the modulus is `q\asymp Q_0`.  Hence `H_q\asymp H`.  All factor-two ratios are ordinary compact smooth coordinates and can be retained in `W`/the projective mode rather than replaced by constants.

The primary source `outputs/G304/sources/arxiv_2404.04239/main.tex` (Pascadi, arXiv:2404.04239) independently writes the same truncated Poisson transform in the separated form
\[
c_{j,u}(h)=\Psi_j(|h|/H_j)e(-huF/Q),
\tag{2.4}
\]
with compact `Psi_j` and uniform derivative bounds.  G864 does not need to import an external analytic theorem from that paper: (2.2) is rederived directly, and (2.4) is used only as a provenance cross-check explaining the phase hidden by the earlier envelope.

The G583 `C^12` implementation yields the already-frozen decay
\[
|c_h|\ll(1+|h|/H)^{-12},
\tag{2.5}
\]
so all truncation/tail operations below have ample room for the required fixed logarithmic target.

---

## 3. What the exact zero mean really says

Assume the normalized pre-Poisson `f` profile is supported in a fixed interval
\[
0<\eta\le t\le \eta^{-1}.
\tag{3.1}
\]
For `H_q>\eta^{-1}`, Poisson summation applied to `x -> \widehat W(x/H_q)` gives
\[
\sum_{h\in\mathbb Z}\widehat W(h/H_q)
=H_q\sum_{m\in\mathbb Z}W(H_qm)=0,
\tag{3.2}
\]
because `m=0` lands at the excluded point `0`, while every `|m|>=1` lies beyond the support.  This proves (0.4).

This is a genuine new certification absent from G706/G819.  But three chronology points prevent overclaiming.

### 3.1 Removing the original Poisson zero mode

Stage A uses the nonzero material family.  From (3.2),
\[
\sum_{h\ne0}c_h=-c_0,
\tag{3.3}
\]
not zero.  This is a coefficient identity only; it neither revives nor cancels the physically separate `h=0` contribution already treated earlier in the Route125 chronology.

### 3.2 Fixed sign/orientation sectors

The live determinant packet is decomposed into compact oriented material cells.  G819's continuous-shell proof itself works after choosing `A,B>0`; the full physical packet also obeys the frozen Hermitian relation
\[
X_{-c}=\overline{X_c},
\tag{3.4}
\]
not an antisymmetric cancellation.  Therefore a cancellation requiring the simultaneous sum of `h>0` and `h<0` cannot be credited to one fixed oriented cell.

For a fixed sign `sigma`, the normalized one-sided sum against the actual slow test is a Riemann sum:
\[
H^{-1}\sum_{a>0}\widehat W(\sigma e a/H)U(a/H,s)
=\int_0^\infty \widehat W(\sigma e x)U(x,s)\,dx+o(1).
\tag{3.5}
\]
Nothing in the support of `W` forces the right side to vanish.

### 3.3 Same-scale projective weights destroy the bare mean

Even if both signs were temporarily recombined, G819 needs weights `U(h/H,r/R)` and `V(h/H,r/R)` which vary on the same normalized scale as the Poisson transform.  For a smooth compact test `U`,
\[
H^{-1}\sum_h\widehat W(h/H)U(h/H)
=\int_{\mathbb R}\widehat W(x)U(x)\,dx+O_A(H^{-A}L^{C_A}),
\tag{3.6}
\]
not `0` in general.  Fourier inversion rewrites the main term as the fixed Archimedean pairing
\[
\int W(y)\widehat U(-y)\,dy.
\tag{3.7}
\]
Since `y` lies in a fixed compact interval away from zero, (3.7) is generically of constant size.  This is the exact version of G819's statement that reverse Poisson reconstructs a coherent fixed-target object rather than manufacturing a logarithm.

Thus the newly found global zero mean is real but **not the missing Stage-A estimate**.

---

## 4. Actual-material compression of the G819 side forms

Take the normalized one-side form from G819, suppressing only finite local masks for the moment,
\[
A_{\rho,d}=H^{-1}R^{-1}
\sum_{\substack{a,r\\d\mid a}}
\overline{c_{ea}}\mu(r)U_{\rho,d}(a/H,r/R).
\tag{4.1}
\]
On a fixed sign cell set `a=db`.  Since the mesh in `x=a/H` is `d/H`, ordinary Poisson/Euler summation gives, uniformly for `d<=H L^{-B_0}`,
\[
H^{-1}\sum_{\substack{a>0\\d\mid a}}
\overline{c_{ea}}U(a/H,s)
=\frac1d\overline{\mathcal P_{+,e,W}[\overline U](s)}
+O_A\left(\frac dH L^{C_A}\right).
\tag{4.2}
\]
The large-`d` range is already absolutely summable in the two-sided primitive projector by the G819 `d^{-2}` ledger and can be cut at a polylogarithmic/power threshold with spare margin.

On the physical prime-residual component `mu(r)=-1`.  Consequently (4.1) becomes, schematically and before any positive norm,
\[
A_{\rho,d}
=-\frac1d R^{-1}\sum_{r\asymp R}^{r\ prime}
\mathcal P^{(A)}_{e,W}[U_{\rho,d}](r/R)
+\text{controlled error},
\tag{4.3}
\]
and similarly for `B_{rho,d}`.

Equation (4.3) is the main G864 reduction.  The mysterious material sequence has disappeared into a fixed Archimedean linear operator.  It supplies no residual Mertens sign and no automatic negative logarithm.  The remaining signed information is whatever survives in the exact one-count/local masks and in the joint `d,rho` covariance before positivity.

---

## 5. Ramanujan and residue modes: genuine positive result

Let `D>=2`, `b not congruent 0 mod D`, and let
\[
F_s(x)=\widehat W(\sigma e x)U(x,s)
\]
be compactly supported and smooth on the strict Stage-A material cell.  Then
\[
S_{b,D}(s):=H^{-1}\sum_a F_s(a/H)e(ba/D).
\tag{5.1}
\]
Poisson summation gives
\[
S_{b,D}(s)=\sum_{m\in\mathbb Z}
\widehat F_s\!\left(H\left(m-\frac bD\right)\right).
\tag{5.2}
\]
Because
\[
\left\|\frac bD\right\|\ge\frac1D,
\]
repeated integration by parts yields, for every fixed `A`,
\[
|S_{b,D}(s)|\ll_A L^{C_A}(H/D)^{-A}.
\tag{5.3}
\]
This proves (0.8).

Therefore any bounded/polylogarithmic **nonprincipal additive residue mode of the material coordinate** is annihilated to much better than the needed logarithmic scale.  In particular, after Fourier expanding a zero-mean periodic factor modulo a fixed set of low primes, every genuinely nonzero additive frequency is harmless.

The qualification “genuinely” matters.  If a later exact condition such as `d|a` makes a periodic character constant on that subfamily, its frequency has become principal and (5.3) is no longer applicable.  Such resonant states must be returned to the constant-projection covariance.  This prevents double counting cancellation across the exact primitive-gcd projector.

This result is compatible with G688: removing all nonconstant low-prime modes never addressed the arithmetic constant projection `A_P(c)`.  G864 now shows that the actual Poisson coefficient is in fact very well adapted to deleting those nonconstant modes; the obstruction really is the resonant/constant channel.

---

## 6. Why a spectral theorem does not attach at Stage A

The exact separated primary-source coefficient (2.4) is precisely the kind of smooth material sequence that appears in modern dispersion/exceptional-spectrum arguments **while a discrete determinant or Kloosterman variable is still present**.  That observation does not supply a theorem at the current stage.

Frozen G706 proves that on the live physical determinant shell
\[
e_n(-Nh_1\bar q_1)\overline{e_n(-Nh_2\bar q_2)}=1
\]
and the remaining reciprocal factor is only
\[
e(-Nk/(q_1q_2)),
\]
a bounded-variation Archimedean phase.  Frozen G819 then replaces the giant-prime integer incidence by its continuous Stage-A shell volume.  After those legal operations there is no theorem-facing modulus/cusp/Kloosterman sum on which a Kuznetsov or exceptional-Maass theorem can act.

Hence:

- applying a spectral theorem to (4.3) is a category mismatch;
- restoring the discarded discrete determinant first changes the problem into an **unsplit Stage-A/Stage-B theorem**, which may be a worthwhile future route but is not a proof of the present Stage-A covariance;
- no external spectral theorem is used positively in G864.

---

## 7. Sharpened successor theorem

G819 asked for a fixed-log theorem uniform over the low-projective side forms with actual `c_h`.  G864 reduces the material part further.

A future theorem need only control the resonant outputs of the explicit operators
\[
\mathcal P_{\sigma,e,W}U(s)
=\int_0^\infty\widehat W(\sigma e x)U(x,s)\,dx,
\tag{7.1}
\]
with:

- bounded physical `e|k` and nonzero bounded `c=k/e`;
- exact one-count and primitive-gcd projectors;
- prime residuals `r_i\asymp R` and hard prime `n\asymp P`;
- the fixed compact Stage-A shell/projective modes;
- the slow reassembled factor `e(-Nk/(q_1q_2))`;
- no target averaging.

All genuinely nonprincipal polylogarithmic material residue frequencies may first be deleted by (5.3).  What remains is a bounded/low-complexity resonant Archimedean covariance.  One sufficient target is still
\[
\sum_{d,\rho}\mu(d)A_{\rho,d}B_{\rho,d}N_\rho
\ll L^{-\delta},
\tag{7.2}
\]
relative to the natural Stage-A normalization, but `A_{rho,d},B_{rho,d}` may now be replaced by their explicit transforms (4.3) plus controlled errors.

This is strictly narrower than the G819 target: the missing logarithm cannot be blamed on arbitrary material coefficients, generic low-prime nonprincipal modes, or the Poisson tail.  It lives in the **resonant one-sided Archimedean material/residual covariance**.

---

## 8. Claim ledger

| Claim | G864 status |
|---|---|
| exact physical coefficient `c_h=hat W(h/H_q)` before standard smooth superposition | **PROVED directly by Poisson** |
| primary Pascadi separated form `Psi_j e(-alpha h)` matches this structure | **source cross-check; no external theorem imported** |
| complete two-sided `sum_h c_h=0` for support away from zero | **PROVED exact Poisson identity** |
| nonzero two-sided family itself has zero mean | **NO: equals `-c_0`** |
| fixed-sign Stage-A material family has forced zero mean | **NO** |
| generic slow projective test gets a fixed log from `c_h` alone | **NO; explicit operator (0.7)** |
| nonprincipal material additive mode modulo `D<=L^B` | **PROVED fixed-power/arbitrary-log negligible** |
| every centered low-prime mode after all gcd projectors | **NOT CLAIMED; resonant divisor states return to A0** |
| primitive `d` restoration compatible with actual coefficient | **PROVED Riemann/Poisson compression with `1/d` one-side mass** |
| direct Stage-A Kuznetsov/spectral attachment | **NO theorem-facing discrete modulus remains** |
| Stage-A `X_c` fixed-log estimate | **OPEN** |
| U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 9. Provenance hashes checked during G864

- `outputs/G819/RESULT.md`: `4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9`, sidecar match.
- `outputs/G706/RESULT.md`: `b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611`, sidecar match.
- `outputs/G688/RESULT.md`: `5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0`, sidecar match.
- `outputs/G583/RESULT.md`: `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`, sidecar match.
- `outputs/G273/RESULT.md`: `6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61`, sidecar match.
- `outputs/G304/sources/arxiv_2404.04239/main.tex`: `1681aaeb99d26284ac139a2a9c04b3c203ba842bc3d06e099d1a3eeddada1ca5` (primary source copy inspected for the truncated-Poisson formula).

No Lean/lake. No push. No target averaging. No unfinished G830 result used. G824 was late-frozen and unnecessary. G323 was excluded from positive evidence because no current sidecar exists.

## Final conclusion

The actual Poisson coefficient does contain real cancellation that the G819 envelope could not see.  It gives an exact full-lattice mean identity and very strong cancellation against genuine nonprincipal low-modulus material modes.  But after the legal fixed-sign/oriented Stage-A localization and multiplication by the same-scale smooth shell kernel, the coefficient becomes the explicit nonzero Archimedean functional (0.7).  There is no automatic `L^{-delta}` and no direct spectral theorem at this stage.

\[
\boxed{\textbf{Actual }c_h\textbf{ narrows A0 sharply, but does not close it. Stage A OPEN; Goldbach OPEN.}}
\]
