# G362 RESULT — hostile falsification of Route143

Date: 2026-08-30  
Durable child: `goldbach-g362-260830`  
Logical session: `s_d6634f6c4b46ac7519e01269`

## Verdict

**PASS as a component lemma, with two minor theorem-interface repairs.** Route143's Fouvry–Shparlinski giant peeled-prime component survives this independent hostile audit. At the square-root modulus collar `alpha=1/2`, every fixed-margin block with

\[
10/19<\beta<13/24
\]

in the stated **giant-prime component `P>=Q`** has a genuine fixed power saving after primitive descent, all `r/v/gcd/frequency` families, and the too-giant branch are restored. The endpoint `13/24` is **not another Route139-style best-block overclaim**: in the Fouvry–Shparlinski ledger the worst giant-prime block is the smallest giant prime `P\asymp Q`, so the endpoint controls the whole `P>=Q` component rather than only a favorable top subwindow.

This does **not** delete the whole H5 box or the whole Route125 exterior. Lower peeled-prime blocks `P<Q`, all-small-prime anatomy, and other nonrecombined layers remain outside this lemma. **Goldbach remains OPEN.**

The independent PASS/FAIL ledger was frozen in `TRACE.md` before reading any G355/G361/G363 result or trace; those sibling files were not used.

## 1. Primary theorem independently checked

The primary source was independently fetched from the publisher and preserved under the owned directory:

`outputs/G362/sources/fouvry_shparlinski_2011.pdf`

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arithmetica 150.3 (2011), 285–314, Theorem 3.3, printed p.301. PDF SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

With

\[
S_q(a;x)=\sum_{\substack{x<p\le2x\\(p,q)=1}}e_q(a\bar p),
\]

Theorem 3.3 states, for every `epsilon>0`,

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\epsilon
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\epsilon,
}
\tag{1}
\]

uniformly for

\[
\boxed{1\le x\le Q^{3/2}.}
\tag{2}
\]

The modulus `q` is an arbitrary integer (not required prime), the average is over the modulus family, and the numerator is protected by a maximum over primitive residue classes. There is no average over the fixed Goldbach target `N` or over additive shifts. The proof's observation that the range `x<Q^{3/4}` is trivial is not an additional lower-range hypothesis.

The paper's definition section also explicitly says the same upper bounds, up to constants, may be used for the prefix prime sum `2<=p<=x`. Consequently bounded-variation smooth dyadic prime weights follow by partial summation. This is a **derived corollary**, not the literal wording of Theorem 3.3.

## 2. Exact arithmetic normalization and primitive descent

On the certified Route139 cube-free anatomy, write

\[
g=(a,m),\qquad a=g a_0,
\]
\[
g=h g_1,\qquad m=h^2g_1uv^2=g h u v^2,
\]

with `h,g_1,u,v,a_0` pairwise coprime. For squarefree `u>1`, the exact prime peel is

\[
\kappa(u)
=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p,
\qquad u=rp,
\tag{3}
\]
where `kappa=mu*mu`.

For one nonzero Route125 Poisson frequency `j`, after absorbing the unit `h r v^2` into the numerator, the reciprocal phase is

\[
e_{a_0}(K_0\bar p),
\qquad K_0=(N/g)j\times(\text{unit mod }a_0).
\tag{4}
\]

Put

\[
D=(K_0,a_0),\qquad q'=a_0/D.
\tag{5}
\]

Then exactly

\[
e_{a_0}(K_0\bar p)=e_{q'}(K'\bar p),
\qquad(K',q')=1.
\tag{6}
\]

Since multiplication by the unit does not change the gcd and

\[
D\mid (N/g)j,
\tag{7}
\]

there are only `N^{o(1)}` possible descent factors for fixed `(g,j)`. For a fixed `D`, the map `a_0=Dq'` is one-to-one, and a dyadic `a_0` family becomes a dyadic **subset** `q'\asymp Q/D`. The absolute modulus average in (1) legally enlarges this subset to all moduli in the same dyadic block.

One small detail should be made explicit in Route143: the original peel has `(p,a_0)=1`, while after descent Theorem 3.3 requires only `(p,q')=1`. Enlarging to the latter can newly admit primes dividing `D`. Subtracting them costs at most `omega(D)` primes per descended modulus. After all residual families this error is power-saving in the active collar, so it does not alter the theorem, but it should not be silently omitted.

The degenerate `q'=1` layer is not fed into Theorem 3.3 and is handled directly.

## 3. Full exponent ledger with descent factor retained

Write

\[
A=N^\alpha,\quad M=N^\beta,
\quad g=N^\delta,\quad h=N^\eta,
\quad v=N^\nu,\quad r=N^\rho,
\quad p=N^\tau,\quad D=N^\sigma.
\]

The physical factorization gives

\[
\boxed{
\beta=\delta+\eta+2\nu+\rho+\tau.
}
\tag{8}
\]

The original reduced modulus and the descended modulus have sizes

\[
Q=A/g=N^{\alpha-\delta},
\qquad
Q'=Q/D=N^{\alpha-\delta-\sigma}.
\tag{9}
\]

The Route143 giant component is

\[
P\ge Q,
\qquad\tau\ge\alpha-\delta,
\tag{10}
\]
so

\[
\boxed{
\rho\le\beta-\alpha-\eta-2\nu.
}
\tag{11}
\]

Whenever

\[
P\le(Q')^{3/2},
\]

apply (1). Restoring the squarepart family `v` by cardinality and the residual squarefree family `r` using

\[
\sum_{r\sim R}|\kappa(r)|\ll R\log R,
\]

gives the two theorem-facing exponents

\[
\boxed{
E_1(\sigma)
=\frac{13}{10}(\alpha-\delta-\sigma)
 +\frac35\tau+\nu+\rho,
}
\tag{12}
\]

\[
\boxed{
E_2(\sigma)
=\frac{13}{12}(\alpha-\delta-\sigma)
 +\frac56\tau+\nu+\rho.
}
\tag{13}
\]

Positive primitive descent (`sigma>0`) therefore strictly improves both powers. The worst descent layer is `sigma=0`.

At `sigma=0`, eliminate `tau` via (8):

\[
E_1
=\frac{13}{10}\alpha+\frac35\beta
 -\frac{19}{10}\delta-\frac35\eta-\frac15\nu
 +\frac25\rho,
\tag{14}
\]

\[
E_2
=\frac{13}{12}\alpha+\frac56\beta
 -\frac{23}{12}\delta-\frac56\eta-\frac23\nu
 +\frac16\rho.
\tag{15}
\]

Both increase with `rho`, hence decrease as the peeled prime gets larger. This monotonicity is the crucial hostile check. On the whole giant region `P>=Q`, the worst block is therefore the **bottom giant block** `P\asymp Q`. Using (11),

\[
\boxed{
E_1\le
\beta+\frac9{10}\alpha-rac{19}{10}\delta-\eta-\nu,
}
\tag{16}
\]

\[
\boxed{
E_2\le
\beta+\frac{11}{12}\alpha-rac{23}{12}\delta-\eta-\nu.
}
\tag{17}
\]

Thus all gcd-overlap and squarepart exponents are favorable, and the primitive squarefree layer is indeed worst.

At `alpha=1/2`,

\[
E_1\le\beta+\frac9{20},
\qquad
E_2\le\beta+\frac{11}{24}.
\tag{18}
\]

The second term binds at

\[
\boxed{\beta=13/24.}
\]

Exactly on that boundary,

\[
E_1=\frac{119}{120}<1,
\qquad
E_2=1.
\tag{19}
\]

Hence every fixed-margin `beta<=13/24-epsilon` gives a fixed power saving on the entire theorem-accessible giant component.

## 4. Why this is not the Route139 best-block mistake

The earlier Baker audit found that the Baker exponent became worse as the peeled prime shortened from `P\asymp Q` toward `P\asymp Q^{1/2}`; evaluating only the favorable top block therefore could not control the whole Baker window.

Route143 has the opposite geometry. Its component starts at `P\ge Q`, and (14)–(15) are already worst at the **smallest allowed** prime, namely `P\asymp Q`. Every larger peeled prime makes both FS terms smaller. Therefore the `13/24` computation at the bottom giant boundary is a worst-case bound, not a best-case extrapolation.

This hostile distinction is the main reason Route143 passes.

## 5. Poisson-frequency and arithmetic family restoration

The certified Route125 normalization supplies material frequency length

\[
J\asymp\frac{AM}{gN}L^{O(1)}
\]

and Poisson prefactor

\[
J^{-1}\asymp\frac{gN}{AM}L^{O(1)}.
\]

For each fixed `j!=0`, apply the prime theorem first; only then sum over the material frequencies in absolute value. The `J` cardinality cancels the prefactor. No fixed-target sign is erased before theorem use.

The remaining outer families have the following complete costs:

- `g|N`, hence the `g` family is divisor-many, not length `N^delta`;
- writing `g=h g_1`,
  \[
  \sum_{h g_1\mid N,(h,g_1)=1}|\kappa(g_1)|
  \le4^{\omega(N)}=N^{o(1)};
  \]
- `D|(N/g)j`, hence the descent family is divisor-many for fixed `(g,j)`;
- the squarepart variable `v` costs `N^{\nu+o(1)}`;
- the residual squarefree variable `r` costs `N^{\rho+o(1)}`;
- dyadic/Mellin/smooth families are only polylogarithmic/subpower.

Thus (12)–(17) have not silently dropped an `N^delta`, `N^eta`, or `N^sigma` multiplicity.

## 6. Too-giant descended modulus branch

If the descended modulus is so small that

\[
P>(Q')^{3/2},
\]

then

\[
Q'<P^{2/3}.
\]

For fixed `D`, direct summation over the descended modulus family and the prime family gives

\[
\sum_{q'}|S_{q'}|
\ll (Q'+1)P
\ll P^{5/3}+P.
\tag{20}
\]

Restoring `r,v`, the main direct exponent is

\[
E_{\rm bad}=\frac53\tau+\nu+\rho.
\tag{21}
\]

Using (8),

\[
E_{\rm bad}
=\frac53\beta-rac53\delta-rac53\eta
 -\frac73\nu-rac23\rho
\le\frac53\beta.
\tag{22}
\]

At `beta=13/24`,

\[
\frac53\beta=\frac{65}{72}=1-\frac7{72},
\]

so this branch has ample power saving. The extra `+P` term is smaller. Thus the theorem-range failure after a large primitive descent does not create a hidden endpoint obstruction.

## 7. Hostile PASS/FAIL ledger

| Audit item | Verdict |
|---|---|
| Fouvry–Shparlinski Theorem 3.3 statement, range, modulus average | **PASS** |
| Composite moduli and primitive numerator maximum | **PASS** |
| Fixed adversarial target `N` (no target/shift averaging) | **PASS** |
| Exact primitive descent `D=(K,a_0)` | **PASS** |
| Descended modulus subset / family count | **PASS** |
| Newly admitted primes dividing `D` after descent | **PASS after explicit harmless subtraction** |
| Smooth prime weight and `log p/log(rp)` | **PASS as partial-summation corollary, not literal theorem text** |
| Poisson frequency count/prefactor | **PASS** |
| `g,h,g_1,D` family restoration | **PASS** |
| `r,v` family restoration | **PASS** |
| Descent exponent `sigma` | **PASS; positive descent improves the FS powers** |
| Worst block over all `P>=Q` | **PASS; worst is `P\asymp Q`** |
| `13/24` at `alpha=1/2` | **PASS for the stated giant-prime component** |
| Too-giant branch | **PASS** |
| Claim of a whole H5/whole exterior theorem | **FAIL if asserted; Route143 correctly does not assert it** |
| Goldbach | **OPEN** |

## 8. Required parent wording repairs

The mathematics of the component survives, but two statements should be made explicit before promotion:

1. **Primitive descent coprimality:** after replacing modulus `a_0=Dq'` by `q'`, Theorem 3.3's prime sum may contain primes dividing `D`; subtract this divisor-many lower-dimensional error explicitly.
2. **Smooth weighting:** cite Theorem 3.3 for the unweighted reciprocal-prime sum and separately derive the Route143 smooth prime weight by the paper's prefix-sum remark plus partial summation.

Neither repair changes the exponent ledger or `13/24` endpoint.

## Bottom line

The hostile attempt did **not** reproduce the Route139 failure. Fouvry–Shparlinski's modulus-averaged reciprocal-prime estimate genuinely controls the entire giant peeled-prime band `P>=Q` (with a separate direct estimate after excessive primitive descent), and the worst case occurs exactly at `P\asymp Q`. At `A\asymp N^{1/2}`, this component reaches every fixed-margin box below

\[
\boxed{\beta=13/24.}
\]

It remains only a component theorem. Lower prime peels and other Route125/H5 anatomy remain open, and **Goldbach remains OPEN**.
