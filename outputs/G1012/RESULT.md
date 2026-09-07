# G1012 RESULT — exact cross-conductor I30 relative trace, product-modulus discriminant Bessel theorem, and the moving-level obstruction

Date: 2026-09-01  
Task: `G1012 - I30 cross-conductor relative-trace theorem`  
Durable logical session: `s_d502b3c54b79d77622468dec`

## Verdict

\[
\boxed{
\textbf{STRUCTURAL PASS / QUANTITATIVE OPEN: a genuine pre-positive cross-}C_1,C_2\textbf{ relative trace is constructed exactly,}
\\
\textbf{and a product-modulus complete-discriminant Bessel theorem is proved without any common integer discriminant assumption;}\\
\textbf{however the theorem is dimensionally critical at }L=C_1C_2\asymp P^4,\ H\asymp P=L^{1/4},
\\
\textbf{so it does not supply the missing fixed power on the actual repaired packet.}
}
\]

G1012 obtains two exact positive results and one sharp obstruction.

1. On every clean repaired top I30 block covered by frozen G887/G950, the moving conductor, cellwise discriminant, exact common-DFI product-character coefficient, and common physical `h` variable can be kept in **one synthesis operator before the final positive norm**. Expanding that one norm produces a genuine cross-conductor Gram kernel
   \[
   \mathcal K(z_1,z_2)
   =\sum_h b_{z_1}(h)\overline{b_{z_2}(h)}
   \chi_{C_{z_1}}(h^2-\Delta_{z_1})
   \chi_{C_{z_2}}(h^2-\Delta_{z_2}),
   \tag{0.1}
   \]
   with the exact q-output scalar still attached. No separate positive norm in `C`, `q`, or the two spectra is introduced before (0.1).
2. If `(C_1,C_2)=1`, no common integer discriminant is needed. The ordered residue pair `(Delta_1 mod C_1, Delta_2 mod C_2)` has a canonical CRT class `Delta_tilde mod L`, `L=C_1C_2`, and exactly
   \[
   \boxed{
   \chi_{C_1}(h^2-\Delta_1)\chi_{C_2}(h^2-\Delta_2)
   =\chi_L(h^2-\widetilde\Delta).
   }
   \tag{0.2}
   \]
   Thus the coprime cross-conductor Gram is one quadratic-discriminant trace at the product modulus `L`; equality of arbitrary integer lifts across cells is neither assumed nor needed.
3. For every odd squarefree `L`, G1012 proves the complete product-modulus Bessel estimate
   \[
   \boxed{
   \frac1L\sum_{\Delta\bmod L}
   \left|\sum_{h\in I}c_h\chi_L(h^2-\Delta)\right|^2
   \ll L^{o(1)}\sum_{h\in I}|c_h|^2,
   }
   \tag{0.3}
   \]
   uniformly for intervals `I` of length `H<=L`; on the top four-prime clean model the implicit loss is actually absolute at the power scale. This extends the G888 balanced-semiprime complete-discriminant mechanism from one conductor `C~P^2` to the cross-product modulus `L~P^4`.

The obstruction is the normalization of (0.3). If one freezes a product modulus `L` and then uses complete-discriminant Bessel as a positive fallback, the critical effective pair-discriminant support is

\[
\boxed{
\frac LH=P^{3+o(1)}.
}
\tag{0.4}
\]

A fixed power `P^{-rho}` from that mechanism requires effective support at least

\[
\boxed{
D_{\rm pair,eff}(L)\ge P^{3+\rho+o(1)}.
}
\tag{0.5}
\]

and a residual `P^{-2\delta}` would require `P^{3+2\delta+o(1)}` up to the arbitrarily small G950 rank cost.

The known physical labels do not provide this support at fixed `L`.

- In the exact G837/G949 chronology `d` is a **common physical coordinate** outside the coherent q-sum; it must not be duplicated merely because one has opened a Gram. Hence the literal d-entropy is only `P^{1+o(1)}`.
- Even under the deliberately over-generous relaxation in which one grants two independent copies `d_1,d_2`, their joint cardinality is only `P^{2+o(1)}`, still a full `P` below the critical `P^3` threshold before any requested fixed saving.
- On the clean coprime balanced-semiprime sector, `L` has four distinct prime factors and the number of ordered decompositions `L=C_1C_2` with each `C_i` a two-prime factor is at most
  \[
  \binom42=6.
  \tag{0.6}
  \]
  More generally a fixed squarefree `L` has at most `tau(L)=P^{o(1)}` relevant conductor factorizations in the bounded-factor-count top corridor. Thus **moving conductors do not become a polynomial transverse family after `L` is frozen**.

Therefore the complete-Delta theorem (0.3), although genuine and common-integer-discriminant free, is not the missing I30 theorem. It proves that a strategy which first constructs the cross kernel, then freezes `L`, and only then seeks complete-discriminant orthogonality has moved the critical dimension from `C/H~P` to `L/H~P^3` and has made the dimensional problem worse.

The only way for moving conductors themselves to help is to exploit variation of `L` **before any positive separation by product modulus**. That is exactly the new theorem class not supplied by G888/G951/G952 or by G1012:

\[
\boxed{
\textbf{a weighted moving-}(L,\widetilde\Delta)\textbf{ two-spectrum relative-trace / large-sieve theorem at }H=L^{1/4},
}
\tag{0.7}
\]

with the actual G950 low-complexity pair weights and the exact post-DFI coefficients retained.

There is a second independent wall which G1012 does not erase. Frozen G949 quantitatively repairs G887: G837 removes a blind `Q`-Cauchy tax relative to its diagonal q-Hilbert mass, but it does **not** prove an absolute physical `Q^{-1}` saving from the hostile `P^6` baseline. G1012 therefore never writes `Q^{-1}` as already earned. The exact q-output scalar is carried inside the cross-conductor trace, and any final endpoint still needs either

\[
M\mathcal D_Q\ll Q^{-1+o(1)}P^6
\tag{0.8}
\]

plus a transverse theorem relative to that same diagonal mass, or one direct physical estimate that simultaneously performs the q calibration and cross-conductor cancellation.

Accordingly:

\[
\boxed{
\begin{array}{l}
\text{genuine nonseparable cross-}C_1,C_2\text{ trace before final positivity: PASS},\\
\text{common integer discriminant across cells required: NO},\\
\text{coprime CRT reduction to }L=C_1C_2: \text{EXACT},\\
\text{G950 low-complexity h-coherence survives cross pairing: PASS},\\
\text{complete-discriminant Bessel at arbitrary odd squarefree }L: \text{NEW PROVED LEMMA},\\
\text{fixed-}L\text{ critical support }L/H=P^3\text{ at the top: EXACT},\\
\text{known d/conductor labels meet that threshold: NO},\\
\text{moving-}L\text{ relative-trace fixed power: OPEN},\\
\text{absolute physical }Q^{-1}\text{ calibration from }P^6: \text{OPEN},\\
\text{I30: OPEN},\\
\text{binary Goldbach: OPEN}.
\end{array}
}
\tag{0.9}
\]

---

## 1. Fixed target, one-count, and chronology

Throughout, `N` is one fixed adversarial sufficiently large even Goldbach target. No averaging over `N` is introduced.

The I30 object is already downstream of the inherited physical positive second moment. G1012 does not reopen a Möbius, `kappa`, root number, orientation sign, or any other sign erased there.

The only still-live DFI oscillation used in the theorem-facing clean block is the exact product-character residue coefficient certified structurally by G837/G887/G949. The legal chronology is:

1. keep the common physical `q,r,d,k` data and both repaired spectral/cusp packets coherent;
2. recombine the complete repaired cusp packet before advertising the unrestricted quadratic-discriminant character;
3. perform the exact common-`r` product-character transform
   \[
   R_q(d;\psi)
   =\frac1q\sum_{r\bmod q}^{*}\overline\psi(r)e_q(-rd);
   \tag{1.1}
   \]
4. retain `R_q(d;psi)` as part of the scalar state coefficient while the full moving `C,Delta,h` row is still intact;
5. sum all moving conductor/orbital states inside one synthesis amplitude;
6. take the final positive `h` norm only after that coherent sum;
7. never use the DFI residue phase again, and never count the formal cardinality of `r,r'` as discriminant entropy after the G886/G887 repair.

This is stricter than the old Route414 bookkeeping because G949 has superseded the claim that step 3 already earns a physical `Q^{-1}` from `P^6`.

---

## 2. Frozen project inputs and the quantitative repair

G1012 used the following returned hash-stable project results positively:

```text
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
350ee22211aebc0590471b10d0017291595dc75cb6720d8b7c1a17a94066401a  outputs/G888/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305  outputs/G950/RESULT.md
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
d6f2e8e389c44fce7c34c8ecefe12257b873ad09a920b16510b710493d65d7f5  outputs/G952/RESULT.md
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
1f8448c4e9c4adf87ed4bc3c3ea5621b8366a003ab848023097b33432fd48640  synthesis/PARENT_ROUTE_423_I30_wave36_quantitative_repair.md
63c06e6a5718c11852a1aed2e3cc7d362a3eb57728e51e1205f3bf034984bcce  synthesis/PARENT_ROUTE_425_wave36_maintained_frontier.md
```

The binding quantitative statement is Route423/G949, not the older G887 exponent prose.

G837 proves a Hilbert-valued no-blind-Cauchy theorem for the exact q-product-character transform. G949 proves that this means

\[
\mathcal E_Q\ll P^{o(1)}M\mathcal D_Q
\tag{2.1}
\]

relative to the q-diagonal Hilbert mass `M D_Q`, not

\[
\mathcal E_Q\ll Q^{-1}P^6
\tag{2.2}
\]

without the additional physical calibration (0.8). A principal one-q channel can saturate (2.1) up to constants. G1012 therefore treats every q coefficient as part of the cross-level state coefficient and gives it **zero unearned physical exponent credit**.

G950 is the other decisive repair: the actual physical `h` vector is a compact smooth convolution family and, for every fixed `epsilon,A>0`, admits a common `P^epsilon`-dimensional approximation with power-small error. Consequently arbitrary moving-vector saturation is no longer the binding obstruction for the actual clean packet.

---

## 3. The exact pre-positive cross-conductor synthesis operator

Fix one clean top dyadic/valuation block and one physical nonzero `d`. Let `z` denote the remaining repaired state labels after coherent cusp recombination. The label includes its moving conductor `C_z`, cellwise discriminant

\[
\Delta_z\equiv4A_zB_z\pmod{C_z},
\tag{3.1}
\]

its repaired spectral/orbital labels, and its exact q/product-character scalar data.

On the full-conductor constituent, frozen G887/G950 give a theorem-facing row of the form

\[
F_z(h)=b_z(h)\chi_{C_z}(h^2-\Delta_z),
\qquad |h|\ll H_z,\quad H_z\asymp P,
\tag{3.2}
\]

where `b_z` belongs to the G950 smooth low-complexity family.

Absorb every scalar coefficient except the `h` row into `a_z`; in particular `a_z` contains the exact `R_{q_z}(d;psi_z)` factor rather than a nominal `Q^{-1/2}` replacement.

Define the coherent synthesis operator at that fixed physical `d` by

\[
\boxed{
(\mathcal T_d a)(h)
:=\sum_{z\in\mathcal Z_d}a_z b_z(h)\chi_{C_z}(h^2-\Delta_z).
}
\tag{3.3}
\]

The genuine cross-conductor relative-trace energy is

\[
\boxed{
\mathcal E_{\rm X}
:=\sum_d\|\mathcal T_d a\|_{\ell^2(h)}^2.
}
\tag{3.4}
\]

No conductor-wise norm appears inside (3.3). The moving `C_z`, moving `Delta_z`, both repaired spectra hidden in `z`, and the common physical `h` are all combined before the norm in (3.4).

Expanding only the **one final norm** gives

\[
\mathcal E_{\rm X}
=\sum_d\sum_{z_1,z_2\in\mathcal Z_d}
 a_{z_1}\overline{a_{z_2}}\,
 \mathcal K_d(z_1,z_2),
\tag{3.5}
\]

with

\[
\boxed{
\mathcal K_d(z_1,z_2)
=\sum_h c_{z_1,z_2}(h)
\chi_{C_1}(h^2-\Delta_1)
\chi_{C_2}(h^2-\Delta_2),
}
\tag{3.6}
\]

where

\[
c_{z_1,z_2}(h):=b_{z_1}(h)\overline{b_{z_2}(h)}.
\tag{3.7}
\]

Equation (3.6) is the requested **genuine cross-`C_1,C_2` nonseparable relative trace**.

**Classification:** exact theorem-facing construction from frozen G887/G950 plus one Hilbert-space expansion.

### One-count guardrail

The outer coordinate in (3.4) is the same physical `d` for both sides after the final norm is opened. It is not source-legal to turn (3.5) into two independent physical variables `d_1,d_2` merely to create transverse cardinality. This matters quantitatively in Section 8.

---

## 4. Coprime conductors: CRT removes the common-integer-discriminant requirement

Assume now that `C_1,C_2` are odd, squarefree, and coprime. Let

\[
L=C_1C_2.
\tag{4.1}
\]

There is a unique class `Delta_tilde mod L` satisfying

\[
\widetilde\Delta\equiv\Delta_1\pmod{C_1},
\qquad
\widetilde\Delta\equiv\Delta_2\pmod{C_2}.
\tag{4.2}
\]

This is a canonical invariant of the **ordered residue pair**. It does not require choosing compatible integer representatives for `Delta_1` and `Delta_2`.

Since the Jacobi character factors over coprime moduli,

\[
\begin{aligned}
\chi_L(h^2-\widetilde\Delta)
&=\chi_{C_1}(h^2-\widetilde\Delta)
  \chi_{C_2}(h^2-\widetilde\Delta)\\
&=\chi_{C_1}(h^2-\Delta_1)
  \chi_{C_2}(h^2-\Delta_2).
\end{aligned}
\tag{4.3}
\]

Hence

\[
\boxed{
\mathcal K_d(z_1,z_2)
=\sum_h c_{z_1,z_2}(h)\chi_L(h^2-\widetilde\Delta).
}
\tag{4.4}
\]

At the hostile top scale

\[
C_1,C_2=P^{2+o(1)},
\qquad
L=P^{4+o(1)},
\qquad
H=P^{1+o(1)}=L^{1/4+o(1)}.
\tag{4.5}
\]

Thus G951's quarter-conductor geometry is not an artifact of separately positive conductor norms. It is already present in the exact Gram kernel of the fully nonseparable operator (3.3).

**Classification:** exact CRT algebra; independently finite-checked in `CHECKER.py`.

---

## 5. G950 coherence survives cross-conductor pairing

G950 proves that for every fixed `epsilon,A>0` the one-row physical weights have decompositions

\[
b_z=b_z^{\parallel}+b_z^{\perp},
\qquad
b_z^{\parallel}\in V,
\qquad
\dim V\le P^{\epsilon},
\qquad
\|b_z^{\perp}\|_2\ll P^{-A},
\tag{5.1}
\]

with uniform bounded/smooth physical profiles on the normalized `h` interval.

The cross weight is the pointwise product

\[
c_{z_1,z_2}=b_{z_1}\overline{b_{z_2}}.
\tag{5.2}
\]

Choose the one-row approximation with dimension at most `P^{epsilon/2}`. If `e_1,...,e_R` is a basis for its common space, the main pair product lies in

\[
W:=\operatorname{span}\{e_i\overline{e_j}:1\le i,j\le R\},
\tag{5.3}
\]

so

\[
\dim W\le R^2\le P^{\epsilon}.
\tag{5.4}
\]

The cross terms containing `b^perp` remain power-small in `l^2` because the physical main profiles have uniform `P^{o(1)}` sup norms, a consequence of the compact smooth G950 convolution formula. Increasing `A` absorbs every fixed restoration budget.

Therefore:

\[
\boxed{
\text{for every fixed }\epsilon>0,\text{ all physical cross weights }c_{z_1,z_2}
\text{ lie to power accuracy in one common }P^\epsilon\text{-dimensional space.}
}
\tag{5.5}
\]

This is important: the cross-conductor obstruction below is **not** caused by arbitrary `h` coding.

**Classification:** new proved corollary of frozen G950.

---

## 6. G1012-A — complete-discriminant Bessel theorem for arbitrary odd squarefree product modulus

Let `L` be any odd squarefree integer. Write

\[
\chi_L(n)=\prod_{p\mid L}\left(\frac np\right).
\tag{6.1}
\]

Let `I` be an interval of `H` integers, `H<=L`, and let `c_h` be arbitrary complex coefficients supported on `I`. Define

\[
S_c(\Delta)
:=\sum_{h\in I}c_h\chi_L(h^2-\Delta).
\tag{6.2}
\]

### Theorem G1012-A

\[
\boxed{
\frac1L\sum_{\Delta\bmod L}|S_c(\Delta)|^2
\le
\left(
3^{\omega(L)}\frac HL
+\prod_{p\mid L}\left(2+\frac1p\right)
\right)\|c\|_2^2.
}
\tag{6.3}
\]

In particular, if `omega(L)=P^{o(1)}` and `H<=L`,

\[
\boxed{
\frac1L\sum_{\Delta\bmod L}|S_c(\Delta)|^2
\ll P^{o(1)}\|c\|_2^2.
}
\tag{6.4}
\]

On the coprime balanced-semiprime cross sector, `omega(L)=4`, so the factor in (6.3) is absolute at the power scale.

### Proof

For an odd prime `p`, frozen G888 proves the exact local correlation

\[
\sum_{\Delta\bmod p}
\left(\frac{h_1^2-\Delta}{p}\right)
\left(\frac{h_2^2-\Delta}{p}\right)
=
\begin{cases}
p-1,&h_1^2\equiv h_2^2\pmod p,\\
-1,&h_1^2\not\equiv h_2^2\pmod p.
\end{cases}
\tag{6.5}
\]

Equivalently the local factor is

\[
p\,1_{h_1^2\equiv h_2^2\ (p)}-1.
\tag{6.6}
\]

CRT therefore gives the exact product kernel

\[
\begin{aligned}
K_L(h_1,h_2)
&:=\sum_{\Delta\bmod L}
\chi_L(h_1^2-\Delta)\chi_L(h_2^2-\Delta)\\
&=\prod_{p\mid L}
\left(p\,1_{h_1^2\equiv h_2^2\ (p)}-1\right)\\
&=\sum_{d\mid L}
(-1)^{\omega(L/d)}d\,
1_{h_1^2\equiv h_2^2\ (d)}.
\end{aligned}
\tag{6.7}
\]

For fixed `h_1` and squarefree `d`, the congruence

\[
h_2^2\equiv h_1^2\pmod d
\tag{6.8}
\]

has at most `2^{omega(d)}` residue classes modulo `d`: at each odd prime there are at most the two roots `h_2=+/-h_1`, and if `p|h_1` there is only one root. Hence in an interval of length `H`, the row degree of the relation (6.8) is at most

\[
2^{\omega(d)}\left(\frac Hd+1\right).
\tag{6.9}
\]

The relation matrix is symmetric, so Schur's test gives

\[
\left|
\sum_{h_1^2\equiv h_2^2\ (d)}
 c_{h_1}\overline{c_{h_2}}
\right|
\le
2^{\omega(d)}\left(\frac Hd+1\right)\|c\|_2^2.
\tag{6.10}
\]

Expanding the square of (6.2), inserting (6.7), and using (6.10),

\[
\begin{aligned}
\sum_{\Delta\bmod L}|S_c(\Delta)|^2
&\le
\sum_{d\mid L}d\,2^{\omega(d)}\left(\frac Hd+1\right)\|c\|_2^2\\
&=
\left(
H\sum_{d\mid L}2^{\omega(d)}
+\sum_{d\mid L}d2^{\omega(d)}
\right)\|c\|_2^2\\
&=
\left(
H3^{\omega(L)}
+\prod_{p\mid L}(1+2p)
\right)\|c\|_2^2.
\end{aligned}
\tag{6.11}
\]

Divide by `L` and note

\[
\frac1L\prod_{p\mid L}(1+2p)
=\prod_{p\mid L}\left(2+\frac1p\right).
\tag{6.12}
\]

This proves (6.3).

No coprimality condition `(Delta,L)=1` is needed: zeros of the quadratic character are already included in the exact correlation (6.5).

**Classification:** new `proved_lemma`; no external theorem used.

---

## 7. G1012-B — weighted sampled pair-discriminant theorem after freezing L

Theorem G1012-A gives a precise benchmark for any architecture that freezes the cross-product modulus before using positivity.

Fix one `L` and let `Pi_L` be a family of cross-pair states with CRT discriminants

\[
\widetilde\Delta_\pi\pmod L.
\]

Give each state a nonnegative weight `u_pi`. Put

\[
U_L:=\sum_{\pi\in\Pi_L}u_\pi,
\qquad
\Omega_L:=\max_{\delta\bmod L}
\sum_{\pi:\widetilde\Delta_\pi=\delta}u_\pi,
\qquad
D_{\rm pair,eff}(L):=\frac{U_L}{\Omega_L}.
\tag{7.1}
\]

Assume the physical pair weights lie in one common subspace `W_L` of dimension `R` and satisfy `||c_pi||_2<=B`. By Section 5 one may take

\[
R\le P^\epsilon
\tag{7.2}
\]

for every fixed `epsilon>0`, up to power-small errors.

Let

\[
v_\Delta=(\chi_L(h^2-\Delta))_{h\in I}.
\]

Theorem G1012-A says the positive Gram operator

\[
G_L:=\frac1L\sum_{\Delta\bmod L}v_\Delta v_\Delta^*
\]

has operator norm `L^{o(1)}` on the physical interval. Hence

\[
\sum_{\Delta\bmod L}\|P_{W_L}v_\Delta\|_2^2
\ll LRP^{o(1)}.
\tag{7.3}
\]

Grouping the physical pair states by `Delta_tilde` then gives

\[
\boxed{
\sum_{\pi\in\Pi_L}u_\pi
\left|\sum_h c_\pi(h)\chi_L(h^2-\widetilde\Delta_\pi)\right|^2
\ll
\Omega_L L R P^{o(1)}B^2.
}
\tag{7.4}
\]

Pointwise Cauchy instead gives

\[
\le H U_L B^2.
\tag{7.5}
\]

Thus this **Bessel-after-freezing-L fallback** has relative factor

\[
\boxed{
G_{L,\Delta}
\ll
P^{o(1)}\frac{LR}{H D_{\rm pair,eff}(L)}.
}
\tag{7.6}
\]

This is the exact product-modulus analogue of the fixed-`C` G950/G953 effective-support formula.

At the top,

\[
L=P^{4+o(1)},\qquad H=P^{1+o(1)},\qquad R=P^{\epsilon+o(1)},
\tag{7.7}
\]

so (7.6) becomes

\[
G_{L,\Delta}
\ll
\frac{P^{3+\epsilon+o(1)}}{D_{\rm pair,eff}(L)}.
\tag{7.8}
\]

Therefore:

- no improvement over pointwise Cauchy is available from this mechanism unless
  \[
  D_{\rm pair,eff}(L)\gg P^{3+o(1)};
  \tag{7.9}
  \]
- a relative `P^{-rho}` needs
  \[
  \boxed{D_{\rm pair,eff}(L)\ge P^{3+\rho+\epsilon+o(1)}};
  \tag{7.10}
  \]
- after absorbing the arbitrarily small G950 rank cost, a `P^{-2\delta}` target requires essentially
  \[
  \boxed{D_{\rm pair,eff}(L)\ge P^{3+2\delta+\varepsilon}}
  \tag{7.11}
  \]
  for some fixed positive margin `varepsilon`.

**Important scope:** (7.4)--(7.11) diagnose the natural positive fallback after the genuine cross kernel has been constructed. They are **not** an impossibility theorem for a future direct moving-level relative trace that estimates (3.5) before separating `L`.

---

## 8. Fixed-L physical support is far below the P^3 threshold

### 8.1 Conductor factorization contributes no fixed power at fixed L

On the clean balanced-semiprime corridor, write

\[
C_1=p_1p_2,
\qquad
C_2=p_3p_4,
\qquad
p_i\asymp P,
\tag{8.1}
\]

with four distinct primes in the hostile coprime sector. Then

\[
L=p_1p_2p_3p_4.
\]

For fixed `L`, an ordered decomposition into two two-prime factors is determined by choosing the two primes assigned to `C_1`. Hence there are at most

\[
\boxed{\binom42=6}
\tag{8.2}
\]

ordered pairs `(C_1,C_2)`.

Thus the very conductor motion that makes the family look large globally disappears once the product modulus is frozen. It contributes no polynomial `D_pair,eff(L)`.

For bounded-factor-count squarefree top conductors, the same statement is `tau(L)=P^{o(1)}` rather than the literal constant `6`.

**Classification:** proved elementary factorization bound; finite-checked in `CHECKER.py`.

### 8.2 The exact one-count d-family is even smaller than the naive pair count

Frozen G837's Hilbert theorem has the form

\[
\sum_{d\ne0,k}
\left\|\sum_{q,a} \lambda_{q,a}R_q(d;\psi_{q,a})X_{q,a}(d,k)\right\|^2.
\tag{8.3}
\]

Thus `d` is one common external physical coordinate. Opening the final norm does not create a second independent physical copy.

The far I30 `d` family has size

\[
P^{1+o(1)}.
\tag{8.4}
\]

Hence the literal source-legal d-entropy is at most `P^(1+o(1))`, two powers below the critical `P^3` scale in (7.9).

Even if one intentionally **overestimates** the available entropy and allows two independent copies `(d_1,d_2)`, the cardinality is only

\[
P^{2+o(1)},
\tag{8.5}
\]

still below `P^3` by a full power of `P`. Therefore no uncertainty about whether one or two d labels survive can rescue the fixed-L complete-discriminant route.

### 8.3 What could still exist

The full repaired two-spectrum/orbital packet contains labels beyond the explicit physical `d` and conductor factorization. G1012 does **not** prove that those labels have only `P^{o(1)}` cardinality, and therefore does not claim a universal impossibility theorem.

What is missing is a frozen theorem showing that these additional labels

1. genuinely change the CRT discriminant at fixed product `L`,
2. survive with weighted effective support `>=P^(3+)`, and
3. preserve the same G950 low-complexity `h` block and q chronology.

No current project result proves such a family. Consequently the known physical sources do not attach G1012-B with a fixed power.

---

## 9. Why varying L must be used before positivity

The global moving-conductor family may contain many different products

\[
L=C_1C_2.
\]

Theorem G1012-A cannot simply pool them: its exact orthogonality variable is `Delta mod L`, and the quadratic character itself changes with `L`. There is no common ambient residue group on which the complete-Delta identity for different `L` becomes one orthogonality relation.

Choosing arbitrary integer representatives `Delta_tilde_L` and feeding them into an ordinary fixed-integer-discriminant conductor large sieve would silently impose the common-integer invariant which G1012 was specifically asked not to assume. Frozen G951 already identifies this interface failure.

Likewise taking a positive sum over `L` first and applying (7.4) blockwise cannot create extra cancellation from the number of different `L`; it has erased the cross-level signs before they are used.

Therefore the only meaningful use of moving conductors is a theorem acting on the full matrix

\[
(z,h)\longmapsto
b_z(h)\chi_{C_z}(h^2-\Delta_z)
\tag{9.1}
\]

or, equivalently, directly on the cross Gram (3.6), **while `C_1,C_2` and hence `L` are still moving inside one operator**.

This is the precise sense in which G1012 locates a new cross-level relative trace rather than another complete-discriminant average.

---

## 10. Overlapping conductors do not give a free quadratic replacement

The coprime sector is enough to obstruct any claimed uniform theorem, but the overlap geometry should be recorded.

If `p|(C_1,C_2)`, the local factor is

\[
\left(\frac{h^2-\Delta_1}{p}\right)
\left(\frac{h^2-\Delta_2}{p}\right)
=
\left(\frac{(h^2-\Delta_1)(h^2-\Delta_2)}p\right).
\tag{10.1}
\]

Generically this is a quartic polynomial character, not a quadratic polynomial associated with a CRT lift. If

\[
\Delta_1\equiv\Delta_2\pmod p,
\]

the factor becomes a resonant square selector away from the two local roots rather than a source of automatic cancellation.

Hence a future full theorem must stratify common-prime overlap. G1012-A applies directly only to the hostile coprime product sector. Since that sector already sits at `H=L^(1/4)`, solving overlap alone cannot close the uniform I30 top cell.

**Classification:** exact local algebra, already consistent with frozen G951.

---

## 11. The q-baseline wall remains logically independent

G1012 deliberately does not restore the obsolete Route414 statement

\[
\text{“G837 already gives an absolute }Q^{-1}\text{ from }P^6\text{.”}
\]

Frozen G949 proves only the no-tax statement (2.1) unless one additionally establishes

\[
M\mathcal D_Q\ll Q^{-1+o(1)}P^6.
\tag{11.1}
\]

The synthesis operator (3.3) respects this correction: `a_z` contains the exact q-output coefficient and no q power is factored out by hand.

Consequently even a future cross-level theorem of relative strength

\[
P^{-2\delta-\eta}
\tag{11.2}
\]

against the same q-diagonal mass would still need (11.1) to close the physical `P^6 -> P^(11/2-2delta)` ledger.

There are therefore two modular successor inputs:

### A. Physical q calibration

\[
\boxed{
M\mathcal D_Q\ll Q^{-1+o(1)}P^6.
}
\tag{11.3}
\]

### B. Moving-level cross-conductor relative trace

For the actual G950 weight class and exact post-DFI state weights, prove before positive `L` separation a fixed power strong enough that

\[
\boxed{
\mathcal E_{\rm X}
\ll P^{-2\delta-\eta+o(1)}M\mathcal D_Q
}
\tag{11.4}
\]

for some fixed `eta>0`, with the normalization of `M D_Q` matched exactly to (11.3).

Together (11.3)--(11.4) yield the hostile target.

A stronger and cleaner successor is a **one-shot physical theorem** which avoids naming two resources:

\[
\boxed{
\mathcal E_{\rm X}
\ll P^{11/2-2\delta+o(1)}
}
\tag{11.5}
\]

for the actual top repaired I30 packet, with all `q,C,Delta,h` variables kept in the single pre-positive operator (3.3). Such a theorem would simultaneously calibrate q and exploit cross-conductor transversality, eliminating any risk of double spending.

Neither (11.3), (11.4), nor (11.5) is proved here.

---

## 12. Relation to the quarter-conductor self-dual wall

Frozen G952 proves that for one squarefree modulus `M`,

\[
\sum_h W((h-h_0)/H)\chi_M(h^2-D)
\]

is Fourier-dual to a square-argument Kloosterman trace of dual length `M/H`. At the single-conductor I30 scale `H~M^(1/2)` this is exactly self-dual.

In the cross-conductor coprime Gram, the modulus is instead

\[
M=L=C_1C_2\asymp P^4,
\]

while `H~P=L^(1/4)`. Direct completion is therefore even farther from a pointwise fixed-power estimate: the dual length is

\[
L/H=P^3.
\tag{12.1}
\]

Theorem G1012-A shows that **complete averaging over all CRT discriminants can still recover a Bessel theorem despite this short length**. This is an important distinction from pointwise completion. But the same ratio `L/H=P^3` reappears as the exact amount of effective discriminant support needed before sampled Bessel beats pointwise Cauchy.

Thus the quarter-conductor wall has two equivalent faces:

- pointwise: a length-`L^(1/4)` quadratic-character trace has no routine fixed power;
- complete-discriminant fallback: the orthogonality theorem exists, but one must populate at least `L/H=L^(3/4)=P^3` effective discriminants at the **same product modulus** before it improves the physical sampled norm.

The actual repaired packet currently supplies neither a pointwise quarter-conductor theorem nor a `P^3` fixed-L transverse family.

---

## 13. Finite diagnostics

`outputs/G1012/CHECKER.py` uses only the Python standard library and verifies:

1. the exact prime correlation (6.5) for several odd primes;
2. the coprime cross-conductor CRT character identity (4.3) on sample balanced semiprimes;
3. the complete squarefree product-modulus Gram identity (6.7) by comparing the direct complete `Delta` energy with the kernel expansion;
4. the Schur bound used in (6.10)--(6.11) on a finite four-prime example;
5. the exact count `6` of ordered two-prime/two-prime decompositions of a fixed four-prime product;
6. the exponent ledger `L/H=P^3` and the requirement `D_pair,eff>=P^(3+rho)`.

Final diagnostic output:

```text
G1012 CHECKER PASS
prime correlation identity: PASS
coprime cross-conductor CRT identity: PASS
squarefree product-modulus complete Gram identity: PASS
sample direct energy = 15802
sample Schur bound >= direct energy: True
fixed four-prime L ordered semiprime decompositions = 6
top fallback Bessel threshold: D_pair,eff >= P^(3+rho); for rho=2delta, >= P^(3+2delta)
known d1*d2 support exponent 2 is subcritical by at least one full P-power
```

These computations are diagnostics only. Sections 3--8 contain the exact mathematical derivations.

---

## 14. External-source audit

G1012 uses **no new external theorem positively**.

All new claims are exact CRT, finite character correlation, divisor expansion, Schur-test, low-rank product-space, and factorization arguments. External literature-dependent results appearing inside frozen G951/G952 are used only as inherited project context about already-known interfaces; G1012 does not import a new literature theorem from them.

Therefore no new primary-source theorem needs promotion or correction-status auditing for the proofs in G1012.

---

## 15. Claim ledger

| Claim | G1012 status |
|---|---|
| fixed adversarial even `N`; no target averaging | **preserved** |
| no erased physical Möbius/kappa/root-number sign reused | **preserved** |
| exact q/product-character scalar remains inside moving conductor trace | **YES** |
| physical `Q^-1` from hostile `P^6` is already proved | **NO; G949 repair enforced** |
| genuine cross-`C_1,C_2` Gram before conductor-wise positivity | **NEW EXACT CONSTRUCTION** |
| common integer discriminant across cells needed for coprime cross Gram | **NO** |
| CRT residue-pair invariant `Delta_tilde mod C_1C_2` | **NEW/INHERITED EXACT LEMMA, rederived** |
| G950 h-weight coherence survives pair products at `P^epsilon` rank | **NEW PROVED COROLLARY** |
| arbitrary odd-squarefree product-modulus complete-discriminant Bessel (6.3) | **NEW PROVED LEMMA** |
| fixed-L sampled pair norm has relative factor `LR/(H D_pair,eff)` | **NEW PROVED COROLLARY** |
| top fixed-L critical support is `P^3` | **EXACT EXPONENT LEDGER** |
| fixed four-prime L has polynomially many balanced-semiprime decompositions | **NO; at most 6** |
| common physical d may be duplicated into d1,d2 for entropy | **NO / one-count guardrail** |
| even artificial d1,d2 support reaches P^3 | **NO; at most P^2** |
| current project proves enough other orbital labels at fixed L | **NO / OPEN** |
| overlapping conductors reduce uniformly to one quadratic CRT trace | **NO; generic common-prime factor is quartic** |
| moving L can be pooled by current complete-Delta Bessel | **NO** |
| direct moving-(L,Delta) relative-trace fixed power | **OPEN / MINIMAL NEW THEOREM** |
| q-baseline physical calibration | **OPEN** |
| I30 | **OPEN** |
| binary Goldbach conjecture | **OPEN** |

---

## Bottom line

G1012 succeeds in constructing the object the task asked for. The correct clean-top I30 theorem-facing object is not a collection of conductor-wise positive norms. It is one synthesis operator in which the exact q-output scalar, moving squarefree composite conductor, repaired discriminant, two-spectrum state, and common physical `h` vector remain coherent until the final norm. Its off-diagonal kernel is the genuine cross-conductor trace (3.6).

On coprime conductor pairs, CRT eliminates the need for any common integer discriminant across cells: the pair is exactly a single quadratic trace modulo `L=C_1C_2`. G1012 also proves a complete-discriminant Bessel theorem for arbitrary odd squarefree `L`, and G950's low-complexity `h` coherence survives the cross pairing.

But that positive theorem exposes the decisive dimensional obstruction. At the top `L~P^4` and `H~P`, freezing `L` before using complete-discriminant orthogonality requires `P^3` effective pair-discriminant support merely to reach the critical scale. Fixed-L conductor factorization supplies only `P^{o(1)}` choices, the actual common physical d-family supplies only `P`, and even the illegal/over-generous two-d relaxation supplies only `P^2`. Thus **complete-discriminant orthogonality after product-modulus separation cannot be the missing fixed-power mechanism**.

The next theorem must exploit the fact that `L` itself moves, while the conductors and CRT discriminants remain inside one operator and before any positive `L` split. In parallel, Route423's q-baseline calibration remains necessary unless a one-shot physical relative-trace theorem performs both jobs at once.

\[
\boxed{\textbf{I30 remains OPEN. Binary Goldbach remains OPEN.}}
\]
