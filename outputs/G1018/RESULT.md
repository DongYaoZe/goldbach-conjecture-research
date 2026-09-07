# G1018 RESULT — restore non-favorable M1 circle sectors

Date: 2026-09-01
Durable logical session: `s_814913c4ae14150d74e8f29d`
Durable child: `goldbach-g1018-260901`

## Verdict

**EXACT ALL-SECTOR RAMANUJAN RELATIVE TRACE + FIXED-POWER DELETION OF EVERY NON-IDENTITY CIRCLE DESCENDANT.**

**THE NON-FAVORABLE SECTORS THEMSELVES CANNOT BE DELETED WHOLESALE:** every sector has the same physical identity mechanism, with exact coefficient `phi(c1) phi(c2)`, and circle-overlap sectors are not gcd-sparse at fixed-power strength.

The favorable-coprime restriction in G842/G956 can nevertheless be removed from the maintained M1 frontier.  The correct extension is not another one-variable primitive trace.  For arbitrary circle moduli `c1,c2` and arbitrary physical squarefree `q1,q2`, the complete two-circle/common-quotient packet has the exact transform

\[
\boxed{
\mathcal T_{c_1,c_2}(X_1,X_2)
 =\sum_{x\in\mathbf Z}W(x/R)
 c_{c_1}(X_1-q_1x)\,c_{c_2}(X_2-q_2x),
}
\tag{0.1}
\]

where `c_m(n)` is the Ramanujan sum.  No favorable coprimality is assumed.

On exact physical support `X_i=q_i r_0`, this becomes

\[
\boxed{
\mathcal T^{\rm phys}_{c_1,c_2}(r_0)
 =\sum_x W(x/R)
 c_{c_1}(q_1(r_0-x))c_{c_2}(q_2(r_0-x)).
}
\tag{0.2}
\]

The physical identity `x=r_0` is

\[
\boxed{
W(r_0/R)\phi(c_1)\phi(c_2)
=CW(r_0/R)
\frac{\phi(c_1)}{c_1}\frac{\phi(c_2)}{c_2},
\qquad C=c_1c_2.
}
\tag{0.3}
\]

Thus the all-sector main coefficient is a positive product of the two primitive-circle local densities.  On the favorable sector `(c1,c2)=1`, (0.3) reduces exactly to G956's `C phi(C)/C` local-density main.

Every `x != r_0` descendant is collectively negligible after the inherited circle-modulus summation.  The elementary bounds

\[
|c_c(M)|\le (c,M),
\qquad
\sum_{c\asymp Q}(c,M)\ll Q\tau(|M|)
\tag{0.4}
\]

for nonzero `M` imply, uniformly for fixed physical `q_i,r_0` and any nonzero `t=r_0-x`,

\[
\sum_{c_1,c_2\asymp Q}
|c_{c_1}(q_1t)c_{c_2}(q_2t)|
\ll Q^2N^{o(1)}.
\tag{0.5}
\]

There are only `O(R)` material nonzero `t` on a compact common-quotient cell, so the whole non-identity all-sector circle packet is

\[
\ll RQ^2N^{o(1)}.
\tag{0.6}
\]

The inherited absolute identity-shell circle scale is `Q^4 N^{o(1)}` on `c_1,c_2\asymp Q`; hence (0.6) carries the relative gain

\[
\boxed{R/Q^2=Q^{-1}K^{o(1)}.}
\tag{0.7}
\]

Since strict M1 has `R=QK^{-o(1)}`, `Q=N^{1/2+o(1)}`, and `K=N^{\kappa+o(1)}` with `\kappa<1/12`, this is far more than the fixed `K` power needed by the M1 bookkeeping (`Q^{-1}=K^{-1/(2\kappa)+o(1)}`, at worst `K^{-6+o(1)}` as `\kappa\uparrow1/12`).  The gain is extracted while both physical Möbius signs, both centered-semiprime coefficients, the exact one-count, and every still-live kappa/root-number sign remain linear and unspent.

Therefore **the separate “restore non-favorable circle sectors” gate is closed at the transform level**.  The remaining all-sector M1 obstruction is the identity/local-density four-structure covariance, now with coefficient

\[
\frac{\phi(c_1)}{c_1}\frac{\phi(c_2)}{c_2}
\]

rather than the favorable-only `phi(c1 c2)/(c1 c2)`.  No fixed-power estimate for that physical covariance is proved here.

**M1 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Scope, fixed target, and dependency gate

Throughout, `N` is one fixed sufficiently large adversarial even target.  There is no average over `N`.

The positive project input is the frozen G736 two-delta/common-quotient packet.  Before either physical equation is analytically collapsed it retains

\[
E_i=a_0b_i-q_ir_0-N_0,
\qquad i=1,2,
\tag{1.1}
\]

with one common physical quotient `r_0`, and the four live arithmetic structures

\[
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}.
\tag{1.2}
\]

After the two circle expansions and common-`r_0` Poisson, G736 gives the exact dual integer

\[
\nu=h_1q_1c_2-h_2q_2c_1+m c_1c_2,
\tag{1.3}
\]

where `h_i` runs over primitive residues modulo `c_i`.  Put

\[
C=c_1c_2,
\qquad X_i=a_0b_i-N_0.
\tag{1.4}
\]

For one fixed normalized compact common-quotient weight `W`, the unreduced two-circle trace is

\[
\boxed{
\begin{aligned}
\mathcal T_{c_1,c_2}(X_1,X_2)
={}&R
\sum_{h_1\bmod c_1}^{*}
\sum_{h_2\bmod c_2}^{*}
\sum_{m\in\mathbf Z}
\widehat W\!\left(\frac{R\nu}{C}\right)\\
&\times e_{c_1}(h_1X_1)e_{c_2}(-h_2X_2).
\end{aligned}}
\tag{1.5}
\]

G842 specializes (1.5) to a favorable sector and then obtains one primitive relative frequency.  G1018 returns to (1.5), before that specialization.

Frozen project dependencies used positively or for maintained-frontier comparison were read directly.  Current SHA-256 values at the G1018 dependency gate were:

```text
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  outputs/G736/RESULT.md   [read-only]
549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8  outputs/G842/RESULT.md   [read-only]
7aa3d0de659809fb68bfa866ea9ca15220f625d58966542ae98cc8a831ad87f6  outputs/G891/RESULT.md   [read-only]
6357629e4b98a917a4347f5a6a2c8042f08e64e23b5b107e5f199cc6c9b7d3af  outputs/G892/RESULT.md   [read-only]
bce5882c0baeb32a4ed3afd880d70efa52006bcf544c1e9bd48aad5fb0a32edd  outputs/G955/RESULT.md   [read-only]
278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e  outputs/G956/RESULT.md   [read-only]
```
  No unfinished current-wave sibling result is used positively.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:
`cc0ca4da212f54cd9364893247fbcd8353dfc070114320c7920c6b0a5b76a909`.

---

## 2. Exact classification of the excluded circle sectors

G842's favorable condition is

\[
(q_1c_2,c_1)=(q_2c_1,c_2)=1.
\tag{2.1}
\]

This is equivalent to the simultaneous three conditions

\[
\boxed{
(q_1,c_1)=1,
\qquad(q_2,c_2)=1,
\qquad(c_1,c_2)=1.
}
\tag{2.2}
\]

Indeed the first gcd in (2.1) is one exactly when both `(q1,c1)` and `(c2,c1)` are one; the second is analogous.

Define three collision flags

\[
A:=1_{(q_1,c_1)>1},
\qquad
B:=1_{(q_2,c_2)>1},
\qquad
S:=1_{(c_1,c_2)>1}.
\tag{2.3}
\]

The favorable sector is `(A,B,S)=(0,0,0)`.  The excluded set is exactly the seven nonzero Boolean sectors:

| sector | exact failure |
|---|---|
| `A` | `(q1,c1)>1`, other two gcds one |
| `B` | `(q2,c2)>1`, other two gcds one |
| `S` | `(c1,c2)>1`, own `q_i` gcds one |
| `AB` | both own collisions, no circle overlap |
| `AS` | first own collision plus circle overlap |
| `BS` | second own collision plus circle overlap |
| `ABS` | all three collisions |

This classification is exact; there are no further non-favorable cases hidden by (2.1).

The three defects have different geometric meanings.  An `A` or `B` collision shortens the congruence period created by the corresponding circle.  An `S` collision changes the product period into an lcm period.  Their combinations do both.  Section 5 gives the exact descendant period simultaneously for all seven cases.

**Classification:** `proved_lemma / elementary gcd equivalence`.

---

## 3. All-sector periodic frequency packet

No inverse modulo `q_ic_j` is introduced in this section.

For `n mod C`, define the periodic coefficient

\[
\boxed{
F(n):=
\sum_{\substack{h_1(c_1)^*,\ h_2(c_2)^*\\
h_1q_1c_2-h_2q_2c_1\equiv n\;(C)}}
 e_{c_1}(h_1X_1)e_{c_2}(-h_2X_2).
}
\tag{3.1}
\]

As `m` varies in (1.3), each pair `(h1,h2)` contributes to the complete arithmetic progression with that residue.  Hence (1.5) is exactly

\[
\mathcal T_{c_1,c_2}
=R\sum_{\nu\in\mathbf Z}
\widehat W(R\nu/C)F(\nu\bmod C).
\tag{3.2}
\]

This remains true whether or not `nu` is primitive, whether or not `c1,c2` are coprime, and whether or not `q_i` are units in their own circle moduli.

Take the finite Fourier transform of `F`.  For `a mod C`,

\[
\begin{aligned}
\frac1C\sum_{n(C)}F(n)e_C(an)
={}&\frac1C
\sum_{h_1(c_1)^*}\sum_{h_2(c_2)^*}
 e_{c_1}(h_1X_1)e_{c_2}(-h_2X_2)\\
&\times e_{c_1}(a h_1q_1)e_{c_2}(-a h_2q_2).
\end{aligned}
\tag{3.3}
\]

The two primitive numerator sums separate **at this exact Fourier step**, giving

\[
\boxed{
\frac1C\sum_{n(C)}F(n)e_C(an)
=
\frac1C
c_{c_1}(X_1+a q_1)c_{c_2}(X_2+a q_2).
}
\tag{3.4}
\]

No positive norm and no physical absolute value has occurred.  This is the correct replacement for G842's primitive-frequency bijection on bad sectors.

**Classification:** `proved_lemma / exact finite Fourier identity`.

---

## 4. Exact all-sector Ramanujan relative trace

Use Fourier inversion in (3.2), then ordinary one-dimensional Poisson with the convention

\[
\widehat W(y)=\int_{\mathbf R}W(u)e(-uy)\,du.
\tag{4.1}
\]

The inner frequency sum is

\[
R\sum_{\nu\in\mathbf Z}
\widehat W(R\nu/C)e_C(-a\nu)
=C\sum_{k\in\mathbf Z}W((-a-kC)/R).
\tag{4.2}
\]

Substituting (3.4), the factors `C` cancel and the change of variable `x=-a-kC` gives

\[
\boxed{
\mathcal T_{c_1,c_2}(X_1,X_2)
=\sum_{x\in\mathbf Z}W(x/R)
 c_{c_1}(X_1-q_1x)c_{c_2}(X_2-q_2x).
}
\tag{4.3}
\]

This proves (0.1).

### Favorable specialization

If `(q1,c1)=(q2,c2)=(c1,c2)=1`, then multiplication by `q_i` is a unit change in the Ramanujan sums and CRT merges the two circle factors.  Formula (4.3) is therefore equivalent to the G842 single primitive relative trace.  G1018 is an extension, not a competing normalization.

Outside the favorable sector, the one-dimensional primitive support `(nu,C)=1` is generally false and should not be forced.  Formula (4.3) remains exact without it.

**Classification:** `proved_lemma / exact all-sector transform`.

---

## 5. Physical descendant transform: exact double divisor/lcm shells

On exact physical support (1.1),

\[
X_i=q_ir_0.
\tag{5.1}
\]

Thus (4.3) becomes (0.2).

Use the exact Ramanujan identity

\[
c_c(n)
=c\sum_{\substack{d\mid c\\c/d\mid n}}\frac{\mu(d)}d.
\tag{5.2}
\]

For `d_i|c_i`, put

\[
n_i:=c_i/d_i,
\qquad
M_i(d_i):=\frac{n_i}{(n_i,q_i)}.
\tag{5.3}
\]

Then

\[
n_i\mid q_i(r_0-x)
\quad\Longleftrightarrow\quad
M_i(d_i)\mid r_0-x.
\tag{5.4}
\]

Therefore the exact all-sector physical descendant is

\[
\boxed{
\begin{aligned}
\mathcal T^{\rm phys}_{c_1,c_2}(r_0)
={}&C
\sum_{d_1\mid c_1}\sum_{d_2\mid c_2}
\frac{\mu(d_1)\mu(d_2)}{d_1d_2}\\
&\times
\sum_{\substack{x\in\mathbf Z\\
x\equiv r_0\;({\rm mod}\;L(d_1,d_2))}}
W(x/R),
\end{aligned}}
\tag{5.5}
\]

where

\[
\boxed{
L(d_1,d_2)
:=\operatorname{lcm}\!\left(
\frac{c_1/d_1}{(c_1/d_1,q_1)},
\frac{c_2/d_2}{(c_2/d_2,q_2)}
\right).
}
\tag{5.6}
\]

Equation (5.5) is the requested exact descendant transform for all seven excluded sectors.

For the base pair `d1=d2=1`, if

\[
g_i=(c_i,q_i),
\qquad
s=\left(c_1/g_1,c_2/g_2\right),
\tag{5.7}
\]

then

\[
\boxed{
L(1,1)=\frac{C}{g_1g_2s}.
}
\tag{5.8}
\]

Thus:

- `A` shortens the first period through `g1>1`;
- `B` shortens the second through `g2>1`;
- `S` shortens the combined period through `s>1`;
- the mixed sectors multiply these degeneracies exactly as in (5.8), with (5.6) giving the complete divisor-shell refinement.

On the favorable sector `g1=g2=s=1`.  Then `(c1,c2)=1`, so

\[
L(d_1,d_2)=\frac{C}{d_1d_2}.
\]

The pair `(d1,d2)` merges bijectively into `d=d1d2|C`, and (5.5) reduces exactly to G842's signed primitive divisor-shell formula.

**Classification:** `proved_lemma / exact all-sector descendant transform`.

---

## 6. The identity orbit survives every sector

Set `x=r_0` in (0.2).  Then both Ramanujan arguments vanish, so

\[
c_{c_i}(0)=\phi(c_i).
\tag{6.1}
\]

Hence the identity contribution is exactly (0.3).

There are two important consequences.

### 6.1 Bad sectors cannot be discarded as a class

The identity coefficient is positive and has natural `C` scale on every fixed-power dyadic circle cell.  In particular, circle overlap `S` is not a sparse event: for example, the dyadic subfamily where both circle moduli are divisible by a fixed prime has positive counting density.  Likewise, an own collision `(q_i,c_i)>1` is not uniformly fixed-power sparse unless one has an additional lower bound on the prime factors of the physical `q_i`; no such hypothesis is part of the maintained G736/G842 M1 packet.

Therefore a proof that simply declares all non-favorable circle pairs negligible by gcd counting is false at the required uniform fixed-power level.

### 6.2 Exact extension of the G956 local density

On the favorable sector `(c1,c2)=1`,

\[
\frac{\phi(c_1)}{c_1}\frac{\phi(c_2)}{c_2}
=\frac{\phi(C)}C,
\tag{6.2}
\]

which is exactly G956's positive Euler-density main.

When `c1,c2` share primes, the correct density is instead the product in (0.3); a common circle prime is counted independently in the two primitive numerator conditions.  Replacing it by `phi(c1c2)/(c1c2)` would lose one local factor and is algebraically wrong.

Thus the bad sectors change the local density but do not create a new sign.

**Classification:** `proved exact obstruction + exact local-density extension`.

---

## 7. Gcd sparsity deletes every non-identity descendant after circle summation

The key point is that the same defects which destroy primitive `nu` support create no large aggregate off the physical identity once the actual circle variables are summed.

### Lemma 7.1 — Ramanujan gcd bound

For every positive `c` and integer `M`,

\[
\boxed{|c_c(M)|\le(c,M).}
\tag{7.1}
\]

This follows directly from the standard divisor formula for `c_c(M)` (or its equivalent `mu(c/(c,M))phi(c)/phi(c/(c,M))` form).

### Lemma 7.2 — dyadic gcd average

For fixed nonzero `M` and `Q>=2`,

\[
\boxed{
\sum_{Q\le c<2Q}(c,M)
\ll Q\tau(|M|).
}
\tag{7.2}
\]

Proof: use

\[
(c,M)=\sum_{d\mid(c,M)}\phi(d).
\tag{7.3}
\]

Then

\[
\sum_{c\asymp Q}(c,M)
=\sum_{d\mid M}\phi(d)\#\{c\asymp Q:d\mid c\}.
\tag{7.4}
\]

Only `d<=2Q` can occur, and for such `d`

\[
\#\{c\asymp Q:d\mid c\}\le Q/d+1\le3Q/d.
\tag{7.5}
\]

Since `phi(d)/d<=1`, (7.2) follows.

### Apply to the physical trace

For `x!=r_0`, put

\[
t=r_0-x\ne0.
\tag{7.6}
\]

The strict M1 physical scales have `q_i\asymp Q`, `|t|\ll R`, with `Q,R=N^{1/2+o(1)}`.  Hence `|q_it|<=N^{1+o(1)}` and uniformly

\[
\tau(|q_it|)=N^{o(1)}.
\tag{7.7}
\]

From (7.1)--(7.2), for each side

\[
\sum_{c_i\asymp Q}|c_{c_i}(q_it)|
\ll QN^{o(1)}.
\tag{7.8}
\]

Therefore, even after restricting to any one of the seven bad-sector subsets,

\[
\sum_{c_1,c_2\asymp Q}
|c_{c_1}(q_1t)c_{c_2}(q_2t)|
\ll Q^2N^{o(1)}.
\tag{7.9}
\]

A compact `R`-scale weight permits `O(R)` values of `x`, so summing every nonzero `t` gives

\[
\boxed{
\mathcal T_{\rm off-id}^{\rm all\ sectors}
\ll RQ^2N^{o(1)}
}
\tag{7.10}
\]

at the raw two-circle level for one fixed physical outer state.  The same bound holds with the inherited fixed-complexity smooth delta weights because they are bounded uniformly on a dyadic circle cell; restricting to gcd sectors only decreases the absolute sum.

The inherited absolute identity-shell normalization is `Q^4N^{o(1)}`: there are `Q^2` circle pairs and each identity coefficient has `C\asymp Q^2` scale.  Thus (7.10) is smaller by

\[
\frac{RQ^2}{Q^4}
=\frac{R}{Q^2}
=Q^{-1}K^{o(1)}.
\tag{7.11}
\]

This gain is obtained **before** any positive norm or absolute envelope is applied to (1.2).  Only afterward may the inherited G736/G842 physical envelope be restored.  Consequently the complete off-identity all-sector component inherits a fixed `K` power over the maintained `ARK^2N^{o(1)}` M1 scale.

G1018 deliberately states the robust relative factor `Q^{-1+o(1)}` rather than manufacturing a larger numerical `K` exponent from endpoint conversion.  Any fixed positive `K` power is enough for M1, and `Q^{-1}` is much stronger on every compact strict-M1 cell.

**Classification:** `proved fixed-power component deletion`, relative to frozen G736's circle normalization and positive outer envelope.

---

## 8. Sign and one-count chronology

The legal order of operations is:

1. fix one complete physical outer state, retaining `mu(q1)mu(q2) beta_K^circ(b1) conjugate(beta_K^circ(b2))`, the common one-count, and all still-live kappa/root-number signs linearly;
2. use only the two primitive circle numerator sums and common-quotient Poisson already present in frozen G736;
3. take the finite Fourier transform (3.4) in the **circle dual residue**, creating Ramanujan sums but no physical norm;
4. apply one-dimensional Poisson to obtain the exact all-sector physical trace (4.3);
5. split the exact physical identity `x=r0` from `x!=r0`;
6. on `x!=r0`, sum the actual circle moduli and obtain the gcd factor `Q^{-1+o(1)}` from (7.2)--(7.11);
7. only after step 6 may the inherited positive physical envelope spend the outer arithmetic signs.

The identity part is never put in a positive envelope and then reused for signed cancellation.  It remains as the explicit four-structure successor theorem in Section 9.

No physical Möbius sign is confused with the Möbius coefficients in the Ramanujan divisor identity.  No kappa/root-number sign is reused after positivity.  The common physical one-count is carried by the same `W(x/R)` line through the transform.

**Classification:** chronology audit PASS.

---

## 9. The new maintained all-sector M1 core

After Section 7 removes every non-identity circle descendant, the only circle-sector survivor is the identity/local-density packet.

At fixed physical row `(a,r)` the frozen G892/G956 affine identities remain

\[
q_2=q_1+a\Delta,
\qquad
b_2=b_1+r\Delta,
\qquad
ab_1-q_1r=N_0.
\tag{9.1}
\]

The all-sector replacement for G956's favorable local-density core is therefore schematically

\[
\boxed{
\begin{aligned}
\mathcal S_{\rm all,loc}
=\sum_X
&\frac{\phi(c_{1,X})}{c_{1,X}}
 \frac{\phi(c_{2,X})}{c_{2,X}}
 \Omega_X\\
&\times\mu(q_X)\mu(q_X+a_X\Delta_X)\\
&\times\beta_K^\circ(b_X)
\overline{\beta_K^\circ(b_X+r_X\Delta_X)}.
\end{aligned}}
\tag{9.2}
\]

Here `Omega_X` retains the exact normalized circle/delta amplitudes (including the `C W(r/R)` scale before normalization), common one-count, all smooth/gcd/separation masks, and every still-live kappa/root-number sign.  No target average is hidden in `X`.

A sufficient successor theorem is:

> **All-sector M1 positive-local-density four-structure covariance theorem.**  For some fixed `delta>0`, uniformly for one fixed adversarial sufficiently large even `N` and every compact strict-M1 cell,
> \[
> |\mathcal S_{\rm all,loc}|
> \ll ARK^{2-\delta+o(1)},
> \tag{9.3}
> \]
> with the gain extracted before a positive norm separates either Möbius pair or centered-semiprime pair.

On the favorable sector, (9.2) is exactly G956's core because (6.2) holds.  Thus G1018 does not introduce a second unrelated theorem gate; it enlarges the maintained G956 theorem to all circle sectors.

G1018 does **not** prove (9.3).  In particular the positive local density in (9.2) supplies no new sign, so the same G841/G956 warning against scalarizing to a generic Möbius/Mertens theorem still applies.

**Status:** exact core reduction + open successor theorem.

---

## 10. Why the favorable restriction is now unnecessary, but M1 is still open

The prior favorable restriction served two purposes:

1. it made `nu` primitive modulo `C`;
2. it made the two reciprocal phases one CRT additive character.

G1018 shows that neither property is needed for the full circle packet.  Primitive circle numerators can instead be Fourier-summed directly, yielding Ramanujan sums.  The cost is that the geometric descendants are double divisor/lcm shells rather than one divisor family.  Gcd averaging over the actual circle moduli then deletes all non-identity descendants with a fixed power.

What survives is not a new bad-sector resonance.  It is the same physical identity mechanism already exposed by G892/G956, with the local density corrected from `phi(C)/C` to the two-circle product density when the circles overlap.

Therefore the M1 frontier should no longer list “non-favorable circle sectors” as an independent analytic obstruction.  It should list only the **all-sector positive-local-density two-Möbius/two-centered-semiprime affine covariance** (9.3).

This is a meaningful closure of the G1018 restoration gate, not a proof of M1 or Goldbach.

---

## 11. External-source audit

G1018 uses **no new external theorem positively**.

The only non-elementary starting object is frozen project input G736's already-audited two-delta/common-quotient trace.  G1018 does not re-import Heath-Brown's delta method from the literature; it starts from G736's exact project theorem.

All new positive G1018 claims are derived from:

- finite Fourier inversion on `Z/CZ`;
- the definition and elementary divisor formula for Ramanujan sums;
- one-dimensional Poisson summation with normalization written explicitly;
- elementary gcd identities;
- the standard divisor bound `tau(n)=n^{o(1)}` for `n<=N^{O(1)}`.

No current/corrected/withdrawn literature theorem is being promoted.  Hence the task's primary-source correction audit is vacuous for the new G1018 theorem.

---

## 12. Finite diagnostics

`outputs/G1018/CHECKER.py` is stdlib-only.  It verifies finite instances of:

1. the exact eight-sector classification (one favorable plus all seven bad Boolean sectors);
2. the periodic-frequency DFT identity (3.4);
3. the physical double-divisor/lcm descendant identity (5.5);
4. the identity coefficient `phi(c1)phi(c2)`;
5. sample Ramanujan/gcd average sizes.

Recorded output:

```text
PASS sector classification 8 [(False, False, False), (False, False, True), (False, True, False), (False, True, True), (True, False, False), (True, False, True), (True, True, False), (True, True, True)]
```


```text
PASS general periodic-DFT/Ramanujan transform 188
PASS physical double-divisor descendant transform 188
PASS identity coefficient phi(c1)phi(c2) 188
Ramanujan gcd-average diagnostics [(6, 5, 158, 360, 8), (35, 12, 362, 878, 24), (77, 9, 316, 568, 12), (30, 7, 314, 654, 16)]
G1018 DIAGNOSTIC PASS
```

Finite computation is diagnostic only.  Sections 2--8 provide the exact/algebraic proofs.

---

## 13. Claim ledger

| Claim | G1018 status |
|---|---|
| fixed adversarial target `N` | **preserved** |
| favorable iff `(q1,c1)=(q2,c2)=(c1,c2)=1` | **PROVED** |
| exactly seven non-favorable Boolean sectors | **PROVED** |
| favorable primitive relative trace G842 | **frozen input / recovered as specialization** |
| all-sector periodic frequency packet `F(n)` | **PROVED exact** |
| finite Fourier transform is product of two Ramanujan sums | **PROVED exact** |
| all-sector Ramanujan trace (4.3) | **PROVED exact** |
| all-sector double-divisor/lcm descendant transform (5.5) | **PROVED exact** |
| physical identity coefficient is `phi(c1)phi(c2)` | **PROVED exact** |
| bad sectors can all be deleted wholesale by gcd sparsity | **NO / REFUTED as uniform fixed-power strategy** |
| off-identity descendants after circle summation | **PROVED fixed-power deletable (`Q^{-1+o(1)}` relative gain)** |
| shared-circle density equals `phi(c1c2)/(c1c2)` | **NO in general; corrected to product density** |
| favorable density recovered when `(c1,c2)=1` | **PROVED exact** |
| physical Möbius/semiprime signs spent before new gain | **NO** |
| target averaging used | **NO** |
| independent non-favorable-sector gate remains | **NO at transform level; restored by G1018** |
| all-sector four-structure local-density covariance fixed power | **OPEN** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing bottom line

The favorable G842 primitive trace is not the maximal exact circle transform.  Before imposing favorable coprimality, the primitive numerator pair has an exact finite Fourier transform whose coefficients are two Ramanujan sums.  This gives a single all-sector formula (4.3) and an exact double-divisor/lcm descendant formula (5.5) covering all seven excluded gcd sectors.

The bad sectors contain a genuine full-scale physical identity orbit, so deleting them wholesale is the wrong goal.  But every non-identity descendant is killed collectively by elementary gcd sparsity in the actual circle-modulus sums, with relative factor `Q^{-1+o(1)}` and without spending any of the four physical arithmetic structures.

The surviving bad-sector contribution is therefore not a new analytic species.  It is the same fixed-target two-Möbius/two-centered-semiprime affine covariance already isolated by G956, with the universal two-circle positive local density

\[
\frac{\phi(c_1)}{c_1}\frac{\phi(c_2)}{c_2}.
\]

Accordingly the maintained M1 frontier can be widened from the favorable sector to **all circle sectors**.  The remaining theorem is the all-sector four-structure covariance (9.3).

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

