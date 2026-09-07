# G1020 RESULT — M1 wildcard final-core attack

Date: 2026-09-01
Durable logical session: `s_63364c87fba0a829762f23f9`
Durable child: `goldbach-g1020-260901`

## Verdict

\[
\boxed{\textbf{NEW FIXED-POWER DELETION OF THE INTERNAL SEMIPRIME-SQUARE LAYER}}
\]

and

\[
\boxed{\textbf{EXACT PARITY-PRESERVING CROSS-PRODUCT NORMAL FORM FOR THE DISTINCT-SEMIPRIME CORE}}
\]

but

\[
\boxed{\textbf{NO COMPLETE }K^{-\delta}\textbf{ OR LOGARITHMIC SAVING FOR THE FINAL FOUR-STRUCTURE COVARIANCE.}}
\]

G1020 attacks the low-shell M1 endpoint after the frozen Wave37 refinements G1017--G1019.

The maintained all-sector identity/local-density core is, schematically,

\[
\mathcal S_{\rm loc}
=
\sum_X
\rho_X\Omega_X
\mu(q_{1,X})\mu(q_{2,X})
\beta_K^\circ(b_{1,X})
\overline{\beta_K^\circ(b_{2,X})},
\tag{1020.1}
\]

where

\[
\rho_X
=
\frac{\varphi(c_{1,X})}{c_{1,X}}
\frac{\varphi(c_{2,X})}{c_{2,X}},
\qquad 0<\rho_X\le1,
\tag{1020.2}
\]

and every state satisfies the exact affine identities

\[
q_2=q_1+a\Delta,
\qquad
b_2=b_1+r\Delta,
\qquad
ab_1-q_1r=N_0,
\tag{1020.3}
\]

hence

\[
q_2b_1-q_1b_2=N_0\Delta.
\tag{1020.4}
\]

`Omega_X` retains the exact common one-count, circle/delta normalization, smooth/gcd/separation localizers and every kappa/root-number or other sign still legally live. The target `N` is fixed and adversarial throughout. The inherited trivial scale is

\[
\boxed{ARK^2N^{o(1)}}.
\tag{1020.5}
\]

The new G1020 progress is as follows.

1. The internal semiprime collision `p=t` inside the true coefficient
   \[
   \beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_T(t)
   \]
   is now proved fixed-power negligible. On every physical affine row of length `J=K^{1+o(1)}`, the number of indices for which `b_j` is a perfect square is at most
   \[
   J^{1/2}N^{o(1)}.
   \]
   Consequently every centered row-pair term containing at least one `p=t` contribution is
   \[
   \boxed{\ll ARK^{3/2+o(1)}},
   \tag{1020.6}
   \]
   a genuine `K^{-1/2+o(1)}` component gain over (1020.5).

2. After deleting that layer, every actual semiprime value appearing in the surviving physical coefficient is a product of two **distinct** primes and is therefore squarefree with Möbius value `+1`.

3. On the inherited own/cross-unit and no-shared-semiprime-prime packet, the actual--actual distinct-semiprime sector admits the exact cross-product variables
   \[
   \boxed{x_1:=q_2b_1,\qquad x_2:=q_1b_2.}
   \tag{1020.7}
   \]
   They satisfy
   \[
   \boxed{x_1-x_2=N_0\Delta,}
   \tag{1020.8}
   \]
   \[
   \boxed{(x_1,x_2)=(q_1,q_2)=:g,}
   \tag{1020.9}
   \]
   and, because each inserted semiprime has even Möbius parity,
   \[
   \boxed{\mu(x_1)=\mu(q_2),\qquad \mu(x_2)=\mu(q_1).}
   \tag{1020.10}
   \]
   Therefore
   \[
   \boxed{\mu(x_1)\mu(x_2)=\mu(q_1)\mu(q_2).}
   \tag{1020.11}
   \]
   This is an exact **parity-preserving cross-product normal form**.

4. The normal form is useful diagnostically but does not itself break the parity barrier. Absorbing a distinct semiprime into the opposite physical Möbius variable changes the arithmetic argument but leaves the Möbius sign exactly unchanged. Thus a putative wildcard proof cannot count cross-product fusion itself as new cancellation.

5. The centered coefficient still has to remain coherent. Writing
   \[
   \beta_K=\beta_K^{\ne}+\beta_K^{\square},
   \qquad
   \gamma_K:=\beta_K^{\ne}-\lambda_K,
   \tag{1020.12}
   \]
   gives the exact identity
   \[
   \beta_K^\circ=\gamma_K+\beta_K^{\square}.
   \tag{1020.13}
   \]
   After the square layer is deleted, the final core is governed by
   \[
   \mu(q_1)\mu(q_2)
   \gamma_K(b_1)\overline{\gamma_K(b_2)}.
   \tag{1020.14}
   \]
   Expanding `gamma_K=(beta_K^{ne}-lambda_K)` into its four scalar/semiprime insertion levels and estimating those levels separately recreates the raw `lambda_1 conjugate(lambda_2) mu(q_1)mu(q_2)` channel. Frozen G841/G1019 show why that generic scalar route is the fixed-power Mertens/zeta barrier. Therefore the zero-, one-, and two-semiprime insertion levels must remain coupled until the saving is obtained.

6. Combining frozen G1018 with the elementary local-prime truncation from G1017 also removes the former favorable-sector bookkeeping issue completely: for any fixed `theta>0`, the all-sector density (1020.2) may be replaced by
   \[
   \rho_X^{\le K^\theta}
   :=
   \prod_{i=1}^2
   \prod_{\substack{p\mid c_{i,X}\\p\le K^\theta}}
   \left(1-\frac1p\right)
   \tag{1020.15}
   \]
   at total cost
   \[
   \boxed{O(ARK^{2-\theta+o(1)})}.
   \tag{1020.16}
   \]
   Together with the frozen short-`Delta` deletion, the surviving packet may therefore be taken to have large row separation, only small local circle primes, low determinant/modulus excess, own/cross units, no shared physical semiprime prime, and now distinct internal semiprime primes as well.

The remaining theorem is consequently sharper than the raw G956 statement:

> **Parity-preserving semiprime-insertion covariance theorem.**  On the exact all-sector identity packet, prove a fixed `K` power for the coherent centered covariance (1020.14), without splitting the zero/one/two semiprime-insertion levels and without taking a positive norm that erases either physical Möbius factor or either centered semiprime factor. On the actual--actual level one may use the exact cross-product coordinates (1020.7)--(1020.11), but the theorem must couple that level to the one- and zero-insertion counterterms which implement centering.

G1020 does **not** prove this theorem. No external theorem is used positively in the new G1020 claims. The new positive content is elementary affine/divisor algebra and exact finite support counting, combined only with frozen/hash-valid project inputs.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen dependency gate and maintained frontier

G1020 is not a STRICT BLIND task. It used only frozen/read-only current-wave sibling finals and frozen ancestry as positive inputs or obstruction context.

At the G1020 dependency gate the relevant RESULT hashes were:

```text
584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36  outputs/G563/RESULT.md
69baab4badfb397505fef847c1f6ca8ac50b700b7bab03f5f78a9904e75c130e  outputs/G623/RESULT.md
54976b7e58c124baf65da0c4bb326d084aebfbeec4d75a7fb3c2040ea1157022  outputs/G678/RESULT.md
2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b  outputs/G841/RESULT.md
549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8  outputs/G842/RESULT.md
278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e  outputs/G956/RESULT.md
dc5d86b00a3027ddddb649877597f228b5ff3b067f58557d242b7d8cef1fafef  outputs/G1017/RESULT.md
dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f  outputs/G1018/RESULT.md
13758a89e846565f65adafff6e891692e3c360124c07e3df0f309ed6fac2bb86  outputs/G1019/RESULT.md
```

All nine files were read-only when checked.

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`873bbc4882462723637ae8e14a26edc97cf1c9c7d8d3b2562d6f3aa2ab7bd3c7`.

### Maintained inputs used

- G1018 removes the separate non-favorable-circle restoration gate: every non-identity circle descendant is fixed-power small after circle summation, and the surviving all-sector identity density is exactly (1020.2).
- G1017 removes high local-prime fluctuations and short row separations by fixed powers on the favorable packet; Section 5 below extends the local-prime truncation to the all-sector product density.
- G1019 proves that generic ambient centering or termwise expansion still contains the raw scalar Möbius/Mertens channel.
- G623 supplies the hostile-audited own/cross-unit cleanup, no-shared-semiprime-prime repair and the exact affine row counts.
- G678 supplies the low-gcd/low-excess determinant anatomy and the fact that the maintained hard packet has large separation, own/cross units and no shared physical semiprime prime.
- G563 explicitly records that the internal `p=t` semiprime collision had remained undeleted; G1020 closes that component.

No target average is introduced.

---

## 2. Exact internal-square decomposition

Write the true prime-window coefficient as

\[
\beta_K(n)
=
\sum_{pt=n}\omega_P(p)\omega_T(t).
\tag{1020.17}
\]

Separate the repeated-prime part

\[
\boxed{
\beta_K^{\square}(n)
:=
\sum_{\substack{p^2=n}}
\omega_P(p)\omega_T(p),
}
\tag{1020.18}
\]

and put

\[
\boxed{\beta_K^{\ne}:=\beta_K-\beta_K^{\square}.}
\tag{1020.19}
\]

The centered coefficient is

\[
\beta_K^\circ=\beta_K-\lambda_K.
\]

Define

\[
\gamma_K:=\beta_K^{\ne}-\lambda_K.
\tag{1020.20}
\]

Then exactly

\[
\boxed{\beta_K^\circ=\gamma_K+\beta_K^{\square}.}
\tag{1020.21}
\]

Hence for two rows

\[
\boxed{
\begin{aligned}
\beta_1^\circ\overline{\beta_2^\circ}
={}&
\gamma_1\overline{\gamma_2}
+\beta_1^{\square}\overline{\gamma_2}
+\gamma_1\overline{\beta_2^{\square}}
+\beta_1^{\square}\overline{\beta_2^{\square}}.
\end{aligned}}
\tag{1020.22}
\]

Every term other than the first is supported on at least one physical affine value which is a perfect square. This exact support split is compatible with scalar centering: the scalar `lambda_K` remains inside `gamma_K`; no centered subtraction is discarded.

**Classification:** `proved_lemma / exact algebra`.

---

## 3. New lemma: square values are sparse on an M1 affine row

Fix one primitive/gcd-descended physical row. In the notation of G623, on a fixed determinant gcd layer `e` the row length is

\[
J_e\asymp Ke,
\qquad e=K^{o(1)}
\tag{1020.23}
\]

on the hard collar. For fixed outer `(a_0,c_0,k)` the affine value is

\[
\boxed{b_j=b_*+r_*j}
\tag{1020.24}
\]

with nonzero integer step `r_*` of polynomial size in `N`.

Let

\[
\mathscr Q:=\{j\in I: b_j=y_j^2\text{ for some integer }y_j\}
\]

for an interval `I` of `J_e` consecutive row indices, and put `M=|mathscr Q|`.

### Lemma 3.1

Uniformly on every legal M1 row,

\[
\boxed{M\ll J_e^{1/2}N^{o(1)}.}
\tag{1020.25}
\]

### Proof

Take two distinct square hits `j_1<j_2`, put

\[
\Delta=j_2-j_1.
\]

Then

\[
\begin{aligned}
r_*\Delta
&=b_{j_2}-b_{j_1}\\
&=y_{j_2}^2-y_{j_1}^2\\
&=(y_{j_2}-y_{j_1})(y_{j_2}+y_{j_1}).
\end{aligned}
\tag{1020.26}
\]

For one fixed `Delta`, every square-hit pair therefore gives a factorization of the nonzero integer `r_*Delta`. The factor pair determines the two square roots by

\[
y_{j_2}=(v+u)/2,
\qquad
y_{j_1}=(v-u)/2.
\]

Thus the number of hit pairs at that separation is at most

\[
\tau(|r_*\Delta|).
\]

All legal `r_*Delta` are at most `N^{O(1)}`, so uniformly

\[
\tau(|r_*\Delta|)=N^{o(1)}.
\]

Summing over `1<=Delta<J_e`,

\[
\binom M2
\le
\sum_{1\le\Delta<J_e}\tau(|r_*\Delta|)
\ll J_eN^{o(1)}.
\tag{1020.27}
\]

This proves (1020.25).

No prime distribution theorem and no target average is used.

**Classification:** `proved_lemma`.

---

## 4. Fixed-power deletion of every term containing `p=t`

On a fixed `e` layer, G623's physical outer-state count is

\[
\ll \frac{AR}{e^2}N^{o(1)}.
\tag{1020.28}
\]

The unrestricted row-pair count is `J_e^2`, giving the critical scale

\[
\frac{AR}{e^2}(Ke)^2
=ARK^2.
\tag{1020.29}
\]

If at least one row entry belongs to `beta_K^square`, Lemma 3.1 gives at most

\[
M J_e
\ll J_e^{3/2}N^{o(1)}
\tag{1020.30}
\]

ordered pairs, up to an immaterial factor two for which side is square.

The true semiprime coefficient, its centered remainder and all inherited fixed-complexity weights are pointwise `N^{o(1)}` on the maintained packet. Therefore the complete `e`-layer contribution of the last three terms of (1020.22) is

\[
\ll
\frac{AR}{e^2}(Ke)^{3/2}N^{o(1)}
=
ARK^{3/2}e^{-1/2}N^{o(1)}.
\tag{1020.31}
\]

Restoring the subpower hard `e` family costs only `N^{o(1)}`. Hence

\[
\boxed{
\mathcal S_{p=t}
\ll ARK^{3/2+o(1)}.
}
\tag{1020.32}
\]

This is a full

\[
\boxed{K^{-1/2+o(1)}}
\]

component saving over the final M1 trivial scale.

The gain is support-theoretic and is obtained before any use of the physical Möbius signs. Once the square-support bound is taken, those signs are discarded for this component and are never reused.

If the `P` and `T` prime windows are disjoint, `beta_K^square` is already identically zero; (1020.32) is then vacuous but consistent.

**Classification:** `proved fixed-power component deletion`.

---

## 5. All-sector local-prime truncation

G1018 changes the favorable G956 density `phi(c_1c_2)/(c_1c_2)` into the exact all-sector product

\[
\rho(c_1,c_2)
=
\frac{\varphi(c_1)}{c_1}
\frac{\varphi(c_2)}{c_2}.
\tag{1020.33}
\]

For `Z>=2`, define

\[
\delta_Z(c)
:=
\prod_{\substack{p\mid c\\p\le Z}}
\left(1-\frac1p\right).
\tag{1020.34}
\]

The G1017 elementary estimate applies to each factor separately:

\[
\left|\frac{\varphi(c)}c-\delta_Z(c)\right|
\le\frac{\log c}{Z\log2}.
\tag{1020.35}
\]

Since every displayed factor lies in `[0,1]`,

\[
\boxed{
|\rho(c_1,c_2)-\delta_Z(c_1)\delta_Z(c_2)|
\le
\frac{\log c_1+\log c_2}{Z\log2}.
}
\tag{1020.36}
\]

On `c_i\asymp Q=N^{1/2+o(1)}`, taking

\[
Z=K^\theta
\]

with fixed `theta>0` gives

\[
\rho(c_1,c_2)
=
\delta_{K^\theta}(c_1)\delta_{K^\theta}(c_2)
+K^{-\theta+o(1)}.
\tag{1020.37}
\]

Only after this pointwise gain is obtained do we restore the positive physical envelope, yielding (1020.16).

Thus G1017's local-prime truncation extends cleanly to the all-sector G1018 identity core.

**Classification:** `proved fixed-power component reduction`, elementary deduction from frozen inputs.

---

## 6. Distinct-semiprime cross-product Möbius normal form

After Section 4, every actual semiprime term in `beta_K^ne` has

\[
b_i=p_it_i,
\qquad p_i\ne t_i,
\]

so

\[
\boxed{b_i\text{ is squarefree},\qquad \mu(b_i)=+1.}
\tag{1020.38}
\]

The maintained hard packet also has:

\[
(b_i,q_i)=1,
\qquad
(b_1,q_2)=(b_2,q_1)=1,
\qquad
(b_1,b_2)=1,
\tag{1020.39}
\]

where the first conditions are the own-unit packet, the second are the cross-unit packet, and the last is the hostile-repaired no-shared-physical-semiprime-prime condition.

Define the crossed products

\[
x_1=q_2b_1,
\qquad
x_2=q_1b_2.
\]

Because the factors are squarefree and coprime,

\[
\mu(x_1)=\mu(q_2)\mu(b_1)=\mu(q_2),
\]

and similarly

\[
\mu(x_2)=\mu(q_1).
\]

This proves (1020.10)--(1020.11).

The determinant identity gives immediately

\[
x_1-x_2
=q_2b_1-q_1b_2
=N_0\Delta,
\]

which is (1020.8).

Finally, every common prime divisor of `x_1,x_2` must lie in both `q_1,q_2`: all `q`--`b` cross gcds are one and `(b_1,b_2)=1`. Therefore

\[
(x_1,x_2)=(q_1,q_2)=g,
\]

which is (1020.9). Frozen G678 gives `g=K^{o(1)}` on the hard low-gcd core.

Hence the actual--actual distinct-semiprime part may be viewed as a prescribed-factorization Möbius correlation on two almost-coprime squarefree crossed products separated by the exact fixed-target shift `N_0Delta`.

Opening the two prime products recovers

\[
q_2p_1t_1-q_1p_2t_2=N_0\Delta,
\tag{1020.40}
\]

but the compact form (1020.7)--(1020.11) makes the parity issue transparent.

**Classification:** `proved_lemma / exact normal form`.

---

## 7. Why cross-product fusion is not itself parity breaking

A tempting wildcard interpretation of Section 6 would be:

> absorb the semiprime factors into the physical Möbius variables and claim that the new longer Möbius arguments supply fresh oscillation.

The exact sign identity refutes that as a free-saving principle.

The inserted physical semiprime has two distinct prime factors, hence even Möbius parity:

\[
\mu(b_i)=+1.
\]

Therefore

\[
\mu(qb_i)=\mu(q)
\]

whenever `(q,b_i)=1`. Cross-product fusion is an exact reparameterization of the same sign, not a new alternating factor.

This does **not** rule out a theorem which exploits the changed geometric argument `x=qb`. It says that such a theorem must use the prescribed factorization, the shift relation and the centered insertion geometry; it cannot credit the fusion as an additional independent Möbius cancellation.

This distinction matters because the centered coefficient contains a zero-insertion scalar level.

Let

\[
\gamma_i=\beta_i^{\ne}-\lambda_i.
\]

Then

\[
\boxed{
\gamma_1\overline{\gamma_2}
=
\beta_1^{\ne}\overline{\beta_2^{\ne}}
-\overline{\lambda_2}\beta_1^{\ne}
-\lambda_1\overline{\beta_2^{\ne}}
+\lambda_1\overline{\lambda_2}.
}
\tag{1020.41}
\]

There are therefore four insertion levels:

- two actual distinct-semiprime insertions;
- one insertion on the first side only;
- one insertion on the second side only;
- zero insertions.

On every actual insertion, Möbius parity is unchanged. The last term is the raw scalar physical Möbius pair. If (1020.41) is broken apart by triangle inequality before a gain is obtained, the zero-insertion level is exactly the G841/G1019 Mertens channel.

Thus the necessary cancellation is not “Möbius parity versus semiprime parity.” The semiprime insertion is parity preserving. The only remaining escape is a **coherent covariance between the physical semiprime-incidence levels and their scalar counterterms**.

This is a sharper theorem-design obstruction than merely saying that the coefficient is centered.

**Classification:** `proved exact sign chronology + frozen G841/G1019 obstruction`.

---

## 8. The final reduced G1020 core

Choose small fixed constants `theta,epsilon,eta>0`. Combining the frozen component deletions and Sections 4--5, the final all-sector low-shell core may impose simultaneously:

1. all non-identity circle descendants removed by G1018 with a fixed `Q^{-1+o(1)}` gain;
2. the exact identity density replaced by
   \[
   \delta_{K^\theta}(c_1)\delta_{K^\theta}(c_2)
   \]
   with fixed-power error;
3. large row separation
   \[
   |\Delta|>K^{1-\epsilon};
   \]
4. low determinant/modulus excess
   \[
   g h_{q_1}(\Delta)\le K^{\eta+o(1)};
   \]
5. own and cross units;
6. no shared physical semiprime prime;
7. no internal repeated semiprime prime `p=t` by the new G1020 estimate (1020.32).

Define

\[
\gamma_K(n)=\beta_K^{\ne}(n)-\lambda_K.
\]

The only remaining theorem-facing packet is therefore

\[
\boxed{
\begin{aligned}
\mathcal S_{1020}^{\rm core}
:=
\sum_{X\in\mathscr X_{\rm final}}
&\delta_{K^\theta}(c_{1,X})
\delta_{K^\theta}(c_{2,X})
\Omega_X\\
&\times\mu(q_{1,X})\mu(q_{2,X})
\gamma_K(b_{1,X})
\overline{\gamma_K(b_{2,X})}.
\end{aligned}}
\tag{1020.42}
\]

The complete discarded error is bounded by a fixed positive `K` power, with exponent the minimum of the inherited component exponents and the new `1/2` square exponent.

A sufficient theorem is: for some fixed `delta>0`,

\[
\boxed{
|\mathcal S_{1020}^{\rm core}|
\ll ARK^{2-\delta}N^{o(1)}.
}
\tag{1020.43}
\]

The gain must be obtained before any positive norm or termwise triangle inequality separates (1020.41).

### Equivalent insertion-covariance formulation

A future proof may organize (1020.42) as a compensated sum over the zero/one/two distinct-semiprime insertion levels. On the two-insertion level it may use the exact cross-product coordinates

\[
x_1=q_2b_1,\qquad x_2=q_1b_2,\qquad x_1-x_2=N_0\Delta,
\]

with

\[
(x_1,x_2)=K^{o(1)},
\qquad
\mu(x_1)\mu(x_2)=\mu(q_1)\mu(q_2).
\]

But it must keep the one- and zero-insertion counterterms coupled to that level. A theorem for the two-insertion term alone does not close the centered packet, and a theorem for the zero-insertion term alone is the raw Mertens gate.

This is the **minimal successor theorem** produced by the wildcard attack.

---

## 9. What was not proved

G1020 does not prove:

1. a fixed `K^{-delta}` bound for (1020.42);
2. a logarithmic saving for (1020.42);
3. that the cross-product Möbius coordinate admits a current Chowla/Burgess/Kuznetsov theorem at the required fixed-target factor-restricted scale;
4. an asymptotic formula for the centered semiprime covariance;
5. that the candidate determinant singular-series main is the true physical main;
6. that any generic Möbius theorem becomes easier after the parity-preserving fusion;
7. binary Goldbach.

The square deletion is a true component theorem. The cross-product normal form is a true exact algebraic reduction. The final covariance theorem remains open.

---

## 10. Finite diagnostics

`outputs/G1020/CHECKER.py` is stdlib-only. It checks:

1. 4,000 random affine rows: every pair of square hits satisfies the divisor-factorization identity behind Lemma 3.1, and the pair count is bounded by the divisor budget;
2. 12,000 exact small affine/determinant examples satisfying the relevant unit/no-shared conditions: (1020.8)--(1020.11) and the gcd identity (1020.9);
3. 10,000 exact instances of the centered square decomposition (1020.22).

Recorded output:

```text
square_hit_divisor_budget_checks 4000
cross_product_mobius_normal_form_checks 12000
centered_square_split_checks 10000
G1020_DIAGNOSTICS_PASS
```

Finite diagnostics are not proofs of the asymptotic statements. The proofs are Sections 2--7.

---

## 11. Claim ledger

| Claim | G1020 status |
|---|---|
| all-sector identity/local-density core | **frozen G1018 input** |
| favorable-only gate still separate | **NO; frozen G1018 closes it at transform level** |
| short `Delta` collar fixed-power small | **frozen G623/G1017 input** |
| high local circle primes fixed-power small on all-sector density | **PROVED extension** |
| high determinant/modulus excess fixed-power small | **frozen G678 input** |
| own/cross-unit and no-shared-semiprime-prime packet | **frozen hostile-audited input** |
| internal `p=t` was already deleted upstream | **NO; G563/G576 explicitly retained it** |
| square hits on one affine row `<<J^(1/2)N^o` | **PROVED LEMMA** |
| every centered pair term containing `p=t` | **NEW FIXED-POWER DELETION, `K^-1/2+o(1)`** |
| surviving actual semiprime values are squarefree with `mu(b)=+1` | **PROVED** |
| crossed products satisfy `x1-x2=N0 Delta` | **PROVED EXACT** |
| crossed products have gcd `(q1,q2)` | **PROVED EXACT on maintained unit/no-share packet** |
| cross-product Möbius sign equals original physical Möbius pair | **PROVED EXACT** |
| semiprime insertion supplies a fresh parity sign | **NO / REFUTED** |
| termwise centered expansion avoids raw Mertens | **NO / frozen G841/G1019 obstruction** |
| final parity-preserving insertion covariance (1020.43) | **OPEN** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. External-source audit and discipline

G1020 uses **no external theorem positively** in a new claim.

The new square-hit theorem uses only the difference-of-squares factorization and the standard divisor bound for polynomial-size integers. The cross-product normal form is elementary squarefree/Möbius/gcd algebra. The all-sector local-prime truncation is elementary Euler-product algebra.

All non-elementary analytic inputs are frozen project results whose provenance was audited in their own tasks. Therefore G1020 does not promote any new literature theorem or make any new current/withdrawal claim.

No target averaging. No Lean/lake. No push. All G1020 writes are confined to `outputs/G1020`.

## Parent-facing bottom line

The wildcard did not close M1, but it removes one component which had explicitly survived since G563: the internal physical semiprime square `p=t`. Perfect squares are too sparse on an M1 affine row to remain critical; after the exact centered split, every term touching that layer is `K^{-1/2+o(1)}` below the final envelope.

This leaves only distinct semiprime insertions. On their actual support, the semiprime has Möbius value `+1`, so it can be absorbed into the opposite physical modulus without changing the Möbius sign. The resulting crossed products

\[
x_1=q_2b_1,\qquad x_2=q_1b_2
\]

are squarefree, almost coprime and satisfy the exact fixed-target shift

\[
x_1-x_2=N_0\Delta.
\]

But this fusion is parity preserving. It is not free cancellation. After centering, the real object is a coherent second finite difference between zero-, one-, and two-semiprime insertion levels. Separating those levels revives the raw G841 Mertens channel; keeping them together is the only identified Mertens-safe route.

Thus the final theorem is now extremely specific: a fixed-target, large-separation, low-excess, all-sector, distinct-semiprime **parity-preserving insertion covariance** with both Möbius signs and both true centered semiprime structures intact until the gain is extracted.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
