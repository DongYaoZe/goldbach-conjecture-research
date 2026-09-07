# G1013 TRACE — hostile audit of G950 h-weight coherence

Date: 2026-09-01
Durable child: `goldbach-g1013-260901`
Logical session: `s_0383cb0c57964f1b6b424c54`

## 0. Audit scope and provenance fence

Task: audit G950's claims that the repaired I30 common-`k` weight produces a compact smooth convolution profile in the second Fourier/Poisson variable `h`, that the moving physical family admits a common `P^epsilon`-dimensional approximation with power-small `l2` error, that sparse hostile `k` trims should be paid separately rather than inserted as rough masks, and that the character/cusp repair does not create discriminant-dependent rough `h` weights.

Fixed adversarial sufficiently large even `N` throughout. No target averaging. I30 is already downstream of inherited positive moments; no Mobius/kappa/root-number sign erased by positivity is reused.

G1013 is not STRICT BLIND. Nevertheless, at the dependency gate the target `outputs/G950/RESULT.md` was **writable** and `outputs/G950/RESULT.sha256` did not exist. Its current SHA-256 was

`9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305`.

Therefore G950 itself is treated only as the proposition under audit/provisional planning material, not as certified evidence. The positive proof below is reconstructed independently from frozen/hash-valid G582, G616, G624, G649, G684, G838, G886, G887, G888 and the directly read Drappeau primary source. Exact hashes are in `SOURCE_MANIFEST.txt`.

## 1. First physical Poisson weight — PASS

Frozen G582 gives the exact reciprocity/Poisson identity, with `L=ab`,

\[
\sum_{(C,L)=1}\Phi_z(C/P)e_L(B\bar C)
=
\frac{P}{L}\sum_{k\in\mathbb Z}
\widehat\Phi_z(kP/L)S(B,k;L),
\tag{1.1}
\]

up to the harmless Fourier-sign convention. The smooth Archimedean reciprocity phase may be folded into the compact dyadic profile `Phi_z` because its inherited variation is `P^{o(1)}` at each fixed derivative order.

Put

\[
K_z=L/P\asymp P.
\]

Then the literal physical material-frequency coefficient is

\[
\boxed{W_z(k)=\widehat\Phi_z(k/K_z).}
\tag{1.2}
\]

This is exact Fourier algebra, not an analytic saving theorem.

## 2. Common-k product and convolution formula — PASS

After the inherited transverse Parseval/positive energy, the two physical copies are diagonal in the same material frequency `k`. Thus one pair/orbit state has Archimedean coefficient

\[
\Omega_z(k)=W_{1,z}(k)\overline{W_{2,z}(k)}.
\tag{2.1}
\]

Choose one common dyadic scale `K_0\asymp K_{i,z}\asymp P` and write

\[
W_{i,z}(K_0t)=\widehat\Phi_{i,z}(\lambda_{i,z}t),
\qquad \lambda_{i,z}=K_0/K_{i,z}\asymp1.
\tag{2.2}
\]

Use the convention

\[
\widehat f(\xi)=\int_{\mathbb R}f(x)e(-x\xi)\,dx,
\]

and define

\[
\widetilde\Phi(x)=\overline{\Phi(-x)}.
\]

Then

\[
\overline{\widehat\Phi(\lambda t)}
=
\widehat{\widetilde\Phi}(\lambda t),
\tag{2.3}
\]

while

\[
\widehat{\lambda^{-1}f(\cdot/\lambda)}(t)=\widehat f(\lambda t)
\qquad (\lambda>0).
\tag{2.4}
\]

Therefore, by `widehat(f*g)=widehat f widehat g`, the Fourier transform of the normalized common-`k` profile is exactly

\[
\boxed{
B_z(x)
:=\widehat{\Omega_z(K_0\,\cdot)}(x)
=
\big(\lambda_{1,z}^{-1}\Phi_{1,z}(\cdot/\lambda_{1,z})\big)
*
\big(\lambda_{2,z}^{-1}\widetilde\Phi_{2,z}(\cdot/\lambda_{2,z})\big)(x),
}
\tag{2.5}
\]

up to only the global `x -> -x` convention if the opposite Fourier sign is used.

This independently verifies G950's main convolution formula.

## 3. Compact support and derivative bounds — PASS

Each physical `Phi_{i,z}` is a `C_c^infty` profile supported in a fixed dyadic compact set after normalization, with every fixed-order seminorm `P^{o(1)}` uniformly on the legal cells. Since `lambda_{i,z}\asymp1`, bounded rescaling preserves these properties.

The convolution of two compactly supported functions is supported in the Minkowski sum of their supports. Hence there is one fixed compact interval `I_*` such that

\[
\boxed{\operatorname{supp}B_z\subset I_*}
\tag{3.1}
\]

for every state in one fixed dyadic/orbital packet.

For each fixed `J`, differentiating one convolution factor gives

\[
\|B_z^{(J)}\|_\infty
\le
\|f_{1,z}^{(J)}\|_\infty\|f_{2,z}\|_1
\ll_J P^{o(1)},
\tag{3.2}
\]

and similarly with derivatives on the other factor. Thus

\[
\boxed{\|B_z^{(J)}\|_\infty\ll_J P^{o(1)}\quad\text{for every fixed }J.}
\tag{3.3}
\]

Because the profiles are genuinely `C_c^infty`, extension by zero creates no boundary discontinuity; the variable support is not a hidden hard indicator.

## 4. Literal h scale after the second Poisson transform — PASS

On a clean full-conductor common-`k` orbit with modulus `C_z`, periodic Poisson in `k` gives the usual scale

\[
H_z=C_z/K_0.
\tag{4.1}
\]

At the top balanced I30 scale, `C_z=P^{2+o(1)}` and `K_0=P^{1+o(1)}`, so

\[
H_z=P^{1+o(1)}.
\]

The full-conductor term has the form

\[
\boxed{
T_z^{\rm full}
=K_0\sum_h b_z(h)\chi_{C_z}(h^2-\Delta_z),
\qquad
b_z(h)=B_z(h/H_z),
}
\tag{4.2}
\]

on the clean odd-squarefree sector after coherent cusp recombination. Equation (3.1) gives `O(H_z)=O(P^{1+o(1)})` material `h` values. There is no uncontrolled Fourier tail: the second transform returns a compact convolution of the original Archimedean profiles.

## 5. DFI xi separation does not invalidate the physical formula — PASS with chronology guardrail

Frozen G649 introduces a Fourier/Mellin coordinate `xi` to separate the **smooth delta weight** and explicitly requires its transform norm to be charged. Its theorem-facing one-side block is schematically

\[
\mathcal K_{q,r}^{\pm}(d,k;\xi)
=
\sum_{s,c}\alpha_s^\pm\beta_c^\pm
V_{d,k,q,\xi}^{\pm}(s,c)e_q(\pm rsc)S(A\bar d,k;sc).
\tag{5.1}
\]

The `xi` coordinate is a linear representation variable, not a new physical copy of the material sequence. Before the second common-`k` Fourier transform, one may linearly recombine the separation and return to the original physical smooth weight, with the already-recorded transform norm restored. G1013 does **not** claim that each artificial `xi` fiber separately has the literal formula (2.5).

Therefore the source-legal statement is packet-level:

> first undo/recombine the auxiliary smooth separation, then take the physical common-`k` transform.

This is sufficient for G950's physical convolution claim and avoids an unproved regularity assertion for arbitrary representation fibers.

## 6. Common P^epsilon-dimensional approximation — PASS, with the discrete l2 exponent made explicit

Fix `epsilon,A>0`, one conductor block, and one dyadic `H_z\asymp H_0` block. Put

\[
\theta_z=H_0/H_z\asymp1,
\qquad F_z(x)=B_z(\theta_zx).
\tag{6.1}
\]

All `F_z` are supported in one fixed compact interval and, for every fixed `J`,

\[
\|F_z^{(J)}\|_\infty\ll_J P^{o(1)}.
\tag{6.2}
\]

Let

\[
M=\lceil P^{\epsilon/2}\rceil.
\]

Partition the common normalized support into `M` intervals and on each interval replace `F_z` by its Taylor polynomial of degree `J-1` at the left endpoint. The uniform pointwise remainder is

\[
\ll_J P^{o(1)}M^{-J}
=P^{-\epsilon J/2+o(1)}.
\tag{6.3}
\]

There are `O(H_0)=P^{1+o(1)}` discrete `h` points. Hence the **discrete l2** error is

\[
\|b_z-b_z^{\parallel}\|_2
\ll
H_0^{1/2}P^{o(1)}M^{-J}
\ll
P^{1/2-\epsilon J/2+o(1)}.
\tag{6.4}
\]

Choose a fixed integer

\[
J>\frac{2A+1}{\epsilon}+2.
\tag{6.5}
\]

Since `J` is fixed once `(A,epsilon)` are fixed, the `P^{o(1)}` derivative bound is legitimate, and (6.4) is `O(P^{-A})` for sufficiently large `P`.

The piecewise monomials on the fixed partition form a common, state-independent space `V_{epsilon,A}` of dimension

\[
R\le JM\ll_{A,\epsilon}P^{\epsilon/2}\ll P^\epsilon.
\tag{6.6}
\]

Thus

\[
\boxed{
b_z=b_z^{\parallel}+b_z^{\perp},\quad
b_z^{\parallel}\in V_{\epsilon,A},\quad
\dim V_{\epsilon,A}\ll P^\epsilon,\quad
\|b_z^{\perp}\|_2\ll P^{-A}.}
\tag{6.7}
\]

No regularity in the **state variable** `z` is assumed. The profile may vary adversarially with `d`, orbital data, conductor cells, etc.; the common subspace follows only from uniform support and `h`-smoothness.

This verifies G950's low-complexity theorem and supplies the `H_0^{1/2}` factor that was only implicit in its prose.

## 7. Sparse hostile k trims — PASS, but only for certified additive exceptional slices

Frozen G616/G624 prove for any selected legal frequency set `E`

\[
\mathcal M_E\ll P^{2+o(1)}|E|.
\tag{7.1}
\]

Consequently every `|E|\le P^{3/4-\eta}` contributes

\[
\mathcal M_E\ll P^{11/4-\eta+o(1)},
\tag{7.2}
\]

including the small-`|k|` sector and the large-`(A,k)` exceptional set.

For a linear theorem-facing common-`k` trace,

\[
\sum_{k\notin E}W(k)F(k)
=
\sum_kW(k)F(k)-\sum_{k\in E}W(k)F(k).
\tag{7.3}
\]

Thus the source-legal implementation is to bound the full smooth trace by the discriminant method and pay the exceptional term by the already-proved sparse-set estimate. There is no need to replace `W(k)` by `W(k)1_{k\notin E}`, which would manufacture a discontinuity and destroy (2.5).

Guardrail: (7.3) licenses this maneuver only for exceptional slices for which an independent certified global bound such as (7.1) exists. It does **not** permit arbitrary pair-dependent masks, cusp restrictions, or state deletions to be silently removed from the physical theorem.

## 8. Primary-source repaired cusp audit

G1013 directly read Drappeau's primary TeX `divtm-siegel.tex` rather than relying only on project summaries.

The source explicitly states:

1. scaling matrices for cusps `u/w` of `Gamma_0(q)` using `[q,w^2]`;
2. the singular-cusp criterion: the multiplier character conductor divides `q/(w,q/w)`;
3. generalized Kloosterman sums for pairs of singular cusps;
4. the same-cusp formula `eq:expr-Saa` with the arithmetic restrictions `eq:Saa-cond-delta` and `eq:Saa-cond-alpha`;
5. Kuznetsov's geometric kernel as `S_{ab}(m,n;c)/c` with Bessel argument `4 pi sqrt(mn)/c`.

The current arXiv record for 1504.05549 was rechecked on 2026-09-01. No withdrawal/correction marker affecting these formulas was found.

Frozen G684 derives from this source the exact repaired one-side packet

\[
 e_v(\alpha c_0)S(m,k;Sc_0)
=
\sum_{\chi\bmod v}A_v(\chi;\alpha)
\sum_{u\bmod g_\chi}^{*}
S^{(Sd_\chi,\chi^*)}_{\infty,u/S}
(m,w_\chi k;S\sqrt{w_\chi}c_0),
\tag{8.1}
\]

where

\[
g_\chi=(S,d_\chi),\qquad w_\chi=d_\chi/g_\chi.
\]

For the source-normalized Kuznetsov kernel, the repair carries a scalar `sqrt(w_chi)`, but the Bessel argument is exactly invariant:

\[
\boxed{
\frac{4\pi\sqrt{m w_\chi k}}
     {S\sqrt{w_\chi}c_0}
=
\frac{4\pi\sqrt{mk}}{Sc_0}.}
\tag{8.2}
\]

Thus `w_chi`, even when polynomially large, does not create a new normalized material-frequency scale. Its source normalization can alter scalar amplitudes/norm blocks, but not the `h`-shape in (2.5).

## 9. What repaired labels really do to h — G950 needs a packet-level wording guardrail

Frozen G886 proves on a fixed repaired orbit cell:

- `r,r'` occur only in Gauss/product-character scalar coefficients;
- the clean discriminant is `Delta=4AB`, independent of `r,r'`;
- the material Fourier denominator is the ordinary `M=Sc_0=sc`, not `Mw_chi`, `M sqrt(w_chi)`, etc.;
- a **fixed cusp numerator** does not give the unrestricted quadratic-character kernel. It gives the restricted Ramanujan-root selector
  \[
  \widehat{\mathcal O}_{M,g,a}(h)
  =\sum_{y\bmod M}^{*}1_{y\equiv a\;(g)}
   c_M(A\bar y+By+h).
  \tag{9.1}
  \]
- coherent summation over the complete cusp packet restores the unrestricted quadratic-discriminant transform.

Therefore the literal claim

> “every repaired label creates no `h` dependence”

would be false. Individual cusp labels **do** create arithmetic `h`-selectors.

What is true, and what G950's detailed chronology actually uses, is the stronger useful separation:

\[
\boxed{
\text{repaired labels create no new arbitrary smooth }h\text{-weight coding;}
\quad
\text{cusp-label }h\text{-dependence belongs to the arithmetic kernel and must be coherently recombined.}}
\tag{9.2}
\]

After that recombination the smooth coefficient remains precisely the low-complexity physical profile `b_z(h)=B_z(h/H_z)`.

This is the key hostile guardrail. The G950 theorem is **packet-level, not individual-cusp-label-level**. Premature triangle/Cauchy/positive separation of cusp numerators before recombination would leave (9.1), and then one cannot feed the restricted arithmetic selector into `b_z` and cite the smooth `P^epsilon`-rank theorem.

## 10. Discriminant dependence versus low-rank dependence

A second wording distinction is necessary. The smooth profile `b_z` need not be literally independent of `Delta_z`: both may depend on the same state `z` through `d`, orbital geometry, or conductor cells. G950 does not need such independence.

The correct statement is that **all** physical smooth profiles in the block, even if adversarially correlated with the discriminant, lie to arbitrary power accuracy in one common `P^epsilon`-dimensional subspace. This is exactly the hypothesis needed for the moving-vector extension of G888.

Hence G1013 rejects the overly strong phrase “the h weight is discriminant-independent” if interpreted literally. The certified replacement is “no arbitrary discriminant-indexed h coding beyond a common low-dimensional smooth class, after coherent cusp arithmetic has been moved into the kernel.”

## 11. Moving-vector G888 extension — PASS

Frozen G888 gives, for fixed clean `C`, the Gram operator bound

\[
\left\|\frac1C\sum_{\Delta\bmod C}v_\Delta v_\Delta^*\right\|
\ll P^{o(1)},
\qquad
v_\Delta(h)=\chi_C(h^2-\Delta).
\tag{11.1}
\]

Let `Z` be a physical state set with discriminant map `z -> Delta_z`, maximum fiber multiplicity

\[
\mu=\max_\Delta\#\{z:\Delta_z=\Delta\},
\]

and suppose `b_z` lies in a common `R`-dimensional subspace `V` with `||b_z||_2<=B`. Then

\[
|\langle b_z,v_{\Delta_z}\rangle|^2
\le B^2\|P_Vv_{\Delta_z}\|_2^2.
\]

Grouping by discriminant and summing an orthonormal basis of `V`,

\[
\boxed{
\sum_{z\in Z}|\langle b_z,v_{\Delta_z}\rangle|^2
\ll \mu C R P^{o(1)}B^2.}
\tag{11.2}
\]

The approximation error in (6.7) is harmless after choosing `A` larger than the fixed polynomial restoration budget.

At top `C=P^{2+o(1)}`, `H=P^{1+o(1)}`, `R<=P^epsilon`, comparison with pointwise Cauchy `|Z|HB^2` gives relative factor

\[
\frac{\mu C R}{|Z|H}P^{o(1)}.
\tag{11.3}
\]

Thus if

\[
\frac{|Z|}{\mu}\ge P^{1+2\delta+\eta}
\]

and `epsilon<eta`, then (11.3) is

\[
P^{-2\delta-(\eta-\epsilon)+o(1)},
\]

stronger than the residual `P^{-2delta}` target.

## 12. What remains open

G1013 finds no weight-coherence obstruction beyond the packet-level guardrail above. The remaining problem is unchanged:

1. prove sufficient effective distinctness/bounded fibers for the **actual** post-G837 repaired discriminant map using genuinely moving `d`/orbital data; `r,r'` cannot be counted because G886/G887 show they have already been consumed into scalar product-character coefficients and do not move `Delta` on a fixed cell;
2. handle pooling when the conductor `C` itself moves between cells;
3. preserve coherent cusp recombination and the common low-rank smooth class while doing so.

A sharp sufficient theorem remains

\[
\boxed{
|Z_C|/\mu_C\ge P^{1+2\delta+\eta}
}
\tag{12.1}
\]

on enough top conductor cells (or an equivalent joint moving-conductor Bessel theorem), with the G950/G1013 `P^epsilon` smooth-weight space retained and `epsilon<eta`.

## 13. Hostile verdict

- G950 convolution formula: **PASS / proved exact Fourier lemma**.
- fixed compact support and fixed-order derivative bounds: **PASS**.
- common `P^epsilon`-dimensional approximation: **PASS**, with explicit discrete `l2` factor `H_0^{1/2}` and choice (6.5).
- sparse-trim chronology: **PASS** for independently certified exceptional `k` slices; not a license to remove arbitrary masks.
- `r,r'` create moving smooth `h` weights: **NO**.
- `w_chi` inflates normalized material frequency / `h` scale: **NO**.
- individual cusp labels create no `h` dependence at all: **FALSE**; they create arithmetic restricted-root selectors.
- coherent cusp packet creates new arbitrary smooth `h` coding: **NO**; after recombination the arithmetic selector belongs to the discriminant kernel and the smooth profile remains low-complexity.
- literal `b_z` independent of discriminant/state: **NOT REQUIRED and generally not claimed**; common low-rank control is the valid statement.
- actual discriminant transversality: **OPEN**.
- moving-conductor pooling: **OPEN**.
- I30: **OPEN**.
- binary Goldbach: **OPEN**.

The correct promotion of G950 is therefore **HOSTILE PASS WITH A PACKET-LEVEL / NONCOMMUTATION GUARDRAIL**, not an unrestricted labelwise weight-independence theorem.
