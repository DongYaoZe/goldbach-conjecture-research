# G792 RESULT — I30 skew-diagonal pair-trace / relative trace construction

Date: 2026-09-01  
Durable logical session: `s_4d8b8dbdc47efbc4a176f32f`

## Verdict

\[
\boxed{\textbf{EXACT ONE-COUNT SKEW PROJECTOR + NONSEPARABLE PAIR-PRETRACE CONSTRUCTION; NEW POWER ENDPOINT STILL OPEN}}
\]

G792 gives an exact construction for the frequency geometry suggested by G744.

For every fixed repaired pair of widths

\[
w_+,w_-\in\mathbf N,
\qquad g=(w_+,w_-),
\]

there is a skew-diagonal unipotent transfer with a transverse Bezout coordinate whose Fourier expansion is

\[
\mathscr U(y)
 =\sum_{t\in\mathbf Z} A_{(w_+/g)t}\,\overline{B_{(w_-/g)t}}\,e(ty).
\]

The coherent projector

\[
\Pi_g H(y):=\frac1g\sum_{h\bmod g}H\!\left(y+\frac hg\right)
\]

then gives exactly

\[
\boxed{
\Pi_g\mathscr U(y)
 =\sum_{k\in\mathbf Z}
 A_{w_+k}\,\overline{B_{w_-k}}\,e(gky).
}
\tag{0.1}
\]

Thus the physical common base `k` is recovered with **one count**, including the case `(w_+,w_-)>1`. Moreover `Pi_g` is an orthogonal projection of operator norm `1`, and

\[
\boxed{\Pi_g=\prod_{p^\nu\Vert g}\Pi_{p^\nu}}
\tag{0.2}
\]

as commuting local cyclic projectors. Hence the gcd correction can be inserted coherently without paying a positive factor `g` by Cauchy or by splitting the `h`-sum.

The DFI common-residue structure can also be retained nonseparably. For fixed `(q,d,xi)` define on `G x G`

\[
\boxed{
F_{q,d,\xi}
 :=\frac1q\sum_{r\bmod q}^{*}
 e_q(-rd)\,f^+_{q,r,d,\xi}\boxtimes f^-_{q,r,d,\xi}.
}
\tag{0.3}
\]

This is a genuine non-pure-tensor pair test. Its positive square

\[
H_{q,d,\xi}:=F_{q,d,\xi}^{*}*F_{q,d,\xi}
\]

has spectral operator

\[
(\pi_+\boxtimes\pi_-)(H)
=(\pi_+\boxtimes\pi_-)(F)^*(\pi_+\boxtimes\pi_-)(F)\ge0
\tag{0.4}
\]

and geometric expansion

\[
\boxed{
H_{q,d,\xi}
=\frac1{q^2}\sum_{r,r'\bmod q}^{*}
 e_q((r-r')d)
 \big((f^+_r)^**f^+_{r'}\big)
 \boxtimes
 \big((f^-_r)^**f^-_{r'}\big).
}
\tag{0.5}
\]

Therefore the common DFI channel is kept all the way into a positive pair trace; it is not first Cauchy-separated and later reused illegally.

Applying the skew transfer and the block projector `Pi_g` to the right/material-frequency Whittaker coordinate of this pair pre-trace gives a source-facing relative-trace architecture whose spectral side contains the exact common-`k` products

\[
\rho_{+,\mathfrak a_+}(w_+k)
\overline{\rho_{-,\mathfrak a_-}(w_-k)}
\]

with the repaired character/cusp labels still coherent. Its geometric side is the correlated `r,r'` sum (0.5) of products of the two one-side diagonal/Kloosterman orbital kernels, with the same base `k` imposed by (0.1).

What G792 does **not** prove is a power estimate for the resulting pair trace. The physical hostile-certified ledger, taken from hash-validated G649 rather than from the G743 compensation claim, remains

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}.
\]

So the required analytic pair-trace endpoint is still an extra

\[
\boxed{P^{-1/2-2\delta}}
\tag{0.6}
\]

relative to coefficient-blind/separated energy. At the top DFI scale `Q=P^{1/2+o(1)}`, even an ideal full `r`-channel gain `Q^{-1}=P^{-1/2+o(1)}` leaves a further necessary transverse/common-`k` gain

\[
\boxed{P^{-2\delta+o(1)}}.
\tag{0.7}
\]

No audited theorem supplies that endpoint for the moving Route344 character/cusp packet. The new projector itself cannot: a one-common-`k` example attains equality in its norm-one bound.

G743's p-adic normalization compensation is **not independently reconstructed here** and is therefore not used as a proved input. G792 only carries the repaired width/source factors symbolically and constructs a lossless pair trace around them.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Fences and source status

The target is one fixed adversarial even `N`. No target averaging is introduced.

The I30 physical object has already passed through the inherited positive second moment. Therefore no Mobius, kappa, root-number, or other physical sign erased at that stage is reused in G792.

The raw/target exponent ledger is taken from hash-validated `outputs/G649/RESULT.md`. G743 was hash-validated and read, but its new normalization compensation is treated only as candidate background because this task explicitly forbids silently promoting it unless independently reconstructed. G792 does not need that promotion for the exact skew-projector construction.

Primary sources directly inspected for positive source-facing facts:

1. Sary Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, local primary TeX `outputs/G56/drappeau_src/divtm-siegel.tex`, especially lines 479--501: Kuznetsov for Dirichlet multiplier systems and **general singular cusps**, including holomorphic, Eisenstein, Maaß and opposite-sign versions.
2. Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, DOI `10.1017/fms.2026.10176`, especially Theorem 2.3 and Section 2.2: adelic pre-trace kernel followed by left/right unipotent integration, with nonarchimedean test operators used to control local spectral data.

The product-group kernel manipulations below use only tensoring, finite linearity, convolution adjoints, Fourier orthogonality, and the cited one-group pre-trace/Kuznetsov interfaces. No new published pair-trace theorem is claimed.

---

## 2. Exact skew transfer

Write

\[
e(x):=e^{2\pi i x}.
\]

Let

\[
F_+(x)=\sum_{m\in\mathbf Z}A_m e(mx),
\qquad
F_-(x)=\sum_{n\in\mathbf Z}B_n e(nx)
\]

be trigonometric polynomials; the `L^2` statement follows by density.

Put

\[
g=(w_+,w_-),
\qquad
w_+=ga,
\qquad
w_-=gb,
\qquad
(a,b)=1.
\tag{2.1}
\]

Choose integers `u,v` satisfying

\[
au+bv=1.
\tag{2.2}
\]

Define the **skew transfer with transverse Bezout coordinate**

\[
\boxed{
\mathscr U_{w_+,w_-}(F_+,F_-)(y)
:=\int_0^1
F_+(w_-x+uy)
\overline{F_-(w_+x-vy)}\,dx.
}
\tag{2.3}
\]

Expanding the Fourier series gives phase

\[
(mw_--nw_+)x+(mu+nv)y.
\]

The `x`-integral forces

\[
mb=na.
\]

Since `(a,b)=1`, there is a unique `t in Z` with

\[
m=at,
\qquad n=bt.
\tag{2.4}
\]

Then (2.2) gives

\[
mu+nv=t(au+bv)=t.
\]

Hence

\[
\boxed{
\mathscr U_{w_+,w_-}(F_+,F_-)(y)
=\sum_{t\in\mathbf Z}
 A_{at}\overline{B_{bt}}e(ty).
}
\tag{2.5}
\]

At `y=0`, this is exactly the bare skew period of G744: it selects proportional indices. The transverse coordinate records the proportionality parameter `t` as an honest Fourier frequency.

### Bezout-choice independence

Every other solution of (2.2) has

\[
u'=u+bs,
\qquad
v'=v-as.
\]

On the selected locus `mb=na`,

\[
mu'+nv'
=mu+nv+s(mb-na)
=t.
\]

Therefore the transferred Fourier series (2.5) is independent of the chosen Bezout pair. The coordinate realization changes, but the resulting pair-frequency object does not.

**Classification:** `proved_lemma`.

---

## 3. Exact common-base projector

Define on `L^2(R/Z)`

\[
\boxed{
(\Pi_g H)(y)
:=\frac1g\sum_{h\bmod g}
H\!\left(y+\frac hg\right).
}
\tag{3.1}
\]

On a Fourier mode `e(ty)`,

\[
\Pi_g e(ty)
=
1_{g\mid t}e(ty).
\tag{3.2}
\]

Thus `Pi_g` is the orthogonal projection onto frequencies divisible by `g`; in particular

\[
\Pi_g^2=\Pi_g=\Pi_g^*,
\qquad
\|\Pi_g\|_{2\to2}=1.
\tag{3.3}
\]

Combining (2.5) and (3.2), write `t=gk`:

\[
\boxed{
\Pi_g\mathscr U(y)
=\sum_{k\in\mathbf Z}
A_{w_+k}\overline{B_{w_-k}}e(gky).
}
\tag{3.4}
\]

This is the desired exact common-base one-count. No extra proportional pair survives.

### Local factorization

If

\[
g=\prod_{p^\nu\Vert g}p^\nu,
\]

define

\[
\Pi_{p^\nu}H(y)
:=p^{-\nu}\sum_{h\bmod p^\nu}
H\!\left(y+\frac h{p^\nu}\right).
\tag{3.5}
\]

Each local projector kills frequencies not divisible by `p^nu`, and the projectors commute. Therefore

\[
\boxed{
\Pi_g=\prod_{p^\nu\Vert g}\Pi_{p^\nu}.
}
\tag{3.6}
\]

This is precisely a coherent local projector realization. The normalized average is part of one operator; it is not a family of `g` positive pieces. Consequently the projector costs no factor `g` in `L^2`.

### Sharpness

Take `A_m` supported only at `m=w_+k_0` and `B_n` only at `n=w_-k_0`. Then (3.4) contains one Fourier mode and

\[
\|\Pi_g\mathscr U\|_2
=|A_{w_+k_0}B_{w_-k_0}|.
\]

Hence the norm-one estimate is sharp. The projector repairs the counting; it supplies **no automatic cancellation**.

**Classification:** `proved_lemma`; no-power-saving sharpness is exact.

---

## 4. Automorphic realization at one repaired pair label

Fix one repaired character/cusp pair label

\[
\alpha=(\chi_+,\mathfrak a_+;\chi_-,\mathfrak a_-)
\]

with source widths

\[
w_+=w_{\chi_+},
\qquad
w_-=w_{\chi_-}.
\]

Choose scaling matrices for the singular cusps so that the unipotent coordinate is period one. Drappeau's directly inspected generalized-cusp Kuznetsov source provides the relevant Fourier expansions and spectral decomposition for holomorphic, Eisenstein and Maaß spectra.

For a spectral vector on each side, suppressing the height/Whittaker factor into the coefficient, write

\[
F_{\phi_+}(x)=\sum_m A_{\phi_+}(m)e(mx),
\qquad
F_{\phi_-}(x)=\sum_n B_{\phi_-}(n)e(nx).
\]

Then (3.4) gives

\[
\Pi_g\mathscr U_{\phi_+,\phi_-}(y)
=
\sum_k
A_{\phi_+}(w_+k)
\overline{B_{\phi_-}(w_-k)}
 e(gky).
\tag{4.1}
\]

For the Route344 packet, the exact Gauss coefficients, generalized-cusp labels, source factors such as the repaired `sqrt(w_chi)` normalization, character-wise levels, and all local masks are retained as part of the coefficient vector attached to `alpha`. G792 does not divide them out and does not appeal to G743's compensation to declare them power-neutral.

If signed `k` is needed, positive and negative `k` ranges may be treated as separate constant-many pieces. This avoids relying on an opposite-sign relative-trace statement when only a same-sign source theorem is available; Drappeau's source in fact prints both signs, but no power is gained by this constant split.

---

## 5. Coherent varying-width packet

The widths vary with the character labels, so there is not one scalar `Pi_g` for the whole repaired packet. The correct object is a direct-sum operator.

Let `A` denote the finite packet of repaired pair labels in one dyadic/local cell and put

\[
\mathscr H_{\rm pair}
:=\bigoplus_{\alpha\in A}\mathscr H_\alpha.
\]

Define

\[
\boxed{
\boldsymbol\Pi
:=\bigoplus_{\alpha\in A}
\Pi_{g_\alpha},
\qquad
 g_\alpha=(w_{+,\alpha},w_{-,\alpha}).
}
\tag{5.1}
\]

Then

\[
\|\boldsymbol\Pi\|=1.
\tag{5.2}
\]

All character and cusp coefficients remain entries of one packet vector. Equation (5.1) is therefore a **matrix/direct-sum projector**, not a Cauchy separation over labels. It is exactly the type of local operator flexibility suggested by the HPY framework, but G792 does **not** claim that HPY's one-`PGL2` theorem already realizes this two-moving-group block operator globally.

**Classification:** direct-sum operator construction is exact; a uniform automorphic pair-Hecke implementation over all moving labels is a `candidate interface`.

---

## 6. Nonseparable DFI pair test

The pair trace must also keep the common DFI residue. Fix a DFI modulus `q`, physical shift `d`, and every auxiliary Fourier/Mellin parameter `xi`. Let `f^+_r,f^-_r` be the one-side test/operators representing the two coefficient-preserving DFI blocks at this fixed fiber.

Define on `G x G`

\[
F_{q,d,\xi}
=\frac1q\sum_{r\bmod q}^{*}
 e_q(-rd) f^+_r\boxtimes f^-_r.
\tag{6.1}
\]

Unless the `r`-dependence is degenerate, (6.1) is not a pure tensor. For a pair representation

\[
\Pi=\pi_+\boxtimes\pi_-,
\]

linearity gives

\[
\boxed{
\Pi(F_{q,d,\xi})
=\frac1q\sum_{r\bmod q}^{*}
 e_q(-rd)\,
 \pi_+(f^+_r)\otimes\pi_-(f^-_r).
}
\tag{6.2}
\]

This is the operator-level version of G744's fixed-fiber low-`r` channel structure.

For energy estimates take the positive convolution square

\[
H_{q,d,\xi}:=F_{q,d,\xi}^**F_{q,d,\xi}.
\tag{6.3}
\]

Then

\[
\Pi(H)=\Pi(F)^*\Pi(F)\ge0.
\tag{6.4}
\]

Opening the convolution gives the exact geometric channel identity

\[
\boxed{
H_{q,d,\xi}
=\frac1{q^2}
\sum_{r,r'\bmod q}^{*}
 e_q((r-r')d)
 \big((f^+_r)^**f^+_{r'}\big)
 \boxtimes
 \big((f^-_r)^**f^-_{r'}\big).
}
\tag{6.5}
\]

The phase bookkeeping in (6.5) is crucial. It shows that positivity and the common `r` channel coexist: one need not split in `r` before forming a positive spectral quantity.

**Classification:** exact convolution/pre-trace algebra.

---

## 7. Pair pre-trace and its two sides

HPY Theorem 2.3 gives a pointwise adelic pre-trace decomposition for one `PGL2`, and Section 2.2 obtains PBK by unipotent integration. Tensoring two such kernel identities and using finite linearity gives the corresponding identity for the finite-rank/nonseparable test (6.1) on `G x G`.

Let

\[
K_H((x_+,x_-),(y_+,y_-))
:=\sum_{\gamma_+,\gamma_-}
H\big((x_+,x_-)^{-1}(\gamma_+,\gamma_-)(y_+,y_-)\big).
\tag{7.1}
\]

At the material-frequency/right Whittaker coordinate apply the skew map

\[
(x,s)\longmapsto
\big(n(w_-x+us),\ n(w_+x-vs)\big)
\tag{7.2}
\]

and similarly on the second kernel variable. Integrating in the two skew variables `x,x'` and applying `Pi_g` in the transverse variables `s,s'` produces a kernel with Fourier expansion only at

\[
(s,s')\text{-frequencies }(gk,g\ell).
\]

By Section 3, its `(gk,g ell)` coefficient is exactly the common-base pair coefficient with indices

\[
(w_+k,w_-k;\,w_+\ell,w_-\ell).
\tag{7.3}
\]

### Spectral side

The product pre-trace decomposition expresses the resulting distribution as a sum/integral over pair spectral sectors. In the cusp-cusp sector the common-`k` feature is

\[
\boxed{
\rho_{\phi_+,\mathfrak a_+}(w_+k)
\overline{\rho_{\phi_-,\mathfrak a_-}(w_-k)}
}
\tag{7.4}
\]

multiplied by the coherent Route344 coefficient/source packet and by the nonseparable operator (6.2). The holomorphic, Maaß and Eisenstein sectors on each side must all be retained, together with mixed product spectral sectors when the full product pre-trace is used.

Because `H=F^**F`, the associated pair operator is positive before any later majorization.

### Geometric side

For each `(r,r')`, (6.5) is a pure tensor of two one-side convolution kernels. Applying one-side PBK/Kuznetsov to each factor gives a one-side right-Whittaker kernel of the form

\[
\mathcal K^\pm_{r,r'}(n,n')
=
\mathcal D^\pm_{r,r'}(n,n')
+
\mathcal O^\pm_{r,r'}(n,n'),
\tag{7.5}
\]

where `D` denotes the identity/diagonal orbit and `O` the generalized Kloosterman/Bessel orbital sum. Drappeau's printed general-cusp formula gives exactly this spectral/geometric separation at singular cusps.

The G792 pair geometric side is therefore

\[
\boxed{
\frac1{q^2}\sum_{r,r'}^{*}
 e_q((r-r')d)
\sum_{k,\ell} B_{k\ell}
\mathcal K^+_{r,r'}(w_+k,w_+\ell)
\mathcal K^-_{r,r'}(w_-k,w_-\ell),
}
\tag{7.6}
\]

for the common-base quadratic test matrix `B`. Expanding (7.5) gives four orbit types:

\[
D\times D,
\quad D\times O,
\quad O\times D,
\quad O\times O.
\tag{7.7}
\]

The hard term is `O x O`: a correlated product of the two generalized Kloosterman orbital kernels with the same `(r,r',d,k,ell)` and with the exact width one-count imposed by `Pi_g`.

Equation (7.6) is the promised nonseparable pair-trace geometry. It is not a product of two independently estimated PBK formulas because the `r,r'` phase and the common-base test matrix remain outside and couple both factors.

---

## 8. Parseval form of the I30 endpoint

The transverse coordinate is useful because it converts the common material frequency into an ordinary Fourier variable.

For one fixed repaired pair label,

\[
\Pi_g\mathscr U_d(y)
=\sum_k \mathscr B_d(k)e(gky).
\tag{8.1}
\]

Hence Parseval gives

\[
\boxed{
\|\Pi_g\mathscr U_d\|_{L^2(\mathbf R/\mathbf Z)}^2
=\sum_k|\mathscr B_d(k)|^2.
}
\tag{8.2}
\]

For varying character/cusp labels, replace `Pi_g` by the direct-sum projector `bold Pi` and keep the packet coefficients inside the vector before taking the norm.

Thus the desired I30 energy can be represented, after the exact one-side transforms and all source factors are restored, as a projected skew-transfer norm of the schematic form

\[
\boxed{
\sum_d
\|\boldsymbol\Pi\,\mathscr U_d\|_2^2.
}
\tag{8.3}
\]

This is an exact geometric/spectral re-packaging of the common-`k` norm, not a bound.

---

## 9. Endpoint capable of the required saving

The hostile-certified physical scale from G649 is

\[
\mathcal E_{\rm raw}=P^{6+o(1)}
\]

and the sufficient target is

\[
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}.
\]

Therefore any pair-trace theorem that proves

\[
\boxed{
\sum_d\|\boldsymbol\Pi\,\mathscr U_d\|_2^2
\ll P^{11/2-2\delta+o(1)}
}
\tag{9.1}
\]

with all DFI, balanced-array, character/cusp, localizer and transform norms included would close this I30 energy bottleneck.

In relative form, let `J_Q^sep` denote the coefficient-blind/separately estimated trace energy on a dyadic DFI block `q~Q`. A strong sufficient dyadic endpoint is

\[
\boxed{
J_Q^{\rm pair,off}
\ll
P^{-1/2-2\delta+o(1)}J_Q^{\rm sep}
}
\tag{9.2}
\]

uniformly over the admissible `Q`-range, followed by divisor/dyadic restoration at `P^{o(1)}` cost.

The pair construction clarifies how much more than pure `r`-orthogonality is needed. If, optimistically, the `r,r'` part of (7.6) supplied a full channel gain

\[
Q^{-1},
\]

then the remaining factor required from the transverse/common-`k` pair trace would be

\[
\boxed{
\frac{Q}{P^{1/2+2\delta}}.
}
\tag{9.3}
\]

At the top DFI scale

\[
Q=P^{1/2+o(1)},
\]

this is precisely

\[
\boxed{P^{-2\delta+o(1)}}.
\tag{9.4}
\]

This is the shortest quantitatively meaningful successor endpoint exposed by G792:

> **full DFI-channel orthogonality plus a fixed transverse/common-`k` pair-trace gain `P^(2 delta)` at top conductor**, with the corresponding stronger residual gain on lower-`Q` blocks if they are not already smaller for independent reasons.

No audited source theorem proves (9.2)--(9.4). In particular, the actual one-side vectors depend on `d`, so the explicit phase `e_q((r-r')d)` cannot simply be replaced by `r=r'` through bare `d`-orthogonality.

**Classification:** `open theorem endpoint`, quantitatively sufficient if proved.

---

## 10. Why the construction itself does not close I30

Three exact guardrails prevent overclaiming.

### 10.1 The gcd projector is lossless, not saving

Section 3 gives `||Pi_g||=1`, with a one-frequency equality example. So fixing the G744 gcd/one-count defect creates no power gap by itself.

### 10.2 The skew transfer is a reorganization of Fourier data

The transverse coordinate turns the proportionality parameter into a Fourier frequency. Parseval (8.2) is an identity. No cancellation has yet been proved between different spectral pairs, different DFI channels, or different physical shifts.

### 10.3 Positivity does not diagonalize the DFI channel

The positive square (6.5) still contains `r != r'`. Its phase is useful structure, but the test kernels themselves move with `d,r`. Therefore one cannot use the `d`-sum twice or pretend exact orthogonality after the coefficients have changed.

Consequently G792 constructs the correct arena for a pair large sieve; it does not supply that large sieve.

---

## 11. Relation to G743 normalization closure

G743 states a positive p-adic normalization compensation which would restore the worst repaired raw scale to `P^(6+o(1))` at the exact pair interface. G792 hash-validated and read that result, but the present task requires it to remain candidate unless independently reconstructed.

G792 does **not** reconstruct G743's complete p-adic compensation, so it does not use the compensation formula as a proved lemma.

Instead:

1. the physical `P^6 -> P^(11/2-2delta)` ledger is taken from earlier hash-validated G649;
2. the Route344 source widths and `sqrt(w_chi)` factors are carried as explicit packet weights;
3. the new `Pi_g` operator proves only that the unequal-width **one-count correction itself** has no `g`-multiplicity loss;
4. any separate claim that the full repaired character/cusp normalization is globally power-neutral remains outside G792's proved content.

This separation prevents a circular use of the candidate closure.

---

## 12. Finite diagnostics

`outputs/G792/CHECKER.py` uses only the Python standard library and verifies:

- the exact skew-transfer formula (2.5) on 128 random trigonometric-polynomial cases;
- the exact projected common-base formula (3.4);
- Bezout-choice independence on representative width pairs;
- CRT factorization of `Pi_g` for `1<=g<=40`;
- a one-common-`k` sharpness example showing no projector saving;
- the `F^*F` DFI phase bookkeeping in (6.5).

Final output:

```text
G792 CHECKER PASS
skew/projector random cases= 128
max numerical error= 6.076240065327036e-14
CRT projector factorizations checked= 40
single-common-k sharpness checked
nonseparable r-channel F*F phase bookkeeping checked
```

These finite checks are diagnostic only. The selector/projector identities are proved exactly above.

---

## 13. Provenance

Hash-validated project inputs:

```text
5fefda4c6f15df4d1cf6eec528be5562c7bc061a89222aa6e02ad7aa0b8c4222  tasks/G792.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640  outputs/G744/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
```

Directly inspected local primary source:

```text
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

Directly inspected published primary source:

- Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, DOI `10.1017/fms.2026.10176`; Theorem 2.3 and Section 2.2 were inspected in the published/accepted PDF.

No withdrawn/corrected theorem is used positively. No Lean/lake. No push. G792 writes only under `outputs/G792`.

---

## 14. Classification table

| Claim | G792 status |
|---|---|
| bare skew period selects proportional Fourier indices | **proved exact** |
| transverse Bezout coordinate records proportionality parameter `t` | **proved exact** |
| `Pi_g` leaves exactly `(w_+k,w_-k)` | **proved exact** |
| common base `k` is counted once for arbitrary gcd | **proved exact** |
| `Pi_g` is orthogonal, norm `1` | **proved exact** |
| `Pi_g` factors into coherent prime-power projectors | **proved exact** |
| gcd projector itself gives a fixed `P`-power saving | **NO / sharp counterexample** |
| varying-width packet can be represented by direct-sum projectors | **proved operator construction** |
| HPY already proves the full two-moving-group projector theorem | **NO** |
| common DFI `r` can be encoded in a nonseparable pair test | **proved exact algebra** |
| positive square retains `e_q((r-r')d)` coherently | **proved exact algebra** |
| pair pre-trace spectral side contains exact common-`k` Fourier products | **source-facing construction** |
| geometric side is correlated product of one-side diagonal/Kloosterman kernels | **source-facing construction** |
| bare `d`-sum forces `r=r'` in actual I30 | **NO** |
| G743 full normalization compensation independently reconstructed | **NO / candidate only here** |
| pair-trace endpoint `P^(-1/2-2delta)` known | **NO / OPEN** |
| top-scale ideal `r` gain leaves `P^(2delta)` transverse gain | **YES / exact exponent ledger** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

The G744 skew-period suggestion can be made exact without paying the gcd.

The key repair is not an ad hoc congruence split. It is the transverse Bezout coordinate (2.3), which turns the proportionality parameter into a Fourier mode, followed by the norm-one local projector (3.1). This gives the exact physical source indices

\[
(w_+k,w_-k)
\]

with one count and factors prime by prime.

The same construction fits a genuinely nonseparable pair pre-trace in which the DFI residue is kept as the low-rank test (6.1) and positivity is introduced only by the convolution square (6.3). The resulting geometric side keeps the full `r,r',d,k,ell` correlation instead of destroying it by separate one-spectrum majorants.

That is a real structural advance, but the analytic wall is now explicit rather than removed. The successor theorem must extract

\[
P^{1/2+2\delta}
\]

from this positive pair trace. Even ideal top-scale DFI-channel orthogonality accounts for only `P^(1/2)`; a further `P^(2delta)` common-`k`/transverse gain is still required.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
