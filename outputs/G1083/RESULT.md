# G1083 RESULT — prime-product-sensitive unfolded M1 relative trace

Date: 2026-09-02 (+08:00)  
Durable child: `goldbach-g1083-260901`  
Logical session: `s_452f571e0ce19304b011c713`

## Verdict

\[
\boxed{\textbf{EXACT REPAIR OF THE PP-RT THEOREM INTERFACE / NO FIXED }K\textbf{ POWER PROVED}}
\]

G1083 does not prove the missing M1 fixed-power estimate. It does make the G1019 prime-product-sensitive relative-trace target promotion-safe against the binding G1016 two-delta transfer warning and against the all-sector circle geometry.

The main conclusions are:

1. **The theorem cannot start from a shellwise on-shell positive-density coefficient.** In the exact G736 two-delta chronology the semiprime values and common quotient are independently unfolded, and the two physical equations
   \[
   E_i:=X_i-q_i r_0=0,
   \qquad X_i:=a_0b_i-N_0,
   \tag{0.1}
   \]
   are restored only after the complete two-delta expansion is recombined. G1016 proves that the physical scale `ARK^2` is not an inherited positive envelope for arbitrary transformed shells.

2. **There is nevertheless an exact all-sector local relative trace before recombination.** For every fixed unfolded state and arbitrary circle moduli `c_1,c_2`, finite Fourier summation of the two primitive circle numerators followed by one-dimensional Poisson gives
   \[
   \boxed{
   \mathcal T_{c_1,c_2}(X_1,X_2)
   =\sum_{x\in\mathbf Z}W(x/R)
   c_{c_1}(X_1-q_1x)c_{c_2}(X_2-q_2x),
   }
   \tag{0.2}
   \]
   where `c_m(n)` is the Ramanujan sum. This is an exact identity on the **unfolded** state space and requires no favorable coprimality.

3. **The distinguished `x=r_0` term retains the two delta defects.** From (0.1)--(0.2),
   \[
   \boxed{
   \mathcal I_X
   =W(r_0/R)c_{c_1}(E_1)c_{c_2}(E_2).
   }
   \tag{0.3}
   \]
   Only after both physical equations are imposed does this become
   \[
   W(r_0/R)\phi(c_1)\phi(c_2).
   \tag{0.4}
   \]
   Thus `phi(c_1)phi(c_2)` is a correct **on-shell identity coefficient**, not a universal positive baseline for the independently unfolded packet.

4. **The actual all-sector shell is two-dimensional.** Opening both Ramanujan sums gives the exact double-divisor transform
   \[
   \boxed{
   \begin{aligned}
   \mathcal T_{c_1,c_2}(X_1,X_2)
   ={}&C
   \sum_{d_1\mid c_1}\sum_{d_2\mid c_2}
   \frac{\mu(d_1)\mu(d_2)}{d_1d_2}\\
   &\times
   \sum_x W(x/R)
   1_{\,c_1/d_1\mid X_1-q_1x}
   1_{\,c_2/d_2\mid X_2-q_2x},
   \end{aligned}}
   \qquad C=c_1c_2.
   \tag{0.5}
   \]
   On the favorable sector `(c_1,c_2)=1`, the map `(d_1,d_2)\mapsto d_1d_2` is a bijection onto `d|C` and the coefficient collapses to `mu(d)/d`, recovering the old one-divisor shell. In general it does not.

5. **Shared circle primes give an exact non-collapse obstruction.** If `c_1=c_2=p` is prime, the four double-shell coefficients are
   \[
   1,\qquad -\frac1p,\qquad -\frac1p,\qquad \frac1{p^2}
   \tag{0.6}
   \]
   for `(d_1,d_2)=(1,1),(p,1),(1,p),(p,p)`. The two middle states have the same product `d_1d_2=p` but are different congruence conditions and together have coefficient `-2/p`, not `mu(p)/p=-1/p`. Hence an all-sector low shell cannot honestly be represented by one scalar Möbius divisor without extra structure.

6. **There is a natural exact product-low extension of the favorable cutoff, but its Euler completion is on-shell only.** Put `Y=K^eta` and define
   \[
   \boxed{
   D_Y(c_1,c_2)
   :=\sum_{\substack{d_1\mid c_1,\ d_2\mid c_2\\d_1d_2<Y}}
   \frac{\mu(d_1)\mu(d_2)}{d_1d_2}.
   }
   \tag{0.7}
   \]
   When `(c_1,c_2)=1`, this is exactly the old favorable truncation `sum_{d|C,d<Y}mu(d)/d`. On the physical identity `E_1=E_2=0,x=r_0`,
   \[
   \boxed{
   D_Y(c_1,c_2)
   =\frac{\phi(c_1)}{c_1}\frac{\phi(c_2)}{c_2}
   +O\!\left(\frac{\tau(c_1)\tau(c_2)}Y\right)
   =\frac{\phi(c_1)}{c_1}\frac{\phi(c_2)}{c_2}
   +K^{-\eta+o(1)}.
   }
   \tag{0.8}
   \]
   But on a general unfolded state the same double shell carries the defect selectors
   \[
   c_i/d_i\mid E_i+q_i(r_0-x),
   \tag{0.9}
   \]
   so (0.8) cannot be substituted shellwise before the two deltas have been recombined.

7. **The G1019 Mertens-safe coefficient restriction remains necessary and becomes more precise.** After the independently physical G1020 square-support deletion, define the literal distinct-prime semiprime profile
   \[
   \beta_K^{\ne}(n)
   =\sum_{\substack{pt=n\\p\ne t}}
   \omega_P(p)\omega_T(t),
   \qquad
   \gamma_K:=\beta_K^{\ne}-\lambda_K.
   \tag{0.10}
   \]
   The theorem must retain
   \[
   \boxed{
   \mu(q_1)\mu(q_2)
   \gamma_K(b_1)\overline{\gamma_K(b_2)}
   }
   \tag{0.11}
   \]
   as a coherent coefficient through the relative trace. It may not first replace the two `gamma_K` factors by arbitrary centered Hilbert arrays.

8. **The zero/one/two semiprime insertion levels cannot be separated before the gain.** Exactly,
   \[
   \begin{aligned}
   \gamma_1\overline{\gamma_2}
   ={}&\beta_1^{\ne}\overline{\beta_2^{\ne}}
   -\overline{\lambda_2}\beta_1^{\ne}
   -\lambda_1\overline{\beta_2^{\ne}}
   +\lambda_1\overline{\lambda_2}.
   \end{aligned}
   \tag{0.12}
   \]
   Bounding these four levels separately recreates the raw scalar Möbius pair in the last term. Frozen G841/G1019 prove that a generic fixed-`K`-power theorem for that scalar affine-Möbius channel, with its natural dyadic uniformity, forces fixed-power Mertens cancellation and a fixed zero-free strip for `zeta`.

9. **G1020's parity-preserving cross-product coordinate is valid only on actual insertion levels.** For distinct actual semiprimes `b_i=p_it_i`, the frozen own/cross-unit packet gives
   \[
   x_1=q_2b_1,\qquad x_2=q_1b_2,
   \qquad x_1-x_2=N_0\Delta,
   \tag{0.13}
   \]
   and `mu(x_1)mu(x_2)=mu(q_1)mu(q_2)`. This is a useful coordinate for the two-insertion term, but there is no corresponding semiprime factor on the one- or zero-insertion counterterms. It therefore cannot replace the coherent coefficient (0.11).

10. **The promotion-safe successor is an unfolded prime-product relative trace, not a generic centered-coefficient theorem.** Let `mathscr U` be the exact G736 independently unfolded state space, and retain the exact normalized two-Heath-Brown-delta weights, common one-count, all gcd/localizer states and every still-live kappa/root-number/Buchstab sign. For an explicitly declared all-sector double-shell selector `mathscr L_X` — in particular the product-low selector `d_1d_2<Y` — define the corresponding exact kernel from (0.5). A sufficient low-shell theorem is, for some fixed `delta>0`,
   \[
   \boxed{
   \left|
   \sum_{X\in\mathscr U}
   \Xi_X\mu(q_{1,X})\mu(q_{2,X})
   \gamma_K(b_{1,X})\overline{\gamma_K(b_{2,X})}
   \mathcal R^{\mathscr L}_{X}
   \right|
   \ll
   A R K^{2-\delta}N^{o(1)}.
   }
   \tag{0.14}
   \]
   Here `Xi_X` is not an arbitrary coefficient: it denotes the literal inherited normalized physical/delta/localizer data, and `mathcal R_X^L` is the exact double-shell Ramanujan kernel before two-delta recombination.

11. **Because the aggregate high-shell transfer is itself still open after G1016, the cleanest single sufficient theorem is the full-kernel version of (0.14).** Replace `mathcal R_X^L` by the complete all-sector kernel (0.2), with every exact circle/delta normalization retained. This avoids first splitting a transformed kernel and then trying to recover physical one-count through positivity. It is stronger than a low-shell theorem but is currently the weakest single theorem which simultaneously avoids the G1016 transfer gap and the G841 scalar-Mertens substitution.

No such fixed-power theorem is proved in G1083.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and scope

G1083 is not STRICT BLIND. The target `N` is one fixed adversarial sufficiently large even integer throughout; no target averaging is used.

The following positive project inputs were read-only and matched their `RESULT.sha256` sidecars at the G1083 gate:

```text
584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36  G563
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  G736
2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b  G841
278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e  G956
89455220c28f216b87849f4989eb9f89be303fac41f4b4f117ffdd3ace7181fa  G1016
 dcF11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f  G1018
13758a89e846565f65adafff6e891692e3c360124c07e3df0f309ed6fac2bb86  G1019
810d7d6cf67736884a55579c2806b57688dd610f6ab801085e5694204481da34  G1020
```

The G1018 hash above is case-insensitive; its exact lowercase value is
`dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f`.

G1018 is used only for the exact local all-sector transform, which is independently rederived in Section 3. Its claimed aggregate `Q^{-1}` physical off-identity deletion is **not** used.

Current Wave38 G1078 existed during G1083 as a writable RESULT with no sidecar. It was read only as an unfinished navigation lead and is excluded from every positive inference. G1079--G1082 had no RESULT at the dependency gate.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:
`8f980f08e7fe4a63d44d406810487503a0bd9b4aa4a20d568744f4d1cc353a26`.

---

## 2. Binding chronology: the relative trace lives on the unfolded two-delta space

Frozen G736 begins with the hostile-certified M1 affine geometry

\[
q_j=q_0+a_0j,
\qquad
B_j=B_0+c_0j,
\qquad
b_{j,k}=B_j+q_jk,
\qquad
 a_0B_0-q_0c_0=N_0.
\tag{2.1}
\]

For a common physical `k`, put

\[
r_0=c_0+a_0k.
\tag{2.2}
\]

The two physical equations are

\[
E_i:=a_0b_i-q_ir_0-N_0=0.
\tag{2.3}
\]

Equivalently, with

\[
X_i:=a_0b_i-N_0,
\tag{2.4}
\]

one has `E_i=X_i-q_i r_0`.

G736 unfolds `b_1,b_2,r_0` independently and inserts two exact delta symbols. Before their complete recombination the transformed state space therefore contains many states with `E_i != 0`. The exact complete two-delta expansion restores the original common physical one-count, but G1016 proves that this is a cancellation/recombination statement and not a positive shellwise envelope.

This is the first correction to the original G1019 theorem interface: a theorem written only after substituting `E_1=E_2=0` is not by itself a theorem for a transformed shell unless a separate transfer result is supplied.

The strict-M1 maintained physical scale is

\[
A R K^2N^{o(1)}.
\tag{2.5}
\]

Frozen G736 also proves the exact critical scale identity: separate square-root cancellation in the two semiprime slots, the two row/Möbius slots and the common-quotient Poisson direction merely pays the density of the two physical delta constraints. Thus a successful PP-RT theorem must be genuinely joint; a sequence of independent positive `L^2` bounds has no spare fixed `K` power.

---

## 3. Independent all-sector finite-Fourier/Ramanujan reconstruction

This section rederives the exact local transform rather than importing any physical deletion claim.

For fixed unfolded outer data and fixed circle moduli `c_1,c_2`, let

\[
C=c_1c_2.
\]

After common-`r_0` Poisson, the circle numerator relation is periodic modulo `C`. Define

\[
F(n)
:=
\sum_{\substack{h_1(c_1)^*,\ h_2(c_2)^*\\
 h_1q_1c_2-h_2q_2c_1\equiv n\;(C)}}
 e_{c_1}(h_1X_1)e_{c_2}(-h_2X_2).
\tag{3.1}
\]

For `a mod C`, finite Fourier gives

\[
\begin{aligned}
\frac1C\sum_{n(C)}F(n)e_C(an)
={}&\frac1C
\sum_{h_1(c_1)^*}e_{c_1}(h_1(X_1+a q_1))\\
&\times
\sum_{h_2(c_2)^*}e_{c_2}(-h_2(X_2+a q_2))\\
={}&\frac1C
c_{c_1}(X_1+a q_1)c_{c_2}(X_2+a q_2).
\end{aligned}
\tag{3.2}
\]

No gcd assumption on `c_1,c_2,q_1,q_2` is used.

Fourier inversion in the periodic residue and ordinary one-dimensional Poisson in the common quotient then gives exactly

\[
\mathcal T_{c_1,c_2}(X_1,X_2)
=\sum_{x\in\mathbf Z}W(x/R)
 c_{c_1}(X_1-q_1x)c_{c_2}(X_2-q_2x).
\tag{3.3}
\]

This is (0.2). It is an equality of the full local circle packet for one unfolded outer state. Therefore deriving it before physical recombination is legal; what requires care is any later positive decomposition of its terms.

**Classification:** `proved_lemma / exact finite Fourier + Poisson identity`.

---

## 4. Exact defect guardrail at the geometric identity

Substitute

\[
X_i=E_i+q_ir_0
\tag{4.1}
\]

into (3.3):

\[
\mathcal T_{c_1,c_2}
=\sum_xW(x/R)
 c_{c_1}(E_1+q_1(r_0-x))
 c_{c_2}(E_2+q_2(r_0-x)).
\tag{4.2}
\]

At `x=r_0`,

\[
\boxed{
\mathcal I_X
=W(r_0/R)c_{c_1}(E_1)c_{c_2}(E_2).
}
\tag{4.3}
\]

Since

\[
c_c(0)=\phi(c),
\tag{4.4}
\]

one recovers (0.4) when `E_1=E_2=0`.

For `E != 0`, the Ramanujan value can have either sign and is generally much smaller than `phi(c)`. Thus the positive local density is a property of the physical identity orbit, not a coefficient which may be inserted on every unfolded state.

This proves directly, without using the unfinished G1078 result, the chronology correction required by G1016.

**Classification:** `proved exact lemma`.

---

## 5. Exact all-sector double-shell theorem

Use the exact Ramanujan identity

\[
\boxed{
 c_c(n)
 =c\sum_{\substack{d\mid c\\c/d\mid n}}
 \frac{\mu(d)}d.
}
\tag{5.1}
\]

Insert (5.1) twice into (3.3). This gives

\[
\begin{aligned}
\mathcal T_{c_1,c_2}
={}&C
\sum_{d_1\mid c_1}\sum_{d_2\mid c_2}
\frac{\mu(d_1)\mu(d_2)}{d_1d_2}\\
&\times
\sum_xW(x/R)
1_{c_1/d_1\mid X_1-q_1x}
1_{c_2/d_2\mid X_2-q_2x}.
\end{aligned}
\tag{5.2}
\]

This is an exact identity on every favorable or non-favorable circle sector.

### 5.1 Favorable collapse

If `(c_1,c_2)=1`, every divisor `d|C` has a unique factorization

\[
d=d_1d_2,
\qquad d_i\mid c_i.
\]

Moreover `(d_1,d_2)=1`, so

\[
\frac{\mu(d_1)\mu(d_2)}{d_1d_2}
=\frac{\mu(d)}d.
\tag{5.3}
\]

With the favorable unit conditions on `q_i`, the two congruences also merge by CRT. Hence (5.2) specializes exactly to the one-divisor primitive shell used upstream.

### 5.2 Shared-prime obstruction

If `p|c_1` and `p|c_2`, the map `(d_1,d_2)\mapsto d_1d_2` is not injective. For the minimal example `c_1=c_2=p`, the states `(p,1)` and `(1,p)` are different congruence restrictions but both have product `p`; their combined coefficient is `-2/p`.

Therefore a theorem which simply writes the all-sector packet as

\[
\sum_{d\mid C}\frac{\mu(d)}d(\cdots)
\]

has silently lost state information outside the favorable coprime sector.

**Classification:** `proved exact structural obstruction`.

---

## 6. Product-low double shell and on-shell Euler completion

To retain compatibility with the old favorable cutoff, define

\[
Y:=K^\eta
\tag{6.1}
\]

and select

\[
d_1d_2<Y.
\tag{6.2}
\]

On the favorable coprime sector, (6.2) is exactly `d<Y` after `d=d_1d_2`. Thus it is a natural all-sector extension, although it remains a two-dimensional shell rather than a new scalar Möbius variable.

At the physical geometric identity `E_1=E_2=0,x=r_0`, every congruence in (5.2) is satisfied. The normalized double-shell coefficient is therefore exactly (0.7).

The complete unrestricted double sum factors:

\[
\sum_{d_1\mid c_1}\sum_{d_2\mid c_2}
\frac{\mu(d_1)\mu(d_2)}{d_1d_2}
=
\frac{\phi(c_1)}{c_1}
\frac{\phi(c_2)}{c_2}.
\tag{6.3}
\]

For every omitted pair `d_1d_2>=Y`,

\[
\frac1{d_1d_2}\le\frac1Y.
\]

There are at most `tau(c_1)tau(c_2)` pairs, hence

\[
\boxed{
\left|
D_Y(c_1,c_2)
-\frac{\phi(c_1)}{c_1}\frac{\phi(c_2)}{c_2}
\right|
\le
\frac{\tau(c_1)\tau(c_2)}Y.
}
\tag{6.4}
\]

On compact strict M1 fixed-power cells, `c_i=N^{O(1)}` and `K=N^{kappa+o(1)}` with fixed positive `kappa`, so

\[
\tau(c_1)\tau(c_2)=K^{o(1)}.
\tag{6.5}
\]

This proves (0.8).

The scope restriction is essential. On a general unfolded state, the product-low term at `x=r_0` is instead

\[
\sum_{\substack{d_1\mid c_1,d_2\mid c_2\\d_1d_2<Y}}
\frac{\mu(d_1)\mu(d_2)}{d_1d_2}
1_{c_1/d_1\mid E_1}
1_{c_2/d_2\mid E_2},
\tag{6.6}
\]

and the other `x` values contain the shifted defects in (0.9). There is no statewise reduction of (6.6) to the positive density (6.3).

Thus G956's Euler-density insight has a correct all-sector extension **on physical identity support**, but G1016 blocks promoting that local on-shell identity into a shellwise aggregate theorem by triangle inequality.

**Classification:** `proved local/on-shell Euler completion + exact transfer guardrail`.

---

## 7. Literal prime-product coefficient after the physical square deletion

Frozen G1020 proves directly on the physical affine row that the internal repeated-prime semiprime layer `p=t` is fixed-power sparse. G1083 uses only that source-free physical support deletion and its exact parity lemma; it does not use G1020's older reliance on the aggregate all-sector `Q^{-1}` claim.

Write

\[
\beta_K(n)
=\sum_{pt=n}\omega_P(p)\omega_T(t).
\tag{7.1}
\]

After deleting the repeated-prime component before the two-delta transformation, define

\[
\beta_K^{\ne}(n)
=\sum_{\substack{pt=n\\p\ne t}}
\omega_P(p)\omega_T(t),
\qquad
\gamma_K(n)=\beta_K^{\ne}(n)-\lambda_K(n).
\tag{7.2}
\]

The remaining coefficient is

\[
\mu(q_1)\mu(q_2)
\gamma_K(b_1)\overline{\gamma_K(b_2)}.
\tag{7.3}
\]

The point of writing (7.2) literally is theorem-class restriction. The proof is allowed to exploit:

- that the actual insertions are products of two primes in the certified physical windows;
- the prescribed smooth/prime weights;
- the common affine row and exact fixed-target equations;
- the fact that the two centered factors are the same physical profile family;
- the exact counterterm `lambda_K` dictated by that physical construction.

A theorem uniform over arbitrary mean-zero arrays has forgotten precisely the structure G1019 showed to be necessary.

---

## 8. Coherent insertion covariance and the Mertens guardrail

Expand only as an identity, not as a positive estimate:

\[
\begin{aligned}
\gamma_1\overline{\gamma_2}
={}&\beta_1^{\ne}\overline{\beta_2^{\ne}}
-\overline{\lambda_2}\beta_1^{\ne}
-\lambda_1\overline{\beta_2^{\ne}}
+\lambda_1\overline{\lambda_2}.
\end{aligned}
\tag{8.1}
\]

These are the two-, one-, one-, and zero-semiprime insertion levels of one coherent centered profile.

If a proof applies triangle inequality to (8.1) before obtaining its saving, the zero-insertion term contains

\[
\mu(q_1)\mu(q_2)\lambda_1\overline{\lambda_2}.
\tag{8.2}
\]

Frozen G841 supplies an exact Ramanujan/Fourier lower channel showing that a generic fixed-power theorem for the raw affine Möbius family already controls a power smoothed Mertens sum; under the explicitly stated natural dyadic-window uniformity it forces a fixed zero-free strip for `zeta`. Frozen G1019 independently proves that mere ambient centering does not remove this channel because one can construct centered bounded low-energy arrays which equal one on the complete sparse physical row.

Therefore a G1083 theorem is called **Mertens-safe** only in the following precise limited sense:

- its admissible coefficient class is the literal physical prime-product convolution (7.2) with its exact counterterm;
- arbitrary centered arrays and scalar replacements are not legal inputs;
- the gain is obtained on the coherent product (7.3), before (8.1) is estimated term-by-term.

This blocks the **known formal G841/G1019 scalar substitution**. It is not a claim that a future PP-RT theorem could have no other deep consequence for Möbius or zeta.

**Classification:** `exact theorem-interface restriction; analytic saving open`.

---

## 9. Parity-preserving cross-products are a subcoordinate, not the full theorem

For an actual distinct-semiprime insertion on both sides, frozen G1020 gives

\[
b_i=p_it_i,
\qquad p_i\ne t_i,
\qquad \mu(b_i)=+1,
\tag{9.1}
\]

and on the own/cross-unit no-shared-prime packet

\[
x_1=q_2b_1,
\qquad x_2=q_1b_2,
\tag{9.2}
\]

with

\[
x_1-x_2=N_0\Delta,
\qquad
(x_1,x_2)=(q_1,q_2),
\qquad
\mu(x_1)\mu(x_2)=\mu(q_1)\mu(q_2).
\tag{9.3}
\]

This is exact and may be exploited inside the two-insertion term.

However:

1. the one-insertion terms have a semiprime on only one side;
2. the zero-insertion term has none;
3. in the unfolded two-delta trace, the physical shift relation arises only on the recombined physical support.

Hence there is no single crossed-product substitution that parameterizes the entire centered bracket while respecting the G1016 chronology. Using (9.2) on the two-insertion term and then treating the counterterms separately is exactly the forbidden route back to (8.2).

The cross-product normal form is therefore a **local arithmetic coordinate inside PP-RT**, not a replacement for PP-RT.

---

## 10. Promotion-safe theorem targets

Let `mathscr U` denote the exact independently unfolded G736 state space after all already-certified physical restrictions but before imposing `E_1=E_2=0`. Let

\[
a_X
:=\mu(q_{1,X})\mu(q_{2,X})
\gamma_K(b_{1,X})\overline{\gamma_K(b_{2,X})}
\Xi_X,
\tag{10.1}
\]

where `Xi_X` means only the **literal inherited** one-count labels, normalized smooth localizers, gcd/excess/projector data and still-live kappa/root-number/Buchstab factors. It is not an arbitrary coefficient sequence.

For fixed `X,c_1,c_2`, let `mathcal H_X(c_1,c_2)` denote the exact normalized weight coming from the two Heath-Brown delta kernels and the legal circle/localizer amplitudes. No `Q^4` or `ARK^2` normalization is inserted by hand.

### Target A — exact product-low all-sector UPP-RT

Put `Y=K^eta` and define

\[
\begin{aligned}
\mathcal R^{<Y}_X(c_1,c_2)
:={}&C
\sum_{\substack{d_1\mid c_1,d_2\mid c_2\\d_1d_2<Y}}
\frac{\mu(d_1)\mu(d_2)}{d_1d_2}\\
&\times\sum_xW_X(x/R)
1_{c_1/d_1\mid X_{1,X}-q_{1,X}x}
1_{c_2/d_2\mid X_{2,X}-q_{2,X}x}.
\end{aligned}
\tag{10.2}
\]

A promotion-safe low-shell theorem is: for some fixed `delta>0`,

\[
\boxed{
\left|
\sum_{X\in\mathscr U}a_X
\sum_{c_1,c_2}\mathcal H_X(c_1,c_2)
\mathcal R^{<Y}_X(c_1,c_2)
\right|
\ll A R K^{2-\delta}N^{o(1)}.
}
\tag{10.3}
\]

Every displayed arithmetic structure remains linear until the gain is obtained. No on-shell substitution is made before the theorem.

Equation (10.3) is the repaired G1019 PP-RT for the actual all-sector low shell.

### Target B — full-kernel UPP-RT

Define

\[
\mathcal R_X(c_1,c_2)
:=\sum_xW_X(x/R)
 c_{c_1}(X_{1,X}-q_{1,X}x)
 c_{c_2}(X_{2,X}-q_{2,X}x).
\tag{10.4}
\]

Prove

\[
\boxed{
\left|
\sum_{X\in\mathscr U}a_X
\sum_{c_1,c_2}\mathcal H_X(c_1,c_2)
\mathcal R_X(c_1,c_2)
\right|
\ll A R K^{2-\delta}N^{o(1)}.
}
\tag{10.5}
\]

This is stronger analytically than (10.3), but it is the weakest **single** theorem currently sufficient to bypass both unresolved transfer issues at once: it does not first split high/low shells and does not first impose the physical delta support. Since the complete circle/delta transform is an exact identity, no shellwise positive transfer is needed after (10.5).

### If one insists on Target A only

Then one additionally needs an independent aggregate theorem for the complementary exact double-shell family `d_1d_2>=Y`, on the full unfolded state space, strong enough to leave a fixed `K` power. The local pointwise shell ratios from G1016/G956 are not that theorem.

Thus the current theorem frontier is not simply “prove the local-density four-structure covariance.” It is:

\[
\boxed{
\text{joint unfolded two-delta transfer} + \text{literal prime-product coherent covariance},
}
\tag{10.6}
\]

or one full-kernel theorem which performs both tasks simultaneously.

---

## 11. Current theorem-interface search

No external analytic theorem is used positively in any new G1083 lemma; Sections 3--9 are finite Fourier/Poisson, divisor, Möbius and support algebra on frozen project inputs. Therefore no new literature theorem is load-bearing for the positive claims.

A current source check was nevertheless made to test whether (10.3) or (10.5) is already a black-box instance of recent technology.

### Blomer--Pascadi 2026

Direct primary PDF cached under `outputs/G1083/sources/`:

```text
d2e5b377f427390e55b8b24917bc9712c220f037bfec295ccae882d1a6c76f5a  blomer_pascadi_2607.24311.pdf
e0c290269a606476528f78a48886102a6353b35cb7c4dda1ec1bea28efe253df  blomer_pascadi_2607.24311.txt
```

Theorem 1.1 accepts one modulus `c`, two complex coefficient sequences `alpha_m,beta_n`, and one Kloosterman kernel `S(am,n;c)`; in the critical square-root range it saves `c^{-1/32+o(1)}`. The theorem is valid for arbitrary moduli and is very strong, but the G1083 packet has two moving circle moduli, an exact common-quotient/delta weight, two Möbius coefficient families and two coherent centered prime-product profiles. Reducing to two arbitrary arrays by Cauchy would spend precisely the covariance the target must preserve. No literal attachment is obtained.

### Other current near matches

- Pascadi's 2025 non-abelian amplification theorem is again a bilinear Type-II Kloosterman theorem for composite moduli, not the four-structure two-delta packet.
- Lichtman's shifted-prime Möbius result proves the fixed-shift conjecture only **on average over shifts** in the stated range, whereas G1083 has one fixed adversarial target/affine shift and cannot substitute shift averaging.
- Current GL(3)/GL(2) spectral reciprocity frameworks, including Yang 2025, do not present a theorem with the literal two moving circle moduli and four physical arithmetic coefficient slots of (10.5).

These are no-match comparisons, not impossibility statements. G1083 does not claim that a new specialization or a future relative-trace theorem cannot solve (10.5).

---

## 12. Diagnostics

`outputs/G1083/CHECKER.py` is stdlib-only. It verifies finite instances of:

1. the Ramanujan divisor identity (5.1);
2. the exact all-sector double-shell equality (5.2);
3. the defect guardrail `x=r_0 -> c_{c_i}(E_i)`, including on-shell `c_c(0)=phi(c)`;
4. favorable coprime collapse `(d_1,d_2)<->d_1d_2`;
5. the shared-prime non-collapse witness;
6. the product-low on-shell Euler completion and elementary `tau(c_1)tau(c_2)/Y` tail bound;
7. coherent centering algebra;
8. parity preservation under insertion of a distinct squarefree semiprime.

Recorded output:

```text
ramanujan_divisor_identity=PASS 2349
all_sector_double_shell=PASS 1200
identity_term_defect_guardrail=PASS 450
favorable_single_shell_collapse=PASS 1319
shared_prime_two_dimensional_shell=PASS
product_low_identity_completion=PASS 2646
coherent_centering=PASS 5000
semiprime_insertion_parity=PASS 3748
G1083_DIAGNOSTICS_PASS
```

The checker is diagnostic only. It proves no infinite analytic cancellation estimate.

---

## 13. Claim ledger

| Claim | G1083 status |
|---|---|
| fixed adversarial target `N`; no target averaging | **PRESERVED** |
| G736 two-delta unfolded chronology | **frozen input** |
| physical `ARK^2` is a shellwise positive envelope | **NO; frozen G1016 refutes this input claim** |
| all-sector Ramanujan transform (3.3) | **PROVED exact / independently reconstructed** |
| arbitrary unfolded `x=r0` term equals `phi(c1)phi(c2)` | **NO** |
| arbitrary unfolded `x=r0` term equals `c_{c1}(E1)c_{c2}(E2)` | **PROVED exact** |
| on-shell identity coefficient is `phi(c1)phi(c2)` | **PROVED exact** |
| all-sector shell is one scalar Möbius divisor | **NO** |
| exact all-sector double shell `(d1,d2)` | **PROVED** |
| favorable coprime double shell collapses to old single `d` | **PROVED** |
| shared circle prime prevents single-shell identification | **PROVED exact witness** |
| product-low `d1d2<K^eta` extends favorable old low shell | **PROVED exact definition/equivalence on favorable sector** |
| product-low on-shell coefficient completes to product Euler density with `K^-eta+o(1)` tail | **PROVED** |
| this on-shell Euler completion automatically transfers shellwise to unfolded aggregate | **NO / G1016 transfer gap** |
| G1020 repeated-prime semiprime layer | **frozen physical component deletion used before unfolding** |
| arbitrary centered arrays are admissible PP-RT coefficients | **NO / G1019 Mertens witness** |
| coherent literal prime-product centering is required | **YES / theorem-interface necessity** |
| splitting zero/one/two insertion levels before gain is safe | **NO; recreates scalar Möbius term** |
| crossed products parameterize the full centered bracket | **NO; actual-insertion subcoordinate only** |
| repaired low-shell UPP-RT (10.3) | **OPEN theorem target** |
| full-kernel UPP-RT (10.5) | **OPEN theorem target / cleanest single sufficient theorem** |
| Blomer--Pascadi 2026 black-box closes UPP-RT | **NO DIRECT MATCH** |
| fixed `K^-delta` gain proved by G1083 | **NO** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G1083 repairs the PP-RT target in the two places where the Wave37 shorthand was too compressed.

First, **all-sector low shell is not one Möbius divisor**. The exact Ramanujan trace is a double shell `(d_1,d_2)`. Favorable coprime circles collapse it to the familiar one-divisor coefficient, but shared circle primes make that collapse false. The natural product cutoff `d_1d_2<K^eta` does recover the expected product Euler density on the exact physical identity with a `K^{-eta+o(1)}` tail.

Second, **that physical Euler density cannot be inserted before the two deltas have recombined**. On the unfolded state the geometric identity carries `c_{c_1}(E_1)c_{c_2}(E_2)`, and G1016 forbids restoring the physical one-count after shellwise positivity without a new aggregate transfer theorem.

The resulting theorem target is therefore an **unfolded prime-product-sensitive relative trace**. It keeps the exact two-delta/Ramanujan kernel, both physical Möbius signs, both literal centered prime-product profiles and all one-count/localizer/root-number data coherent until the fixed `K` power is produced. This coefficient restriction blocks the known G841/G1019 scalar-Mertens substitution; splitting the centered insertion levels would immediately reopen it.

No current audited bilinear Kloosterman or spectral-reciprocity theorem accepts this full interface, and G1083 proves no new analytic power estimate.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
