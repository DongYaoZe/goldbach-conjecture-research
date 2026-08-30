# G335 RESULT — Bettin–Chandee loses `kappa` at its first main Cauchy step

Date: 2026-08-30
Durable child: `goldbach-g335-260830`
Logical session: `s_41fa2e68b2369f3715123acb`
Status: **NEGATIVE CERTIFICATE FOR THE EXISTING BC / ORDINARY L2 LARGE-SIEVE ARCHITECTURE. NO NEW EXPONENT REGION. Goldbach remains OPEN.**

## 1. Exact answer to the task

For one Route125 gcd layer write
\[
a=g a_0,\qquad m=g m_0,\qquad K=N/g,
\qquad Q=A/g,\qquad X=M/g,
\]
with `(a_0,m_0)=1`, and after Poisson in the smooth `f` variable
\[
H\asymp \frac{AM}{gN}.
\]
After the already-audited smooth/Mellin separations and dyadic decomposition of `h\ne0`, the theorem-facing family is, up to `N^{o(1)}` smooth weights,
\[
\boxed{
\mathcal T_g
=H^{-1}\!\sum_{h\asymp H}\rho_h
 \sum_{a_0\asymp Q}\mu(g a_0)
 \sum_{m_0\asymp X\atop(a_0,m_0)=1}
 \kappa(gm_0)
 e\!\left(\pm K h\frac{\overline{m_0}}{a_0}\right),
}
\tag{G335.1}
\]
where `kappa=mu*mu`.  The factor `H^{-1}` is the Poisson Jacobian `F/a_0` at exponent level.

There is a notational trap.  In the Route125 notation requested by G335 the two arithmetic coefficients are
\[
\alpha_{a_0}=\mu(g a_0),\qquad \beta_{m_0}=\kappa(gm_0).
\]
In **Bettin–Chandee's own Theorem 1 notation**, however,
\[
\boxed{
 m_{BC}=m_0,\quad n_{BC}=a_0,\quad a_{BC}=|h|,
 \quad \alpha^{BC}_{m_0}=\kappa(gm_0),
 \quad \beta^{BC}_{a_0}=\mu(g a_0),
 \quad \nu^{BC}_{h}=\rho_h,
 \quad \vartheta=\pm N/g.
}
\tag{G335.2}
\]
Thus the special `kappa` sequence is the **BC `alpha_m` slot**, i.e. the variable whose inverse appears in the reciprocal phase.

### First loss of `kappa`

Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769 / Adv. Math. 328 (2018), Theorem 1 (`thm:boundTri`, Eq. (1.2)) begins its proof in Section 2 as follows.

1. It first pulls out `(n,vartheta)` and applies Cauchy to reduce to the case where the **BC `beta_n`** sequence is coprime to `vartheta`.  Under (G335.2) this acts on `mu(g a_0)`, not on `kappa(gm_0)`.
2. Immediately afterwards, on arXiv PDF p. 5, Eq. **(2.1)** (source label `bfc`), it says that it applies Cauchy–Schwarz to the **sum over `m`** and obtains
   \[
   \mathcal B(M,N,A)
   \ll \|\alpha\|_2\,\mathcal C_1(M,N,A;\beta,\nu)^{1/2}.
   \tag{G335.3}
   \]

Under (G335.2), (G335.3) is exactly
\[
\boxed{
\kappa(gm_0)\quad\longmapsto\quad
\|\kappa(g\,\cdot)\|_{2,m_0\asymp X}.
}
\tag{G335.4}
\]
This is the **first proof step at which the special convolution structure of `kappa` is lost**.  It occurs *before* the amplifier, complementary-divisor switch, reciprocity, and the later Section 4 Cauchy step.  The later Cauchy therefore cannot be blamed for the loss: by then `kappa` has already disappeared from the expanded expression.

Moreover (G335.4) has no hidden power saving.  On the mandatory `g=1` layer, squarefree integers alone give
\[
\|\kappa\|_{2,m\asymp X}\gg X^{1/2-o(1)},
\]
while uniformly for squarefree `g`, the elementary divisor-square bound gives
\[
\|\kappa(g\,\cdot)\|_{2,m_0\asymp X}
\ll \tau(g)X^{1/2}(\log X)^{O(1)}.
\]
Hence BC's first Cauchy treats the `kappa` slot at the generic square-root `L^2` power scale.

## 2. Opening `kappa` before Eq. (2.1): exact product-collapse obstruction

The full theorem must in particular handle the mandatory `g=1` layer, so no complicated allocation of primes dividing `g` is needed to expose the first obstruction.  There
\[
\kappa(m)=\sum_{rs=m}\mu(r)\mu(s),
\]
and (G335.1) becomes
\[
H^{-1}\sum_{a,h}\mu(a)\rho_h
\sum_{rs\asymp X\atop(a,rs)=1}
\mu(r)\mu(s)
 e\!\left(\pm Kh\frac{\overline{rs}}a\right).
\tag{G335.5}
\]

The following elementary lemma is decisive.

> **Product-collapse lemma.**  If a kernel `F(r,s)` depends on `r,s` only through their product, `F(r,s)=G(rs)`, then on any exactly separated product range
> \[
> \sum_{r,s}\mu(r)\mu(s)G(rs)
> =\sum_m (\mu*\mu)(m)G(m).
> \]
> Consequently every linear manipulation which does not distinguish the two factors before regrouping is *identically* the original `kappa` sum.

The reciprocal phase, coprimality `(a,rs)=1`, and the original smooth `m=rs` cutoff all depend on the opened pair only through `rs`.  Standard dyadic/Mellin separation of the hyperbolic cutoff costs only `N^{o(1)}` and does not by itself create cancellation.  Thus opening `kappa` and then following BC to Eq. (2.1) is algebraically inert: it recombines to (G335.4).

The finite checker `outputs/G335/g335_ledger.py` verifies this collapse exactly for arbitrary integer test kernels on all product cutoffs `<80`.

## 3. Can one distinguish `r,s` first by a large sieve?  The best ordinary L2 scale is exactly critical

There is one natural pre-(2.1) way to distinguish the factors: Fourier-expand the reciprocal phase on the unit group modulo `a`.  Exactly,
\[
e_a(c\overline m)
=\frac1{\varphi(a)}\sum_{\chi\bmod a}
G_a(\chi;c)\,\chi(m),
\qquad
G_a(\chi;c):=
\sum_{x\bmod a}^{*}e_a(c\overline x)\overline{\chi(x)},
\tag{G335.6}
\]
up to the harmless choice of conjugating every character.  For primitive `chi` and `(c,a)=1`, changing `x` to its inverse identifies `G_a(chi;c)` with a standard Gauss sum times a unit character value, so `|G_a(chi;c)|=a^{1/2}`.  Imprimitive and `(c,a)>1` components require conductor/gcd bookkeeping and do not give a uniformly smaller power scale.  In the no-go below I therefore **grant the favorable square-root Gauss scale throughout**; this can only make the tested large-sieve route stronger.  With `c=Kh`, opening `kappa` then turns the multiplicative character coefficient into the product of two Möbius Dirichlet polynomials, because
\[
\chi(rs)=\chi(r)\chi(s).
\]

Now grant, **optimistically**, the strongest ordinary character-large-sieve scale one could hope to use without exploiting any special Möbius correlation:
\[
\sum_{q\asymp Q}\sum_{\chi}^{*}
\left|\sum_{n\asymp L}c_n\chi(n)\right|^2
\ll (Q^2+L)\|c\|_2^2 N^{o(1)}.
\tag{G335.7}
\]
This is used only as a favorable benchmark: G335 does not need a stronger current theorem than Bettin–Chandee to reach the negative conclusion.

In the Route125 hard geometry
\[
Q=N^\alpha,\qquad X=N^\beta,
\qquad H=N^{\alpha+\beta-1+o(1)}
\quad (g=1).
\]
At the post-BV face `alpha=1/2` and throughout the relevant `beta<1`,
\[
Q^2=N\gg X,H.
\]
Applying (G335.7) after (G335.6), and Cauchy only at this character-family stage, gives the most favorable ordinary `L^2` scale
\[
|\widetilde{\mathcal T}_1|
\ll
Q^{-1/2}(QX^{1/2})(QH^{1/2})N^{o(1)}
=oxed{Q^{3/2}(XH)^{1/2}N^{o(1)}}
\tag{G335.8}
\]
before restoring the Poisson factor.  If the two Möbius factors are kept separate, any ordinary two-block `L^2` grouping has the same geometric product: grouping `r` against `(s,h)`, or `s` against `(r,h)`, replaces `X^{1/2}H^{1/2}` by `R^{1/2}(SH)^{1/2}` or its symmetric version.  A genuinely better estimate therefore requires a new signed higher-moment/cross-factor theorem, not another ordinary `L^2` regrouping.

Restoring `H^{-1}` gives
\[
H^{-1}Q^{3/2}(XH)^{1/2}
=Q^{3/2}X^{1/2}H^{-1/2}
=N^{\boxed{\alpha+1/2}+o(1)}.
\tag{G335.9}
\]
This cancellation of `beta` is exact.  Therefore at
\[
\boxed{\alpha=1/2}
\]
the best ordinary character-large-sieve benchmark is
\[
\boxed{N^{1+o(1)}},
\tag{G335.10}
\]
with **no fixed power and no guaranteed logarithmic saving, for every `beta` in the large-`M` exterior**.

A cruder fixed-modulus Parseval/orthogonality treatment is strictly worse.  At the BC wall `beta=10/19` it gives exponent
\[
\frac{1+\alpha+\beta}{2}=\frac{77}{76}>1.
\]
The exact checker verifies both `77/76` and (G335.10).

Thus opening `kappa` does improve the *shape* of the naive BC estimate only in the vacuous sense that the ordinary global large-sieve benchmark stays at the critical exponent after BC itself has crossed above `1`; it never produces the strict `<1` needed to delete a box.

## 4. Comparison with the certified BC wall

For `beta>=alpha`, Route125's certified first BC term is
\[
E_1=\frac{3+14(\alpha+\beta)+5\beta}{20},
\]
so at `alpha=1/2`
\[
E_1=\frac{10+19\beta}{20}.
\]
Hence
\[
E_1=1\quad\Longleftrightarrow\quad\beta=\frac{10}{19},
\]
and for `beta=10/19+delta`,
\[
E_1=1+\frac{19}{20}\delta.
\]
The second BC term is still below `1` at the wall:
\[
E_2=\frac{293}{304}.
\]

The ordinary pre-Cauchy character route (G335.9) does **not** turn the wall into a positive region: it gives exactly exponent `1` for every `beta`, so the target `o(N/log N)` is still missed.  This is a structural criticality caused by the `Q^2` character family at `Q\asymp N^{1/2}`, not an accident of the BC amplifier optimization.

## 5. Gcd, nonprimitive, zero-mode, and family restoration

- `g=1` is a mandatory Route125 layer.  Therefore the no-go above already prevents an ordinary `L^2` opening of `kappa` from proving the **whole** exterior box; no favorable behavior on `g>1` can remove this layer.
- For `g>1`, one must keep `kappa(gm_0)` intact unless the convolution is opened exactly; `kappa(gm_0)=kappa(g)kappa(m_0)` is false when `(g,m_0)>1`.  This is the hostile correction already recorded in the Route125 audit.
- The initial BC reduction of `(n,vartheta)>1` maps to fixed divisors of `(a_0,N/g)` and does not touch the `kappa` variable.  Such target-divisor layers are `N^{o(1)}` in count and do not move the fixed-power conclusion.
- In the character experiment, nonprimitive or `(a,Kh)>1` layers do not improve the favorable square-root-Gauss benchmark; their generalized Gauss/gcd factors are at best neutral and generally worse.  They therefore cannot turn (G335.10) into a saving by an ordinary absolute-value restoration.
- The Poisson **zero mode is not reopened here**.  Route135 has already hostile-certified its deletion; G335 concerns only `h\ne0`.
- The withdrawn Dong–Robles–Zeindler arXiv:2601.00292 v1 result is not used anywhere in this audit.

## 6. Weakest genuinely new theorem exposed by the proof audit

The failure pinpoints a sharper target than “improve Bettin–Chandee.”  At `g=1`, `A\asymp N^{1/2}`, write `RS=X=N^\beta` and `H=N^{\beta-1/2}`.  A new theorem should control the **opened signed four-variable family before BC's Eq. (2.1)**:
\[
\boxed{
\sum_{a\asymp N^{1/2}}\mu(a)
\sum_{h\asymp H}\rho_h
\sum_{r\asymp R}\mu(r)
\sum_{s\asymp S}\mu(s)
1_{(a,rs)=1}
 e\!\left(Kh\frac{\overline{rs}}a\right)
\ll HN^{1-\eta}
}
\tag{G335.11}
\]
for some fixed `eta>0`, uniformly in the fixed adversarial integer `K=N` (and with the legal smooth product cutoffs).  Even a sufficiently strong logarithmic gain over the critical ordinary-large-sieve scale could be useful, but a fixed `eta` is the clean robust target.

Equivalently, in character language one needs a signed cross-factor estimate that beats
\[
Q^{3/2}(RSH)^{1/2}
\]
by a genuine factor `N^{-eta}` (or enough logarithms) **while retaining the varying modulus Möbius sign and the two opened Möbius factors**.  Neither Bettin–Chandee's proof nor an ordinary character `L^2` large sieve supplies that gain.

## Verdict

1. **First exact loss:** Bettin–Chandee Section 2, Eq. (2.1), arXiv p.5: Cauchy in its `m` variable replaces Route125's `kappa(gm_0)` by its arbitrary `L^2` norm.
2. **Opening before that step is algebraically inert unless one genuinely distinguishes the two Möbius factors.**
3. **The natural ordinary character-large-sieve distinction is exactly critical:** post-Poisson exponent `alpha+1/2`, hence `1` at `alpha=1/2`, independent of `beta`.
4. Therefore **no nonempty region beyond `beta=10/19` is obtained by the existing BC / ordinary L2 large-sieve architecture**.  A positive route requires a new signed cross-factor theorem of the form (G335.11), not a reorganization of the same Cauchy argument.

Goldbach remains **OPEN**.
