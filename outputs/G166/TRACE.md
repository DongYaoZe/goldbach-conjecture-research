# G166 TRACE — hostile audit of Route088 Poisson / Bettin–Chandee root saving

Date: 2026-08-29
Durable child: `goldbach-g166-260829`
Logical session: `s_4bb17c2be165cfe49ef1ff14`
Session run: `r_6e81ffc6f5c159d77fdd2fd3`

## Constraints observed

- Child isolation respected: all writes are under `outputs/G166/` only.
- No Lean/lake command was used.
- No git push/reset/clean/rebase was used.
- The protocol's shared `audit/ACTIVITY.jsonl` write was not performed because the child packet imposes the stricter write-isolation rule. This TRACE is the substantive trace.

## Inputs actually inspected

Local hashes:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G166.md` — `d2b16e3a02913ea3bb0c58e9ef0da803a728fd16fbfd855f966d55ea90f737ca`
- Route083 — `0e0bbd0b7ae1e291c3c8d7c3c5bc9719c9ee8f544ab19003e81234404a994e46`
- Route085 — `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`
- Route086 — `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`
- Route087 — `1a04f31b6441c8e208142b213c2bea95a51f6c65cff67e00f9cd1488f2c0ddc1`
- Route088 — `02a446439b1da363402ba455669f5c054c5b6ff413ffc6dd7ef9c3857046f9f0`
- cached Bettin–Chandee source — `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`
- G138, G144–G148, G150–G153 RESULTS were read. `outputs/G149/RESULT.md` is absent in this workspace.
- G161 and G162 RESULTS were also read as later adversarial context.

Primary literature inspected:

1. Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, primary TeX source cached locally. Exact items checked: Theorem `thm:boundTri`, Remark `ptrmk`, Corollary `c1`, and Section `pc1` proving c1.
2. W. Duke, J. Friedlander, H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), author-hosted primary PDF. Theorems 1–3 and the arbitrary-coefficient / coprimality setup were checked. Theorem 2 has the older `(a+MN)^(3/8)(M+N)^(11/48+eps)` shape.
3. DFI95/97 determinant chapter was bibliographically identified as W. Duke, J. Friedlander, H. Iwaniec, *Representations by the determinant and mean values of L-functions*, LMS Lecture Note Ser. 237 (1997), pp. 109–115/116. The accessible book preview did not expose the chapter body. Therefore I do **not** claim an independent line-by-line read of DFI95; the exact old determinant error quoted below is taken from Bettin–Chandee c1's explicit comparison with DFI95, while DFI97 itself was read from the primary PDF.

## 1. Exact localized equation and gcd reduction

For a macroscopic interior box (`b,d>1`) write schematically

`T_box = sum_{ab+cd=N} mu(a)mu(c) W_A(a/A)W_B(b/B)W_C(c/C)W_D(d/D) log(b)log(d)`.

Let `g=(a,c)`, `a=g a0`, `c=g c0`. Any solution forces `g|N`; put `N=g N0`. On the nonzero Möbius support, `a,c` are squarefree. Consequently:

- `g` is squarefree;
- `(g,a0)=(g,c0)=(a0,c0)=1`;
- `mu(a)mu(c)=mu(g)^2 mu(a0)mu(c0)=mu(a0)mu(c0)`.

So Route088's squarefree/gcd normalization is exact, not heuristic.

The equation becomes

`a0 b + c0 d = N0`.

Both legal congruence orientations are:

`d = N0 * inv(c0) (mod a0)`,

and

`b = N0 * inv(a0) (mod c0)`.

There is no Euler-phi density here: for fixed coprime `a0,c0` it is one ordinary residue class, hence density `1/a0` (or `1/c0` in the other orientation).

## 2. Poisson normalization and sign

Using `hat F(xi)=int_R F(x)e(-xi x) dx`, define

`F_{a0,c0}(x) = W_D(x/D) W_B((N0-c0*x)/(a0*B)) log((N0-c0*x)/a0) log x`.

Then exactly

`sum_{d = r (mod a0)} F(d)
 = (1/a0) sum_{h in Z} hat F(h/a0) e(h r/a0)`,

with `r=N0 inv(c0) (mod a0)`. Thus the reciprocal phase is

`e( (N/g) h inv(c0) / a0 )`.

I independently sanity-checked this Fourier-sign convention numerically with Gaussian Schwartz functions; the two test cases agreed to about `1e-16`. This is only a normalization check, not proof evidence beyond the exact algebra above.

The zero mode is

`(1/a0) hat F(0) = (g/a) int_R W_D(x/D) W_B((N-cx)/(aB)) log((N-cx)/a) log x dx`.

It is a genuine local main term and must not be deleted boxwise.

## 3. The true support length and the endpoint warning

The `d`-support is controlled simultaneously by the explicit `d` cutoff and by the induced `b` cutoff. Its natural length is, up to fixed cutoff constants,

`L_d ~ min(D, a0 B/c0)`.

In the Route088 **macroscopic interior**, where both additive shares are fixed fractions of `N`,

`AB ~ N`, `CD ~ N`,

we get

`a0 B/c0 ~ AB/C ~ N/C ~ D`,

so `L_d ~ D`. Hence

`H_g ~ a0/D ~ A/(gD) ~ AC/(gN)`.

The opposite Poisson orientation has

`L_b ~ min(B, c0 D/a0) ~ B`

and the same scale `H_g ~ C/(gB) ~ AC/(gN)`.

This is where Route088's endpoint restriction is essential. If, for example, `AB/N=lambda -> 0` while `CD~N`, then

`L_d ~ lambda D`,

not `D`; the frequency length grows by `lambda^{-1}`. The BC determinant ratio likewise satisfies `R ~ lambda^{-1}`. Thus there is no uniform extension of the Route088 estimate to additive-share endpoints without paying a polynomial penalty when `lambda` is a power of `N`.

## 4. BC theorem matching, including theta and coprimality

For a fixed `g` and a positive-frequency dyadic block `h~H'`, the principal Route088 assignment is

- BC `m = c0 ~ C/g`,
- BC `n = a0 ~ A/g`,
- BC frequency variable `a_BC = h ~ H'`,
- `vartheta = N/g`.

The required theorem coprimality `(m,n)=1` is exactly `(c0,a0)=1`.

The **final** Bettin–Chandee theorem is stated for arbitrary nonzero `vartheta`; it does not require `(vartheta,n)=1` or `(vartheta,mn)=1`. The proof temporarily imposes coprimality hypotheses and later removes them. Therefore factors shared by `N/g` and `a0` do not require an extra application-level decomposition.

Negative frequencies are handled by splitting `h>0` and `h<0` and replacing `vartheta` by `-vartheta` (or conjugating). The BC theorem allows nonzero signed `vartheta` through the absolute conductor.

The zero coefficient `h=0` is outside the BC trilinear estimate and is the main term above.

At the principal frequency scale `H_g=A/(gD)`, the BC conductor is exactly

`1 + |N/g| H_g / ((C/g)(A/g))
 = 1 + N/(CD)`,

hence `O(1)` only in the fixed-share macroscopic interior.

## 5. The coupled Fourier amplitude really can be separated in the interior

This was the most dangerous omitted step in Route088. It is not legitimate to simply replace `hat F_{a,c}(h/a)` by a product coefficient. However, after scaling it has a standard compact smooth three-variable form.

Put

`a0=(A/g)u`, `c0=(C/g)v`, `x=Dy`, `h=H' z`, `H0=A/(gD)`, and `rho=H'/H0`.

After pulling out `D` and the two logarithmic amplitudes (`<= log(N)^2`), the Fourier transform is a smooth function of `(u,v,z)` whose core is

`K_rho(u,v,z)
 = int W_D(y)
       W_B((N-CD*v*y)/(AB*u))
       [normalized log factors]
       e(-rho*z*y/u) dy`.

For fixed-share interior boxes, `u,v,z` range over fixed compact sets bounded away from zero and the `b,d` arguments stay in fixed positive compact support. Hence for `rho<=O(1)` all fixed-order derivatives of `K_rho` are uniformly bounded (up to fixed cutoff constants and harmless log powers).

A smooth compact extension to a 3-torus has an absolutely summable Fourier series once sufficiently many derivatives are taken. Thus

`K_rho(u,v,z)=sum_{r,s,t} kappa_{rst} phi_r(u) psi_s(v) chi_t(z)`

with

`sum |kappa_{rst}| = O_{W,rho0}(1)`

for principal/lower frequency blocks. Each one-variable factor is absorbed into the arbitrary BC coefficient sequences; their L2 norms are unchanged up to constants. The factor `1/a0=(g/A)u^{-1}` is also a one-variable factor and causes no coupling.

For `rho>>1`, integrate by parts in `y` more times than the number of derivatives needed for the Fourier-series separation. This gives an arbitrarily large negative power of `rho`; differentiating the residual separated kernel consumes only finitely many of those powers. Therefore the high-frequency dyadic blocks form a convergent geometric tail. For lower blocks `H'<=H0`, the BC bound is monotone enough in `H'` that the principal scale is the worst one, up to `log N` many dyadic blocks.

Conclusion: in the fixed-share smooth interior, the omitted separability step costs `log(N)^{O(1)}` (indeed, with fixed normalized weights the separation L1 mass is `O(1)` before bookkeeping logs), **not** a positive power of `N`. Route088 should state this lemma explicitly rather than assume separability.

If `H0<1` (`AC<N` by a fixed power), every nonzero integer frequency is already in the Fourier tail; repeated integration by parts gives arbitrary power saving after choosing enough derivatives. Uniformity again fails if `AC/N` approaches 1 at an `N`-dependent rate without a fixed margin.

## 6. Fixed-g aggregation: primorial stress test

The parent text only said that `g=1` is worst. Tracking the powers makes this stronger.

For fixed `g`, relative to `g=1`:

- Poisson prefactor `gD/A`: `g^(+1)`;
- three L2 norms `sqrt(A/g)sqrt(C/g)sqrt(H1/g)`: `g^(-3/2)`;
- BC first term `(H_g A_g C_g)^(7/20)(A_g+C_g)^(1/4)`: `g^(-21/20-1/4)`;
- BC second term `(H_g A_g C_g)^(3/8)(H_gA_g+H_gC_g)^(1/8)`: `g^(-9/8-1/4)`.

Therefore the two fixed-g contributions decay as

`g^(-9/5)` and `g^(-15/8)`.

So even for a primorial `N`, summing the principal BC bounds over admissible `g|N` is bounded by convergent zeta sums; no `tau(N)` loss is needed at this stage. The ubiquitous BC `N^eps` factor remains, and any other divisor-count loss would at worst be `N^{o(1)}`, absorbable only when a **fixed** power margin is present.

For `g` so large that `H_g<1`, use the Fourier-tail estimate rather than pretending there is a BC frequency interval of length below 1.

## 7. Exponents recomputed from scratch

Let

`A=N^alpha`, `C=N^gamma`, `s=alpha+gamma`, `m=max(alpha,gamma)`.

In the macroscopic interior take `D~N^(1-gamma)` and, for `g=1`,

`H~N^(s-1)`, `D/A~N^(1-s)`.

The L2 product is

`A^(1/2) C^(1/2) H^(1/2) = N^(s-1/2)`.

The first BC bracket contributes

`(HAC)^(7/20)(A+C)^(1/4)
 = N^((7/20)(2s-1)+m/4)`.

After the prefactor and L2 norms this is

`E1 = (7/10)s + (1/4)m + 3/20`.

The second BC bracket gives

`E2 = (7/8)s + (1/8)m`.

No missing `H`, `D/A`, or square-root norm was found.

Stress points:

- `(alpha,gamma)=(1/2,1/2)`: `E1=39/40`, `E2=15/16`.
- `(3/5,2/5)` or `(2/5,3/5)`: `E1=1`, `E2=19/20`; hence the endpoints do **not** have a fixed power saving.
- On `alpha+gamma=1`, `E1<1` iff `max(alpha,gamma)<3/5`, i.e. exactly `2/5<alpha,gamma<3/5`; `E2` is weaker there.
- On the symmetric line `alpha=gamma=t`, `E1<1` iff `t<17/33`; `E2<1` until `t<8/15`, so `E1` binds.

The persisted script `outputs/G166/exponent_audit.py` recomputes these with exact rational arithmetic. It ran successfully and also verifies the fixed-g powers `-9/5` and `-15/8`.

## 8. Bettin–Chandee Corollary c1, exact comparison

BC c1 treats

`m1 n2 - m2 n1 = Delta`

with smooth weights in `m1,m2` and arbitrary coefficients in `n1,n2`. Its main is

`sum_{(n1,n2)|Delta} (n1,n2)/(n1 n2) alpha_n1 beta_n2
 * int f((x+Delta)/n2) g(x/n1) dx`,

and its error is

`O( (eta R)^(3/2) ||alpha|| ||beta||
    (N1 N2)^(7/20) (N1+N2)^(1/4+eps) (M1M2)^eps )`,

where

`R=M1 N2/(M2 N1) + M2 N1/(M1 N2)`.

The proof Section `pc1` explicitly produces a sum over divisors `d|Delta`, nonzero frequencies, the reciprocal phase `e((h Delta/d) inv(n1)/n2)`, and then applies `thm:boundTri` with Remark `ptrmk`. It also explicitly notes that one may assume `|Delta|<=4 D_BC` with `D_BC=M1N2+M2N1`; there is no assumption that `Delta` is fixed or small. Thus `Delta=N` is permitted in the relevant geometry.

For Route086/088 use the determinant-size assignment

`M1=B`, `M2=D`, `N1=C`, `N2=A`.

Then

`R = BA/(DC) + DC/(BA)`,

exactly as Route088 states. In a fixed-share interior, `R=O(1)`.

With Möbius coefficient norms `||alpha||<=C^(1/2)`, `||beta||<=A^(1/2)`, the c1 error, after restoring the two logarithmic amplitudes, is

`log(N)^{O(1)} N^eps (AC)^(17/20) (A+C)^(1/4)`.

Thus

`E_det = (17/20)s + (1/4)m`.

At the root center this is again `39/40`. On `s=1`, c1 gives precisely the same open root segment `2/5<alpha,gamma<3/5`. On `alpha=gamma=t`, c1 only reaches `t<20/39`, slightly weaker than the custom Poisson/BC threshold `t<17/33` once `s>1`.

BC also explicitly quotes the older DFI95 determinant error

`(eta R)^(19/8) ||alpha|| ||beta|| (N1N2)^(3/8)(N1+N2)^(11/48+eps)(M1M2)^eps`.

Under the Route088 determinant assignment this gives

`E_DFI=(7/8)s+(11/48)m`.

Thus the old determinant technology already gives `95/96` at the root center, the root segment `5/11<alpha,gamma<6/11`, and symmetric reach `t<48/95`. The independently inspected primary DFI97 bilinear Theorem 2 has the same characteristic `3/8` and `11/48` exponents. I do not upgrade the exact DFI95 determinant statement to an independently read primary claim because the accessible DFI95 chapter preview did not expose its body; its exact determinant formula here is BC's explicit comparison.

The raw `log b`, `log d` weights do not satisfy a unit-amplitude c1 hypothesis until normalized. Divide the two smooth weights by `log N`, apply c1 with the standard fixed smooth derivative family (or a polylogarithmic `eta`), and restore at most `log(N)^2` plus derivative bookkeeping. This is harmless against a fixed power margin, but it should not be silently omitted.

## 9. The plus-sign issue in c1

The printed c1 is a **difference** determinant with positive `m1,m2`. So Route088 must not cite c1 verbatim for `ab+cd=N`.

However the plus variant is proof-stable. Reflect the second smooth determinant variable: write `y=-m2`. Then

`m1 n2 + d n1 = Delta`

becomes

`m1 n2 - y n1 = Delta`, with `y` supported on a negative dyadic interval. In the c1 Poisson proof this reflection sends the smooth integration coordinate to its negative and changes only signs of the reciprocal / smooth perturbation phases. `thm:boundTri` and Remark `ptrmk` depend on `|vartheta|` and derivative magnitudes, so the error bound and `R` are unchanged. Equivalently, one can derive this reflected case directly from the exact Route088 Poisson formula plus the separation lemma in Section 5, so the root saving does not rely on treating the reflected c1 as a black box.

The reflected c1 main, with `n1=c`, `n2=a`, becomes after `x=-ct`

`(a,c)/a * int f((N-c t)/a) g_+(t) dt`,

under the exact condition `(a,c)|N`. This is **identically the h=0 Poisson main** found in Section 2. Hence no gcd density, sign, or local singular factor is missing.

Classification: the plus-sign c1 formula is an internally derived, literature-dependent corollary; it is not the literal printed statement and should be labeled as such.

## 10. Main-term compatibility and what does not close

The local theorem has the form

`T_box = M0_box + nonzero-frequency error`.

The hostile audit found no justification for deleting `M0_box`, and G138 already shows why boxwise main deletion is dangerous. The c1 main confirms the same gcd-weighted local lattice density.

This is algebraically compatible with the Route083/085 philosophy: zero modes must be recombined over the full smooth partition before one invokes the already-proved global centered-major cancellation. But G166 does **not** promote this to a global Goldbach closure, for three reasons:

1. A uniform fixed power margin is available only on compact subregions strictly inside the exponent inequalities. Boxes approaching `alpha=3/5` or `2/5` at an `N`-dependent distance can have margin `O(1/log N)`, which is not enough to absorb logs/`N^eps`.
2. Additive-share endpoints (`AB/N` or `CD/N` tending to zero) make the true Fourier length and c1 ratio grow. Route088's macroscopic interior theorem does not cover them.
3. The special `d=1` atom has `G_N(1)=S(N)` and is not a smooth `log d` determinant block. It must be treated separately. By contrast `b=1` vanishes because `log 1=0`.

A standard smooth/dyadic partition contributes only `log(N)^{O(1)}` boxes. Therefore any **fixed compact interior region** with exponent margin `delta>0` sums safely after choosing the BC epsilon smaller than that margin. What remains is coverage/recombination of transition and boundary regions, not the central root box itself.

## 11. Hostile verdict

I tried to falsify normalization, sign, gcd, theta-coprimality, frequency length, coefficient norms, exponent arithmetic, divisor aggregation, and c1 main matching.

- No fatal error was found in the **macroscopic fixed-share interior** root-saving mechanism.
- The previously implicit amplitude-separation step is repairable with an explicit compact-smooth Fourier-series lemma at no polynomial cost.
- The `N^(39/40+eps) log(N)^{O(1)}` center error survives.
- The exact root-line saving region is open: `2/5<alpha,gamma<3/5`; endpoints have exponent 1 and are not covered with fixed power saving.
- The custom Poisson/BC estimate is slightly stronger than direct c1 for symmetric `s>1`: `t<17/33` versus c1's `t<20/39`.
- c1's plus-sign use requires a reflected proof variant, not a verbatim citation, but its main and error are consistent with the exact Poisson derivation.
- This is a **local candidate lemma**, not a closure of Route085 and not a proof of Goldbach. Boundary shares, exponent-transition strips, the `d=1` atom, and exact global recombination remain to be audited/covered.
