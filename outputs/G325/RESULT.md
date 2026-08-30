# G325 RESULT — independent stress test of the Route125 zero mode

## Verdict

**INDEPENDENT POSITIVE CERTIFICATION of the Route128 zero-mode scale.**  This derivation was completed without reading `outputs/G302/RESULT.md` or `TRACE.md`.

For every fixed `J>0`, a smooth Route125 lifted box in the central/macroscopic post-Route111 geometry has Poisson zero mode
\[
\boxed{Z^{(0)}(N)\ll_J N(\log N)^{-J}+N^{31/32+o(1)}.}
\]
In particular `Z^(0)=o(N/log N)` uniformly for each fixed even target `N`.

The key bookkeeping survives an adversarial gcd/divisor split.  After the exact change of variable `u=mf/N`, the zero mode contains a harmonic Möbius variable of natural length `A/(gd)`.  Split `q=gd` at `A/N^(1/8)`.  In the small-`q` sector this length is at least `N^(1/8)`; an exact semigroup expansion of the coprimality restriction, followed by a semigroup cutoff, leaves a Möbius variable of length at least `N^(1/16)`.  The discarded semigroup tail is `N^(-1/32+o(1))`.  The complementary large-`q` sector is substantially smaller (`N^(13/16+o(1))` at the worst post-Route111 value `A=N^(1/2+o(1))`).

No average over `N` is used.  The outer `g,d` families cost only polylogarithmic or `N^o(1)` factors, never a fixed power.

## Geometry and exact zero-mode formula

Write `L=log N`, `kappa=mu*mu`.  A Route125 smooth lifted box is
\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)
 \frac{\log b\,\log f}{\log(mf)}W(a,b,m,f),
\]
with `a~A`, `b~B`, `m~M`, `f~F`, both additive shares macroscopic up to powers of `L`, and the post-Route111 condition
\[
A\ge N^{1/2}L^{-C_0}.
\]
Let
\[
g=(a,m),\quad a=ga_0,\quad m=gm_0,\quad N=gN_0,
\]
so `g|N` and `(a0,m0)=1`.  Poisson in `f` modulo `a0` has zero frequency
\[
\frac1{a_0}\int V_{g,a_0,m_0}(f)\,df.
\]
Now make the exact substitution
\[
u=\frac{mf}{N}=\frac{m_0f}{N_0}.
\]
Then
\[
f=\frac{N_0u}{m_0},\qquad
b=\frac{N_0(1-u)}{a_0},\qquad
\frac{df}{a_0}=\frac{N}{g a_0m_0}\,du,
\]
and critically
\[
\boxed{\log(mf)=\log(Nu).}
\]
Thus the denominator no longer couples the arithmetic variables.  For each fixed `u` the remaining kernel separates into an `a0` weight and an `m0` weight, apart from `(a0,m0)=1`:
\[
Z^{(0)}
=N\sum_{g\mid N}\frac1g\int
 \sum_{(a_0,m_0)=1}
 \frac{\mu(ga_0)\kappa(gm_0)}{a_0m_0}
 F_{g,u}(a_0)G_{g,u}(m_0)\,du.
\tag{1}
\]
The functions `F,G` include the dyadic cutoffs and the two numerator logarithms divided by `log(Nu)`.  On the central/macroscopic support, `u` and `1-u` are at least negative fixed powers of `L`; hence all normalized derivatives and amplitudes needed below cost only `L^O(1)`.

## Coprime divisor expansion and the long Möbius variable

Expand
\[
1_{(a_0,m_0)=1}=\sum_{d\mid a_0,\ d\mid m_0}\mu(d),
\]
and put
\[
a_0=dr,\qquad m_0=ds.
\]
For fixed `g,d,u`, (1) becomes a product of two one-variable sums with the crucial coefficient
\[
\frac{N}{g d^2rs}.
\tag{2}
\]
If `mu(gdr)` is nonzero then
\[
q:=gd
\]
is squarefree, `(r,q)=1`, and
\[
\mu(gdr)=\mu(q)\mu(r).
\]
The Möbius variable therefore has dyadic length
\[
\boxed{R_r\asymp \frac{A}{gd}=\frac A q.}
\tag{3}
\]
The companion `s`-sum is harmless under absolute values because `|kappa(n)|<=tau(n)`:
\[
\sum_{s\asymp M/q}\frac{|\kappa(qs)|}{s}|G_{g,u}(ds)|
\ll \tau(q)L^{O(1)}.
\tag{4}
\]
No factorization of `kappa(gm0)` across `g` is used.

## Small-q sector: exact semigroup removal of coprimality

Fix
\[
Q_0:=A N^{-1/8}.
\]
If `q=gd<=Q0`, then by (3)
\[
R_r\ge N^{1/8}.
\tag{5}
\]
For any integer `q`, let `h_q(e)=1` when every prime divisor of `e` divides `q`, and `0` otherwise.  Euler factors give the exact coefficient identity
\[
\boxed{\mu(r)1_{(r,q)=1}=(\mu*h_q)(r).}
\tag{6}
\]
Hence a smooth harmonic Möbius sum is
\[
\sum_{(r,q)=1}\frac{\mu(r)}r H(r/R_r)
=\sum_{e\in\langle p:p\mid q\rangle}\frac1e
 \sum_t\frac{\mu(t)}t H(et/R_r).
\tag{7}
\]
Split the semigroup variable at
\[
E:=R_r N^{-1/16}.
\]
For `e<=E`, the `t`-length is at least `N^(1/16)`.  The maximal Möbius theorem quoted below, specialized to modulus `q=1`, and Abel summation give, for every requested `K`,
\[
\sum_t\frac{\mu(t)}t H(et/R_r)\ll_K L^{-K}
\tag{8}
\]
uniformly in these weights.  Summing `1/e` costs only
\[
\prod_{p\mid q}(1-1/p)^{-1}=q/\varphi(q)\ll\log\log(3q).
\tag{9}
\]
For the semigroup tail, Rankin with exponent `1/2` yields
\[
\sum_{e>E\atop e\in\langle p:p\mid q\rangle}\frac1e
\le E^{-1/2}\prod_{p\mid q}(1-p^{-1/2})^{-1}.
\tag{10}
\]
Since `E>=N^(1/16)`, and
\[
\prod_{p\mid q}(1-p^{-1/2})^{-1}=N^{o(1)}
\]
uniformly for `q<=N` (split the primes at `(log N)^(2/3)`), (10) is
\[
\boxed{N^{-1/32+o(1)}.}
\tag{11}
\]
Therefore the complete small-`q` Möbius factor is
\[
\ll_K L^{-K}+N^{-1/32+o(1)}.
\tag{12}
\]

## Outer family ledger

Because the Möbius factor forces `q=gd` squarefree, `tau(q)=2^{omega(q)}`.  The logarithmic-saving part of the outer family is bounded by convergent/polylogarithmic Euler products:
\[
\sum_{g\mid N\atop g\ \mathrm{sqfree}}\frac{2^{\omega(g)}}g
\le\prod_{p\mid N}(1+2/p)
\ll (N/\varphi(N))^2
\ll (\log\log(3N))^2,
\tag{13}
\]
and
\[
\sum_{d\ge1}\frac{2^{\omega(d)}}{d^2}<\infty.
\tag{14}
\]
Thus no `N^c` family count contaminates the `NL^{-K}` term.  Choosing `K` with enough spare logarithms yields `NL^{-J}`.

For the power tail in (11), the extra product from (10) is only `N^o(1)`, so restoring all `g,d`, dyadic, smooth-separation and `u` factors gives
\[
\boxed{N^{31/32+o(1)}.}
\tag{15}
\]

## Large-q sector

If `q=gd>Q0`, take the `r`-sum trivially.  Split into `g>sqrt(Q0)` or `d>sqrt(Q0)`.  From the reciprocal factors in (2),
\[
\sum_{g\mid N\atop g>\sqrt{Q_0}}\frac{2^{\omega(g)}}g
\ll Q_0^{-1/2}N^{o(1)},
\]
while
\[
\sum_{d>\sqrt{Q_0}}\frac{2^{\omega(d)}}{d^2}
\ll Q_0^{-1/2}L^{O(1)}.
\]
Since `A>=N^(1/2)L^{-C0}`,
\[
Q_0\ge N^{3/8}L^{-C_0},
\]
so the restored large-`q` contribution is at most
\[
\boxed{NQ_0^{-1/2+o(1)}\le N^{13/16+o(1)},}
\tag{16}
\]
well below (15).

This proves the stated bound.

## Fixed-N audit

The Goldbach target `N` is fixed at every step.  It only determines `g|N`, the smooth scale parameters, and the `u`-kernel.  The Möbius cancellation theorem is invoked on an ordinary one-variable sum after (6), with modulus exactly `1`; there is no averaging over `N`, shifts, residue classes, or target fibers.

The argument also answers the cutoff question adversarially.  A fixed cutoff does **not** assume that every `(g,d)` leaves a long Möbius variable.  Instead:

- `gd<=A/N^(1/8)` guarantees a polynomially long `r`-variable and, after the semigroup split, a polynomially long `t`-variable;
- `gd>A/N^(1/8)` is discarded by the reciprocal `1/(gd^2)` geometry with a fixed power saving.

So short Möbius variables can occur, but only in a family whose total mass is already power-negligible.

## Primary-source ledger

The only external cancellation input is the maximal Möbius Bombieri–Vinogradov theorem, used only at modulus `1`.

- **Historical primary source:** H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341, DOI `10.1007/BF01110168`, Corollary 1.
- **Exact displayed formulation independently inspected:** M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123, Proposition 3, printed p.115.  It states that for every `A>0` there is `B>0` such that
  \[
  \sum_{q\le x^{1/2}/(\log x)^B}
  \max_{a\bmod q}\max_{y\le x}
  \left|\sum_{n\le y\atop n\equiv a\,(q)}\mu(n)\right|
  \ll_A x(\log x)^{-A}.
  \]
  The paper explicitly identifies this as `c.f. Corollary 1` of Siebert–Wolke.
- **Coefficient hypothesis:** the sequence is exactly `mu(n)`; no auxiliary coefficient sequence is present.
- **Primitive/nonprimitive condition:** none.  The displayed theorem maximizes over **all** residue classes.  G325 uses only `q=1`, so this issue disappears entirely.
- **Averaging variable:** the theorem averages moduli `q`, but G325 selects the single admissible term `q=1`; the actual cancellation variable is the ordinary Möbius summation variable `t`.
- **Uniformity:** maximal in endpoint `y<=x`; weighted dyadic harmonic sums follow by Abel summation.  Here `x` is polynomially large (`>=N^(1/16)`), so arbitrary powers of `log N` are available.

All other estimates in this result are elementary divisor/Euler-product bounds and exact identities.

## Reusable statement

**Lemma (Route125 zero-mode deletion).**  Let `N` be a fixed sufficiently large even integer.  In any smooth Route125 lifted box with both additive shares at least `N(log N)^(-C)` and with the post-Route111 divisor scale `A>=N^(1/2)(log N)^(-C0)`, the Poisson zero frequency after the logarithmic lift satisfies, for every fixed `J>0`,
\[
Z^{(0)}(N)\ll_J N(\log N)^{-J}+N^{31/32+o(1)}.
\]
The bound is uniform in the dyadic `M` scale.  It preserves the intact coefficient `(mu*mu)(gm0)` and requires no target averaging.  Consequently every such zero mode is `o(N/log N)`.

## Independent-duplicate status

This RESULT and its checker were written before unblinding `outputs/G302`.  Any later comparison with G302 is recorded only in `TRACE.md`; the derivation above does not depend on it.

## Goldbach OPEN

This closes only the Route125 **zero frequency** in the stated central/macroscopic geometry.  The hostile-certified Route125 off-zero polygon still stops at its published Bettin–Chandee boundary; in particular the large-`M`/short-`f` nonzero-frequency region remains open.  Goldbach is **OPEN**.
