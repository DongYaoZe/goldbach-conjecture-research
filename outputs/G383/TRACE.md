# G383 TRACE — nonprimitive phase descent for the direct FS Lemma-2.4 component

Date: 2026-08-30
Durable child: `goldbach-g383-260830`
Logical session: `s_439103c3fd6c16a7a0397fde`

## Scope and isolation

- Read `tasks/G383.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read the current project interfaces actually needed for the task: Routes125, 139, 143, 146, 147, 148, 149.
- Read G377/G378/G379 **task packets only** to understand the adjacent audit boundaries; no sibling RESULT/TRACE was read.
- Independently read the cached primary Fouvry–Shparlinski 2011 PDF/text under `outputs/G362/sources/`; did not read G362 RESULT/TRACE.
- Primary printed pp.294–295 were rendered into a temporary child-owned directory and visually checked; the temporary images are removed before final scope validation.
- Fixed even target `N` remains pointwise throughout.
- No Lean/lake. No push.
- Deliberate project writes are only under `outputs/G383`.

Source hashes before drafting:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G383.md`: `7655d9d83a2573f32fa337b2c230924b4decc19acc19df29db4c2d702f05617c`
- Route125: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- Route139: `096eeb94449089adec2ffc89ea3d6bb668ac3173b875e4a4b8cfd05fef0d9284`
- Route143: `4732dd05fd1855bc1ede46a6a1ed5a10a8a992f1318a6e3b10fa56e6c453835b`
- Route146: `4eb7db6d5bc2797a7943b3e6583c537f444c19fe9b583ce12bc1b755c3242853`
- Route147: `d62f1d43f267a0e5cab57bff36bdde1e3d77f9af456ba6f9843f77aad9c1561a`
- Route148: `aaad378f5e1b371f351d1df3b755b787b0bf6ca004598b23a53302230f1cf2a9`
- Route149: `b7acd271b6076f422e8304df1d9859354a7512d3615458cb68c792407ce5ac5d`
- Fouvry–Shparlinski primary PDF: `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`
- extracted primary text: `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`

## 1. Task target reconstructed

Route148 has a hostile-certified primitive signed-residual component. Route149 proposes a stronger direct use of Fouvry–Shparlinski Lemma 2.4 at the primitive squarefree root

\[
Q=A=N^{1/2},\qquad PR=M=N^\beta,
\qquad P=N^\tau,
\qquad R=N^{\beta-\tau}.
\]

Using `Q` as base, write

\[
PR=Q^{1+h},\qquad P=Q^\sigma,
\qquad R=Q^{1+h-\sigma},
\]

so

\[
h=2\beta-1,\qquad \sigma=2\tau.
\]

The Route125 Poisson material frequency length and prefactor at this root are

\[
H\asymp \frac{AM}{N}=\frac{M}{Q}=Q^h,
\qquad
\frac{N}{AM}=H^{-1}.
\]

The first stated scope gap is that the phase numerator `Nj` need not be primitive modulo the physical modulus `q~Q`.

## 2. Exact phase descent

For fixed nonzero material frequency `j`, put

\[
d=(Nj,q),\qquad q=dq',\qquad Nj=dK'.
\]

Then automatically

\[
(K',q')=1.
\]

For `(x,q)=1`, the inverse modulo `q` reduces to the inverse modulo `q'`, and therefore

\[
 e_q(Nj\bar x_q)
 =e_{q'}(K'\bar x_{q'}).
\tag{2.1}
\]

For the prime-residual phase take `x=rp`.

The more general Route125/139 phase is

\[
 e_{a_0}\!\left((N/g)j\overline{huv^2}\right).
\]

After `u=rp`, the factors `h,v` and all other peeled-off factors are invertible modulo `q=a_0`; hence the phase gcd there is

\[
 d=((N/g)j,q).
\]

The exponent statement in G383 is restricted to the Route148/149 root `g=h=v=1`; this generalized formula is recorded only to make the gcd provenance explicit.

### Exact checker

A dependency-free finite checker verified (2.1) for 734,964 triples `(q,K,x)` with `q<160`, `K<220`, `(x,q)=1`.

## 3. Primary Lemma 2.4 audit

Primary paper:

E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Printed p.294, Lemma 2.3:

\[
\sum_{q\sim Q}J_K(q)
\ll (K^2Q+K^4)K^\varepsilon.
\tag{3.1}
\]

Printed pp.294–295 define

\[
\mathfrak S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})
\right|,
\]

with `(a,q)=1`, `1<=M_ell<=M`, and arbitrary complex inner coefficients `beta_m` controlled only by `||beta||_infty`.

Printed p.295, Lemma 2.4, under `L,M<=q`:

\[
\mathfrak S
\ll
\|\beta\|_\infty q^\varepsilon
\min\left\{
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}
\right\}.
\tag{3.2}
\]

This exact definition is especially important for descent: the absolute value occurs **inside the outer `ell` sum**. Hence restricting the outer `p` set by primality, smooth support, or `(p,d)=1` can be enlarged legally after bounded outer weights are removed. The signed residual `kappa(r)` remains in the arbitrary inner coefficient slot.

The source explicitly notes that the prime-modulus assumption in the antecedent references plays no role; composite moduli are permitted.

## 4. Re-derive the two Route149 modulus-average branches

Set outer length `L=P` and inner length `M=R`.

Using the third branch of (3.2), Hölder, and (3.1):

\[
\sum_{q\sim X}\mathfrak S_q
\ll N^{o(1)}
\left(
X^{5/4}P^{1/2}R^{3/4}
+XPR^{3/4}
\right).
\tag{4.1}
\]

Using the second branch instead:

\[
\sum_{q\sim X}\mathfrak S_q
\ll N^{o(1)}
\left(
X^{5/4}P^{3/4}R^{1/2}
+XP^{3/4}R
\right).
\tag{4.2}
\]

These are not imported from Route149; they were rederived directly from the primary source to make the descent dependence on `X` explicit.

## 5. Extra coprimality after descent

At the root the physical modulus `q` comes from the `mu(a)` variable, so it is squarefree on nonzero support. Therefore if `d|q` and `q=dq'`,

\[
(d,q')=1.
\]

The original reciprocal support `(rp,q)=1` becomes

\[
(rp,q')=1,
\qquad
(rp,d)=1.
\]

For fixed `d`:

- `1_{(r,d)=1}` is folded into the inner coefficient `beta_r`; its sup norm remains `N^{o(1)}` because `|kappa(r)|<=tau(r)`;
- the outer restriction `(p,d)=1` can be dropped when upper-bounding the primary `mathfrak S`, because `mathfrak S` is already a sum of absolute values over the outer variable;
- the q-/d-dependent coefficient is allowed because Lemma 2.4 is uniform over every coefficient sequence at the stated sup norm, and the modulus-average argument uses only that uniform bound.

Thus descent does not create a forbidden coefficient dependence.

## 6. Good descent: `P,R<=q'`

Let

\[
D_*\asymp \frac{Q}{\max(P,R)}.
\]

Fixed dyadic constants are irrelevant because all final cells are used with fixed positive exponent margin; if desired take `D_*=Q/(4max(P,R))` and put the constant-width transition into the bad branch.

For

\[
d\le D_*,
\]

we have

\[
P,R\le q'\asymp Q/d,
\]

so Lemma 2.4 is legal at descended modulus.

For each fixed `j,d`, the exact `q'` set is a subset of the full dyadic interval `q'~Q/d`, with primitive numerator `K'`. Enlarging to the full q' family is legal because the FS bound is a sum of nonnegative `mathfrak S` terms.

Putting `X=Q/d` in (4.1):

\[
B_A(Q/d)
=
 d^{-5/4}Q^{5/4}P^{1/2}R^{3/4}
+d^{-1}QPR^{3/4}.
\tag{6.1}
\]

Similarly from (4.2):

\[
B_B(Q/d)
=
 d^{-5/4}Q^{5/4}P^{3/4}R^{1/2}
+d^{-1}QP^{3/4}R.
\tag{6.2}
\]

Because `d=(Nj,q)`, every such d divides `Nj`. Uniformly for the material range `j<=H(log N)^C`, the divisor count is `N^{o(1)}`. In particular

\[
\sum_{d\mid Nj}d^{-5/4}=O(1),
\qquad
\sum_{d\mid Nj}d^{-1}\le \tau(Nj)=N^{o(1)}.
\]

Restoring the exact Poisson prefactor/frequency family gives

\[
\frac1H
\sum_{j\ll H(\log N)^C}
\sum_{d\mid Nj,d\le D_*}B_A(Q/d)
\ll N^{o(1)}B_A(Q),
\tag{6.3}
\]

and the same for `B_B`.

This is the main family-count result: the descent does **not** pay `D_*`, `H`, or any polynomial number of gcd families.

## 7. Bad descent: theorem length condition fails, but trivial counting suffices

Now take

\[
d>D_*.
\]

Do not apply Lemma 2.4. For fixed `j,d`, the number of possible physical moduli `q=dq'~Q` is

\[
O(Q/d+1).
\]

The absolute size of the prime-residual family is

\[
\sum_{p\sim P}(\log p)
\sum_{r\sim R}|\kappa(r)|
\ll PR N^{o(1)}=M N^{o(1)}.
\]

Therefore

\[
T_{\rm bad}
\ll
\frac{MN^{o(1)}}H
\sum_{j\ll H(\log N)^C}
\sum_{d\mid Nj,d>D_*}(Q/d+1).
\]

The reciprocal divisor tail obeys

\[
\sum_{d\mid Nj,d>D_*}\frac1d
\le \tau(Nj)/D_*
=N^{o(1)}D_*^{-1}.
\]

Hence

\[
T_{\rm bad}
\ll N^{o(1)}\left(QM/D_*+M\right)
\ll M\max(P,R)N^{o(1)}.
\tag{7.1}
\]

This absolute-value step is taken only after the bad gcd sector has been isolated exactly. No Cauchy-first or positive replacement is used in the theorem-facing good sector.

## 8. Exponent calculation

### Branch A

With `P=Q^sigma`, `R=Q^(1+h-sigma)`, the two terms in `B_A(Q)` have exponents

\[
2+(3h-\sigma)/4,
\qquad
2+(\sigma+3h-1)/4.
\]

Thus branch A saves exactly for

\[
3h<\sigma<1-3h.
\tag{8.1}
\]

### Branch B

The two terms in `B_B(Q)` have exponents

\[
2+(\sigma+2h-1)/4,
\qquad
2+(4h-\sigma)/4.
\]

Thus branch B saves exactly for

\[
4h<\sigma<1-2h.
\tag{8.2}
\]

### Bad descent

From (7.1), the Q-exponent is

\[
1+h+\max(\sigma,1+h-\sigma).
\]

It is `<2` exactly for

\[
2h<\sigma<1-h.
\tag{8.3}
\]

Both (8.1) and (8.2) are strict subsets of (8.3) for `h>0`. Therefore every cell on which either direct FS branch saves also has a power-saving bad-descent tail.

In N-exponents, use

\[
h=2\beta-1,
\qquad
\sigma=2\tau.
\]

The union becomes

\[
\tau\in(3\beta-3/2,2-3\beta)
\cup(4\beta-2,3/2-2\beta),
\qquad
1/2<\beta<7/12.
\]

The bad descent is

\[
T_{\rm bad}\ll
N^{\beta+\max(\tau,\beta-\tau)+o(1)},
\]

saving exactly when

\[
2\beta-1<\tau<1-\beta.
\]

The two direct-FS windows imply this automatically with fixed margin.

### Finite symbolic checker

The exact checker additionally verified:

- the branch exponent identities on a rational grid;
- both Route149 windows imply (8.3) throughout the tested rational grid;
- sample exact exponents at the BC/13/24 scales.

## 9. Fixed-N and nonreduced audit

The divisor d is

\[
d=(Nj,q),
\]

not merely `(j,q)`. The proof above only uses

\[
d\mid Nj
\]

and the fixed-N divisor bound. It never assumes `(N,q)=1`.

Therefore factors of d that come from the fixed target N are included in exactly the same good/bad split. No average over N is taken, and there is no multiplication by the number of possible target gcds: all such gcds are already divisors of the one fixed integer `Nj` and are summed with reciprocal `d` gain or handled by the large-d tail.

This certifies the nonprimitive/nonreduced **numerator descent for the exact root reciprocal component**. It does not certify unrelated nonreduced arithmetic anatomy elsewhere in the Route125 decomposition.

## 10. Scope guardrail

What G383 establishes:

- exact phase descent;
- legal primary FS application for all small/medium descent gcds;
- no polynomial d-family loss;
- direct power-saving deletion of the large-d theorem-invalid branch;
- no shrinkage of either direct Route149 exponent window.

What G383 does not establish:

- the remaining primitive Route149 weight/tensor/coefficient mapping blockers;
- the whole Route149 candidate component as a promoted theorem;
- squarepart/repeated-prime/u=1 anatomy;
- all-small factor-selector anatomy;
- a complete H5 strip or Goldbach.

So the correct reusable parent statement is:

> Once a Route149 root prime × signed-residual cell has been legally reduced to the FS Lemma-2.4 class, the condition `(Nj,q)=1` may be removed without changing its fixed-power exponent region.

## 11. Final shared-source stability

Immediately before freeze, the key shared inputs remained byte-identical to the hashes recorded above:

- Route125 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`;
- Route139 `096eeb94449089adec2ffc89ea3d6bb668ac3173b875e4a4b8cfd05fef0d9284`;
- Route148 `aaad378f5e1b371f351d1df3b755b787b0bf6ca004598b23a53302230f1cf2a9`;
- Route149 `b7acd271b6076f422e8304df1d9859354a7512d3615458cb68c792407ce5ac5d`.

No sibling RESULT/TRACE was read during the derivation.

## 12. Freeze record

`RESULT.md` was frozen read-only after full reread.

Authoritative SHA-256:

`bd1c2e30a440971ff12af193320bda47aa9499823d7c7c9b25178bc31ad4d6a5`

Goldbach remains OPEN.
