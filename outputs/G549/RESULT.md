# G549 RESULT — high-quotient M1 survivor: exact 2D affine dispersion target and no-current-theorem certificate

Date: 2026-08-31  
Logical session: `s_90711a940bd2a1bcab7a8137`

## Classification

**SHARPENED NEGATIVE / NEW THEOREM INTERFACE.**

No fixed `K^{-eta}` gain is proved here for the genuinely critical high-quotient M1 top collar. The late G533 low-quotient deletion is not reproved. Instead, the surviving tail is sharpened in three ways:

1. the fixed-power-critical quotient region is localized further to `R = Q K^{-o(1)}`;
2. the exact one-dimensional affine packet is lifted to a two-dimensional `(j,k)` packet on the high-`R` face;
3. after opening the first square and then the actual two-prime coefficient, the surviving off-diagonal is an explicit factorized shifted-determinant correlation. Any fixed power saving over its trivial mean square is sufficient.

No checked BC/DFI descendant, Guria/Ganguly--Guria determinant theorem, ABL theorem, or current fixed-modulus bilinear-Kloosterman theorem attaches to this exact coefficient configuration without collapsing a factor that contains the desired `K`-gain.

**No M1 deletion is claimed. Goldbach remains OPEN.**

---

## 1. Inputs and normalization

G549 assumes the exact determinant coordinate certified in G514 and the source-checked late G533 reduction.

On a strict primitive M1 cell,

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2}=Q^{\upsilon},
\qquad \frac17<\upsilon<\frac16.
\]

The hostile three-prime split is

\[
u=t_2pt_1,
\qquad t_2\asymp H/K,
\qquad pt_1\asymp QK,
\]

and after the G514 divisor switch the exact determinant is

\[
\boxed{ab-qr=N,}
\tag{549.1}
\]

with

\[
a\asymp A:=Q/K,\qquad b\asymp QK,
\qquad q\asymp Q,\qquad |r|\asymp R\le Q.
\tag{549.2}
\]

The physical Poisson normalization contributes the already-certified outer factor `H`.

Write the actual two-prime coefficient on the long determinant entry schematically as

\[
\beta_K(b)
=
\sum_{pt_1=b}
\omega_P(p)\omega_{T_1}(t_1),
\qquad PT_1\asymp QK,
\tag{549.3}
\]

with the Route514/G533 localizers and prime restrictions retained. All harmless smooth/tensor/divisor weights below are suppressed into `N^{o(1)}`; no target average is ever introduced.

G533 already proves, dyadically,

\[
\mathcal D_R\ll HQRN^{o(1)}.
\tag{549.4}
\]

Thus `R<=Q/K` is deleted by `K^{-1}`, and more generally if

\[
R=QK^{-\rho}
\]

with any fixed `\rho>0`, the counting bound itself supplies `K^{-\rho}`.

Therefore the genuinely new fixed-power-critical quotient collar is only

\[
\boxed{R=QK^{-o(1)},}
\tag{549.5}
\]

in particular the hostile dyadic block `R\asymp Q`. This is the region attacked below.

---

## 2. Exact affine packet on the coprime face

Assume first

\[
(a,r)=1.
\]

For fixed `a,r`, let `q_0` be the residue class satisfying

\[
q_0r\equiv-N\pmod a.
\]

Every admissible `q\asymp Q` is

\[
q_j=q_0+ja,
\qquad j\asymp K,
\tag{549.6}
\]

and then

\[
b_j=\frac{N+q_jr}{a}=b_0+jr.
\tag{549.7}
\]

Thus one exact task-facing packet is

\[
\boxed{
S(a,r)=
\sum_{j\asymp K}
\mu(q_0+ja)\,
\beta_K(b_0+jr)\,W_{a,r}(j).
}
\tag{549.8}
\]

The physical block is bounded, up to `N^{o(1)}`, by

\[
H\sum_{a\asymp A}\sum_{r\asymp R}|S(a,r)|.
\tag{549.9}
\]

Trivially `|S(a,r)|\ll K N^{o(1)}`, and since `AK=Q`, (549.9) gives exactly (549.4).

---

## 3. New exact high-quotient lift: a two-dimensional `(j,k)` packet

The high-`R` condition exposes another exact coordinate which is absent in the low-quotient counting argument.

For fixed `a`, write

\[
r=c+ka,
\qquad 0\le c<a,
\qquad (c,a)=1.
\tag{549.10}
\]

The residue class `q_0` depends only on `c`:

\[
q_0(c)c\equiv-N\pmod a.
\]

Put

\[
q_j=q_0(c)+ja,
\qquad
B_j=\frac{N+q_jc}{a}.
\tag{549.11}
\]

Then the determinant variable is **exactly**

\[
\boxed{
b_{j,k}=B_j+q_jk.}
\tag{549.12}
\]

Indeed,

\[
\frac{N+q_j(c+ka)}{a}
=
\frac{N+q_jc}{a}+q_jk.
\]

The `k`-length is

\[
L\asymp \frac{R}{a}
\asymp \frac{RK}{Q}.
\tag{549.13}
\]

Hence:

- at the old boundary `R\asymp Q/K`, `L\asymp1`;
- if `R=QK^{-\rho}`, then `L\asymp K^{1-\rho}`;
- at the genuinely critical top `R\asymp Q`,
  \[
  \boxed{L\asymp K.}
  \tag{549.14}
  \]

So the top survivor is not merely a length-`K` Möbius progression. It is the two-dimensional packet

\[
\boxed{
\sum_{k\asymp K}
\sum_{j\asymp K}
\mu(q_0+ja)
\beta_K(B_j+(q_0+ja)k)
}
\tag{549.15}
\]

averaged over `a` and the reduced residue `c`.

This is the first genuinely new structural output of G549.

---

## 4. Open the first square before taking absolute values

Define the high-quotient mean square

\[
\mathcal M_R
:=
\sum_{a\asymp A}
\sum_{\substack{r\asymp R\\(a,r)=1}}
|S(a,r)|^2.
\tag{549.16}
\]

Opening the square with

\[
j_2=j_1+\Delta,
\qquad |\Delta|<K,
\]

gives

\[
q_2-q_1=\Delta a,
\qquad
b_2-b_1=\Delta r.
\tag{549.17}
\]

More importantly, the determinant equation implies the exact shifted determinant identity

\[
\boxed{
q_2b_1-q_1b_2=N\Delta.
}
\tag{549.18}
\]

Equivalently,

\[
q_1b_2-q_2b_1=-N\Delta.
\]

Thus the off-diagonal is not a generic determinant family. In the `(c,k)` coordinates it is the explicit two-linear-form correlation

\[
\boxed{
\mu(q_j)\mu(q_{j+\Delta})
\beta_K(B_j+q_jk)
\overline{\beta_K(B_{j+\Delta}+q_{j+\Delta}k)}.
}
\tag{549.19}
\]

The three simultaneous relations

\[
q_2-q_1=\Delta a,
\qquad
b_2-b_1=\Delta r,
\qquad
q_2b_1-q_1b_2=N\Delta
\tag{549.20}
\]

must be retained. A theorem which keeps only the last determinant equation throws away exactly the extra structure created by the high-quotient affine packet.

The internal shift `N\Delta` does **not** average the Goldbach target `N`; `N` stays fixed and adversarial throughout.

---

## 5. Exact mean-square threshold: any power over trivial is enough

There are `\asymp AR` outer pairs `(a,r)` and `K` values of `j`.

The exact square diagonal `\Delta=0` satisfies

\[
\mathcal M_R^{\rm diag}
\ll ARK\,N^{o(1)}.
\tag{549.21}
\]

The completely trivial full mean-square estimate is

\[
\mathcal M_R\ll ARK^2N^{o(1)}.
\tag{549.22}
\]

A key sharpening of the G533 theorem target is that one does **not** need a below-diagonal mean square. It is enough to save any fixed power of `K` over (549.22).

### Minimal sufficient theorem

For some fixed `\delta>0`, prove uniformly on a nonempty compact M1 cell that

\[
\boxed{
\mathcal M_R
\ll
AR K^{2-\delta}N^{o(1)}.
}
\tag{549.23}
\]

Then Cauchy in `(a,r)` gives

\[
\begin{aligned}
H\sum_{a,r}|S(a,r)|
&\le
H(AR)^{1/2}\mathcal M_R^{1/2}\\
&\ll
H AR K^{1-\delta/2}N^{o(1)}\\
&=
HQR K^{-\delta/2}N^{o(1)}.
\end{aligned}
\tag{549.24}
\]

At `R\asymp Q`,

\[
\boxed{
H\sum_{a,r}|S(a,r)|
\ll
Q^2H K^{-\delta/2}N^{o(1)}.
}
\tag{549.25}
\]

This is exactly the requested fixed `K`-power gain.

The random/large-sieve scale

\[
\mathcal M_R\ll ARK N^{o(1)}
\tag{549.26}
\]

would correspond to `\delta=1` and would give the very strong physical gain

\[
K^{-1/2}.
\]

Thus the new problem is not “beat a critical analytic exponent by a prescribed amount”. It is:

> prove **any fixed-power cancellation in the off-diagonal of the exact affine mean square**.

That is substantially weaker and more precise than asking for a new generic determinant asymptotic.

---

## 6. Preserve the actual two-prime coefficient before the second Cauchy

Now open the true long-entry coefficient on both copies:

\[
b_1=p_1t_1,
\qquad
b_2=p_2t_1'.
\tag{549.27}
\]

Equation (549.18) becomes

\[
\boxed{
q_2p_1t_1-q_1p_2t_1'=N\Delta.
}
\tag{549.28}
\]

This is the exact pre-compression shifted determinant exposed by G549. It comes together with

\[
q_2-q_1=\Delta a,
\qquad
p_2t_1'-p_1t_1=\Delta r.
\tag{549.29}
\]

The coefficient system contains simultaneously

- `\mu(q_1)`;
- `\mu(q_2)`;
- the prime restriction on `p_1` and `t_1`;
- the prime restriction on `p_2` and `t_1'`;
- the outer factorization `a=\ell t_2` inherited from G514 when that factor is reopened;
- a fixed adversarial shift `N\Delta`.

Compressing either `p_it_i` to an arbitrary one-dimensional sequence reproduces the G533 loss of the internal `K`-geometry. The correct successor theorem should therefore see at least the two-prime structure on both determinant entries, or directly prove (549.23) in affine coordinates.

---

## 7. A useful sparsity fact: the new `k`-average is not a hidden prime-AP average

On the certified strict M1 anatomy the middle prime satisfies

\[
P<N^{1/3-o(1)}=Q^{2/3-o(1)}.
\tag{549.30}
\]

Since

\[
PT_1=QK,
\]
we get

\[
\boxed{
\frac{T_1}{K}=\frac QP>Q^{1/3-o(1)}.
}
\tag{549.31}
\]

On every compact fixed-margin M1 cell there is a fixed positive margin beyond `Q^{1/3}`.

But the high-quotient `k`-length always satisfies

\[
L\le K.
\]

Therefore, on the coprime factor face `(q_j,t_1)=1`, fixing `t_1` in

\[
t_1\mid B_j+q_jk
\]

leaves **at most one** `k` in the physical interval. In particular, opening the prime factor `t_1` does not reveal a long prime arithmetic progression in `k`; it collapses the `k`-sum to an incidence condition.

The same statement applies to `t_1'`. Exceptional overlaps such as `t_1\mid q_j` must be split separately and are not used as a cancellation source here.

This explains why the apparently promising `K\times K` high-quotient packet does not immediately reduce to Bombieri--Vinogradov for primes.

---

## 8. Möbius BDH is a real near miss, but the semiprime weight blocks it

If the factor `\beta_K` in (549.8) were absent, then for fixed `a` the map

\[
c\mapsto q_0(c)\pmod a
\]

is a permutation of reduced residue classes on the primitive `(a,N)=1` face. The sum over `c` would therefore expose precisely the kind of averaged Möbius-in-arithmetic-progressions variance for which classical large-sieve/BDH technology is effective (at least with logarithmic strength in the needed modulus range `a\asymp Q/K`).

The actual packet is instead

\[
\sum_{q\equiv q_0(c)\,(a)}
\mu(q)
\underbrace{\sum_{k\asymp L}
\beta_K(B(q,c)+qk)}_{G_{a,c}(q)}.
\tag{549.32}
\]

The weight `G_{a,c}(q)` depends on exactly the same modulus/residue data. It is neither fixed nor a smooth function of `q`. By (549.31), opening its prime factors does not create a long local progression on which ordinary prime distribution may be inserted.

Applying Cauchy merely to remove `G_{a,c}(q)` returns the natural `K`-diagonal and restores the critical energy. Thus ordinary Möbius BDH alone does not prove (549.23).

The missing input is a **weighted Möbius BDH / two-linear-form semiprime dispersion theorem** for this exact weight, not a stronger unweighted Möbius AP theorem.

---

## 9. Bettin--Chandee: exact quantitative no-near-miss ledger

G533 already evaluated the source-legal application of Bettin--Chandee Corollary c1 after compressing the long coefficient. On the top quotient `R\asymp Q`, its error relative to the critical `Q^2H` scale is

\[
Q^{\Delta_{BC}},
\qquad
\boxed{
\Delta_{BC}=\frac{22\upsilon-1}{20}.
}
\tag{549.33}
\]

Since

\[
\frac17<\upsilon<\frac16,
\]

\[
\boxed{
\frac3{28}<\Delta_{BC}<\frac2{15}.
}
\tag{549.34}
\]

Write

\[
K=Q^{\kappa},
\qquad 0<\kappa\le\upsilon.
\]

Suppose one tried only to multiply the existing BC estimate by a new factor `K^{-\theta}`. Merely crossing the critical scale would require

\[
\theta\kappa>\Delta_{BC}.
\tag{549.35}
\]

Even in the most favorable case `K=H`, so `\kappa=\upsilon`, this requires

\[
\theta>
\frac{\Delta_{BC}}{\upsilon}
=
\frac{22\upsilon-1}{20\upsilon}.
\tag{549.36}
\]

At the two M1 endpoints this ranges from

\[
\boxed{\theta>3/4}
\quad\hbox{to}\quad
\boxed{\theta>4/5}.
\tag{549.37}
\]

For smaller `K` the required `\theta` is larger.

Therefore a square-root-sized `K^{-1/2}` improvement grafted **on top of the existing compressed BC estimate is not enough**. This is an important distinction from the fresh affine mean-square target (549.23), where any `\delta>0` is enough because that route starts directly from the exact critical trivial scale instead of from the BC excess.

---

## 10. Why the current determinant/spectral theorems do not attach

### 10.1 Bettin--Chandee Corollary c1

The source theorem treats

\[
m_1n_2-m_2n_1=\Delta
\]

with two arbitrary coefficient sequences and two smooth variables.

For (549.28), the desirable assignment would put

\[
\mu(q_1),\mu(q_2)
\]

into the two arbitrary slots. Then the other two slots are

\[
p_1t_1,\quad p_2t_1',
\]

which are **not smooth weights**; they are exact semiprime coefficients. Swapping the roles puts the semiprime coefficients in the arbitrary slots but forces the Möbius variables into smooth slots, which is illegal and also loses the desired structure.

Thus c1 has exactly two arithmetic slots too few for the fully opened G549 square.

### 10.2 Guria 2024/2026 source

Guria's theorem for

\[
ad-pb=r
\]

allows one arbitrary coefficient `\alpha(a)` and one prime entry `p`; the remaining determinant entries are unrestricted/smoothed geometric variables. It is an excellent structural precedent, but (549.28) simultaneously contains two Möbius variables and two two-prime entries. Fix-and-restore would cost polynomial families and does not give (549.23).

The theorem is also stated in an isotropic height box, whereas G549 is strongly anisotropic.

### 10.3 Ganguly--Guria determinant/Kuznetsov theorem

The checked theorem gives a very strong error for the smoothly weighted unweighted determinant surface. It has no slots for the pair `\mu(q_1)\mu(q_2)` or the two semiprime coefficients. Its Kuznetsov mechanism therefore cannot simply be quoted after inserting the G549 weights.

### 10.4 Assing--Blomer--Li

The Uniform Titchmarsh divisor paper supplies powerful uniform shifted-convolution and Kloosterman estimates, including arbitrary combined coefficients in specific theorem slots. The printed applications concern `\Lambda` against divisor/character convolutions or automorphic coefficients, and its multilinear Kloosterman theorem has a different coefficient/modulus geometry.

No literal specialization found here retains simultaneously the two Möbius factors, both semiprime factorizations, the `\Delta a` difference constraint and the physical `K`-length. Mapping by first compressing `p_it_i` returns to the already-critical G533 coordinate.

### 10.5 Current Blomer--Pascadi bilinear Kloosterman theorem

The checked current primary source proves a new bilinear estimate for

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\]

at a **fixed complete modulus `c`**, with two arbitrary sequences. In the square-root critical range it saves `c^{-1/32}`.

This is not a determinant theorem with a varying Möbius-weighted modulus. In G549, the would-be modulus is one of the summation entries and changes together with the affine residue data. Completing first produces dual coefficient arrays depending on that modulus and destroys the independent two-sequence hypothesis. No literal source-legal map from (549.19) or (549.28) to the fixed-`c` theorem was found.

Numerically, `c^{-1/32}` would also be too small if treated merely as a multiplicative repair of the already-excessive BC bound, since `1/32<3/28`; this numerical observation is secondary to the coefficient/modulus mismatch.

---

## 11. The sharp successor theorem

The cleanest reusable theorem target produced by G549 is the following.

### High-quotient affine M1 dispersion theorem

Let

\[
A=Q/K,
\qquad Q/K<R\le Q,
\]

and let `\beta_K` be the **actual** two-prime coefficient from the M1 split `PT_1=QK`. For fixed adversarial even `N`, define `S(a,r)` by (549.8), with all legal Route514/G533 smooth localizers and primitive coprimality restrictions.

Prove, on any nonempty compact fixed-power M1 subrange, that for some fixed `\delta>0`,

\[
\boxed{
\sum_{a\asymp Q/K}
\sum_{\substack{r\asymp R\\(a,r)=1}}
\left|
\sum_{j\asymp K}
\mu(q_0(a,r)+ja)
\beta_K(b_0(a,r)+jr)
\right|^2
\ll
\frac QK R\,K^{2-\delta}N^{o(1)}.
}
\tag{549.38}
\]

The fixed-target shift, localizers, squarefree support and admissible numerator/gcd descents must be uniform.

By (549.24), (549.38) immediately gives

\[
\boxed{
\mathcal D_R
\ll
HQR K^{-\delta/2}N^{o(1)},
}
\tag{549.39}
\]

and at `R\asymp Q`,

\[
\boxed{
\mathcal D_R
\ll
Q^2H K^{-\delta/2}N^{o(1)}.
}
\tag{549.40}
\]

Hence any fixed `\delta>0` deletes that high-quotient component.

### Equivalent factorized off-diagonal form

A sufficient stronger version is a `K^{-\delta}` saving over the trivial off-diagonal in the exact system

\[
\boxed{
\begin{cases}
q_2-q_1=\Delta a,\\
p_2t_1'-p_1t_1=\Delta r,\\
q_2p_1t_1-q_1p_2t_1'=N\Delta,
\end{cases}
\qquad 0<|\Delta|<K,
}
\tag{549.41}
\]

with coefficient

\[
\mu(q_1)\mu(q_2)
\]

and all four prime factors retained. This is the determinant/spectral theorem interface that most directly preserves the missing structure.

The theorem need not reach square-root/random scale. **Any fixed saving in `K` over the trivial off-diagonal suffices.**

---

## 12. Gcd and endpoint guardrails

The new identities above are proved first on the coprime face `(a,r)=1`. Other fibers must not be silently merged.

### `(a,r)=e>1`

Then `e|N` and

\[
(a/e)b-q(r/e)=N/e.
\]

This reduces to another coprime affine packet but with changed modulus step and packet length. Subpower divisors `e` do not automatically provide a fixed-power gain, so (549.38) would need a uniform descent/restoration statement before a whole-M1 promotion.

### `(a,N)>1`

The convenient bijection between `c` and reduced `q_0` residue classes is no longer literal. Split this gcd before invoking any Möbius-BDH interpretation.

### Prime overlaps

Fibers such as `(q,t_1)>1`, `(q,t_1')>1`, or analogous overlaps with `t_2` are separate divisor/prime-overlap layers. The sparsity argument in Section 7 is made on the primitive coprime factor face.

### `\Delta=0`

This is the ordinary square diagonal and contributes (549.21). It is not part of the desired cancellation theorem.

### `R=Q/K`

This is already owned by G533 low-quotient counting. G549 makes no new claim there.

### Top support boundary

`R\asymp Q`, `|\Delta|\asymp K` and sharp dyadic endpoints require the usual fixed-margin/smooth partition. No endpoint equality is promoted by this child.

---

## 13. PowerShell exact checker

`outputs/G549/high_quotient_check.ps1` checks without Python:

- the affine solution law `q=q_0+ja`, `b=b_0+jr`;
- the new exact lift `r=c+ka`, `b_{j,k}=B_j+q_jk`;
- the determinant shift and both difference relations;
- the Cauchy transfer from `ARK^{2-delta}` to `HQRK^{-delta/2}`;
- random mean-square `ARK` giving `K^{-1/2}`;
- the BC deficit endpoints `3/28`, `2/15`;
- the maximal-`K` BC repair thresholds `3/4`, `4/5`;
- a strict-M1 numerical check of `T_1/K=Q/P>Q^{1/3}`.

Current output:

```text
G549 PowerShell exact algebra/exponent checks: PASS
affine cases checked: 828
2D high-R lift: PASS
j-square determinant/difference identities: PASS
mean-square transfer: PASS
BC deficit endpoints: 0.107142857143, 0.133333333333
BC maximal-K repair thresholds: 0.75, 0.80
strict M1 T1/K sparsity check: PASS
```

The checker validates algebra and exponent bookkeeping only; it is not evidence for the missing dispersion theorem.

---

## 14. Source provenance

Project/source SHA-256 values used in this child:

- G514 RESULT: `3aae7cb86f0c85bcd28249205529c1bdaa50a2babacdade41e0d89230d279bb6`.
- G533 RESULT: `e6f8c0c2ac49a9360ae519d1eb8dca4a7ee4589abb7d59a432299657d832a1c3`.
- Guria primary TeX: `54d59c81de1b4ae7f6bebf6706e99d61d45cde2b983793ff6cde1c41f42c54ea`.
- Ganguly--Guria primary TeX: `f02f3f23a0c21c37866b2243673596ee816210522a7dad3ac816e1f34af08441`.
- Bettin--Chandee primary TeX: `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.
- Assing--Blomer--Li primary TeX: `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.
- Blomer--Pascadi 2607.24311 source bundle: `8f4f462836983626796b5c1dae20c4aff30c881cadad4b6795ab54d1f358de91`.

Primary theorem statements were checked directly from these local sources. The current Blomer--Pascadi source states the fixed-modulus bilinear theorem and the `c^{-1/32}` critical saving explicitly.

---

## 15. Final parent-facing conclusion

G549 does **not** produce the requested fixed `K^{-eta}` gain from an existing theorem.

It does sharpen the live M1 high-quotient problem substantially:

\[
\boxed{
\text{critical top quotient}
\to
\text{exact }K\times K\text{ affine packet}
\to
\text{two-linear-form mean square}
\to
\text{factorized shifted determinant (549.41)}.
}
\]

The weakest sufficient new input is now explicit:

\[
\boxed{
\mathcal M_R\ll ARK^{2-\delta}N^{o(1)}
\quad\text{for any fixed }\delta>0.
}
\]

This is far weaker than a full asymptotic and far more faithful to the original M1 structure than the compressed generic determinant bound. The main obstruction is not lack of variables: it is the simultaneous coupling of two Möbius factors with two semiprime entries on a very short affine incidence geometry.

**M1 remains OPEN. Binary Goldbach remains OPEN.**
