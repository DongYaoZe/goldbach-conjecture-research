# G857 STRICT-BLIND PROVISIONAL — equality-specific repair of the G721/G747 Irving interface

Date: 2026-09-01  
Durable child: `goldbach-g857-260901`  
Logical session: `s_4cdefbd0c8315bc61d630db2`

## Blind fence

This provisional was derived **before reading G815, Route399, or G817**. Those three sources remain unopened at the time of this freeze.

Positive starting inputs were the task/protocol, G721, hostile G747, the exact equality ancestry (including Route253/301/314 and G562/G583/G603/G645/G673), and Irving's primary source `kloost_paper2.tex` (SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`). The current arXiv record for arXiv:1301.6372 was checked on 2026-09-01 and remained live; no withdrawal/correction notice affecting the used statements was found.

## Provisional verdict

\[
\boxed{\textbf{PASS WITH AN EQUALITY-SPECIFIC ABEL/STIELTJES INTERFACE REPAIR.}}
\]

G747 correctly identified a real gap in G721: Irving's Type-II proof does not tolerate an arbitrary theorem-modulus-dependent pair array `gamma_{n,l,m}`. However, after unpacking the maintained concrete equality packet rather than treating the physical weight as an opaque `w_n(h,r,p)`, G857 finds **no surviving discrete hard-modulus selector coupled to the Irving pair variables**.

On every fixed G721 interior cell (`K\Subset(9/16,4/7)`), the non-kernel hard-`n` dependence can be transferred before Irving by bounded/polylogarithmic-mass Abel/Stieltjes operations, leaving theorem-facing arrays independent of the running modulus `n`. Thus the missing G747 interface is repairable at fixed-power level.

This provisional does **not** address the exact `beta=4/7` logarithmic endpoint. It repairs the interior fixed-power G721 attachment only.

## 1. Exact pre-Irving packet

On equality, after the legal hard-prime/root-number reassembly and before the Irving triangle, the nonzero material packet has the schematic exact form

\[
\frac1H\sum_h c_h
\sum_{n\asymp P}^{n\ \mathrm{prime}}
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G}^{p\ \mathrm{prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right),
\]

with

\[
R=H^2,\qquad RG=N^{1/2},\qquad n\asymp P=N^\beta.
\]

G721 then applies Vaughan to the giant-prime variable `p`, grouping the prescribed residual `r` with the smaller synthetic factor.

The only issue is whether the theorem-facing Vaughan coefficient can be made independent of the running hard modulus `n`.

## 2. Source-level requirement from Irving

Irving Lemma 3.2 fixes one reciprocal variable, applies Cauchy over the modulus family, expands the second reciprocal variable, and then estimates an incomplete reciprocal modulus sum. A pair coefficient independent of the theorem modulus factors outside that modulus sum; a general `gamma_{n,l,m}` does not.

The primary proof also explicitly removes the Archimedean factor

\[
e\!\left(\frac{a(m_1-m_2)}{l m_1m_2 n}\right)
\]
by summation by parts and takes a maximum over modulus prefixes `P\le n<P'`. Hence the source is naturally uniform under modulus-prefix truncation, which is exactly what an Abel/Stieltjes repair requires.

## 3. Equality-specific hard-modulus dependency ledger

### 3.1 Prescribed residual and one-count selector

The deterministic prescribed-window residual `r=t_1\cdots t_7`, its Möbius sign, the canonical giant-prime slot, and the Vaughan convolution selectors depend on the physical reciprocal variables, not on `n`.

After Type-II grouping `l=rs`, they give an arbitrary fixed-depth pair array in `(l,m)` independent of `n`, which is legal by the G482 proof-level extension of Irving Lemma 3.2.

After Type-I grouping `l=rd`, deterministic one-count gives a coefficient depending only on `l`; the complementary long variable has only smooth/logarithmic weight after the same Abel transfer. Thus the printed Type-I interface (`beta_m=1`, with partial summation for smooth/log weights) is recovered.

### 3.2 Unit/coprimality selectors involving n

On the G721 strip,

\[
\deg_N r=2\beta-1<\beta,\qquad
\deg_N p=\frac32-2\beta<\beta,\qquad
\deg_N h=\beta-\frac12<\beta.
\]

Therefore every physical prime factor entering `rp` and every material `h` is smaller than the hard prime `n\asymp N^\beta`. Hence the source condition `(lm,n)=1` is automatic on the physical support.

If `n\mid N`, G673's exact centered-root-number identity makes the nonprincipal reciprocal component zero. Thus the only genuinely discrete target-divisibility hard-prime layer contributes zero to the kernel under study.

Irving's fixed-numerator lemma already handles common factors of the fixed numerator `a=Nh` with the reciprocal variables through its `a=uvc` decomposition; no additional theorem-modulus-dependent pair selector is introduced.

### 3.3 Root number / principal centering

After G673 reassembly the hard-modulus root-number dependence is exactly the kernel

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\]

It must not be counted again as coefficient dependence. The `1/(n-1)` principal-centering correction is fixed-power small in G721/G747 and remains separate.

### 3.4 Prime hard-modulus restriction

The physical hard family is a prime subfamily of `n\asymp P`. Once the pair array is independent of `n`, Irving's absolute modulus average may be enlarged:

\[
\sum_{n\asymp P\atop n\ \mathrm{prime}}|W_n|
\le
\sum_{n\asymp P}|W_n|.
\]

Thus primality is a modulus-subfamily restriction, not an illegal pair coefficient.

### 3.5 Smooth/share/localizer dependence

The maintained concrete Route125/equality normalization does not leave these as arbitrary `n`-dependent masks. After extracting the single Route125 scalar logarithm, the coupled additive-share, smooth and reciprocity factors have bounded normalized total variation.

In particular, the reciprocity correction

\[
F_h(n,l,m)=e\!\left(\frac{Nh}{lmn}\right)
\]

has bounded mixed derivatives in scaled variables, with total derivative cost polynomial in `1+|h|/H`. The certified material coefficient satisfies a weighted moment

\[
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1,
\]

so the full material restoration costs no fixed logarithmic exponent.

The quotient/share weights are handled by the maintained two-dimensional Abel/Stieltjes organization; after rectangle truncation Irving's proof is uniform on arbitrary interval prefixes. No moving `b` or `f` dyadic family must be inserted into the theorem-facing coefficient.

### 3.6 Gcd/numerator/local descent layers

The maintained outer gcd layers have absolutely summable reciprocal powers. Any residual restriction solely on the modulus family can be enlarged away after absolute values. The Irving numerator descent is internal to the primary proof and has convergent reciprocal weights on the critical branch.

No pair-coupled hard-`n` divisibility selector remains after the automatic `(lm,n)=1` observation above.

## 4. Abel/Stieltjes separation lemma

Let one normalized equality Vaughan cell have the form

\[
\sum_{n,l,m} A_{l,m}\,F(n,l,m)
 e_n(a\overline{lm}),
\]

where `A_{l,m}` contains every discrete one-count/Vaughan selector and is independent of `n`, while `F` is the coupled smooth/share/reciprocity weight.

Repeated Abel/Stieltjes summation in the scaled variables expresses this as an integral/signed combination of rectangle-prefix sums

\[
\sum_{n\le N'}\sum_{l\le L'}\sum_{m\le M'}
 A_{l,m}e_n(a\overline{lm}),
\]

with total measure bounded by the normalized mixed variation of `F`, which is `L^{O(1)}` on the material collar and `O(1)` after the certified weighted material restoration.

Each rectangle-prefix pair array is independent of `n`. For Type II this is exactly the proof-level G482 Irving interface. For Type I, the equality one-count/Vaughan structure makes `A_{l,m}=A_l` after smooth/product weights are moved to Abel; the remaining long-variable prefix has coefficient `1` and is source-legal.

Irving's own proof already uses maxima over modulus prefixes after partial summation, so no new modulus theorem is required for these Stieltjes cutoffs.

## 5. Consequence for G721/G747

The G747 blocking objection is valid against G721 as written, because G721 cited an older separation route without proving this equality-specific unpacking. But the objection is **repairable**: the maintained concrete equality implementation supplies precisely the smooth/Abel structure needed to move every non-kernel hard-`n` dependence outside the theorem-facing pair array.

Therefore, subject only to the already-stated G721 source/exponent ledger, the fixed-power deletion on every compact

\[
\boxed{K\Subset(9/16,4/7)}
\]

is source-attachable after this interface repair.

The exact endpoint `beta=4/7` requires a separate explicit logarithmic audit and is not promoted by this provisional.

## 6. Blind provisional classification

| item | strict-blind G857 provisional |
|---|---|
| arbitrary `gamma_{n,l,m}` allowed in Irving | **NO** |
| G747 identifies a real gap in G721 as written | **YES** |
| prescribed residual/Vaughan selectors depend on n | **NO** |
| `(lm,n)=1` creates a moving discrete selector | **NO; automatic by scale** |
| `n|N` creates a surviving hard selector | **NO; centered nonprincipal kernel is zero** |
| root-number dependence remains in coefficient | **NO; exact kernel reassembly** |
| prime hard-modulus family is an illegal coefficient | **NO; enlarge subfamily after absolute value** |
| smooth/share/reciprocity dependence is separable | **YES; Abel/Stieltjes with bounded/polylog variation** |
| Type-II theorem-facing pair array independent of n | **YES after repair** |
| Type-I long-variable source interface recovered | **YES after repair** |
| blocking discrete hard-modulus selector found | **NO** |
| G721 interior `9/16<beta<4/7` repairable | **PROVISIONAL PASS** |
| exact `beta=4/7` endpoint | **NOT AUDITED HERE / OPEN** |
| Goldbach | **OPEN** |

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
