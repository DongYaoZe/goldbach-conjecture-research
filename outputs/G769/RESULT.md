# G769 RESULT 鈥?sign-preserving two-dimensional delta/Poisson exposes a reciprocal determinant kernel, but no source-legal sub-`N` bound

Date: 2026-09-01
Durable logical session: `s_f539a88d4ab7efb1b7908d19`
Task: `G769 鈥?Global gcd-incidence two-dimensional delta/Poisson architecture`

## Verdict

**POSITIVE EXACT TRANSFORM + FIXED-POWER SUPPORT REDUCTION + SHARP THEOREM-INTERFACE OBSTRUCTION. NO GOLDBACH CLOSURE.**

Starting independently from the fixed-even-`N` double-divisor expansion, G769 applies Heath-Brown's exact delta symbol to the physical equation

\[
 dr+es=N
\]

and then performs **two-dimensional Poisson summation in the two physical quotient variables `r,s` before either M枚bius prime-detector sign is put into a positive norm**.

The transform is exact on each smooth dyadic block. Its global dual structure is:

1. the dual zero mode is possible exactly when the circle modulus divides both divisor variables, `q|d` and `q|e`; summing the primitive circle numerator gives the Ramanujan factor `c_q(N)`;
2. in the favorable primitive sector `(de,q)=1`, every nonzero mode has the exact reciprocal kernel

\[
\boxed{
\mathbf 1_{\,me\equiv nd\ (q)}\,
 e_q\!\left(Nm\bar d\right)
}
\tag{V.1}
\]

with both physical coefficients `mu(d) log d` and `mu(e) log e` still present;
3. writing

\[
me-nd=tq
\tag{V.2}
\]

splits the primitive dual family into a dual diagonal `t=0` and an off-diagonal determinant family `t!=0`;
4. on macroscopic physical blocks, the Heath--Brown kernel itself contributes a small-`q` frequency scale. The correct dual lengths are

\[
|m|\ll N^{o(1)}\left(\frac qR+\frac DQ\right),\qquad
|n|\ll N^{o(1)}\left(\frac qS+\frac EQ\right).
\]

Consequently a material primitive nonzero mode must lie in the modulus-dependent wedge

\[
\boxed{DE\ge qQ\,N^{-o(1)}}.
\tag{V.3}
\]

Thus the top delta-modulus sector `q asymp Q=N^{1/2}` is indeed forced to `DE>=N^{1-o(1)}`, while a block with `DE<=N^{1-delta}` can survive only at the fixed-power shorter moduli `q<=N^{1/2-delta+o(1)}`. This is a real support reduction, but not a global deletion of all low-`DE` modes.

However, the same Poisson step also reveals why the obvious modern Kloosterman route does **not** presently close. The compatibility selector `me == nd (mod q)` ties the second M枚bius sequence back to the triple `(m,d,q)`. If one maps the visible reciprocal phase to Bettin--Chandee by `(a,m,n)=(m,d,q)`, the remaining coefficient is

\[
\Gamma(m,d,q)
=
\sum_{e,n:\,me\equiv nd\,(q)}
\mu(e)\log e\; I_{q,d,e}(m,n),
\tag{V.4}
\]

which is a joint three-variable object, not a separated coefficient `nu_m alpha_d beta_q`. Making it positive by Cauchy/absolute values destroys the second physical M枚bius sign before the desired extra saving is obtained. Wright's 2026 partially-fixed-modulus refinement still requires a separated Kloosterman-fraction architecture; Blomer--Pascadi 2026 treats a fixed-modulus bilinear form in **complete Kloosterman sums**, not (V.1) with the determinant selector. No directly applicable primary-source theorem found here bounds (V.1) with both M枚bius signs live.

The criticality is quantitative. On the hardest large-divisor face `D,E asymp N`, `R,S asymp 1`, `q asymp Q=N^{1/2}`, the exact transform has raw scale `N^2` after the `Q^{-2}` delta normalization. Independent square-root cancellation in the two length-`N` physical M枚bius directions supplies exactly the relative factor `N^{-1}` needed merely to return to the natural `N` remainder scale. **Any `o(N)` result therefore needs a further gain while both signs remain coupled.** If the compatibility selector in (V.1) were illegally deleted and the coefficients became separated, Bettin--Chandee's primary Theorem 1 would formally save a fixed power (on this model block, `N^{-1/20}` over the corresponding trivial trilinear bound). The actual selector is precisely what prevents that saving from being attached source-legally.

There is also an unavoidable hostile face: `r=s=1` contains the fixed-target additive correlation

\[
\boxed{
\sum_{d+e=N}\mu(d)\mu(e)\log d\log e.
}
\tag{V.5}
\]

Thus any architecture that dyadically isolates quotient faces and then sums their absolute values must control a fixed-`N` binary M枚bius correlation of essentially the same type of difficulty. G769 does **not** claim that (V.5) lower-bounds the full remainder: different quotient faces can cancel. It does show that ordinary blockwise positive-norm estimates cannot be advertised as a parity-breaking proof.

**Net answer to the task's gain question:** the two-dimensional transform gives a genuine reciprocal kernel and a fixed-power **modulus/support** reduction, but G769 obtains **no source-certified fixed power or logarithmic saving below the global `N`-scale remainder**. A new estimate must treat the reciprocal phase and the determinant compatibility selector jointly, before either M枚bius family is erased.

Goldbach remains **OPEN**.

---

## 1. Independent fixed-`N` starting identity

For a fixed even integer `N`, define

\[
R_\Lambda(N)
:=\sum_{1\le x<N}\Lambda(x)\Lambda(N-x).
\]

Using the exact identity

\[
\Lambda(n)=-\sum_{d\mid n}\mu(d)\log d
\]

in both factors gives

\[
\boxed{
R_\Lambda(N)
=
\sum_{\substack{d,r,e,s\ge1\\dr+es=N}}
\lambda_d\lambda_e,
\qquad
\lambda_d:=\mu(d)\log d.
}
\tag{1.1}
\]

This derivation is independent of G745. No target average is introduced and neither M枚bius sign has been replaced by an absolute value.

Insert a smooth dyadic partition of unity in `d,e,r,s`. A typical block is

\[
\mathcal S(D,E,R,S)
=
\sum_{d,e,r,s}
\lambda_d\lambda_e
W_D(d)W_E(e)W_R(r)W_S(s)
\delta(dr+es-N),
\tag{1.2}
\]

where the `W`'s are smooth, compactly supported on dyadic intervals. Blocks that can meet the physical equation satisfy, up to fixed support constants,

\[
DR+ES\asymp N.
\tag{1.3}
\]

For the central/macroscopic analysis below it is useful to write

\[
X:=DR\asymp N,
\qquad
Y:=ES\asymp N.
\tag{1.4}
\]

Boundary blocks with one of `X,Y=o(N)` remain exact parts of (1.2), but the clean high-product support lemma is stated for (1.4).

**Status:** `proved_lemma`.

---

## 2. Exact delta symbol and two-dimensional Poisson before positivity

G769 directly checked D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, Theorem 1. For integer `k` and `Q>1`, that theorem gives

\[
\delta(k)
=c_QQ^{-2}
\sum_{q\ge1}\sum_{c\bmod q}^{*}
 e_q(ck)
 h\!\left(\frac qQ,\frac{k}{Q^2}\right),
\tag{2.1}
\]

with `c_Q=1+O_A(Q^{-A})` for every fixed `A`, and a smooth kernel `h`. We use (2.1) only as an exact identity. Take the natural `Q=N^{1/2}` (harmless `N^{o(1)}` perturbations are allowed in support bookkeeping).

For fixed `q,c,d,e`, put

\[
F_{q,d,e}(x,y)
:=W_R(x)W_S(y)
 h\!\left(\frac qQ,
 \frac{dx+ey-N}{Q^2}\right).
\tag{2.2}
\]

With Fourier convention

\[
\widehat F(\xi,\eta)
=
\iint_{\mathbb R^2}
F(x,y)e(-\xi x-\eta y)\,dx\,dy,
\]

ordinary Poisson summation after splitting `x,y` into residue classes modulo `q` gives the exact identity

\[
\boxed{
\sum_{r,s\in\mathbb Z}
F_{q,d,e}(r,s)e_q(cdr+ces)
=
\sum_{\substack{m\equiv-cd\,(q)\\n\equiv-ce\,(q)}}
\widehat F_{q,d,e}\!\left(\frac mq,\frac nq\right).
}
\tag{2.3}
\]

Therefore

\[
\boxed{
\begin{aligned}
\mathcal S(D,E,R,S)
={}&c_QQ^{-2}
\sum_{q\ge1}\sum_{c(q)}^*e_q(-cN)
\sum_{d,e}\lambda_d\lambda_eW_D(d)W_E(e)\\
&\times
\sum_{\substack{m\equiv-cd\,(q)\\n\equiv-ce\,(q)}}
I_{q,d,e}(m,n),
\end{aligned}}
\tag{2.4}
\]

where

\[
I_{q,d,e}(m,n)
:=\widehat F_{q,d,e}(m/q,n/q).
\tag{2.5}
\]

Equation (2.4) is the requested sign-preserving two-dimensional architecture. The coefficients `lambda_d lambda_e` are still exactly the two physical prime-detector signs.

**Status:** `proved_lemma`; (2.1) is `literature`, directly checked in the primary source.

---

## 3. Fourier support and dual lengths

The small-`q` behavior of Heath--Brown's kernel must be kept. His Lemmas 4--5 show that, with `x=q/Q`, variation in the second argument occurs on relative scale `x`; after the chain rule in (2.2), an `x`-derivative can therefore cost

\[
R^{-1}+\frac{d}{qQ}
\]

(up to harmless fixed powers handled by repeated integration by parts), and similarly a `y`-derivative costs `S^{-1}+e/(qQ)`. Since the Poisson frequency is `m/q` or `n/q`, the material dual support is

\[
\boxed{
|m|\ll N^{o(1)}\left(\frac qR+\frac DQ\right),
\qquad
|n|\ll N^{o(1)}\left(\frac qS+\frac EQ\right).
}
\tag{3.1}
\]

Thus, using `R asymp N/D`, `S asymp N/E`, the natural dual lengths satisfy

\[
\boxed{
M^*\ll N^{o(1)}D\left(\frac qN+\frac1Q\right),
\qquad
N^*\ll N^{o(1)}E\left(\frac qN+\frac1Q\right).
}
\tag{3.2}
\]

For `q<=Q=N^{1/2}`, these are at most `N^{o(1)}D/Q` and `N^{o(1)}E/Q`, and for the top sector `q asymp Q` both terms have the same size. This correction is essential: small circle moduli can support reciprocal modes even when `DE<N`.

**Status:** `proved_lemma` (smooth Fourier decay).

---

## 4. Global dual zero mode

Set `m=n=0` in (2.3). Because `c` is a unit modulo `q`, the two congruences are equivalent to

\[
q\mid d,
\qquad
q\mid e.
\tag{4.1}
\]

Thus the exact dual zero-mode contribution on a block is

\[
\boxed{
\mathcal Z
=
c_QQ^{-2}
\sum_{q\ge1}c_q(N)
\sum_{\substack{d,e\\q\mid d,\ q\mid e}}
\lambda_d\lambda_eW_D(d)W_E(e)
I_{q,d,e}(0,0),
}
\tag{4.2}
\]

where

\[
c_q(N)=\sum_{c(q)}^*e_q(-cN)
\]

is the Ramanujan sum.

This is the literal zero mode of the **delta/Poisson** coordinate. It should not be silently identified term-by-term with G745's completed Euler zero mode: the latter comes from a different completion and already sums to `mathfrak S(N)N`. Formula (4.2) contains the finite `Q`-dependent delta kernel and must be recombined with the other modes before such an identification is justified.

On nonzero M枚bius support, `d,e` are squarefree, so every `q` in (4.1) is automatically squarefree. The zero mode is therefore explicitly a common-gcd incidence family.

**Status:** `proved_lemma`.

---

## 5. Primitive nonzero modes: exact reciprocal determinant kernel

Consider first the favorable primitive circle sector

\[
(de,q)=1.
\tag{5.1}
\]

The congruences in (2.3) imply

\[
m\equiv-cd\pmod q,
\qquad
n\equiv-ce\pmod q.
\]

Since `d,e,c` are units modulo `q`, so are `m,n`, and

\[
\boxed{me\equiv nd\pmod q.}
\tag{5.2}
\]

Conversely, if `(mde,q)=1` and (5.2) holds, then the circle numerator is uniquely reconstructed as

\[
\boxed{
c\equiv-m\bar d\equiv-n\bar e\pmod q.}
\tag{5.3}
\]

Consequently

\[
e_q(-cN)
=
\boxed{e_q(Nm\bar d)}
=
e_q(Nn\bar e).
\tag{5.4}
\]

The primitive part of (2.4) is therefore exactly of the shape

\[
\boxed{
\begin{aligned}
\mathcal K_{\rm prim}
={}&c_QQ^{-2}
\sum_q\sum_{\substack{d,e\\(de,q)=1}}
\lambda_d\lambda_e W_D(d)W_E(e)\\
&\times
\sum_{\substack{m,n\\me\equiv nd\,(q)}}
 e_q(Nm\bar d)
 I_{q,d,e}(m,n).
\end{aligned}}
\tag{5.5}
\]

No sign has been lost. This is the central G769 reciprocal kernel.

The finite checker `CHECKER.py` exhaustively verifies (4.1), (5.2)--(5.4), the converse reconstruction, and the diagonal parametrization below on tens of thousands of small cases.

**Status:** `proved_lemma`; finite check is diagnostic only.

---

## 6. Dual diagonal and off-diagonal

Write the compatibility relation as

\[
\boxed{me-nd=tq,\qquad t\in\mathbb Z.}
\tag{6.1}
\]

### 6.1 Dual diagonal `t=0`

Let

\[
g=(d,e),\qquad d=ga,\qquad e=gb,\qquad(a,b)=1.
\]

Then

\[
me=nd
\]

is equivalent to

\[
\boxed{m=ak,\qquad n=bk}
\tag{6.2}
\]

for an integer `k`. In the primitive circle sector `(de,q)=1`, (5.4) simplifies further:

\[
\boxed{
e_q(Nm\bar d)=e_q(Nk\bar g).}
\tag{6.3}
\]

On nonzero M枚bius support `d,e` are squarefree, so `g,a,b` are pairwise coprime and

\[
\boxed{
\mu(d)\mu(e)=\mu(a)\mu(b).
}
\tag{6.4}
\]

Thus the common-`g` M枚bius sign cancels algebraically before positivity, exactly as in the independently rechecked gcd descent.

From (3.1) and (6.2),

\[
|k|\ll N^{o(1)}g\left(\frac qN+\frac1Q\right)
\ll N^{o(1)}\frac gQ,
\tag{6.5}
\]

because `q<=Q` and `Q^2=N`. Hence a **nonzero** diagonal mode requires

\[
\boxed{g\ge Q\,N^{-o(1)}=N^{1/2-o(1)}.}
\tag{6.6}
\]

Thus the nonzero dual diagonal is restricted to a huge common gcd independently of whether the circle modulus is at the top scale or smaller:

\[
\boxed{g\ge N^{1/2-o(1)}}.
\tag{6.7}
\]

This is a severe common-gcd resonance. It is not automatically negligible because the common M枚bius sign has disappeared and the remaining phase (6.3) must do real work.

### 6.2 Off-diagonal `t!=0`

Using (3.1) and `D,E` for the divisor lengths,

\[
|me-nd|
\ll N^{o(1)}DE\left(\frac qN+\frac1Q\right)
\ll N^{o(1)}\frac{DE}{Q}.
\]

Therefore

\[
\boxed{|t|\ll N^{o(1)}\frac{DE}{qQ}.}
\tag{6.8}
\]

For the top circle sector `q asymp Q`, this specializes to `|t|<<N^{o(1)}DE/N`; for smaller `q`, a correspondingly longer determinant range survives.

**Status:** `proved_lemma` at exponent/smooth-tail resolution.

---

## 7. Modulus-dependent wedge support for primitive reciprocal modes

The corrected small-`q` Fourier lengths give a sharper but weaker-than-global deletion. Fix a macroscopic block satisfying (1.4). Suppose for some fixed `epsilon>0` that

\[
qQ\ge N^{\epsilon}DE.
\tag{7.1}
\]

Then (6.8) gives `|t|<1` for all material modes once `N` is large, so `t=0`. But (7.1) implies `DE<N`, hence

\[
g=(d,e)\le\sqrt{de}\ll\sqrt{DE}<Q
\]

by a fixed-power margin, whereas a nonzero diagonal requires `g>=Q N^{-o(1)}` by (6.6). Thus `k=0`, hence `m=n=0`; for `q>1` this contradicts `(de,q)=1` and `m congruent -cd (mod q)` with `c,d` units.

Equivalently, after the usual smooth Fourier-tail interpretation,

\[
\boxed{
qQ\ge N^{\epsilon}DE
\quad\Longrightarrow\quad
\mathcal K_{\rm prim,nonzero}
=O_{A,\epsilon}(N^{-A})
}
\tag{7.2}
\]

for every fixed `A`. Therefore every material primitive nonzero mode lies in the wedge

\[
\boxed{DE\ge qQ\,N^{-o(1)}.}
\tag{7.3}
\]

Two useful consequences are:

1. **Top delta moduli.** If `q asymp Q=N^{1/2}`, then
   \[
   DE\ge N^{1-o(1)}.
   \tag{7.4}
   \]
2. **Low divisor product.** If `DE<=N^{1-delta}` for a fixed `delta>0`, then any primitive nonzero mode must have
   \[
   q\le N^{1/2-delta+o(1)}.
   \tag{7.5}
   \]
   Thus the entire top fixed-power portion of the circle-modulus range disappears, but smaller moduli remain.

This modulus/divisor-product wedge is the main positive structural gain of G769. It is a support reduction, not yet an error estimate, and it is deliberately weaker than the overstrong global low-`DE` deletion that one would obtain by forgetting the small-`q` variation scale of Heath--Brown's kernel.

Nonprimitive sectors `(de,q)>1` are not discarded: they remain exactly present in (2.4). Their gcd constraints can only increase arithmetic coupling, and G769 does not claim (7.2) for them without a further local-factor descent. The primitive sector is already sufficient to expose the theorem-interface bottleneck.

**Status:** `proved_lemma` for the stated primitive/macroscopic sector, using the primary delta-kernel derivative bounds.

---

## 8. The hardest quotient face already contains fixed-`N` M枚bius correlation

The exact lattice (1.1) has the face

\[
r=s=1.
\]

Its contribution is

\[
\boxed{
\mathcal F_{1,1}(N)
=
\sum_{d+e=N}
\mu(d)\mu(e)\log d\log e.
}
\tag{8.1}
\]

This is a fixed-target additive two-point M枚bius correlation. The `D,E asymp N`, `R,S asymp1` delta/Poisson block is an invertible transform of this type of object; Poisson does not erase its arithmetic difficulty.

This does **not** prove that the full G745 remainder is at least as large as (8.1). Different `(r,s)` faces can cancel, and the full double-divisor identity is more structured than one face. The rigorous consequence is narrower:

> Any strategy that first takes a positive norm/absolute value over quotient faces and then tries to show each face is `o(N)` must in particular solve a fixed-`N` binary M枚bius correlation problem on the `r=s=1` face.

Thus G769 must keep cross-face cancellation available if it is ever to become a proof architecture.

**Status:** `proved exact subidentity`; difficulty assessment is an obstruction certificate, not an impossibility theorem.

---

## 9. Critical scale ledger on the large-divisor face

Take the model scales

\[
D\asymp E\asymp N,
\qquad
R\asymp S\asymp1,
\qquad
q\asymp Q=N^{1/2}.
\tag{9.1}
\]

Then the dual lengths are

\[
M^*\asymp N^*\asymp Q.
\]

For a fixed `q,d,e`, the congruence (5.2) leaves about `Q^2/q asymp Q` pairs `(m,n)`. Summing the rough cardinalities gives

\[
Q^{-2}
\times (\#q\asymp Q)
\times (\#d\,#e\asymp N^2)
\times (\#(m,n)\text{ after compatibility}\asymp Q)
\asymp N^2.
\tag{9.2}
\]

Thus two independent square-root gains in the two length-`N` physical M枚bius directions together provide only

\[
N^{-1},
\]

which brings (9.2) to the natural `N` scale and no lower. Any proof of

\[
D(N)+T_{\rm trunc}(N)=o(N)
\]

through this face needs an extra gain **in addition to** the cancellation that returns the unfolded dual volume to `N`.

This explains why it is essential that a Kloosterman saving attach while both physical signs are still live.

**Status:** `proved scale ledger` for the stated model architecture; not a lower bound for the true signed sum.

---

## 10. Primary-source theorem audit

### 10.1 Heath-Brown delta symbol 鈥?positive attachment

Primary source directly read: D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, Theorem 1.

Local extracted primary text SHA-256:

`9b919e2d452bd3a4cd22de57f5e630cf4a9bf139856dd57ab096a795a732df38`.

G769 uses this theorem positively only for the exact identity (2.1). All subsequent two-dimensional Poisson algebra is carried out here.

**Attachment:** yes, exact identity only.

### 10.2 Bettin--Chandee 鈥?latent power gain, but coefficient-separation failure

Primary source directly read: Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769 / Adv. Math. 328 (2018).

Primary TeX SHA-256:

`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

Their Theorem 1 bounds separated sums

\[
\sum_{a,m,n}\nu_a\alpha_m\beta_n
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]

with arbitrary one-variable coefficient arrays. Their Corollary 1 treats a determinant equation but permits arbitrary arithmetic coefficients in only two determinant slots; the other two slots are smooth functions.

The visible phase in (5.5) has the right **fraction shape** if one sets

\[
(a,m,n)=(m_{\rm dual},d,q),
\qquad \vartheta=N.
\]

On the model scales `(A,M,N_den)=(N^{1/2},N,N^{1/2})`, their Theorem 1 is formally `N^{-1/20}` better than the trivial trilinear count: the theorem gives exponent `N^{1.95+o(1)}` versus `N^{2+o(1)}` for unit-size separated coefficients.

But the real G769 coefficient is (V.4), because the second physical M枚bius family is constrained by `me==nd (mod q)`. It depends jointly on all three Bettin--Chandee variables. It cannot be put into any one of the three arbitrary coefficient slots. Applying Cauchy or an absolute value to manufacture a separated coefficient erases the `mu(e)` sign and moves the problem into an uncontrolled second moment.

Their determinant Corollary 1 also does not fix this: the G769 determinant relation (6.1) is accompanied by the additional reciprocal phase (5.4), and the two M枚bius sequences occupy the two arithmetic determinant slots already. The extra phase is not one of the corollary's derivative-controlled smooth factors.

**Attachment to the full kernel:** no.

### 10.3 Wright 2026 partially fixed moduli 鈥?same separation obstruction

Primary source directly read: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177.

Primary TeX SHA-256:

`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

Wright's Theorem `BCimprovement` improves the Bettin--Chandee mechanism for a denominator with a fixed factor `R`, still in a separated trilinear form

\[
\sum_{a,m,n}\nu_a\alpha_m\beta_n
 e\!\left(\theta\frac{a\bar m}{nR}\right).
\]

In G769, the circle denominator `q` is not a fixed factor independent of the coefficient variables: it simultaneously divides the determinant `me-nd`, and the residue selector carries the second M枚bius sequence. Freezing enough variables to make `q` a legal denominator factor destroys the simultaneous averaging/sign structure one is trying to exploit.

**Attachment:** no.

### 10.4 Blomer--Pascadi 2026 鈥?wrong complete-sum interface

Primary source directly read: Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (live arXiv record checked 2026-09-01).

Primary TeX SHA-256:

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Their main theorem treats, for a fixed modulus `c`, bilinear forms

\[
\sum_{u,v}\alpha_u\beta_v S(au,v;c)
\]

and gives a `c^{-1/32+o(1)}` saving in the square-root-length critical range. The G769 kernel (5.5) is instead a varying-modulus **Kloosterman fraction** with a determinant-congruence selector. There is no independent complete residue variable whose summation is the Kloosterman sum `S(au,v;q)` while both M枚bius coefficients stay as separated arbitrary arrays.

Completing one variable after Cauchy can manufacture complete sums, but that step forms positive correlations in the other M枚bius family. No theorem in this source bounds the resulting full coupled object.

**Attachment:** no.

### 10.5 Current-source status

The live arXiv abstract pages for arXiv:1502.00769 and arXiv:2607.24311 were checked on 2026-09-01; no withdrawal marker was encountered. G769 uses no withdrawn/corrected theorem positively.

---

## 11. What gain was actually obtained?

It is important to separate three notions.

### A. Algebraic/coordinate gain 鈥?**yes**

The exact transform (2.4) retains both physical signs and turns the primitive nonzero family into the reciprocal determinant kernel (5.5).

### B. Modulus/support gain 鈥?**yes, fixed power**

The macroscopic primitive reciprocal family is confined to the wedge `DE>=qQ N^{-o(1)}`. Hence top moduli `q asymp Q` require `DE>=N^{1-o(1)}`, while `DE<=N^{1-delta}` forces the shorter modulus range `q<=N^{1/2-delta+o(1)}`. This is the fixed-power support reduction (7.2)--(7.5).

### C. Numerical error gain below the natural `N` remainder 鈥?**not proved**

On the surviving high-product face, the available Kloosterman theorems do not attach without destroying or entangling one of the two M枚bius sequences. G769 therefore proves neither

\[
O(N/\log^A N)
\]

nor

\[
O(N^{1-\eta})
\]

for the full nonzero remainder, for any fixed `A,eta>0`.

The correct conclusion is

\[
\boxed{
\text{fixed-power modulus/support reduction, but no certified fixed power/log saving below }N.
}
\tag{11.1}
\]

---

## 12. New theorem target exposed by G769

A theorem strong enough for this coordinate must control, uniformly for fixed adversarial even `N`, a family morally of the form

\[
\boxed{
\sum_{q,d,e,m,n}
\alpha_d\beta_e
\mathbf1_{me\equiv nd\,(q)}
 e_q(Nm\bar d)
W(q,d,e,m,n),
}
\tag{12.1}
\]

where

- `alpha_d=mu(d) log d`, `beta_e=mu(e) log e` remain signed;
- `W` has the delta/Poisson smoothness and dual support (3.1);
- `q<=N^{1/2+o(1)}`;
- the primitive hard support obeys the wedge `DE>=qQ N^{-o(1)}`, with `DE>=N^{1-o(1)}` specifically on `q asymp Q`; 
- diagonal `me=nd` and off-diagonal `me-nd=tq` are both included or separately controlled;
- the estimate beats the product of independent square-root cancellation in `d` and `e` by at least a logarithmic factor on the global `N` scale.

This is a **reciprocal determinant large-sieve problem with two live arithmetic coefficient arrays**, not an ordinary trilinear Kloosterman-fraction problem and not a fixed-modulus bilinear Kloosterman-sum problem.

A plausible future route is to seek a joint spectral/dispersion theorem for (12.1) rather than applying Cauchy first. In particular, the determinant selector should be treated as structure, not as an obstacle to be removed by a positive norm.

---

## 13. Diagnostic finite check

Files:

- `CHECKER.py`
- `checker.txt`

The checker verifies:

1. `m=n=0` is compatible with primitive circle numerator `c` iff `q|d` and `q|e`;
2. in `(de,q)=1`, the two Poisson congruences imply `me==nd (mod q)`;
3. the converse reconstruction `c=-m*d^{-1}=-n*e^{-1} (mod q)`;
4. phase equality `e_q(-cN)=e_q(Nm*d^{-1})=e_q(Nn*e^{-1})`;
5. the exact diagonal parametrization `me=nd => m=(d/g)k, n=(e/g)k`.

Output:

`G769_CONGRUENCE_CHECK=PASS`.

SHA-256 at creation time:

- `CHECKER.py`: `3219ebab343fb22504475d0c756363569c78e2d39c8ee7dedfc7e90140697ffe`;
- `checker.txt`: `ce290eed759bb72616f227ad6f0dd13285908bcd6dec11fba160354b325d8df8`.

The check is diagnostic only; the lemmas above are proved symbolically.

---

## 14. Status table

| Statement | Status |
|---|---|
| Exact double-divisor fixed-`N` lattice (1.1) | **proved_lemma** |
| Heath-Brown delta insertion (2.1) | **literature; primary-source checked** |
| Exact two-dimensional Poisson transform (2.3)/(2.4) | **proved_lemma** |
| Global zero-mode condition `q|d,e` and Ramanujan factor | **proved_lemma** |
| Primitive reciprocal kernel (5.5) | **proved_lemma** |
| Dual diagonal parametrization and `g >= N^{1/2-o(1)}` | **proved_lemma** |
| Off-diagonal parameter bound `|t| <= N^{o(1)}DE/(qQ)` | **proved_lemma** |
| Primitive nonzero wedge `DE>=qQ N^{-o(1)}` on macroscopic blocks | **proved_lemma** |
| Bettin--Chandee gives a latent power gain after deleting the selector | **proved scale comparison; not a legal bound for G769** |
| Bettin--Chandee/Wright/BP directly bound the full two-sign kernel | **no / theorem-interface mismatch** |
| Full reciprocal remainder `o(N)` | **open** |
| Any fixed log/power saving below `N` for the full remainder | **not proved** |
| Goldbach conjecture | **OPEN** |

---

## 15. Parent-facing reusable conclusions

### A. Promote the exact kernel

The central reusable formula is (5.5): after a legal sign-preserving two-dimensional Poisson transform, the primitive fixed-target remainder is governed by

\[
\mu(d)\mu(e)
\mathbf1_{me\equiv nd\,(q)}
 e_q(Nm\bar d).
\]

The second congruence is not bookkeeping noise; it is the structure that must be retained in any future theorem.

### B. Promote the modulus/divisor-product wedge

For macroscopic physical summands, primitive nonzero reciprocal modes satisfy

\[
DE\ge qQ\,N^{-o(1)}.
\]

Thus top moduli `q asymp Q` are confined to `DE>=N^{1-o(1)}`, while lower-product blocks survive only at proportionally smaller circle moduli. Future work should split these two regimes rather than assuming a global high-product deletion.

### C. Do not apply Bettin--Chandee after erasing the selector

Doing so produces a mathematically impressive but irrelevant `N^{-1/20}` model saving. The actual compatibility selector carries the second M枚bius sequence and invalidates the separated-coefficient hypothesis.

### D. Next theorem should be genuinely joint

The missing input is a reciprocal-determinant large sieve/dispersion estimate for (12.1), or a decomposition that turns (12.1) into legal modern Kloosterman objects while preserving **both** physical signs through the cancellation step.

No such theorem was established in G769.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

