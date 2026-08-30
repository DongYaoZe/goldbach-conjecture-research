# G300 TRACE — alternative prime-variable/Kloosterman audit beyond Route124

## Protocol / scope

- Durable child: `goldbach-g300-260830`.
- Fresh Local Shell logical session: `s_9bddd827c9981665fd456770`, Goal mode.
- Read `00_RESEARCH_PROTOCOL.md`, current parent Routes116--126, and the parent-cited source children for Routes124/125 (`outputs/G279/RESULT.md`, relevant `TRACE.md`; `outputs/G273/RESULT.md`).
- Did **not** read G297/G298/G299 sibling RESULT/TRACE.
- No Lean/lake. No push.
- All G300 writes are confined to `outputs/G300`.

## Starting point recovered from Route124

For one smooth dyadic Route111 block

\[
S_{A,B,Y}(N)=\sum_{ab+y=N}\mu(a)\mu(y)(\log b)
W_A(a)W_B(b)W_Y(y),\qquad AB\asymp N,
\]

Route124/G279 sets `d=(a,y)`, `a=dm`, `y=dn`, `K=N/d`; on nonzero Möbius support `d,m,n` are pairwise coprime and

\[
mb+n=K.
\]

An exact quotient selector followed by Poisson in `b` modulo `n`, the substitution `u=(K-mt)/n`, and reciprocity gives the nonzero phase

\[
e(-K h\bar n/m),\qquad |h|\lesssim H\asymp A/d.
\]

The Poisson `1/n` and Fourier Jacobian `n/m` leave a `1/m` coefficient. The theorem map used by Route124 is

\[
A_{th}\asymp A/d\ (h),\quad M_{th}\asymp Y/d\ (n),\quad N_{th}\asymp A/d\ (m),
\quad \vartheta=-N/d,\ R=1.
\]

The norm product is `(Y/d)^{1/2}` and the conductor ratio is `N/Y`. Wright/BC(7.2) gives the five d=1 power exponents

\[
E_1=\tfrac14+\tfrac78\alpha+\tfrac34\gamma,
\quad E_2=\tfrac14+\tfrac98\alpha+\tfrac12\gamma,
\]
\[
E_3=\tfrac14+\tfrac45\alpha+\tfrac{17}{20}\gamma,
\quad E_4=\tfrac14+\alpha+\tfrac{11}{20}\gamma,
\]
\[
E_5=\tfrac14+\tfrac{11}{8}\alpha+\tfrac14\gamma.
\]

Route124 used `E5` to obtain `11 alpha+2 gamma<6`.

## First exact obstruction/correction: the Route124 wall is not a live endpoint

Before invoking any reciprocal theorem, count the exact lattice points. Fix `b~B`. The equality says

\[
y\equiv N\pmod b,\qquad a=(N-y)/b.
\]

The support of `W_Y(y/Y)` has length `O(Y)`, so for fixed `b` there are `O(1+Y/b)` possible `y`, and the `a~A` condition only removes points. Summing over `O(B)` values of `b`,

\[
\#\{(a,b,y):a\asymp A,b\asymp B,y\asymp Y,ab+y=N\}\ll B+Y.
\]

Since every summand has size `O(log N)`,

\[
\boxed{|S_{A,B,Y}(N)|\ll (B+Y)\log N.}
\]

This is pointwise for the fixed adversarial even `N`, includes all signs, all gcds, every Fourier mode if Route124 is inverted, and includes `b=2`/small-b atoms rather than averaging them away.

After Route111, `A>N^{1/2}L^{-C}` and `AB\asymp N`, hence `B\le N^{1/2}L^{C}`. Therefore a sufficient deterministic condition for the required scale is

\[
Y+B=o(N/L^2).
\]

In fixed exponent notation, for every fixed margin,

\[
\boxed{\alpha\ge1/2,\qquad \gamma<1}
\]

is already `o(N/L)`. In particular this crosses the Route124 theorem wall on a huge region. Example:

\[
(\alpha,\gamma)=(1/2,1/3):\quad 11\alpha+2\gamma=37/6>6,
\]

while the deterministic estimate is only

\[
|S|\ll N^{1/2+o(1)}L,
\]

because `B~N^{1/2}` dominates `Y=N^{1/3}`. By contrast Route124's BC fifth term has exponent `49/48>1` there.

This is **not new parent-level progress**: Route117 already proved a stronger endpoint deletion and permits imposing `x,y>N/L^{A+4}` with arbitrary logarithmic accuracy. Thus every fixed-power `gamma<1` cell is already outside the live post-Route117 residual. The correct conclusion is that the Route124 line `11 alpha+2 gamma=6` was a theorem-interface boundary inside an already-deleted endpoint zone, not a live research frontier.

## Live-scale missing exponent

On the actual inherited central residual, `Y\ge N/L^C`, hence on power scale

\[
\gamma=1-o(1).
\]

Substitution into the five Wright/BC exponents gives

\[
E_1=1+\tfrac78\alpha+o(1),\quad
E_2=\tfrac34+\tfrac98\alpha+o(1),
\]
\[
E_3=\tfrac{11}{10}+\tfrac45\alpha+o(1),\quad
E_4=\tfrac45+\alpha+o(1),\quad
E_5=\tfrac12+\tfrac{11}{8}\alpha+o(1).
\]

For `1/2<=alpha<=1`, `E3` dominates all four others (the exact checker verifies the affine differences at both endpoints). Thus Route124's current theorem input has the live-scale deficit

\[
\boxed{\Delta_{124,live}(\alpha)
=E_3-1=\tfrac1{10}+\tfrac45\alpha+o(1).}
\]

At the square-root collar `alpha=1/2`, this is

\[
E_3=3/2,\qquad \Delta=1/2.
\]

So the Route124 transform is not a near-miss at the inherited central scale: it loses at least `N^{1/2-o(1)}` in power. Logarithmic refinements cannot bridge this.

## Wright 2026: can one manufacture a fixed denominator factor R?

Primary source: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026), Theorem 2.1, p.4. It treats

\[
\sum_{a\sim A,m\sim M,n\sim N\atop(m,nR)=1}
\alpha_m\beta_n\nu_a e(\vartheta a\bar m/(nR))
\]

for arbitrary coefficients, `M<<N^2`, polynomially bounded fixed `R`, and explicitly says `R=1` is Bettin--Chandee equation (7.2).

Direct Route124 has no fixed denominator factor, hence `R=1` gives exactly the already-used bound. I also tested an exact factorization of the denominator Möbius variable. The identity

\[
\boxed{\mu(m)=
\sum_{Rq=m\atop(R,q)=1}
\frac{\mu(R)}{\tau(R)}\frac{\mu(q)}{\tau(q)}}
\]

holds for every integer `m`: for squarefree `m`, every factor pair is coprime and each of the `tau(m)` terms equals `mu(m)/tau(m)`; for nonsquarefree `m`, every potentially nonzero coprime squarefree factor pair is impossible.

Let the total denominator scale be `C=A/d`, reciprocal-variable scale `V=Y/d`, and fix one integer factor `R`, so `q~C/R`. Wright maps as

- theorem phase length `A_th=C` (`h`),
- theorem reciprocal length `M_th=V` (`n`),
- theorem denominator cofactor `N_th=C/R` (`q`),
- fixed factor `R`, `theta=-N/d`.

The q-coefficient contains `1/(Rq)~1/C`, so the three L2 norms multiply to `V^{1/2}R^{-1/2}`. After the theorem base, `R^{1/4}`, and conductor `(NR/V)^{1/4}`, the common prefactor has an `R^{-1/2}` gain. The five parenthetical terms then give, relative to the `R=1` bound, the exact per-fixed-R factors

\[
\boxed{R^{-3/8},\ R^{-1/2},\ R^{-1/2},\ R^{-13/20},\ R^{-7/8}.}
\]

But Wright averages no `R`. To reconstruct an exact dyadic factor family `R~R_0`, there are `R_0^{1+o(1)}` possible fixed factors; `1/tau(R)` changes only subpower/log factors. Taking absolute values only after each legal theorem application therefore changes these to

\[
\boxed{R_0^{5/8},\ R_0^{1/2},\ R_0^{1/2},\ R_0^{7/20},\ R_0^{1/8},}
\]

all losses, not gains. The theorem condition `V<<(C/R)^2` additionally forces `R<<C/V^{1/2}`. Thus manufacturing a polynomial-size fixed factor cannot improve the **complete** Route124 family. A subpower `R` gives no fixed power saving. Any rescue would need a theorem that also averages this factor or preserves its Möbius sign; Wright Theorem 2.1 does neither.

This is the requested outer-family restoration certificate and avoids silently treating a varying factor as fixed.

## Baker 2012 prime-variable reciprocal theorem

Primary publisher PDF inspected: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), 351--372.

- Theorem 2, p.352:
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
  \ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
  \]
  for `Q^{1/2}<=x<=2Q`.
- Theorem 1, same page, is pointwise under a squarefree/squarefull factorization and requires the prime length strictly above a square-root threshold; it does not fill the sub-square-root gap.

To expose a prime variable in Route124, on Möbius support use the exact identity

\[
\mu(n)\log n
=-\sum_{pr=n\atop p\ {
m prime},\ (p,r)=1}\mu(r)\log p.
\]

For `n~V`, dyadically put `p~P`, `r~V/P`. Split `g=(h,m)`, `h=gh_0`, `m=gq`. Because `mb+n=K` and `(m,n)=1`, `(K,m)=1`; also `(r,q)=1` and `(h_0,q)=1`, so after reduction the Baker numerator is primitive. The reduced modulus is `q~C/g` and Baker requires

\[
(C/g)^{1/2}\lesssim P\lesssim C/g.
\]

For the Baker-usable gcds, restoring the h and r families and the `1/m` coefficient gives, up to `N^{o(1)}`,

\[
V\left(C^{11/10}P^{-1/5}+CP^{-1/12}\right).
\]

The excluded large-g tail `g\gg C/P`, where the reduced modulus is shorter than the prime interval allowed by Theorem 2, is only trivially bounded by

\[
\ll VP\,N^{o(1)}.
\]

Hence this direct Baker attachment yields at best

\[
\boxed{T_P\ll V\left(C^{11/10}P^{-1/5}+CP^{-1/12}+P\right)N^{o(1)}}.
\]

This can delete some already-easy endpoint prime-factor slices, but at the live scale `V~N` the restoration term `VP` alone exceeds the target for every polynomial `P`. Moreover the exact prime-factor identity has a complementary family with no prime factor in Baker's usable window; it is not power-negligible (products of a fixed number of primes below `C^{1/2}` already give `N/log^O(1)N`-scale squarefree examples in appropriate ranges). Baker therefore supplies no whole-box live polygon.

## Blomer--Pascadi 2026 and spectral completion

Primary source: Valentin Blomer and Alexandru Pascadi, arXiv:2607.24311v1 (27 Jul 2026).

- Theorem 1.1, p.1: balanced bilinear forms of complete Kloosterman sums for one fixed modulus `c`, arbitrary coefficient sequences, unit fixed multiplier.
- Theorem 5.5, pp.23--24: general unbalanced fixed-modulus version with explicit factor `H(M,N,c)`.
- Theorem 1.6, p.3: exceptional-spectrum large sieve at fixed level.

Completion of the Route124 incomplete reciprocal n-sum for fixed modulus `m=c` has the standard form

\[
\sum_n\beta_n e_c(k\bar n)
=\frac1c\sum_{r\bmod c}\widehat\beta_c(r)S(r,k;c).
\]

The completed Fourier array depends on `c`, and the dual variable has full length `c`. Blomer--Pascadi may be applied **separately for each fixed c** (so this dependence is not hidden as a theorem hypothesis), but Theorem 5.5 then has a unit-sized last saving factor when one argument has full length `c`; there is no fixed-modulus power gain to restore over the modulus family. Trying instead to feed these arrays into a spectral large sieve loses the shared coefficient geometry across levels; Route125/G273's Parseval/completion audit already gives a no-gain certificate in the more favorable central-size case. Here `V` can be even longer than `c`.

There is also a primitive-multiplier issue for `k=Kh`; it can be repaired by the same gcd extraction as in the Baker audit, but that repair does not cure the full-dual-length loss.

Thus neither the complete-Kloosterman theorem nor its spectral large-sieve companion improves the Route124 complete family.

## Current-literature sanity check

A current search also encountered arXiv:2601.00292 (Dong--Robles--Zeindler). Its current arXiv record is **withdrawn**: the authors report a missing `L^2` factor in equation (2.53), changing the claimed logarithmic strength. It is therefore not used as a current theorem input.

I did not locate a current primary theorem that simultaneously:

1. keeps the variable-modulus incomplete reciprocal family,
2. accepts arbitrary/two-Möbius coefficients,
3. averages every polynomial outer family introduced by a factorization,
4. is uniform for the fixed target parameter `N`, and
5. improves the live `gamma=1-o(1)` deficit above.

This is a negative search statement, not a novelty claim.

## Exact checker results

The exact rational checker records:

- `(alpha,gamma)=(1/2,1/4)`: Route124 wall exactly `6`, `E5=1`.
- `(1/2,1/3)`: wall `37/6>6`, BC max `49/48`, but cardinality is `N^{1/2+o(1)}`.
- at `gamma=1`, `E3` dominates for every `1/2<=alpha<=1`;
- at `alpha=1/2,gamma=1`, `E3=3/2` (missing power `1/2`).

The reusable checker is `outputs/G300/polygon_check.py`.

## Classification

- Route124 exact reciprocal transform: retained.
- `11 alpha+2 gamma=6` as a live inherited frontier: **REFUTED / MISLOCALIZED**.
- Exact endpoint cardinality polygon: **PROVED**, every fixed-power `gamma<1` is target-negligible post-BV.
- New parent progress from that polygon: **NO**; Route117 had already removed these endpoints more strongly.
- Wright fixed-factor `R` improvement after full R restoration: **NO**, exact restoration exponents all worsen.
- Baker prime-variable theorem for the complete live family: **NO**, usable-window and gcd-restoration tails remain.
- Blomer--Pascadi / direct spectral completion: **NO GAIN**, full dual length and modulus-family geometry.
- Live Route124 BC/Wright missing exponent: `1/10+4 alpha/5+o(1)`, at least `1/2-o(1)`.
- Goldbach conjecture: **OPEN**.
