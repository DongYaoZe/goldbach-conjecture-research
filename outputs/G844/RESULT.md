# G844 RESULT — exact centered-Kloosterman transform and full-Fourier restoration barrier

## Status

**Classification:** `proved exact transform + proved structural no-go for direct positive Blomer–Pascadi attachment`.

G844 finds an exact complete-Kloosterman representation of the corrected G791 centered incidence. The algebraic transfer itself is successful and preserves every external physical sign until a norm is taken. However, the exact transfer exposes a full additive Fourier vector in each prime variable. The centered complete-Kloosterman matrix has no hidden operator-norm gain: after removal of the principal rank-one direction, all remaining singular values are exactly the modulus. Consequently, applying the current Blomer–Pascadi fixed-modulus bounds to short frequency blocks and then restoring the full Fourier vector positively loses a fixed power far larger than the theorem's local saving. The general unbalanced theorem loses more than `c^(5/12)` under such restoration; the Pólya–Vinogradov-style alternative loses at least `c^(1/4)`. A modulus-by-modulus application also destroys the surviving cross-modulus Möbius sign.

Thus G791's proposed endpoint is repaired as follows:

> A Kloosterman transfer exists exactly, but not as a bounded number of `P`-length Blomer–Pascadi forms. Current fixed-modulus BP estimates do not close the G791 collar after faithful full-Fourier restoration. The remaining live target is a genuinely cross-block and cross-modulus structured theorem, or an independent arithmetic compression theorem for the physical prime Fourier vectors before positivity.

**M2 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Controlling inputs and provenance

Frozen inputs used:

- `G789 RESULT` SHA-256
  `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`;
- `G791 RESULT` SHA-256
  `f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453`;
- `G795 RESULT` SHA-256
  `5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c`.

Primary source inspected directly:

Valentin Blomer and Alexandru Pascadi,
*Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, 27 July 2026.

Cached primary TeX:

`literature/blomer_pascadi_2607.24311/main.tex`

SHA-256:

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The arXiv record was rechecked on 1 September 2026 and still lists the same title, authors and initial date.

No theorem from this paper is used as a positive proof of the Goldbach estimate. Its exact statements are used to quantify a direct-attachment obstruction.

---

## 2. Exact centered incidence on a clean unit face

Let `d>=1`, let

`U_d=(Z/dZ)^*`,

and let `C` be a unit modulo `d`. For `x,y in U_d` define

`Delta_{d,C}(x,y)=1_{xy=C (mod d)}-1/phi(d)`.

For additive frequencies `a,b mod d`, write

`e_d(z)=exp(2 pi i z/d)`,

`c_d(a)=sum_{x in U_d} e_d(a x)`,

and

`S(a,b;d)=sum_{x in U_d} e_d(a x+b x^{-1})`.

Then the two-dimensional additive Fourier transform of the centered incidence is exactly

`sum_{x,y in U_d} Delta_{d,C}(x,y)e_d(a x+b y)`

`= S(a,Cb;d)-c_d(a)c_d(b)/phi(d)`.

Hence define the centered Kloosterman matrix

`K^o_{d,C}(a,b):=S(a,Cb;d)-c_d(a)c_d(b)/phi(d)`.

This identity is exact for every modulus, not only primes or squarefree moduli.

### Proof

In the incidence term `xy=C`, every unit `x` determines the unique unit

`y=C x^{-1}`.

Therefore

`sum_{xy=C} e_d(a x+b y)=sum_{x in U_d} e_d(a x+Cb x^{-1})=S(a,Cb;d)`.

The centered constant factor separates:

`phi(d)^(-1)(sum_x e_d(a x))(sum_y e_d(b y))`

`=c_d(a)c_d(b)/phi(d)`.

No positivity and no character norm has been used.

**Classification:** exact finite Fourier identity.

---

## 3. Exact bilinear reconstruction of the physical prime pair

Extend two coefficient vectors `u_x,v_y`, supported on units modulo `d`, by zero to all residue classes and define the full discrete Fourier transforms

`u_hat(a)=sum_x u_x e_d(-a x)`,

`v_hat(b)=sum_y v_y e_d(-b y)`.

Then Fourier inversion gives

`B_{d,C}(u,v)`

`:=sum_{x,y in U_d}u_x v_y Delta_{d,C}(x,y)`

`=d^(-2) sum_{a,b mod d} u_hat(a)v_hat(b)K^o_{d,C}(a,b)`.

Thus the desired Kloosterman transfer is real and exact. It does not require target averaging, replacing a prime by an integer, or discarding the centered term.

For the clean G791 state one has

`C=N * j^{-1} (mod d)`

on `(d,Nj)=1`. Since `S(a,Cb;d)=S(Cb,a;d)`, this is exactly the fixed-unit-multiple shape allowed by Blomer–Pascadi after swapping the two frequency variables.

The physical cross-conductor sign remains outside:

`mu(d)d^(-2) sum_{a,b}u_hat_d(a)v_hat_d(b)K^o_{d,C}(a,b)`.

So the algebra itself does **not** spend `mu(d)`.

**Classification:** exact sign-preserving reparameterization.

---

## 4. Statewise extension to the repaired G789 descendants

G789 writes an exact mask-aware descendant state as

`q=A t c v g w D`,

`j=Gamma ell`,

`Gamma=A v g`,

with true centered incidence

`D | N_A-vg ell p1 p2`

and exact coefficient

`mu(A)mu(t)mu(v)mu(w)/(tc s phi(v)phi(w))`

`* mu(D)(1_{D|N_A-vg ell p1p2}-1/phi(D))`.

After the active-subset decomposition `D=xy`, the surviving primitive collar is modulo the active factor `x`. On a legal unit face, fixing every state variable except `(p1,p2)` gives

`p1 p2 = C_x (mod x)`,

where

`C_x=N_A * (vg ell)^(-1) (mod x)`.

Therefore exactly the same formula applies with `d` replaced by `x` and `C` by `C_x`:

`K^o_{x,C_x}(a,b)=S(a,C_x b;x)-c_x(a)c_x(b)/phi(x)`.

All external factors

`mu(A),mu(t),mu(v),mu(w),mu(x),mu(y)`,

all Ramanujan-mask weights, and all inherited kappa/root-number/localizer signs remain outside the Fourier identity. They are not reused.

The obstruction below is therefore not caused by dropping G718/G789 masks. It already occurs on each correctly stripped unit state, including the clean top conductor slice.

**Classification:** exact descendant-compatible algebra; later positive restoration is the only destructive step.

---

## 5. The centered Kloosterman matrix has a flat nonzero singular spectrum

The most important exact structural fact in G844 is that centering deletes only one singular direction.

Index columns by `x in U_d` and rows by additive frequencies `a mod d`. Define

`F_{a,x}=e_d(a x)`,

`G_{b,x}=e_d(-b C x^{-1})`,

and let

`P_0=I-phi(d)^(-1) 1 1^*`

be orthogonal projection off the constant vector in `C^{phi(d)}`.

Then

`K^o_{d,C}=F P_0 G^*`.

Additive orthogonality gives

`F^*F=d I`,

`G^*G=d I`.

Hence `F/sqrt(d)` and `G/sqrt(d)` are isometries and

`K^o_{d,C}=d V P_0 W^*`.

Therefore the singular values are exactly

- `d`, with multiplicity `phi(d)-1`;
- `0`, for all remaining directions.

In particular

`||K^o_{d,C}||_op=d`.

Equivalently,

`K K^* K=d^2 K`

and

`||K||_F^2=d^2(phi(d)-1)`.

So removing the principal mode does not create any generic spectral gap on the centered subspace.

This is an exact statement, not a heuristic comparison with Weil's bound.

**Classification:** proved operator identity.

---

## 6. Why one-prime completion does not avoid the full Fourier vector

Starting from

`sum_x u_x v(C x^{-1})`,

Fourier inversion in only `v` gives

`d^(-1) sum_{b mod d} v_hat(b) sum_{x in U_d}u_x e_d(Cb x^{-1})`.

The inner object is an **incomplete reciprocal sum** with the physical prime coefficient `u_x`. It is not the Blomer–Pascadi complete Kloosterman sum.

To obtain `S(a,Cb;d)`, one must complete the `x` variable as well:

`sum_x u_x e_d(Cb x^{-1})`

`=d^(-1)sum_a u_hat(a)S(a,Cb;d)`.

Thus the complete-S route necessarily introduces the full additive Fourier vectors in both physical prime variables.

A semiprime-first transform does not help: grouping `z=p1p2` changes the problem to the additive Fourier transform of the semiprime convolution and produces an additive bilinear phase, not a complete two-argument Kloosterman sum. Transforming only the common frequency `j` similarly produces a reciprocal semiprime phase. Completing the remaining prime variables again returns to the full two-dimensional transform above.

**Classification:** exact transform dictionary / no direct one-prime BP interface.

---

## 7. Prime support does not imply short additive Fourier support

G791 warned that additive completion produces a full Fourier vector. G844 confirms that this warning is essential.

The physical vectors are prime-supported, for example

`u_x=b_{1,x}1_{x prime, x~P}`.

Even if `b_{1,x}` contains a smooth dyadic localizer, multiplication by the prime indicator destroys ordinary smooth Fourier decay. Support on a smooth interval of length `P` does **not** imply that `u_hat(a)` is concentrated on frequencies of length `d/P`.

The only unconditional identity available from support alone is Parseval:

`sum_{a mod d}|u_hat(a)|^2=d sum_x|u_x|^2`.

At the abstract tensor level a single supported prime already gives a Fourier vector of constant magnitude on every frequency. Hence no deterministic `d/P` truncation follows from interval support.

For the actual arithmetic prime vector, proving sufficiently strong short-frequency concentration would itself be a new prime exponential-sum theorem at modulus `d`, not a consequence of smooth localizers and not an input supplied by Blomer–Pascadi.

For comparison only: even the hypothetical length `d/P=d^(1-beta)` lies in

`d^[5/12,3/7]`

through M2, strictly below the BP stated balanced nontriviality threshold `d^(13/28)`.

**Classification:** exact support warning + theorem-range comparison.

---

## 8. Positive block restoration destroys the balanced BP gain

Suppose the full frequency range is partitioned into intervals of length

`L=d^lambda`.

There are

`R=d^(1-lambda)`

blocks per Fourier variable. The balanced Blomer–Pascadi theorem gives on one pair of blocks

`||alpha_I||||beta_J|| d^(1+o(1)) d^(-delta(lambda))`,

where

`delta(lambda)=min(`

`3/32-lambda/8,`

`3/16-5lambda/16,`

`7/18-2lambda/3)`.

Restoring all block pairs by positive Cauchy gives

`sum_I ||alpha_I|| <= R^(1/2)||alpha||`,

and similarly for `beta`, so the total restoration cost is `R`, not a bounded constant.

Relative to the exact global operator scale `d`, the theorem-plus-positive-restoration factor is

`d^(1-lambda-delta(lambda)+o(1))`.

Any genuinely BP-saving balanced block has `lambda<7/12`; using only the mandatory third term,

`1-lambda-delta(lambda)`

`>=1-lambda-(7/18-2lambda/3)`

`=11/18-lambda/3`

`>5/12`.

Thus **any positive restoration of a genuinely saving balanced BP block loses at least `d^(5/12-o(1))` relative to the exact full operator norm.**

For the specific G791 hoped-for choice `L=P=d^beta`, `4/7<=beta<=7/12`, the third term is the bottleneck and the exact restoration deficit is

`d^(11/18-beta/3)`,

which ranges from

`d^(53/126)`

at `beta=4/7` down to

`d^(5/12)`

at `beta=7/12`.

This is far larger than the local BP power saving.

**Classification:** proved exponent no-go for positive balanced block restoration.

---

## 9. The general unbalanced BP theorem does not evade the obstruction

Blomer–Pascadi also prove a general theorem for block lengths

`M=d^m`, `N=d^n`.

Its displayed function `H(M,N,d)` contains the mandatory term

`(M^(1/2)N^(1/6)+M^(1/6)N^(1/2))/d^(7/18)`.

Let

`lambda=max(m,n)`,

`nu=min(m,n)`.

This term has exponent

`lambda/2+nu/6-7/18`.

Positive restoration of all frequency rectangles costs

`d^(1-(m+n)/2)`.

Therefore, even using only this one mandatory term, the net exponent relative to the exact full operator scale is at least

`1-(lambda+nu)/2 + lambda/2+nu/6-7/18`

`=11/18-nu/3`.

If the theorem is genuinely power-saving on the block, every term of `H` must be power-small, so in particular

`lambda/2+nu/6<7/18`.

Since `lambda>=nu`, this forces

`2nu/3<7/18`,

hence

`nu<7/12`.

Consequently

`11/18-nu/3>5/12`.

Thus the general unbalanced theorem also cannot survive positive restoration of the full prime Fourier vectors: any block on which it gives a genuine power saving incurs a net loss **strictly larger than `d^(5/12)`** when all frequency rectangles are restored by the theorem alone.

**Classification:** proved theorem-ledger no-go.

---

## 10. The BP Pólya–Vinogradov alternative still loses `d^(1/4)`

The same primary paper gives the all-modulus bound

`||alpha||||beta|| d^(1+o(1))`

`* ((MN)^(1/2)/d^(3/4)+N^(1/2)/d^(1/2)+M^(1/2)/d^(1/4))`.

For `M=d^m`, `N=d^n`, positive restoration of the full frequency rectangles costs

`d^(1-(m+n)/2)`.

The first mandatory theorem term alone contributes

`d^((m+n)/2-3/4)`.

Their product is exactly

`d^(1/4)`.

Therefore this alternative also cannot improve the exact full centered-Kloosterman operator norm after positive full-vector restoration.

**Classification:** proved exponent no-go.

---

## 11. Why the surviving Möbius sign still matters

Before any positive estimate the transformed G791 family has the schematic exact form

`sum_{d~Q}^{sf} mu(d)W(d/Q)d^(-2)`

`* sum_{a,b mod d} U_d(a)V_d(b)K^o_{d,C_d}(a,b)`.

The cross-modulus `mu(d)` remains genuinely linear here.

But every Blomer–Pascadi theorem inspected is a **fixed-modulus absolute bound**. Applying it separately for each `d` and summing the resulting upper bounds replaces the physical `mu(d)` by `|mu(d)|` and loses precisely the cross-conductor coherence that G791 isolated.

The BP paper supplies no modulus-averaged estimate with a Möbius weight that could be applied before this loss.

Hence there are two independent obstructions to using BP directly:

1. **within one modulus:** the exact prime completion is a full Fourier vector, and positive short-block restoration overwhelms the local BP gain;
2. **across moduli:** modulus-by-modulus absolute values erase the surviving `mu(d)` sign.

These are structural interface failures, not a shortage of numerical exponent room inside the local BP theorem.

---

## 12. Reassessment of the G791 conditional target

G791 proposed the following conditional opportunity:

> transfer the hard collar into a bounded number of BP forms with modulus `d~Q` and two effective lengths `P=Q^beta`.

G844 repairs this statement.

### PASS

- the centered hard incidence has an exact complete-Kloosterman Fourier transform;
- the BP modulus and fixed-unit multiplier match exactly on every clean unit state;
- all physical signs and descendant masks can remain linear through this algebraic transform.

### FAIL for direct/current BP attachment

- the exact transform produces full `d`-frequency vectors, not a bounded number of `P`-frequency vectors;
- the centered Kloosterman matrix has exact operator norm `d` and a completely flat nonzero singular spectrum;
- positive blockwise restoration of the balanced/general BP theorem loses at least `d^(5/12-o(1))`;
- the Pólya–Vinogradov alternative loses at least `d^(1/4-o(1))`;
- applying any fixed-modulus bound separately loses the physical cross-`d` Möbius sign.

Therefore the phrase “BP has power room at prime length `P`” remains true only as a local exponent observation. It is **not** a source-legal transfer from G791.

---

## 13. Weakest live successor theorem after G844

The remaining route must avoid both positive block restoration and modulus-by-modulus positivity.

A sufficient new theorem would control, for the actual physical prime Fourier vectors,

`sum_{d~Q}^{sf} mu(d)W_d d^(-2)`

`* <U_d, K^o_{d,C_d} V_d>`

directly, with every G789 descendant and one-count selector retained, and save at least the missing logarithm (or any fixed power) before taking separate positive norms.

Equivalent possible new inputs include:

1. a **cross-modulus centered-Kloosterman covariance theorem** that sees `mu(d)` and the actual prime Fourier vectors simultaneously;
2. a **prime-Fourier compression theorem** strong enough to place the physical vectors into a bounded number of BP-admissible blocks, with proof of the compression before positivity;
3. a nonseparable transform coupling the `j`-frequency and the two prime Fourier variables so that the full block family is treated as one signed object rather than as `d/P` independent blocks.

What is no longer sufficient:

- another fixed-modulus BP exponent improvement of comparable size;
- a smooth-support argument claiming Fourier width `d/P` for prime-supported vectors;
- blockwise Cauchy followed by the current BP theorem;
- taking absolute values in `d` before using the physical Möbius sign.

---

## 14. Diagnostic checker

`outputs/G844/CHECKER.py` verifies on many finite composite and prime moduli:

- the exact centered 2D Fourier identity;
- the polynomial spectral certificate `K K^* K=d^2K`;
- Frobenius multiplicity `d^2(phi(d)-1)`;
- exact bilinear reconstruction from full DFT vectors;
- balanced M2 restoration deficit `11/18-beta/3>=5/12`;
- general unbalanced positive-restoration lower bound `>5/12`;
- the BP Pólya–Vinogradov restoration loss `1/4`;
- the comparison that hypothetical `d/P` lies below the BP balanced nontriviality threshold.

Finite checks are diagnostic only. The proofs above are exact algebra/exponent arguments.

---

## Final verdict

`G844` does **not** close M2. It converts the G791 conditional Kloosterman idea into a precise theorem-facing obstruction.

The good news is that the algebraic interface is now exact:

`centered multiplicative incidence <-> centered complete-Kloosterman matrix`.

The bad news is equally exact:

`centering removes one rank-one mode but leaves operator norm d on phi(d)-1 directions`,

and the physical prime coefficients occupy a full Fourier vector unless a new arithmetic theorem says otherwise. Current Blomer–Pascadi bounds are powerful on short frequency rectangles but cannot be assembled positively into the full G791 vector: the restoration loss is a fixed power (`>=d^(5/12)` for the general BP theorem, `>=d^(1/4)` for its Pólya–Vinogradov alternative), while modulus-by-modulus application also erases `mu(d)`.

So the live frontier is no longer “find a Kloosterman theorem.” It is:

> **prove structured cross-block/cross-modulus cancellation for the exact centered Kloosterman transform before positivity.**

**M2 remains OPEN. Binary Goldbach remains OPEN.**
