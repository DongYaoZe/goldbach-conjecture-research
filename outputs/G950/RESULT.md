# G950 RESULT — actual repaired I30 h-weight is a coherent low-complexity convolution family

Date: 2026-09-01  
Durable child: `goldbach-g950-260901`  
Logical session: `s_8a31c5c9115a35054d0c1276`

## Verdict

\[
\boxed{\textbf{WEIGHT-ATTACHMENT PASS: the physical repaired }h\textbf{-vector is low-complexity; discriminant transversality remains open.}}
\]

G950 resolves the **coefficient-coherence** obstruction left open in G888 on the clean top `O x O` I30 sector.

The actual common-`k` weight is not an arbitrary vector indexed by the discriminant. It comes from the first physical Poisson transform. If `Phi_z` denotes the compactly supported smooth Archimedean profile in one physical cell `z`, then frozen G582 gives, after absorbing the smooth reciprocity phase into `Phi_z`,

\[
W_z(k)=\widehat\Phi_z(k/K_z),
\qquad K_z\asymp P,
\tag{0.1}
\]

up to a harmless Fourier sign convention and fixed dyadic rescaling.

After the inherited positive energy is opened, the common material frequency is diagonal and the physical weight is a product

\[
\Omega_z(k)
= W_{1,z}(k)\overline{W_{2,z}(k)}
\tag{0.2}
\]

with all balanced arithmetic coefficients, local gcd masks and repaired character/cusp coefficients retained outside this Archimedean `k` profile. On a common dyadic scale `K_0~P`, write

\[
W_{i,z}(K_0 t)=\widehat\Phi_{i,z}(\lambda_{i,z}t),
\qquad \lambda_{i,z}\asymp1.
\tag{0.3}
\]

Then ordinary Fourier calculus gives the **literal second-Poisson profile**

\[
\boxed{
B_z(x)
=
\widehat{\Omega_z(K_0\,\cdot)}(x)
=
\left(\lambda_{1,z}^{-1}\Phi_{1,z}(\cdot/\lambda_{1,z})\right)
*
\left(\lambda_{2,z}^{-1}\widetilde\Phi_{2,z}(\cdot/\lambda_{2,z})\right)(x),
}
\tag{0.4}
\]

where `\widetilde\Phi(t)=\overline{\Phi(-t)}`; only an overall sign in `x` depends on Fourier convention.

Thus on the clean odd-squarefree orbital conductor `C_z`, G838's full-conductor term has the actual form

\[
\boxed{
T_z^{\rm full}
=K_0\sum_h b_z(h)
\chi_{C_z}(h^2-\Delta_z),
\qquad
b_z(h)=B_z(h/H_z),
\qquad H_z=C_z/K_0\asymp P.
}
\tag{0.5}
\]

The crucial point is that `B_z` is a convolution of two compactly supported smooth physical profiles. Therefore, uniformly on every fixed dyadic/valuation/orbital cell,

\[
\boxed{
\operatorname{supp}B_z\subset I_*,
\qquad
\|B_z^{(j)}\|_\infty\le P^{o(1)}
\quad\text{for every fixed }j,
}
\tag{0.6}
\]

for one fixed compact interval `I_*` after harmless bounded rescaling. Hence the actual `h` support has length `O(H_z)=O(P)`, exactly the length accepted by G888; no uncontrolled long Fourier tail is created.

The repaired character/cusp geometry does **not** destroy (0.4)--(0.6):

- G684's exact dilation `k -> w_chi k` is accompanied by the matched generalized modulus dilation, leaving the Bessel argument unchanged;
- G886/G887 prove that the material Fourier denominator is not inflated by `w_chi`;
- `r,r'` occur only in the scalar Gauss/product-character coefficient once the repaired label is fixed;
- a fixed cusp numerator gives a restricted arithmetic root selector, but coherent summation of the complete cusp packet restores the full quadratic-discriminant kernel. Therefore that cusp arithmetic belongs to `chi_C(h^2-Delta)`, not to the smooth vector `b_z`.

So the correct chronology is:

\[
\boxed{
\text{coherently recombine the repaired cusp packet first, then apply discriminant Bessel to the smooth }h\text{-profile.}
}
\tag{0.7}
\]

Premature positive separation of individual cusp numerators would replace the full discriminant kernel by affine restricted-root selectors and is **not** covered by the present attachment theorem.

G950 also removes a second possible source of fake roughness. Frozen G616/G624 delete the small-`k` and large-`(A,k)` exceptional sets by independent sparse-set estimates. Those deletions must remain separate errors. One must **not** insert their sharp indicators into `W_z(k)` before (0.4), since that would artificially destroy the physical smooth profile.

The remaining moving family is low-dimensional at every fixed power precision. For every fixed `epsilon>0` and `A>0`, after one fixed dyadic `H_z~H_0` partition there exists a common subspace

\[
V_{\epsilon,A}\subset \ell^2(\{h:|h|\ll H_0\})
\]

with

\[
\boxed{\dim V_{\epsilon,A}\ll P^\epsilon}
\tag{0.8}
\]

such that every physical repaired vector satisfies

\[
\boxed{
b_z=b_z^{\parallel}+b_z^{\perp},
\qquad b_z^{\parallel}\in V_{\epsilon,A},
\qquad \|b_z^{\perp}\|_2\ll P^{-A}.}
\tag{0.9}
\]

This is elementary: on the fixed normalized `x=h/H_0` interval, the functions `B_z(theta_z x)`, `theta_z~1`, have uniform fixed-order derivative bounds (0.6). Partition the interval into `P^{epsilon/2}` fixed subintervals and use fixed-degree Taylor polynomials. Taking the degree large enough in terms of `(A,epsilon)` makes the uniform error power-small. The resulting piecewise-polynomial basis is common to every `q,d,xi` and every coherent repaired orbital label in the cell.

This low-complexity statement is exactly enough to extend G888 from one common `h`-vector to the actual moving physical family.

Let

\[
v_\Delta(h)=\chi_C(h^2-\Delta)
\]

on an `h` interval of length `H\ll P(log P)^B`. G888 proves the operator inequality

\[
\frac1C\sum_{\Delta\bmod C}
|\langle b,v_\Delta\rangle|^2
\ll P^{o(1)}\|b\|_2^2.
\tag{0.10}
\]

Let `Z` be a physical state family at one fixed conductor `C`, with discriminant map `z -> Delta_z`, maximum fiber multiplicity

\[
\mu=\max_\Delta\#\{z:\Delta_z=\Delta\},
\tag{0.11}
\]

and suppose the norm-dyadic block satisfies `\|b_z\|_2\le B`. If all `b_z` lie in a common `R`-dimensional subspace `V`, then

\[
\boxed{
\sum_{z\in Z}
|\langle b_z,v_{\Delta_z}\rangle|^2
\ll
\mu C R P^{o(1)}B^2.
}
\tag{0.12}
\]

Indeed, with `P_V` the orthogonal projection,

\[
|\langle b_z,v_{\Delta_z}\rangle|^2
\le B^2\|P_Vv_{\Delta_z}\|^2,
\]

so after grouping by `Delta`, summing a basis of `V`, and using (0.10), one gets (0.12). The power-small errors from (0.9) are absorbed by choosing `A` larger than the fixed polynomial restoration budget.

Compared with pointwise Cauchy, whose energy scale on the same norm block is

\[
|Z|HB^2,
\]

the moving-weight discriminant Bessel gain is therefore

\[
\boxed{
\frac{\mu C R}{|Z|H}P^{o(1)}.
}
\tag{0.13}
\]

At the hostile top scale

\[
C=P^{2+o(1)},\qquad H=P^{1+o(1)},
\]

and with `R<=P^epsilon`, a sufficient distinctness condition for the required residual `P^{-2delta}` is

\[
\boxed{
\frac{|Z|}{\mu}
\ge P^{1+2\delta+\eta}
\quad\text{for some fixed }\eta>0,
}
\tag{0.14}
\]

because one may choose `epsilon<eta`, yielding

\[
\frac{\mu C R}{|Z|H}
\le P^{-2\delta-(\eta-\epsilon)+o(1)}.
\tag{0.15}
\]

Thus G950 proves that **the actual moving physical `h`-weights cost only an arbitrarily small fixed power, and therefore do not consume the G888 transverse power margin.** A fully transverse family with `|Z|/mu~C~P^2` would still give

\[
P^{-1+\epsilon+o(1)},
\]

far stronger than `P^{-2delta}` for every maintained `delta<1/4`.

However, G950 does **not** prove (0.14) for the actual repaired discriminant map. This distinction is now especially important because frozen G886/G887 corrected G888's earlier schematic picture: the repaired discriminant is independent of `r,r'` on a fixed orbital cell. Those DFI residues therefore may not be counted as discriminant entropy after the G837/G887 product-character transform has consumed them. The state set in (0.14) must consist of the **genuinely remaining** moving `d`/orbital/conductor data.

Accordingly:

\[
\boxed{
\begin{array}{l}
\text{actual repaired }h\text{-weight formula: PASS},\\
\text{cusp/width coherence: PASS},\\
\text{arbitrary moving }h\text{-vector obstruction: REMOVED},\\
\text{common }P^\epsilon\text{-rank approximation with power-small error: PASS},\\
\text{G888 moving-vector Bessel extension: PASS},\\
\text{weight-side loss small enough for }P^{-2\delta}: PASS,\\
\text{actual discriminant bounded-fiber/transversality theorem: OPEN},\\
\text{moving-conductor pooling across different }C: OPEN,\\
\text{I30: OPEN},\\
\text{Goldbach: OPEN}.
\end{array}}
\tag{0.16}
\]

The sharp successor is therefore no longer a weight-coherence theorem. It is a genuine discriminant/conductor transversality theorem for the post-G837 state family, with the physical `h` vectors kept in the G950 low-complexity class.

---

## 1. Dependency chronology

The target is one fixed adversarial sufficiently large even `N`. No averaging over Goldbach targets is introduced.

G950 used only frozen/hash-valid project inputs positively. At the dependency gate G949 had no returned output directory and was not used.

The I30 packet is already downstream of its inherited positive second moment. G950 never reuses a physical Mobius, `kappa`, root-number or other sign erased before this stage.

---

## 2. Literal first-Poisson origin of the material k-profile

Frozen G582 derives, with `L=ab`,

\[
e_C(A\bar n_1)\overline{e_C(A\bar n_2)}
=
 e\left(\frac{A(b-a)}{CL}\right)
 e_L(A(a-b)\bar C).
\tag{2.1}
\]

The first factor has inherited `P^{o(1)}` smooth variation. Fold it into the physical compact dyadic modulus profile and call the result `Phi_z(C/P)`. Then Poisson on residue classes modulo `L` is exactly

\[
\sum_{(C,L)=1}\Phi_z(C/P)e_L(B\bar C)
=
\frac PL\sum_k
\widehat\Phi_z(kP/L)S(B,k;L).
\tag{2.2}
\]

Therefore, with

\[
K_z=L/P\asymp P,
\]

the physical material coefficient is precisely (0.1).

Frozen G649 subsequently performs the coefficient-preserving DFI separation in the balanced factors. Its auxiliary Fourier/Mellin parameter `xi` is an exact representation coordinate, not a new physical copy of the material sequence. G950 deliberately does **not** apply discriminant Bessel separately to arbitrary `xi` pieces. Instead the `xi` representation is recombined linearly back to the literal physical `W_{a,b}(k)` before the second common-`k` transform. The explicitly charged transform norm remains part of the outer scalar bookkeeping. This order makes (0.4) a statement about the actual physical weight rather than an unproved regularity assertion for every artificial separated coordinate.

---

## 3. Why the second transform is a compact convolution, not an arbitrary vector

The energy is diagonal in the same material `k`. Consequently two physical first-Poisson profiles occur as

\[
\widehat\Phi_1(k/K_1)
\overline{\widehat\Phi_2(k/K_2)}.
\tag{3.1}
\]

Choose one dyadic `K_0~K_i` and set `lambda_i=K_0/K_i`. Formula (0.4) follows from the elementary Fourier identities

\[
\widehat{f g}=\widehat f*\widehat g,
\qquad
\mathcal F\{\widehat\Phi(\lambda\cdot)\}(x)
=\lambda^{-1}\Phi(-x/\lambda)
\]

for positive `lambda`, up to the global Fourier sign convention.

Because the original physical profiles have fixed compact dyadic support, their rescaled convolution has fixed compact support. Smoothness and fixed-order seminorms are preserved under bounded rescaling and convolution. This proves (0.6).

This argument also explains the self-duality observation already recorded in G616: completing/Poissoning the material `k` essentially returns to the original physical Archimedean profile. The G838 `h`-weight is therefore highly structured for a reason already present in the exact physical Poisson chronology.

---

## 4. Repaired q, d and cusp-label dependence

At one DFI/valuation cell frozen G684 writes

\[
v=q/(q,sc),\quad c=h_0c_0,\quad S=sh_0,
\quad g_\chi=(S,d_\chi),\quad w_\chi=d_\chi/g_\chi,
\tag{4.1}
\]

and replaces one ordinary Kloosterman block by the coherent packet

\[
A_v(\chi;\eta r)\sqrt{w_\chi}
\sum_{u\bmod g_\chi}^{*}
\frac{S^{(Sd_\chi,\chi^*)}_{\infty,u/S}
(m,w_\chi k;S\sqrt{w_\chi}c_0)}
{S\sqrt{w_\chi}c_0}
\Phi\left(\frac{4\pi\sqrt{m w_\chi k}}
{S\sqrt{w_\chi}c_0}\right).
\tag{4.2}
\]

The Bessel argument in (4.2) is exactly the unrepaired one. Thus `w_chi` changes source indexing and scalar normalization but does not create a new normalized material-frequency scale.

Frozen G886/G887 sharpen this further:

1. `r` is present only in the Gauss/product-character scalar;
2. on a fixed repaired orbital cell the clean discriminant is `Delta=4AB`, independent of `r,r'`;
3. the material Fourier denominator is the ordinary `M=sc`, not `Mw_chi` or `M sqrt(w_chi)`;
4. one fixed cusp numerator is a restricted affine-root selector, while the coherent full cusp packet restores the unrestricted quadratic-discriminant transform.

Therefore:

- `r,r'` do not move the `h`-profile;
- `q` indexes the DFI/arithmetic decomposition but does not create a new physical `k` oscillation; after exact `xi` recombination, `d` and the original orbital variables may move the compact smooth profiles and bounded dyadic rescalings, but only inside the uniform class (0.6);
- `chi,d_chi,w_chi` contribute scalar/source data and bounded rescalings, not arbitrary `h` coding;
- the cusp numerator `u` must be recombined before G888, after which its arithmetic effect belongs in the discriminant kernel.

This is the exact repaired dependence requested by G950.

---

## 5. Sparse physical trims must not be turned into rough h-weights

Frozen G616/G624 prove that arbitrary `k`-sets of cardinality at most `P^{3/4-eta}` are already subcritical, and in particular delete the small-`|k|` sector and the large-`(A,k)` exceptional frequencies.

A tempting but wrong implementation would multiply the surviving smooth `W_z(k)` by hard indicators such as

\[
1_{|k|>P^{3/4-\eta}},
\qquad
1_{(A,k)<P^{1/4+\eta}}.
\]

That would manufacture discontinuities and spoil (0.4).

The source-legal chronology is instead:

1. estimate/delete those sparse exceptional sets using G616/G624;
2. keep the **full smooth physical Poisson profile** on the residual theorem-facing common-`k` trace;
3. apply the G838/G888 transform to that smooth profile.

This preserves both the exact one-count and the physical smooth weight.

---

## 6. Common-subspace theorem

Fix one top conductor `C` and one dyadic `H_z~H_0`. Define

\[
\theta_z=H_0/H_z\asymp1,
\qquad
F_z(x)=B_z(\theta_zx).
\tag{6.1}
\]

By (0.6), all `F_z` are supported in one fixed compact interval and for every fixed `J`

\[
\|F_z^{(J)}\|_\infty\le P^{o(1)}.
\tag{6.2}
\]

Fix `epsilon,A>0`. Partition the common interval into

\[
M=\lceil P^{\epsilon/2}\rceil
\]

subintervals. On each use the Taylor polynomial of degree `J-1`. The remainder is

\[
\ll P^{o(1)}M^{-J}.
\]

Choose fixed `J=J(A,epsilon)` so large that, after the `O(P)` discrete `h` points are counted, the `l2` error is `O(P^{-A})`. The piecewise monomials form a common space of dimension

\[
JM\ll P^\epsilon.
\]

This proves (0.8)--(0.9). No smoothness in the **state variable** `z` is assumed: the profiles may move adversarially with `q,d` inside the uniform physical smooth class. What is forbidden is only unit-scale arbitrary coding in `h`, which the exact Poisson chronology does not generate.

---

## 7. Moving-vector form of G888

For fixed `C`, let `I_h` be the physical `h` interval and define the vector

\[
v_\Delta=(\chi_C(h^2-\Delta))_{h\in I_h}.
\]

G888 says that the positive Gram operator

\[
G_C:=\frac1C\sum_{\Delta\bmod C}v_\Delta v_\Delta^*
\]

has

\[
\|G_C\|\ll P^{o(1)}.
\tag{7.1}
\]

If `V` has dimension `R`, then

\[
\sum_\Delta\|P_Vv_\Delta\|^2
= C\,\operatorname{tr}(P_VG_C)
\le C R\|G_C\|
\ll C R P^{o(1)}.
\tag{7.2}
\]

For each discriminant at most `mu` physical states occur. If `b_z in V`, `||b_z||<=B`, then

\[
\sum_z|\langle b_z,v_{\Delta_z}\rangle|^2
\le
\mu B^2\sum_\Delta\|P_Vv_\Delta\|^2,
\]

which proves (0.12).

Thus arbitrary state-dependent vectors remain a no-go, but a `P^epsilon`-dimensional physical family costs only `P^epsilon`. This is precisely the robustness missing from G888's original same-vector formulation.

---

## 8. Exponent ledger and remaining theorem

On the top balanced cell

\[
C=P^{2+o(1)},\qquad H=P^{1+o(1)}.
\]

Let

\[
D_{\rm eff}:=|Z|/\mu.
\]

The relative energy factor from (0.13) is

\[
\frac{CR}{D_{\rm eff}H}P^{o(1)}.
\]

If

\[
D_{\rm eff}=P^{1+2\delta+\eta+o(1)},
\qquad R=P^{\epsilon+o(1)},
\]

then

\[
\frac{CR}{D_{\rm eff}H}
=P^{-2\delta-(\eta-\epsilon)+o(1)}.
\tag{8.1}
\]

Take `epsilon<eta`. The moving physical weights therefore leave the required `P^{-2delta}` intact.

What is not proved is that the actual post-G837 repaired state family has this `D_eff`. In particular, G886/G887 show that `r,r'` cannot be counted toward it. A successor must prove transversality of the genuine `d`/orbital/conductor discriminant map and handle the fact that the conductor `C` itself moves between cells.

---

## 9. Diagnostics

`outputs/G950/CHECKER.py` checks only finite algebra/ledger statements:

- discrete double-Fourier transform of `DFT(phi) * conjugate(DFT(psi))` equals the corresponding cyclic correlation of `phi,psi`;
- G888's prime discriminant correlation identity in several primes;
- the top exponent identity showing `R=P^epsilon` is harmless whenever the effective-distinctness margin `eta` satisfies `epsilon<eta`.

Representative output:

```text
double-Fourier/correlation max error < 2e-14
prime correlation p=5,7,11 maxerr=0
relative exponent examples beat -2delta
G950 diagnostics PASS
```

These are diagnostics only. Sections 2--8 are the proofs.

---

## 10. Provenance

Frozen/hash-valid project inputs used positively:

```text
4ffc021ef9e3dc7ee88a426ffa07aa1e1febad1a0859afaae03d494e6e9620b7  outputs/G582/RESULT.md
ce2e96c314aeb988fa6e7c3e33dd68741bff8b1bf165fa6bfc8940db3714f78a  outputs/G616/RESULT.md
a59965281746b5a68728cf99ae2b7fb56403fea673ad270b859aa93d76fe0569  outputs/G624/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
350ee22211aebc0590471b10d0017291595dc75cb6720d8b7c1a17a94066401a  outputs/G888/RESULT.md
```

G950 invokes **no new external theorem positively**. The generalized-cusp/Kuznetsov primary-source audit is inherited through frozen G684/G886/G887; the new G950 statements are Fourier algebra, smooth approximation and finite-dimensional Hilbert-space consequences of frozen G888.

At the G950 dependency gate and again during completion, `outputs/G949` was absent and was not used.

No Lean/lake. No push. No target averaging.

---

## Classification table

| Claim | G950 status |
|---|---|
| first physical `k` weight is Fourier transform of compact smooth Archimedean profile | **frozen G582 + exact rewrite** |
| physical energy common-`k` weight is product of two such Fourier profiles | **inherited exact energy chronology** |
| literal post-`k`-Poisson `h` profile is their rescaled convolution | **PROVED exact Fourier lemma** |
| repaired width inflates the `h` frequency scale | **NO** |
| `r,r'` move the `h` profile after character repair | **NO** |
| fixed cusp numerator may be treated as an independent smooth h weight | **NO** |
| coherent cusp packet restores discriminant kernel before h-Bessel | **YES / frozen G886 + exact chronology** |
| hostile sparse `k` trims should be inserted as sharp masks into `W` | **NO; keep as separate G616/G624 errors** |
| physical `h` profiles have fixed support and uniform fixed-order seminorms | **PROVED from convolution formula + frozen smoothness** |
| common `P^epsilon`-dimensional approximation with power-small error | **NEW PROVED LEMMA** |
| G888 Bessel extends to an `R`-dimensional moving-vector family with factor `R` | **NEW PROVED LEMMA** |
| `R=P^epsilon` preserves any fixed transversality margin | **YES / exact exponent ledger** |
| actual post-G837 discriminant effective distinctness `P^(1+2delta+)` | **OPEN** |
| moving conductor `C` transversality/pooling | **OPEN** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The coefficient-coherence obstruction in G888 is not physical on the repaired clean top I30 packet.

The material `k` vector was born as a Fourier transform in the first physical Poisson step. After the positive energy pairs two such vectors, the later common-`k` Fourier transform simply produces a compact convolution of the original smooth Archimedean profiles. The Route344 cusp repair changes character coefficients, levels, widths and arithmetic root selectors, but—when the cusp packet is kept coherent—it does not turn this smooth profile into an arbitrary discriminant-dependent vector.

Consequently the exact repaired `h`-vectors lie, to arbitrary power accuracy, in a common `P^epsilon`-dimensional space for every fixed `epsilon>0`. G888's complete-discriminant Bessel lemma therefore survives the actual moving weights at only a `P^epsilon` cost. Any genuine effective-discriminant distinctness margin larger than `P^(1+2delta)` can absorb that cost and still deliver the required residual `P^-2delta`.

The bottleneck has moved cleanly: **prove the actual post-G837 discriminant/conductor family is sufficiently transverse.** The `h`-weight itself is no longer the obstruction.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
