# G333 RESULT — opening `kappa=mu*mu` before Route125 BC compression

## Verdict

**Negative method certificate, with an exact signed gcd/Poisson reduction.** Opening
\[
\kappa(m)=(\mu*\mu)(m)=\sum_{rs=m}\mu(r)\mu(s)
\]
before the Route125 arbitrary-`L^2` compression is algebraically legitimate and exposes two Möbius signs. After the exact overlap decomposition, Poisson and reciprocity, however, the currently audited Bettin--Chandee, Wright, Duke--Friedlander--Iwaniec/spectral, and Type-I interfaces yield **no complete power-saving exponent region beyond the hostile-certified Route125 wall**
\[
\alpha=\tfrac12,\qquad \beta=\tfrac{10}{19}.
\]

The strongest favorable use of Wright's partially-fixed-modulus theorem actually fails slightly *before* that wall: in the best factor orientation its fourth term requires
\[
\beta<\frac{21}{40}=0.525,
\]
whereas
\[
\frac{10}{19}=0.526315\ldots.
\]
At the Route125 boundary the Wright exponent is exactly
\[
\frac{761}{760}>1.
\]
This failure survives after restoring every gcd family: the relevant gcd powers are all absolutely summable. Thus the obstruction is the theorem exponent, not a hidden divisor-family loss.

Goldbach remains **OPEN**.

## 1. Exact opening and canonical gcd anatomy

Start from one central/macroscopic lifted box
\[
\mathcal S=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu,
\]
with original dyadic sizes
\[
a\asymp A,\qquad m\asymp M,\qquad f\asymp F,\qquad MF\asymp N.
\]
Open the convolution before any coefficient norm:
\[
\mathcal S=-\sum_{ab+rsf=N}\mu(a)\mu(r)\mu(s)\,\mathcal W.
\tag{1}
\]
Only squarefree `a,r,s` contribute. Put
\[
d=(r,s),\qquad r=dr_1,\qquad s=ds_1,
\]
so `d,r_1,s_1` are pairwise coprime. Then define successively
\[
u=(a,d),\qquad
v=(a/u,r_1),\qquad
w=(a/(uv),s_1),
\]
and
\[
d=ud_0,\quad r_1=vr_0,\quad s_1=ws_0,\quad a=uvw a_0.
\]
On Möbius support the seven variables
\[
u,v,w,d_0,r_0,s_0,a_0
\]
are pairwise coprime, and exactly
\[
\boxed{
a=uvw a_0,\qquad
r=uvd_0r_0,\qquad
s=uwd_0s_0.
}
\tag{2}
\]
The signs simplify without taking absolute values:
\[
\boxed{
\mu(a)\mu(r)\mu(s)=\mu(u)\mu(a_0)\mu(r_0)\mu(s_0).
}
\tag{3}
\]
Moreover
\[
(a,rs)=uvw=:g.
\]
The additive equation factors as
\[
ab+rsf
=g\bigl(a_0b+u d_0^2r_0s_0f\bigr).
\]
Hence every populated layer has `g|N`; setting
\[
N_0=N/g,\qquad U=u d_0^2,
\]
one gets the primitive equation
\[
\boxed{
a_0b+U r_0s_0f=N_0,\qquad (a_0,Ur_0s_0)=1.
}
\tag{4}
\]
This is the reusable exact κ-opening lemma.

`kappa_open_checker.py` verifies (2)--(4), including the sign identity, on 79,507 squarefree triples with several exact `b,f` tests per triple.

## 2. Poisson and reciprocity with both Möbius signs retained

Dyadically write
\[
r\asymp R,\qquad s\asymp S,\qquad RS\asymp M.
\]
By symmetry split the factor pairs so that `R>=S`; this costs only a factor 2 and `O(log N)` dyadic product boxes. In one fixed gcd layer,
\[
A_0\asymp A/g,
\]
\[
R_0\asymp \frac{R}{uvd_0},\qquad
S_0\asymp \frac{S}{uwd_0},\qquad
U=u d_0^2,
\]
and
\[
U R_0S_0\asymp M/g.
\]

For fixed `a_0,r_0,s_0`, (4) gives
\[
f\equiv N_0\overline{Ur_0s_0}\pmod{a_0}.
\]
Poisson in the smooth `f` variable has prefactor `F/A_0` and material frequency length
\[
\boxed{H_g\asymp A_0/F\asymp \frac{AM}{gN}.}
\tag{5}
\]
The zero mode is discussed separately below. For `h!=0`, the exact phase is
\[
e\!\left(N_0h\frac{\overline{Ur_0s_0}}{a_0}\right).
\tag{6}
\]
Reciprocity gives
\[
\boxed{
e\!\left(N_0h\frac{\overline{Ur_0s_0}}{a_0}\right)
=e\!\left(-N_0h\frac{\overline{a_0}}{Ur_0s_0}\right)
 e\!\left(\frac{N_0h}{a_0Ur_0s_0}\right).
}
\tag{7}
\]
The final factor is a smooth dyadic perturbation. For the negative theorem audit below, even granting the most favorable standard smooth Fourier/Mellin separation at `N^{o(1)}` cost does not produce an exponent saving.

Crucially, `mu(r_0)` and `mu(s_0)` are both still present at this stage. No positive Cauchy/BDH step has been used.

## 3. Existing theorem attachments

### 3.1 Bettin--Chandee: preserving both factors just returns Route125

Primary source: V. Bettin and S. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1, Theorem 1, PDF p.2. It treats
\[
\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\overline m/n\right)
\]
with arbitrary `L^2` coefficients and `(m,n)=1`; no arithmetic structure in a fourth independent factor is available to the theorem.

There are two basic legal choices after (7).

1. **Keep `r,s` together.** Grouping the denominator product back as `m=rs` gives coefficient
   \[
   \sum_{rs=m}\mu(r)\mu(s)=\kappa(m),
   \]
   exactly the hostile-certified Route125 application. Nothing has changed, and the wall at `alpha=1/2` remains `beta=10/19`.

2. **Fix one opened factor.** Then ordinary BC is a pointwise theorem in that outer factor, so its sign must be lost after the theorem and the full outer family count restored. Wright's theorem was designed precisely to improve this partially-fixed-modulus situation. Therefore the favorable Wright audit below is the relevant stronger test.

Thus opening κ is useful only if a theorem can exploit the second factor *without* either recombining it to κ or paying its full outer family.

### 3.2 Wright Theorem 2.1: favorable map and exact five-term ledger

Primary source: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, Theorem 2.1, PDF p.4. Its form is
\[
\mathcal B(M,N,A;R)=
\sum_{a,m,n\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\overline m/(nR)\right),
\]
with `M << N^2`, fixed `R << M^C`, arbitrary coefficient sequences, and the displayed five-term bound. The theorem is pointwise in the fixed factor `R`; it does not average its sign.

Choose the smaller opened factor as the fixed denominator factor. For one gcd layer set
\[
A_{\rm th}=H_g,\qquad
M_{\rm th}=A_0,\qquad
N_{\rm th}=R_0,\qquad
R_{\rm th}=Us_0,\qquad
\vartheta=-N_0.
\tag{8}
\]
Then `(M_th,N_th R_th)=1` follows exactly from (4), and `N_0` is a nonzero integer because `g|N`. The conductor is
\[
1+\frac{|\vartheta|A_{\rm th}}{M_{\rm th}N_{\rm th}}
\asymp 1+Us_0.
\tag{9}
\]
Hence Wright's explicit `R_th^{1/4}` and conductor factor together cost `R_th^{1/2}`.

For the generic gcd-free layer put
\[
A=N^\alpha,\quad M=N^\beta,\quad S=N^\sigma,
\quad R=N^{\beta-\sigma},
\quad 0\le\sigma\le\beta/2.
\]
After the `L^2` norms, theorem length factor, Poisson prefactor, and the unavoidable pointwise summation over all `s`, the common base exponent is
\[
E_0=\alpha+\beta+\frac\sigma2.
\]
The five terms of Wright Theorem 2.1 then give
\[
\boxed{W_1=\alpha+\frac78\beta+\frac58\sigma,}
\]
\[
\boxed{W_2=\frac34\alpha+\frac98\beta+\frac12\sigma,}
\]
\[
\boxed{W_3=\frac{21}{20}\alpha+\frac45\beta+rac12\sigma+\frac1{20},}
\]
where `W_3` uses the theorem statement's `A_th^{-1/20}`, and
\[
\boxed{W_4=\frac{13}{20}\alpha+\beta+rac7{20}\sigma+rac3{20},}
\]
\[
\boxed{W_5=\frac12\alpha+\frac{11}{8}\beta+rac18\sigma.}
\tag{10}
\]
The source has a known stronger proof-form exponent in its third term; it is irrelevant here because `W_4` is the obstruction.

At `alpha=1/2`, every `W_j` is minimized by fixing the smaller possible factor, i.e. by taking the smallest `sigma`. Already at `sigma=0`,
\[
W_4=\frac{19}{40}+\beta.
\]
Therefore Wright requires
\[
\boxed{\beta<\frac{21}{40}=0.525.}
\tag{11}
\]
At the Route125 wall,
\[
W_4\left(\tfrac12,\tfrac{10}{19},0\right)
=\frac{761}{760}>1.
\tag{12}
\]
The checker records all five values there:
\[
\frac{73}{76},\quad
\frac{147}{152},\quad
\frac{757}{760},\quad
\frac{761}{760},\quad
\frac{37}{38}.
\]
So even the optimal opened-factor Wright orientation does not reach the existing BC frontier.

The generic layer also satisfies Wright's structural hypothesis: with `R>=S`,
\[
A_0\ll R_0^2
\]
has exponent condition `alpha <= 2(beta-sigma)`, which holds with room near `alpha=1/2, beta>=10/19` because `beta-sigma>=beta/2>1/4`. Thus (12) is a genuine exponent failure, not a theorem-domain failure.

### 3.3 Full gcd ledger for Wright

Before the five parenthetical Wright terms, the layer weight after the `s_0` family is
\[
A M S^{1/2}\,
 u^{-3}v^{-2}w^{-5/2}d_0^{-3/2}\,N^{o(1)}.
\tag{13}
\]
After inserting terms 1--5 respectively, the powers of `(u,v,w,d_0)` are
\[
(-23/8,-15/8,-5/2,-11/8),
\]
\[
(-23/8,-15/8,-19/8,-3/2),
\]
\[
(-29/10,-19/10,-12/5,-3/2),
\]
\[
(-14/5,-9/5,-43/20,-33/20),
\]
\[
(-23/8,-15/8,-2,-15/8).
\tag{14}
\]
Every exponent is strictly below `-1`, so the gcd layers are absolutely summable wherever the theorem hypotheses hold. This confirms that no polynomial gcd-family count was hidden in (10)--(12).

### 3.4 Duke--Friedlander--Iwaniec / spectral bilinear technology

Primary source: W. Duke, J. Friedlander, H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23--43. Theorem 2 on printed p.24, equation (1.5), states for fixed positive integer `a` and arbitrary coefficient sequences
\[
B(M,N)\ll \|\alpha\|\|\beta\|
(a+MN)^{3/8}(M+N)^{11/48+\varepsilon}.
\]
Theorem 3 on the same page gives the combined envelope
\[
B(M,N)\ll \|\alpha\|\|\beta\|
(a+MN)^{14/29}(M+N)^{1/58+\varepsilon}.
\]

For each Poisson frequency `h`, group the denominator product and apply Theorem 2 to the reciprocal pair `(a_0,rs)`. Since
\[
a_{\rm DFI}=N_0|h|\ll AM
\]
on material frequencies, and since `(F/A)H=1` in the generic layer, the complete `h`-triangle gives exponent
\[
E_{\rm DFI,2}
=\frac78(\alpha+\beta)+\frac{11}{48}\max(\alpha,\beta).
\tag{15}
\]
At `alpha=1/2`, `beta>=1/2`, this is power-saving only for
\[
\boxed{\beta<\frac{27}{53}=0.509433\ldots.}
\tag{16}
\]
Theorem 3 gives
\[
E_{\rm DFI,3}
=\frac{57}{58}(\alpha+\beta)+\frac1{58}\max(\alpha,\beta),
\]
so at `alpha=1/2` it requires
\[
\boxed{\beta<\frac{59}{116}=0.508620\ldots.}
\tag{17}
\]
Thus Theorem 2 is the better DFI estimate near the wall, but both lie well inside the already-solved BC region.

A direct completion/Kuznetsov maneuver does not improve this ledger with the audited tools: after completion the dual coefficient array depends on the modulus and has full dual length. Any further spectral gain would require a theorem retaining the opened Möbius signs in that modulus-dependent family; no such cited theorem was found.

### 3.5 Type-I restoration cannot touch the generic exterior layer

For Type-I technology G333 uses the already hostile-certified project interface of Route127 rather than importing a new external theorem. Before Poisson, for fixed `(a,s,f)`, the `mu(r)` variable lies in one progression modulo
\[
q_r=\frac{a}{(a,sf)}.
\tag{18}
\]
Similarly
\[
q_s=\frac{a}{(a,rf)}.
\tag{19}
\]
In the generic coprime layer these are both `asymp A`. The longest opened Möbius factor has length at most `M`; hence a square-root Möbius-BV interface would require, even optimistically,
\[
A\lesssim M^{1/2}(\log N)^{-B}.
\]
At `alpha=1/2` and every central `beta<1`, this fails. Type-I can remove gcd-heavy sublayers where (18) or (19) drops, but it cannot remove the generic coprime layer and therefore cannot yield a complete new exterior box.

## 4. Zero frequency, endpoints, and family counts

The task explicitly starts beyond the Route125 off-zero wall. The zero frequency is already hostile-certified by Routes128/135:
\[
Z^{(0)}(N)\ll_J N(\log N)^{-J}.
\]
Opening κ is an exact identity, so after **full recombination** of all `r,s` and gcd layers the same zero mode is recovered. G333 does not claim that each dyadic `s`-sector has a negligible zero mode; sectorwise deletion of principal/zero terms would be illegal.

The remaining bookkeeping costs are subpower:

- `O(log N)` dyadic factor pairs `R,S` with `RS~M`, after symmetry `R>=S`;
- polylogarithmically many smooth/Mellin separation modes to isolate the logarithmic quotient and the smooth reciprocity correction;
- absolutely summable gcd families in the favorable Wright calculation, as shown in (14);
- positive and negative Poisson frequencies are conjugate-size families and cost only a factor 2.

The large-frequency tail remains arbitrary-power small by the same smooth Poisson integration-by-parts mechanism already certified in Route125/135.

## 5. Relation to Route138

Current parent Route138 is a separate **uncertified parent candidate** that applies a pre-Poisson Maynard product-progression theorem only on a factorable reduced-`a` subsector and records a candidate range crossing `10/19`. G333 neither certifies nor refutes that mechanism. It is not a consequence of exploiting both opened κ signs, and it is not yet a complete Route125 box deletion because the modulus-anatomy complement and principal/zero recombination remain unresolved.

Therefore G333's conclusion is specifically:

\[
\boxed{
\text{Opening }\kappa=\mu*\mu\text{ does not, with the audited post-Poisson BC/Wright/DFI/Type-I tools, extend the complete Route125 region beyond }\beta=10/19.
}
\]

## 6. Status ledger

- Exact κ-opening and seven-variable coprime gcd decomposition: **proved_lemma**.
- Sign identity (3), reduced equation (4), frequency scale (5), reciprocity (7): **proved_lemma**.
- Wright mapping and five exponent formulas (10): **literature-dependent proved implication**; exact rational checker passes.
- Gcd summability (13)--(14): **proved_lemma / exact arithmetic check**.
- Wright obstruction `761/760`: **negative method certificate**.
- DFI Theorem 2/3 thresholds (16)--(17): **literature-dependent negative method certificate**.
- Generic Type-I failure: **proved quantitative comparison using the hostile-certified Route127 interface**.
- Any theorem exploiting the outer `mu(s_0)` sign jointly with the reciprocal family without regrouping `rs`: **open**.
- Route125 exterior `beta>=10/19+o(1)` at `alpha~1/2`: **open**.
- Goldbach conjecture: **OPEN**.
