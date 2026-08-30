# G393 TRACE — combined selector × squarepart × nonprimitive descent hostile integrator

Date: 2026-08-30  
Durable child: `goldbach-g393-260830`  
Logical session: `s_9dec6215ce6daa4143cb774e`

## 0. Scope / sources

Task: test simultaneous compatibility of Route153 direct FS, G383 nonprimitive descent, G385 theorem-good-prime selector, and squarepart anatomy `m=u v^2`, including the `R>q'` transition.

Read independently:
- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_153_certified_direct_FS_Lemma24_signed_residual.md`;
- `outputs/G381/RESULT.md` (exact weight / bounded-variation FS attachment);
- `outputs/G383/RESULT.md` (nonprimitive descent);
- `outputs/G384/RESULT.md` (squarepart extension);
- `outputs/G385/RESULT.md` (selector);
- `outputs/G389/RESULT.md` (pointwise long-residual periodization);
- primary Fouvry–Shparlinski 2011 paper copied under `outputs/G393`.

Primary PDF SHA-256:
`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

No Lean/lake. No push. All writes confined to `outputs/G393`.

## 1. Combined root geometry

Work on the reduced Route153 root
\[
Q=A=N^{1/2},\qquad m=u v^2,
\]
with
\[
u,v\text{ squarefree},\qquad (u,v)=1,
\qquad \kappa(m)=\kappa(u).
\]
On one squarepart dyadic block write
\[
V=N^\nu,
\qquad u=pr,
\qquad P=N^\tau,
\qquad R=N^\rho,
\]
so
\[
\boxed{\rho=\beta-2\nu-\tau.}
\tag{T1}
\]
The physical Route125 material-frequency length remains
\[
H\asymp N^{\beta-1/2+o(1)}
\]
because the full physical `m`-scale is `N^beta`, not the shortened squarefree-core scale.

## 2. Freeze the good-prime set before descent

For a fixed `(beta,nu)` dyadic block, define `G=G_{beta,nu}` to be a deterministic union of physical prime dyadic cells lying with fixed margin inside one of the G384 direct-FS windows. Crucially, `G` is chosen from the physical `N`-scales and is **not redefined as q' changes**.

For squarefree `u`, G385 gives the exact selector
\[
\lambda_p(u)=\frac{1_G(p)}{\Omega_G(u)}\qquad(\Omega_G(u)>0),
\]
where
\[
\Omega_G(u)=\#\{p\mid u:p\in G\},
\]
and
\[
\kappa(u)=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
\tag{T2}
\]
For a selected good prime `p` and `u=pr`,
\[
\boxed{\lambda_p(pr)=\frac1{1+\Omega_G(r)}.}
\tag{T3}
\]
Thus the selector factor is residual-only.

If one instead defines `G=G(q')` after descent, `Omega_G(r)` becomes modulus-dependent and the clean Route153/G381 fixed-sequence interface is lost. G393 therefore does not use moving theorem-good sets.

## 3. Squarepart and descent gcd commute exactly

The Route125 reciprocal phase on the squarepart layer is
\[
e_q(Nj\,\overline{prv^2}).
\]
Since `(v,q)=1`, multiplication of the numerator by `\overline{v^2}` does not alter its gcd with q:
\[
\boxed{(Nj\overline{v^2},q)=(Nj,q).}
\tag{T4}
\]
Hence put
\[
d=(Nj,q),\qquad q=dq',\qquad K'=Nj/d.
\]
Then `(K',q')=1`, and
\[
e_q(Nj\overline{prv^2})
=e_{q'}(K'\overline{prv^2})
=e_{q'}(K'\overline{v^2}\,\overline{pr}).
\tag{T5}
\]
The descended numerator remains primitive because `v` is a unit modulo `q'`.

Because root `q` is squarefree on `mu(q)` support, `(d,q')=1`. The original `(prv,q)=1` gives the extra conditions `(r,vd)=1` and outer restrictions `p\nmid vd` in addition to `(pr,q')=1`.

## 4. Exact theorem-facing inner coefficient

Fix `v`, a material frequency `j`, and a descent divisor `d`. On the selected-good branch define
\[
\boxed{
 c_{v,d,G}(r)
 =\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)}
 1_{(r,vd)=1}1_{r\sim R}.
}
\tag{T6}
\]
Then
\[
|c_{v,d,G}(r)|\le |\kappa(r)|\le\tau(r)=N^{o(1)}.
\]
Most importantly, for fixed `(v,d)` it has no dependence on the outer selected prime `p`, the descended modulus `q'`, or the frequency `j` beyond the already fixed divisor layer `d`.

The exact Route125 post-Poisson amplitude still depends smoothly on `(q,p,r,v,j,N)`. G381's bounded-variation lemma applies uniformly after inserting the fixed squarepart `v`: its normalized variation in `r~R` is polylogarithmic. Abel summation converts the analytic dependence into the source's variable upper cutoffs `M_l`; the arithmetic coefficient remains (T6).

The restrictions `p` prime, `p in G`, and `p\nmid vd` are outer restrictions and may be enlarged only after the signed inner absolute value. The coupled condition `p\nmid r` is restored by subtracting a diagonal.

## 5. Good descent: ordinary averaged FS remains legal

Let
\[
D_*\asymp \frac{Q}{\max(P,R)}.
\tag{T7}
\]
For `d<=D_*`, both physical theorem variables satisfy `P,R<=q'~Q/d`. For each fixed `(v,j,d)`, apply Fouvry–Shparlinski Lemma 2.4 and Lemma 2.3 to the full `q'` dyadic family. The coefficient (T6) is fixed for that application; the source maximum absorbs the primitive numerator (T5).

The two averaged branches at scale `X=Q/d` are
\[
B_A(X)=X^{5/4}P^{1/2}R^{3/4}+XPR^{3/4},
\tag{T8}
\]
\[
B_B(X)=X^{5/4}P^{3/4}R^{1/2}+XP^{3/4}R.
\tag{T9}
\]
Their `d` factors are `d^{-5/4}` and `d^{-1}`. Since `d|Nj`, summing all good `d` and all material `j` costs only `N^{o(1)}` after the Route125 Poisson prefactor cancels the frequency count.

Restoring all `v~V` gives exactly the G384 powers
\[
E_1=\frac58+\frac34\beta-\frac12\nu-\frac14\tau,
\quad
E_2=\frac12+\frac34\beta-\frac12\nu+\frac14\tau,
\tag{T10}
\]
\[
E_3=\frac58+\frac12\beta+\frac14\tau,
\quad
E_4=\frac12+\beta-\nu-\frac14\tau.
\tag{T11}
\]
Therefore no new exponent is lost by combining selector, squarepart, and nonprimitive descent.

## 6. Exact combined direct-FS windows

Branch A is legal and power-saving with fixed margin when
\[
\boxed{
\max\!\left(0,\beta-2\nu-\frac12,
3\beta-2\nu-\frac32\right)
<\tau<
\min\!\left(\frac12,\beta-2\nu,
2-3\beta+2\nu\right).
}
\tag{T12}
\]
Branch B is legal and power-saving with fixed margin when
\[
\boxed{
\max\!\left(0,\beta-2\nu-\frac12,
4\beta-4\nu-2\right)
<\tau<
\min\!\left(\frac12,\beta-2\nu,
\frac32-2\beta\right).
}
\tag{T13}
\]
The corresponding source target margins are
\[
\Delta_A=\frac14\min\left\{
\tau-(3\beta-2\nu-3/2),
(2-3\beta+2\nu)-\tau
\right\},
\tag{T14}
\]
\[
\Delta_B=\frac14\min\left\{
\tau-(4\beta-4\nu-2),
(3/2-2\beta)-\tau
\right\}.
\tag{T15}
\]
The literal length/positivity margins from (T12)/(T13) must also stay fixed.

Projecting over tau, a direct-FS selected-prime cell exists exactly in the G384 root region
\[
\boxed{
\frac12<\beta<\frac34,
\qquad 0\le\nu<\frac\beta2,
\qquad \nu>\frac32\beta-\frac78.
}
\tag{T16}
\]

## 7. Large-d tail: no periodization is required

For `d>D_*`, at least one of `P,R` exceeds the descended modulus and Lemma 2.4 need not be legal. Isolate this exact gcd sector and take absolute values. For fixed `v` the core has size `PR=N^{beta-2nu}`; after restoring `v` the bad sector is
\[
\boxed{
T_{\rm bad}
\ll V(PR)\max(P,R)N^{o(1)}
=N^{\beta-\nu+\max(\tau,\rho)+o(1)}.
}
\tag{T17}
\]
It saves iff
\[
2\beta-3\nu-1<\tau<1-\beta+\nu.
\tag{T18}
\]
Every point of either combined FS window (T12) or (T13) satisfies (T18) automatically. Therefore the long/short transition produced by arbitrary numerator descent creates **no new exponent collar**.

This proves compatibility without any periodization theorem.

## 8. Long residual `R>q'`, `P<q'`: pointwise periodization is compatible but optional

For completeness, G389's sharper pointwise mechanism also survives the selector/squarepart interaction.

Fix `q'`, `v`, `d`, and a period
\[
r=bq'+m,\qquad1\le m\le q'.
\]
Then
\[
\bar r\equiv\bar m\pmod{q'}.
\]
The period coefficient is
\[
\boxed{
 c^{(q',b,v,d)}_m
 =\mu^2(bq'+m)
 \frac{\kappa(bq'+m)}{1+\Omega_G(bq'+m)}
 1_{(bq'+m,vd)=1},
}
\tag{T19}
\]
with sup norm `N^{o(1)}` and no outer-`p` dependence. It may depend on `(q',b,v,d)` because Corollary 2.5 is applied **pointwise** to each modulus and period. The exact Route125 smooth weight is handled by Abel inside the period; partial or `p`-dependent intersections are differences of allowed initial cutoffs.

Write `q'=N^gamma` with
\[
\tau<\gamma<\rho.
\]
After restoring `V`, pointwise Corollary 2.5 gives
\[
E_{\rm per,A}
=\beta-\nu-\frac{\tau}{16}+\frac{15\gamma}{16}
\qquad(P\ge(q')^{1/3}),
\tag{T20}
\]
\[
E_{\rm per,B}
=\beta-\nu-\frac\tau2+\gamma
\qquad(P\le(q')^{1/3}).
\tag{T21}
\]
In this sector `rho>tau`, so the trivial bad exponent is
\[
E_{\rm bad}=\beta-\nu+\rho.
\]
Since `gamma<rho`,
\[
E_{\rm per,A}<E_{\rm bad}-\frac{\tau+\rho}{16}
=E_{\rm bad}-\frac{\beta-2\nu}{16},
\tag{T22}
\]
\[
E_{\rm per,B}<E_{\rm bad}-\frac\tau2.
\tag{T23}
\]
Thus pointwise periodization is strictly stronger wherever it is applicable, but it is **not needed** for the combined theorem because (T17) already saves throughout (T12)/(T13).

A naive aggregated periodization after the G381 Abel cutoff should be avoided: the cutoff can depend on the outer prime, creating a period coefficient depending on `p`. The legal implementation is period-by-period pointwise Corollary 2.5 with Abel cutoffs inside each block.

## 9. Coupled diagonals and family restoration

### `p|r`
Enlarging away the squarefree coupling adds a fake diagonal. After restoring `v`, the complete descent family is bounded by
\[
T_{p|r}\ll VQRN^{o(1)}
=N^{1/2+\beta-\nu-\tau+o(1)}.
\tag{T24}
\]
Every point of (T12)/(T13) makes
\[
\Delta_{p|r}=\frac12-\beta+\nu+\tau>0
\]
with fixed margin.

### `p|v` and `p|d`
These are outer restrictions for fixed `(v,d)` and can be discarded only after the inner absolute value; no error family is needed.

### `(r,v)` and `(r,d)`
These remain in the fixed inner coefficient (T6), costing no family beyond the explicit `v` and divisor sums.

### Modulus / frequency / selector families
- full `q'` family: already in FS average on good descent;
- `d|Nj`: `N^{o(1)}` by divisor sums;
- material frequencies: exactly canceled at power scale by the Route125 Poisson prefactor;
- `v~V`: explicit factor `V` already included in (T10)–(T11);
- dyadic `(nu,tau)` and theorem-good selector cells: logarithmically many;
- selector denominator `1+Omega_G(r)`: bounded by 1 and introduces no loss.

## 10. Combined anatomy statement

Fix a squarepart dyadic block `(beta,nu)` and let `G_{beta,nu}` be the union of physical prime cells satisfying (T12) or (T13) with a fixed theorem margin. Then for every fixed even target `N`, the complete reduced-root nonzero-frequency squarepart family
\[
m=u v^2,
\qquad v\sim N^\nu,
\qquad \Omega_{G_{beta,nu}}(u)>0,
\]
is power-saving even when the reciprocal numerator is arbitrarily nonprimitive.

The selector assigns the whole `u`-fiber to good primes; hard prime tags of the same `u` receive weight zero. Thus this is an **anatomy deletion on the selected-good squarefree core**, not merely a tagged-prime component estimate.

It does not delete the no-good core `Omega_G(u)=0`, does not prove a whole H5 box, and does not address other nonreduced gcd/square layers beyond the stated root. The `u=1` squarepart-only layer remains separately easy as in G384.

## 11. Checker

`CHECKER.py` verifies:
- exact selector partition/identity and `lambda_p(pr)=1/(1+Omega_G(r))`;
- invariance of the descent gcd under multiplication by `v^{-2}`;
- exact phase descent on finite ranges;
- the four combined FS exponents;
- automatic positivity of the large-d tail and `p|r` margins throughout 5,513 rational test cells;
- the pointwise-periodized long-r exponents are strictly below the crude bad-tail exponent.

Output:
`OK: selector/descent/squarepart algebra and 5513 exact exponent cells verified`

## 12. Verdict

**Positive combined compatibility.** No hidden coefficient dependence appears if the good-prime set is frozen on the physical squarepart dyadic block before descent. The legal FS inner coefficient is (T6); all dependence on exact Route125 smooth weights is analytic and handled by G381-style Abel cutoffs. Squarepart and numerator descent commute exactly, and the full `v`, `d`, `j`, `q'`, diagonal, and selector ledgers preserve the G384 direct-FS windows.

Pointwise long-residual periodization remains legal and stronger, but is optional because the exact large-d trivial tail already power-saves in every certified combined cell.

Goldbach remains OPEN.

## Freeze / validation record

Final `RESULT.md` SHA-256:
`8205d404781716a4bae31901b253b357ee52daeafc1322a12de9b3c0ea901afd`

Validation before freeze:
- `CHECKER.py`: PASS (`OK: selector/descent/squarepart algebra and 5513 exact exponent cells verified`).
- UTF-8/control-character audit: PASS after cleaning only `pdftotext` control bytes in the child-owned primary-source text extraction; `RESULT.md` required no repair.
- secret scan under `outputs/G393`: no findings.
- scoped git status before hash: only child-owned files under `outputs/G393`.
- no Lean/lake; no push.

`RESULT.md` is frozen at the hash above. Do not edit it except by an explicitly requested new revision.
