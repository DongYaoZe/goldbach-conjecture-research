# PARENT ROUTE 162 — certified selector-compressed primitive squarefree H5 survivor anatomy

Date: 2026-08-30
Status: **CERTIFIED WHOLE-u ANATOMY MAP on the primitive squarefree H5 root. Goldbach OPEN.**

## Inputs

- Route153: hostile-certified direct FS signed-residual tagged component.
- Route158: hostile-certified theorem-good-prime selector promotion.
- hostile-certified Baker and Route143 tagged prime-only components on their stated cells.
- G382: exact tagged-scale integration and breakpoints.
- G391: end-to-end selector + Route153 + Baker + Route143 anatomy integration.
- G397: independent high-beta survivor-shape reconstruction.

All interval statements below are fixed-margin statements; theorem equality lines are retained as collars.

Put
\[
a=3\beta-\frac32,
\qquad b=\frac32-2\beta,
\qquad c=12\beta-6,
\qquad d=6\beta-\frac{11}{4},
\]
and for `beta>4/7`,
\[
m_-=2-3\beta,
\qquad m_+=4\beta-2.
\]

A primitive squarefree `u~N^beta` survives only if **every prime divisor lies in the exact bad-prime set below**.

## 1. `10/19 < beta < 15/28`

Bad prime exponents:
\[
\boxed{0<\tau\le a.}
\]
Therefore every survivor is an ultra-smooth core:
\[
\boxed{P^+(u)\le N^{a+o(1)}.}
\]

At the old BC wall `beta=10/19`, `a=3/38`.

## 2. `15/28 < beta < 13/24`

Bad prime exponents:
\[
\boxed{0<\tau\le a}
\qquad\text{or}\qquad
\boxed{b\le\tau\le c.}
\]
Since `2b>beta`, at most one non-tiny survivor prime exists. Hence every survivor is exactly:

1. an all-tiny core; or
2. \[
   \boxed{u=pr,\qquad b\lesssim\log_Np\lesssim c,\qquad r\le N^{a+o(1)},}
   \]
   with every prime factor of `r` tiny.

## 3. `13/24 < beta < 11/20`

Bad prime exponents:
\[
\boxed{0<\tau\le a}
\qquad\text{or}\qquad
\boxed{b\le\tau\le d.}
\]
Again at most one non-tiny prime exists. Survivors are all-tiny or
\[
\boxed{u=pr,\qquad b\lesssim\log_Np\lesssim d,\qquad r\le N^{a+o(1)}.}
\]
More precisely the residual exponent lies between `11/4-5beta` and `a`.

## 4. `11/20 < beta < 4/7`

Bad prime exponents:
\[
\boxed{0<\tau\le a}
\qquad\text{or}\qquad
\boxed{b\le\tau\le\beta.}
\]
Thus every survivor is all-tiny or
\[
\boxed{u=pr,\qquad b\lesssim\log_Np\le\beta,\qquad 0\le\log_Nr\le a,}
\]
with `r` tiny-supported. This range includes the limiting case `r=1`.

## 5. `4/7 < beta < 7/12`

The direct-FS branches separate. The bad prime set has three disjoint pieces
\[
T=[0,a],
\qquad M=[m_-,m_+],
\qquad U=[b,\beta],
\]
with
\[
a<m_-<m_+<b<\beta.
\]
Exact inequalities
\[
3m_->\beta,
\qquad 2b>\beta,
\qquad m_-+b>\beta
\]
force a finite four-shape list:

### T0 — pure ultra-smooth
Every prime divisor lies in `T`.

### U1 — one upper prime
\[
\boxed{u=pr,\qquad b\lesssim\log_Np\le\beta,\qquad r\le N^{a+o(1)},}
\]
with `r` tiny-supported.

### M1 — exactly one middle prime
\[
\boxed{u=pr,\qquad m_-\lesssim\log_Np\lesssim m_+,}
\]
where the residual is tiny-supported but has total exponent
\[
\boxed{m_-\lesssim\log_Nr\lesssim m_+.}
\]
In particular the residual contains at least two tiny primes. This is the subtle shape that is *not* “one prime times a short residual”.

### M2 — exactly two middle primes
\[
\boxed{u=p_1p_2r,\qquad p_1,p_2\in M,}
\]
with tiny-supported residual and
\[
\boxed{\log_N r\le 7\beta-4<a.}
\]

No third middle prime, second upper prime, or mixed upper+middle survivor is possible in the open range.

## 6. Internal arithmetic multiplicity crossings

For the pure tiny core, `k a >= beta` is necessary if it has `k` distinct prime factors. Two useful internal crossings are
\[
4a=\beta\iff\beta=\frac6{11},
\qquad
3a=\beta\iff\beta=\frac9{16}.
\]
Thus away from collars:

- `13/24<beta<6/11`: pure tiny core has at least 5 prime factors;
- `6/11<beta<9/16`: at least 4;
- `9/16<beta<7/12`: at least 3.

In the lower strip G386 gives the sharper counts:
- at least 7 for `10/19<beta<9/17`;
- at least 6 for `9/17<beta<15/28`.

## 7. Why this is now a whole-u theorem

Route158 assigns each squarefree fiber with at least one theorem-good prime divisor entirely to good tags using
\[
\lambda_p(u)=\frac{1_G(p)}{\Omega_G(u)}.
\]
For `u=pr`, the theorem-facing coefficient becomes
\[
\frac{\kappa(r)}{1+\Omega_G(r)},
\]
which is independent of outer `p`. Hence all hard tags of the same `u` receive selector weight zero; only fibers whose **every** prime lies in the bad set survive.

No `omega(u)` multiplicity loss occurs, and the number of dyadic prime cells is only logarithmic.

## 8. Evidence / promotion gate

- G382 frozen RESULT SHA-256:
  `30dc44218efb3b2df5ff92a95413e29fa446b4bb346ce0ed49b5f1960bb5cc48`.
- G390 blind selector duplicate frozen RESULT SHA-256:
  `794de64745e215526edaa710205bc7e697e3c847584895b3f23209c00fe8cd0b`.
- G391 end-to-end anatomy integration, durable-complete/read-only RESULT SHA-256:
  `1505718107ffec1f892083e77cf351671030358641ef56a48a46efa37b244cf2`.
- G397 independently reconstructed the high-beta finite anatomy and arithmetic crossings; durable-complete RESULT SHA-256:
  `c93c04b10257a84f978a608087772f6cb9d86300a4fcd29056296e59b6d414f3`.
  Its archive missed the final read-only/hash-sidecar metadata, so it is supporting structural evidence rather than the sole promotion basis.

## Scope guardrail

Route162 is a whole-`u` theorem only for the **primitive squarefree H5 root** and the stated tagged theorem union.

Squareparts are handled separately by Route160/161; one must use their `(beta,nu)`-dependent good sets rather than naively substitute `beta-2nu` into this list.

The listed survivor shapes are not themselves deleted. The current deepest analytic target is the no-good balanced tiny-prime core and the one-/two-survivor-prime variants.

Complete H5 and Goldbach remain OPEN.
