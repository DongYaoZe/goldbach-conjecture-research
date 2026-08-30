# G150 RESULT — subpower rough-harmonic Möbius major cancellation survives, with a crucial endpoint quantifier

Date: 2026-08-29  
Durable child: `goldbach-g150-260829`  
Logical session: `s_b01736716f24d961c27d2f3d`

## Executive verdict

**Route081's central zero-free claim survives hostile replacement audit, but only with its stated large-endpoint hypothesis kept explicit.**

Let
\[
L=\log N,
\qquad
\ell=\log\log(3N),
\qquad
\alpha_0=\exp(\ell^3),
\]
and
\[
H_p(X)=
\sum_{\substack{c\le X\\P^-(c)>p}}
\frac{\mu(c)}c.
\]
Then there are absolute constants `c,C>0` such that, uniformly for
\[
2\le p\le\alpha_0,
\qquad
\log X\asymp L,
\]
one has
\[
\boxed{
H_p(X)
\ll
\log(2p)(\log X)^C
\exp(-c\sqrt{\log X}).
}
\tag{0.1}
\]
Consequently, for every fixed `A>0`,
\[
\boxed{
H_p(X)=O_A(L^{-A})
}
\tag{0.2}
\]
uniformly in that regime.

The mechanism is rigorous and classical:

- the Dirichlet series is
  \[
  F_p(s)=\zeta(s)^{-1}
  \prod_{q\le p}(1-q^{-s})^{-1};
  \]
- after shifting to the harmonic variable `s=1+w`, the zero of `1/zeta(1+w)` at `w=0` cancels Perron's `1/w` singularity, so **there is no residue/main at `w=0`**;
- on the classical zero-free displacement `delta asymp1/sqrt(log X)`, the finite removed-prime Euler product costs only
  \[
  \ll\log(2p)\exp(O(\delta\log p));
  \]
- for `p<=alpha0`,
  \[
  \delta\log p
  \ll\ell^3/\sqrt L=o(1),
  \]
  while the contour contributes `exp(-c sqrt(log X))`.

There is, however, an essential hostile correction to any over-broad reading:

\[
\boxed{
\text{(0.2) is false for arbitrary partial cutoffs }X\le N/p^2.
}
\tag{0.3}
\]
Indeed `H_p(X)=1` for `X<=p`, and for `X=p^u` with fixed `u`, G146 proves `H_p(p^u)->rho_D(u)>0`. The arbitrary-log cancellation belongs to the **fully hyperbolically recombined large endpoint** `X\asymp Y/p^2` with `log Y\asymp log N`, not to each individual `c` band.

With that quantifier repaired, the exact Route079/G146 major normalization is strong enough to use (0.2). After recombining the `c,d` hyperbola, including `c=1`, and retaining the exact denominator `1/log(cd)`, the **complete peeled Möbius-core major main** at `alpha0` is arbitrary-logarithmically small after all `p` harmonic, singular-series, and shell-count losses:
\[
\boxed{
M_{\rm peel,major}(N;\alpha_0)
=O_A(N/L^A)
\quad\text{for every fixed }A.
}
\tag{0.4}
\]
This is not merely a gain of one or finitely many logarithms.

Equation (0.4) does **not** make the full centered Route064 packet small. The physical `W_high` / `-log p` contribution, multiple-small-prime boundary states, and the fixed-even-`N` minor/pre-Cauchy signed correlation remain. Route080/G148 identifies the `N^(1/3)` and subpower descriptions only as **whole-packet coordinates**, not sectorwise equalities.

**Goldbach remains open.**

---

## 1. Exact Dirichlet series and cancellation of the Perron pole

With the convention `P^-(1)=infinity`, for `Re(s)>1`,
\[
\begin{aligned}
F_p(s)
&:=\sum_{c\ge1}
\frac{\mu(c)1_{P^-(c)>p}}{c^s}\\
&=\prod_{q>p}(1-q^{-s})\\
&=\boxed{
\zeta(s)^{-1}
\prod_{q\le p}(1-q^{-s})^{-1}}.
\end{aligned}
\tag{1.1}
\]
This is an exact Euler-product identity.

For the harmonic coefficient define
\[
G_p(w):=F_p(1+w).
\tag{1.2}
\]
Perron for `H_p(X)` uses
\[
G_p(w)\frac{X^w}{w}.
\tag{1.3}
\]
Near zero,
\[
\zeta(1+w)^{-1}=w+O(w^2),
\tag{1.4}
\]
whereas
\[
P_p(1+w):=
\prod_{q\le p}(1-q^{-1-w})^{-1}
\tag{1.5}
\]
is holomorphic near `w=0`. Therefore
\[
G_p(w)=wP_p(1)+O_p(w^2)
\tag{1.6}
\]
and
\[
\boxed{G_p(w)/w\text{ is holomorphic at }w=0.}
\tag{1.7}
\]
Thus shifting Perron's contour across zero crosses **no pole** and creates **no residue**.

The value at zero is finite rather than small:
\[
G_p(w)/w\big|_{w=0}=P_p(1)\asymp\log p
\tag{1.8}
\]
by Mertens' product theorem. This does not constitute a main term; it only records the finite size of the analytic integrand at the canceled singularity.

This point is the exact analytic counterpart of G146's combinatorial normalization. The `c=1` term is part of the cancellation. If it is removed, one studies `H_p(X)-1`, which tends toward `-1` across the full rough tail rather than toward zero.

---

## 2. The finite Euler product is harmless exactly in the subpower regime

Let
\[
z=\sigma+it,
\qquad
\sigma=1-\delta,
\qquad
0\le\delta\le1/4.
\]
Then
\[
|1-q^{-z}|\ge1-q^{-1+\delta},
\]
so
\[
\left|
\prod_{q\le p}(1-q^{-z})^{-1}
\right|
\le
\prod_{q\le p}(1-q^{-1+\delta})^{-1}.
\tag{2.1}
\]
Taking logarithms and using the uniformly convergent prime-power tail,
\[
\log |P_p(z)|
\le
\sum_{q\le p}q^{-1+\delta}+O(1).
\tag{2.2}
\]
Put
\[
\eta=\delta\log p.
\]
Since for `q<=p`,
\[
q^\delta-1
\le e^\eta\delta\log q,
\]
we have
\[
\sum_{q\le p}q^{-1+\delta}
\le
\sum_{q\le p}\frac1q
+e^\eta\delta
\sum_{q\le p}\frac{\log q}{q}.
\tag{2.3}
\]
Classical Mertens/Chebyshev estimates give
\[
\sum_{q\le p}\frac1q
=\log\log p+O(1),
\qquad
\sum_{q\le p}\frac{\log q}{q}
=\log p+O(1).
\tag{2.4}
\]
Hence
\[
\boxed{
|P_p(z)|
\ll
\log(2p)
\exp\{O(e^\eta\eta)\}.
}
\tag{2.5}
\]
In particular:

- if `delta log p=o(1)`, the cost is `O(log(2p))`;
- if `delta log p=O(1)`, it is still `O(log(2p))` with a different fixed constant;
- if `delta log p->infinity`, this argument ceases to give a harmless cost.

For the promoted threshold
\[
p\le\alpha_0=e^{\ell^3}
\]
and `log X asymp L`, the usual zeta zero-free shift has
\[
\delta\asymp1/\sqrt{\log X}\asymp1/\sqrt L,
\]
so
\[
\boxed{
\delta\log p
\le
\ell^3/\sqrt L=o(1).
}
\tag{2.6}
\]
The complete removed-prime product therefore costs at most `O(ell^3)`.

This establishes the task's finite-Euler-product condition with room to spare.

---

## 3. Perron proof of arbitrary-logarithmic decay

A sharp endpoint needs no smoothing trick. Given real `X>=2`, put
\[
x=\lfloor X\rfloor+\tfrac12.
\tag{3.1}
\]
Then `H_p(X)=H_p(x)` exactly and `x` is separated by `1/2` from every integer.

Use truncated Perron on
\[
G_p(w)=
\sum_{c\ge1}
\frac{\mu(c)1_{P^-(c)>p}}{c^{1+w}}
\]
with
\[
\kappa=1/\log x.
\tag{3.2}
\]
Because the coefficients have absolute size at most `1/c`, the standard sharp-Perron error at this half-integer endpoint is
\[
E\ll (\log x)^C/T
\tag{3.3}
\]
for a fixed absolute `C`. This is no worse than the truncation regime directly used in the Huang–Li primary proof audited in G106.

Choose
\[
T=\exp(c_1\sqrt{\log x}),
\qquad
\delta=c_0/\log T
\asymp1/\sqrt{\log x},
\tag{3.4}
\]
with fixed slack inside a standard classical zeta zero-free constant. Shift the rectangle from `Re w=kappa` to `Re w=-delta`.

By (1.7), no residue is crossed. The classical zero-free region and the low-height repair already audited in G106/G116 give on this rectangle
\[
|1/\zeta(1+w)|\ll(\log T)^C.
\tag{3.5}
\]
When `delta log p=O(1)`, (2.5) yields
\[
|G_p(w)|
\ll
\log(2p)(\log T)^C.
\tag{3.6}
\]
The left vertical integral is therefore
\[
\begin{aligned}
&\ll
x^{-\delta}\log(2p)(\log T)^C
\int_{-T}^T\frac{dt}{\sqrt{\delta^2+t^2}}\\
&\ll
\log(2p)(\log x)^C
\exp(-c\sqrt{\log x}).
\end{aligned}
\tag{3.7}
\]
On the horizontal sides `|w|asymp T`, so
\[
\ll\log(2p)(\log x)^C/T.
\tag{3.8}
\]
Combining (3.3), (3.7), and (3.8) proves
\[
\boxed{
H_p(X)
\ll
\log(2p)(\log X)^C
e^{-c\sqrt{\log X}}.
}
\tag{3.9}
\]

At `p<=alpha0` and `log X asymp L`,
\[
\log(2p)\ll\ell^3,
\]
so for every fixed `A`,
\[
\ell^3L^C e^{-c\sqrt L}=O_A(L^{-A}).
\]
Thus
\[
\boxed{
H_p(X)=O_A(L^{-A})
}
\tag{3.10}
\]
uniformly over the claimed subpower/large-endpoint range.

### Edge cases

- **Small p:** the finite product is bounded by a constant depending only on a finite set of primes, so (3.9) only improves.
- **p near alpha0:** this is the worst allowed Euler-product case, but (2.6) still tends to zero.
- **Sharp X:** the half-integer replacement (3.1) leaves the arithmetic sum unchanged.
- **Strict `d>p`:** this alters the endpoint by at most one integer in the derived `c` cutoff; (3.9) is uniform for all such sharp endpoints once `log X asymp L`.
- **X/p separation:** no separate analytic hypothesis is needed beyond the displayed contour conditions, but the actual large hyperbolic endpoint has `X/p=N^{1-o(1)}`, far stronger than required.

---

## 4. The hostile quantifier: the theorem is false for small or fixed-depth X

A stronger-looking assertion
\[
H_p(X)=O_A(L^{-A})
\quad\text{for every }X\le N/p^2
\tag{4.1}
\]
is false.

If `X<=p`, then no integer `2<=c<=X` is `p`-rough, hence
\[
\boxed{H_p(X)=1.}
\tag{4.2}
\]
If `X=p^u` with fixed `u`, G146 proves
\[
\boxed{
H_p(p^u)=\rho_D(u)+o_u(1),
}
\tag{4.3}
\]
and `rho_D(u)>0` for every finite `u`.

Therefore (3.10) is a statement about **large cumulative endpoints**. This is exactly enough for the Route079 major only after all relevant `c,d` bands have been recombined hyperbolically.

This distinction must remain visible in the parent synthesis:

> an individual `c` band, fixed-depth partial peel, or even-parity `c` layer does not inherit the arbitrary-log bound. The cancellation occurs only in the cumulative full rough coefficient including `c=1`.

---

## 5. Why the actual `d>p` full endpoint lies in the good range

Let the hyperbolically recombined product variable be
\[
y=pcd.
\]
The exact prime-peel condition `d>p` implies
\[
\boxed{c<y/p^2.}
\tag{5.1}
\]
Thus the cumulative rough coefficient in the major main is evaluated at
\[
X=X_{p,y}\asymp y/p^2.
\tag{5.2}
\]

For any fixed requested final saving, discard first a short physical product boundary
\[
y<N/L^B
\tag{5.3}
\]
with `B=B(A)` large. Before peeling, the canonical least-prime representation of each physical complement is unique; after peeling, the normalized prime-divisor weights sum to one. Hence this short product region has a trivial absolute envelope
\[
\ll N/L^{B-C}
\tag{5.4}
\]
for some fixed logarithmic `C`, so it can be made `O_A(N/L^A)`.

On the remaining range `y>=N/L^B`, uniformly for `p<=alpha0`,
\[
\begin{aligned}
\log X_{p,y}
&\ge L-B\log L-2\ell^3+O(1)\\
&=L-o(L),
\end{aligned}
\tag{5.5}
\]
and obviously `log X<=L+O(1)`. Hence
\[
\boxed{\log X_{p,y}\asymp L.}
\tag{5.6}
\]
Moreover
\[
\log(X_{p,y}/p)
\ge L-B\log L-3\ell^3+O(1)
\asymp L,
\tag{5.7}
\]
so the endpoint is not remotely close to the small-`X` obstruction.

Therefore every non-negligible **full hyperbolic endpoint** forced by `d>p` lies in the uniform Perron range (3.10).

---

## 6. Exact reconciliation with G146's Dickman law

There is no tension between (3.10) and G146.

If
\[
p=N^\rho
\]
for fixed `rho>0`, then at the full `d>p` endpoint
\[
X\asymp N/p^2,
\]
so
\[
\frac{\log X}{\log p}
=\frac1\rho-2+o(1).
\tag{6.1}
\]
This rough depth is fixed. G146 therefore gives
\[
H_p(X)\to
\rho_D(1/\rho-2)>0
\tag{6.2}
\]
whenever the depth is positive.

On the attempted zero-free shift,
\[
\delta\log p
\asymp
\frac{\rho L}{\sqrt L}
=\rho\sqrt L\to\infty,
\tag{6.3}
\]
so the removed-prime finite Euler product is no longer harmless. The proof of (3.10) correctly stops.

At the subpower cutoff,
\[
\log p\le\ell^3=o(\sqrt L),
\]
so simultaneously
\[
\delta\log p=o(1)
\tag{6.4}
\]
and
\[
\frac{\log(N/p^2)}{\log p}
\to\infty.
\tag{6.5}
\]
Thus G146's finite-depth Dickman residual gives way to true asymptotic cancellation only in the subpower regime. The two pictures are exactly compatible.

---

## 7. The denominator `1/log(cd)` can be kept exactly; no Mellin loss is needed

G126 notes the exact representation
\[
\frac1{\log(cd)}
=\int_0^\infty c^{-t}d^{-t}\,dt.
\]
G131 correctly warns that the resulting theorem must include `t=0`; positive `t` does not by itself create the needed cancellation.

For the **major-main audit** there is a cleaner route which avoids this issue entirely. In the hyperbolically recombined product coordinate
\[
y=pcd,
\]
one has the exact identity
\[
\boxed{
\frac1{\log(cd)}
=rac1{\log(y/p)}.
}
\tag{7.1}
\]
The denominator is therefore independent of `c`.

At major-main level, the prime-`d` archimedean change of variables contributes the standard factor
\[
\frac{dy}{pc},
\tag{7.2}
\]
so the signed `c` dependence is exactly
\[
\frac{\mu(c)}c,
\tag{7.3}
\]
while `d>p` gives the upper endpoint (5.1).

Hence the rough harmonic sum may be used **without replacing** `1/log(cd)` by a constant. On the retained large-product range,
\[
\log(y/p)=L+O_B(\log L)+O(\ell^3)\asymp L,
\tag{7.4}
\]
so it is simply a smooth `O(1/L)` weight in `(y,p)`.

If one chooses to freeze it after a narrow product-shell localization, then
\[
\frac1{\log(y/p)}-\frac1L
=O_B(\ell^3/L^2),
\tag{7.5}
\]
but no such replacement is required for G150. This avoids any un-audited Mellin-parameter tail.

The key structural requirement is instead:

\[
\boxed{
\text{recombine the whole relevant }(c,d)\text{ hyperbola before applying (3.10).}
}
\tag{7.6}
\]
A fixed `c` shell does not have the cancellation.

---

## 8. Singular-series and local-factor bookkeeping does not consume the saving

There are two normalizations in the existing notes, and they should not be conflated.

1. Route070 often studies the **stripped** rough Möbius correlation
   \[
   \sum_{p,r}\mu(r)\Lambda(N-pr)\cdots
   \]
   after factoring out the parent Route064 coefficient `S(N)`.
2. Restoring the full centered Möbius contribution multiplies this stripped correlation by that common parent factor `S(N)`.

The major analysis of the stripped correlation itself carries the usual Goldbach local kernel. Thus, depending on where the common factor is factored in the notation, one may see one or two factors of `S(N)`. This normalization issue is harmless for the present estimate because
\[
\boxed{\mathfrak S(N)\ll\log\log(3N)=O(\ell).}
\tag{8.1}
\]
Even `S(N)^2` costs only `O(ell^2)`.

There is also no hidden fatal `c`-dependent singular correction. If one first fixes `pc`, the two-linear-form local factor contains, for prime divisors `q|c`, factors of the shape
\[
\frac{q-1}{q-2}=1+O(1/q).
\tag{8.2}
\]
For a squarefree multiplicative correction `g(c)` with `g(q)=1+O(1/q)`, the weighted rough Dirichlet series factors as
\[
\sum
\frac{\mu(c)g(c)1_{P^-(c)>p}}{c^s}
=\zeta(s)^{-1}
\prod_{q\le p}(1-q^{-s})^{-1}
K_{p}(s),
\tag{8.3}
\]
where the generic local factor of `K_p` differs from one by
\[
O(q^{-1-\sigma}).
\]
Thus `K_p` is absolutely and uniformly convergent already for `sigma>=3/4`. The same zero-free proof survives unchanged. This is consistent with G131/G146's statement that the rough Möbius layers share a common major rational kernel after their SW recombination.

The parity prime `2` is a separate fixed local factor and never occurs inside rough `c` once `p>=2`.

---

## 9. p harmonic sum, shell counts, c=1, and the full peeled major

For the canonical unit centered Möbius core, the least-prime major normalization has the harmonic factor
\[
\sum_{p\le\alpha_0}\frac1p.
\]
Mertens gives
\[
\boxed{
\sum_{p\le\alpha_0}\frac1p
=\log\log\alpha_0+O(1)
=3\log\ell+O(1).
}
\tag{9.1}
\]
Thus summing all least-prime blocks costs only an iterated logarithm.

For reference, even the hostile extra `log p` weight costs only
\[
\sum_{p\le\alpha_0}\frac{\log p}{p}
=O(\log\alpha_0)=O(\ell^3),
\tag{9.2}
\]
although that stress weight is **not** a reason to identify the separate physical `-log p` sector with the Möbius core.

The remaining decompositions cost only fixed logarithmic powers:

- product/smooth shells;
- dyadic least-prime blocks;
- finitely many Vaughan classes if one later expands the reflected prime;
- gcd/end-point partitions;
- the singular/local factors of Section 8.

All can be prepaid because the basic coefficient bound is exponentially stronger than every power of `L^{-1}`.

The endpoint `c=1` must be retained. It is included in `H_p(X)` and is exactly what permits the zero at `s=1` to kill the Perron main. Excluding it changes the cumulative coefficient to
\[
H_p(X)-1,
\]
which is not small.

Therefore, after:

1. recombining the full `c,d` hyperbola;
2. retaining `c=1`;
3. discarding only the trivially arbitrary-log small short-product boundary;
4. using the exact denominator (7.1);
5. summing all `p` and shell/local costs with spare logarithms,

one obtains
\[
\boxed{
M_{\rm peel,major}(N;\alpha_0)
=O_A(N/L^A)
\quad\text{for every fixed }A.
}
\tag{9.3}
\]

Hence the answer to Task 6 is:

\[
\boxed{
\textbf{the full hyperbolically recombined peeled Möbius-core major main is arbitrary-log small.}
}
\tag{9.4}
\]
It does not merely gain one or finitely many logarithms.

A partial `c` band or an adverse parity layer is a different object and need not be small.

---

## 10. What (9.3) does not remove from the full centered packet

Route064's clean unique-small-prime centered coefficient is
\[
\boxed{
C_{N,\alpha_0}(pr)
=-\log p-\mathfrak S(N)\mu(r)
+O_A(L^{-A}).
}
\tag{10.1}
\]
G150 addresses the second term after its prime-divisor peel and full `c`-range major recombination. It does not control the first term.

Thus the following remain:

- the physical `W_high` / clean `-log p` packet;
- multiple-small-prime boundary terms where the clean unique-small-prime formula is not valid and the full `W_high+S(N)mu(m)` state must be retained;
- primitive/nonprimitive and prime-power bookkeeping already known to be negligible globally, but not a license for termwise deletion;
- the minor/pre-Cauchy oscillatory remainder of the rough Möbius core.

This limitation is forced by earlier audits, not a matter of caution. Route076/G138 proves that some isolated semiprime sectors possess genuine wrong-sign mains at the `N/L` scale or larger after local factors. Route080/G148 proves that enormous cancellation does occur when the **whole physical packet** is transported between `alpha0` and `N^(1/3)`, but it expressly gives no semiprime-, Omega-, least-prime-, or `c`-band invariance.

Therefore
\[
\boxed{
\text{peeled Möbius-core major smallness }\not\Rightarrow
\text{ full centered Route064 packet smallness.}
}
\tag{10.2}
\]
There is no Goldbach closure here.

---

## 11. The exact remaining fixed-N theorem target

G146's same-frequency invariant survives untouched. If `U` is any allowed collection of `c` bands, the exact recombined coefficient at a fixed rough integer `r` is
\[
\mu(r)W_U(r),
\qquad
0\le W_U(r)\le1,
\tag{11.1}
\]
and restoring all prime-divisor peel terms gives `W_U(r)=1`. Thus the major cancellation of Section 9 does **not** imply a Parseval or pointwise coefficient shortening.

The remaining analytic theorem is therefore still fixed-target and pre-Cauchy. In Route070 notation, for every fixed even `N`, one needs control of the special least-prime family
\[
\boxed{
\sum_{q\sim Q}\lambda_t(q)
\left(
\sum_{d\sim D}
\Lambda(d)d^{-t}\gamma(N-qd)\Xi(q,d)
-M_q(N;D,t)
\right),
}
\tag{11.2}
\]
with:

- `q=pc` and the exact canonical least-prime coefficient from G131;
- the `q`/`p,c` signed sum taken **before** any Cauchy that replaces `mu(c)` by square weights;
- the quotient prime `d` retained;
- the exact squarefree, roughness, gcd, dyadic and moving-endpoint selectors retained;
- the major/diagonal `M_q` retained and recombined, not discarded;
- uniformity for the one fixed Goldbach target `N`;
- aggregate error `o(N/L)` at minimum, or `O_A(N/L^A)` as a convenient sufficient form.

In the product-shell organization used by G150 one can avoid Mellin entirely and state the equivalent theorem directly for the exact additive-product equation
\[
\boxed{ab+pcd=N}
\tag{11.3}
\]
after subtracting the now-understood major contribution.

For **full centered closure**, even (11.2) is not enough as an isolated sector theorem. It must be coupled compatibly with the physical `W_high/-log p` and multiple-small-prime packets, because those are where Route080's whole-packet cancellation may live.

So the post-G150 theorem design is:

> the independent obstruction called the “peeled rough Möbius major main” is removed at the promoted subpower scale; the remaining obstruction is the fixed-`N` signed minor/pre-Cauchy cross-correlation, together with preservation of the whole physical cross-sector cancellation.

---

## 12. Route080 comparison: coordinates, not sectorwise identities

Route080/G148 proves, for the complete physical packet,
\[
P(N^{1/3})-P(\alpha_0)
=O_A(N/L^A),
\tag{12.1}
\]
and after restoring the separately audited mean,
\[
\mathcal E_\triangle(N;N^{1/3})
-\mathcal E_\triangle(N;\alpha_0)
=O_A(N/L^A).
\tag{12.2}
\]
These are global whole-packet statements.

G150's result lives inside one theorem-facing coordinate system: the fully recombined peeled Möbius **major** in the subpower least-prime picture. It is therefore illegal to infer from (9.3) that:

- the `N^(1/3)` semiprime sector is small;
- a corresponding Omega layer is small;
- the physical `-log p` least-prime packet is small;
- each `c` band is small;
- a factor-restricted centered packet is alpha-invariant.

The correct relation is:

\[
\boxed{
\text{one-third and subpower are whole-packet coordinates; G150 removes only one major component in the subpower coordinate.}
}
\tag{12.3}
\]

This is fully consistent with the genuine large negative local mains proved in G138.

---

## 13. Classification

| Claim | G150 verdict |
|---|---|
| `F_p(s)=zeta(s)^-1 prod_{q<=p}(1-q^-s)^-1` | **proved exact** |
| Perron `1/w` creates a residue at `w=0` | **refuted; canceled by the zero of `1/zeta(1+w)`** |
| finite Euler product on `1-delta` costs only `log p` when `delta log p=o(1)` | **proved** |
| `p<=exp((loglog N)^3)`, `log X~log N` satisfies `delta log p=o(1)` | **proved** |
| uniform `H_p(X)=O_A(L^-A)` for `log X~L` | **proved from classical zero-free/Perron input** |
| same bound for every `X<=N/p^2` | **refuted; `H_p(X)=1` for `X<=p`** |
| small fixed p causes a problem | **no** |
| `p` near `alpha0` causes a problem | **no** |
| sharp integer endpoint causes a problem | **no; half-integer Perron cutoff handles it** |
| actual full `d>p` endpoint has enough `X/p` separation | **yes; `X/p=N^{1-o(1)}` off a trivially small product boundary** |
| fixed-power Dickman law contradicts zero-free decay | **no; fixed power violates `delta log p=O(1)` and has fixed rough depth** |
| Mellin `t`-uniformity is needed for the major audit | **no; exact product coordinate makes `1/log(cd)` independent of `c`** |
| `c=1` may be dropped before rough-harmonic cancellation | **no; doing so destroys the zero normalization** |
| `c`-dependent prime-pair local factors destroy the zero-free mechanism | **no; their generic correction is `1+O(1/q)` and factors into an absolutely convergent Euler product** |
| p harmonic sum consumes a logarithmic power of `N` | **no; it is `3 log ell+O(1)`** |
| singular-series growth consumes the zero-free saving | **no; at worst iterated-log factors** |
| full hyperbolically recombined peeled Möbius-core major | **`O_A(N/L^A)` for every fixed `A`** |
| individual fixed-depth / adverse `c` band major | **not small in general; Dickman/main obstruction remains locally** |
| full centered Route064 packet follows from the Möbius-core major bound | **false** |
| physical `W_high/-log p` and multiple-small-prime boundaries | **remain** |
| fixed-N pre-Cauchy/minor correlation | **open** |
| Route080 gives sectorwise equality | **false; whole-packet only** |
| Goldbach conjecture | **open** |

---

## 14. Provenance and final parent-safe statement

Primary/local source used for the classical contour model:

- Huang–Li primary TeX, `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, SHA-256 `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`.

The low-height zeta repair, actual-contour uniformity, and related Perron bookkeeping were independently audited in G106/G116; G150 independently specialized the same classical mechanism to the much simpler rough harmonic Euler product.

The safe parent promotion is:

> **For `alpha0=exp((loglog N)^3)`, the cumulative rough harmonic Möbius coefficient at every non-negligible full hyperbolic endpoint `X~Y/p^2` with `p<=alpha0` and `log Y~log N` is arbitrary-logarithmically small. After complete `c,d` hyperbolic recombination, inclusion of `c=1`, and exact retention of `1/log(cd)`, all p-harmonic, singular-series, and shell losses remain absorbable. Hence the peeled Möbius-core major main is `O_A(N/log^A N)` for every fixed `A`. This assertion is false for arbitrary interior/fixed-depth c cutoffs and says nothing by itself about the physical `-log p`/multiple-small-prime boundary packet or the fixed-N minor/pre-Cauchy signed correlation.**

No Lean/lake command was used. No push was performed. All G150 task-owned writes are under `outputs/G150/`.
