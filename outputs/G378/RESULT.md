# G378 RESULT — hostile proof-stage audit of G366 FS/Vaughan signed-residual component

Date: 2026-08-30  
Durable child: `goldbach-g378-260830`  
Logical session: `s_beb2d94a8c77cd4318b28ab7`

## Verdict

**HOSTILE CERTIFICATION OF THE INTENDED PRIMITIVE SMOOTH COMPONENT, WITH ONE STATEMENT-LEVEL WEIGHT-CLASS REPAIR. Goldbach remains OPEN.**

I tried to falsify G366's reopened Fouvry--Shparlinski/Vaughan argument at every theorem-facing stage. The claimed joint lower-prime component survives the audit.

The central point is real: Fouvry--Shparlinski's 2011 proof contains, before the final prime maximum has destroyed the residual sign, a double reciprocal-sum estimate with an **arbitrary bounded coefficient sequence in one variable**. In the direct Vaughan pieces, the Route139 residual coefficient `kappa(r)` legally occupies that slot. In the bilinear Vaughan piece, after an explicit smooth/Mellin separation one may group

\[
t=rm,
\qquad
\gamma_t=\sum_{rm=t}\kappa(r)\beta_m,
\]

without making `gamma_t` depend on the outer Vaughan variable, and

\[
|\gamma_t|\le (\tau*\tau)(t)=d_4(t)\ll_\varepsilon t^\varepsilon.
\]

The exact exponent elimination is correct. With

\[
RP=Q^{1+h},\qquad P=Q^\sigma,
\]

the primitive squarefree smooth component has a fixed power saving whenever

\[
\boxed{
0<h<\frac1{12},
\qquad
7h<\sigma<1-3h
}
\tag{378.1}
\]

with fixed positive distance from the three boundaries. In the parent variables

\[
Q=N^{1/2},\qquad M=N^\beta,\qquad P=N^\tau,
\]
so that `h=2beta-1`, `sigma=2tau`, this is

\[
\boxed{
\frac12<\beta<\frac{13}{24},
\qquad
7\beta-\frac72<\tau<2-3\beta.
}
\tag{378.2}
\]

At the hostile-certified Bettin--Chandee wall `beta=10/19`, this gives

\[
\boxed{\frac7{38}<\tau<\frac8{19}},
\]

and the test cell `tau=1/4` is strictly inside the certified collar.

This is **not** a theorem for the nonprimitive phase, squarepart/gcd layers, `u=1`, all lower-prime anatomy, the whole Route125 exterior, or Goldbach.

---

## 1. Primary source and exact theorem interface

Primary source:

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, **Acta Arith. 150.3 (2011), 285--314**, DOI `10.4064/aa150-3-5`.

Child-owned primary PDF:

`outputs/G378/fouvry_shparlinski_2011.pdf`

SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

Relevant source locations:

- Lemma 2.3, printed p.294;
- Lemma 2.4, printed p.295;
- Corollary 2.6, printed pp.295--296;
- Vaughan decomposition (3.4), printed p.298;
- Theorem 3.3 and proof, printed pp.301--303.

Lemma 2.4 estimates the double reciprocal sum

\[
\mathcal S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})
\right|,
\]

under

\[
(a,q)=1,\qquad L,M\le q,\qquad 1\le M_\ell\le M,
\]

where `beta_m` is an arbitrary complex sequence controlled only by `||beta||_infty`.

This is exactly the theorem-facing slot needed by G366. It occurs *before* one is forced to freeze `r` and replace all numerators by a separate `max_a` for each residual value.

Theorem 3.3 itself is

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\varepsilon,
\]

uniformly for `1<=x<=Q^(3/2)`. The proof explicitly goes through Vaughan pieces `W1,W2,W3,W4`. In `W4` its coefficient satisfies

\[
|\beta_m|\le\tau(m).
\]

No averaging in the Goldbach target occurs anywhere in this interface.

---

## 2. Independent certification of the symmetric FS average

G366's auxiliary symmetric average is correct.

From the first alternative of Lemma 2.4,

\[
\mathcal S_q
\ll
\|\beta\|_\infty q^{\varepsilon+1/8}
L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8}.
\]

Lemma 2.3 gives

\[
\sum_{q\sim Q}J_K(q)
\ll_\varepsilon (K^2Q+K^4)K^\varepsilon.
\]

Hölder over `q` therefore yields, for `L,M<=Q`,

\[
\boxed{
\begin{aligned}
\sum_{q\sim Q}\max_{(a,q)=1}\mathcal S
\ll_\varepsilon \|\beta\|_\infty Q^\varepsilon
\big(&Q^{9/8}(LM)^{3/4}\\
&+Q L^{3/4}M
+Q L M^{3/4}
+Q^{7/8}LM\big).
\end{aligned}}
\tag{378.3}
\]

There is no omitted modulus-family factor. The primitive maximum costs nothing beyond this because Lemma 2.4 is already uniform in `a` and its right side is independent of `a`.

**Classification:** `proved_lemma`, independently rederived from the primary source.

---

## 3. Direct Vaughan pieces: `kappa(r)` really is a legal coefficient

In the primitive squarefree Route139 cell,

\[
r\sim R,\qquad r\text{ squarefree},\qquad
|\kappa(r)|=2^{\omega(r)}=\tau(r)\ll_\varepsilon r^\varepsilon.
\]

After replacing the prime sum by the corresponding von Mangoldt sum and applying Vaughan, the reciprocal phase becomes

\[
e_q(a\overline{r m n}).
\]

### `W2`

Fix the Vaughan variable `n~Q^ell`. Since `(n,q)=1`, replace `a` by the still-primitive numerator `a\bar n`. Apply (378.3) to the two variables `(m,r)` with

\[
\beta_r=\kappa(r)1_{r\sim R}.
\]

This sequence is independent of the outer FS variable `m` and independent of `q`. The condition `(r,q)=1` is imposed by the reciprocal sum itself, not hidden in `beta_r`.

### `W3`

The same insertion works. The source's `log m` is an outer logarithmic weight and costs only a logarithm, or is removed by partial summation exactly as in the published proof.

Thus there is **no hidden outer-variable dependence** in the theorem-facing residual coefficient.

---

## 4. Direct-piece exponent ledger

Write

\[
P=Q^\sigma,\qquad R=Q^{1+h-\sigma}.
\]

For fixed `n~Q^ell`, the other Vaughan factor has scale

\[
M_0\asymp P/Q^\ell=Q^{\sigma-\ell}.
\]

Apply (378.3) to `(M_0,R)`, then restore the `Q^ell` choices of `n`. The four exact powers of `Q` are

\[
\boxed{
\begin{aligned}
D_1(\ell)&=\frac{15}{8}+\frac34h+\frac14\ell,\\
D_2(\ell)&=2+h-\frac14\sigma+\frac14\ell,\\
D_3&=\frac74+\frac34h+\frac14\sigma,\\
D_4&=\frac{15}{8}+h.
\end{aligned}}
\tag{378.4}
\]

They are all `<2` whenever

\[
\ell<\frac{1-6h}{2},\qquad
\ell<\sigma-4h,\qquad
\sigma<1-3h,\qquad
h<\frac18.
\tag{378.5}
\]

In the final collar `sigma>7h`, both theorem variables are automatically `<=Q`.

G366's direct exponent ledger is correct.

---

## 5. The dangerous point: grouping `t=rm`

A naive grouping under a sharp hyperbola cutoff can indeed be wrong, because `m<=P/n` would make the admissible factorisations of `t=rm` depend on the outer variable `n`.

The grouping is nevertheless legal for the intended Route125 component after the smooth separation is made explicit.

For each smooth dyadic amplitude, use multiplicative Mellin inversion. A factor depending on the prime product `nm` becomes a superposition of terms `n^{i\theta}m^{i\theta}`. After `t=rm`,

\[
m^{i\theta}=t^{i\theta}r^{-i\theta}.
\]

Thus the grouped inner coefficient is of the form

\[
\gamma_t(\theta)
=
\sum_{rm=t}\kappa(r)r^{-i\theta}\beta_m
\tag{378.6}
\]

(up to further unit-modulus Mellin twists), which is independent of the outer Vaughan variable.

Using the primary-source bound `|beta_m|<=tau(m)`, one has

\[
\boxed{
|\gamma_t(\theta)|
\le
\sum_{rm=t}\tau(r)\tau(m)
=(\tau*\tau)(t)=d_4(t)
\ll_\varepsilon t^\varepsilon.
}
\tag{378.7}
\]

Also

\[
(r,q)=(m,q)=1
\iff
(t,q)=1,
\]

so no q-dependent coefficient is created by the coprimality conditions.

### Required statement repair

G366-B should **not** be read as a theorem for an arbitrary unspecified smooth two-variable weight. The proof certifies weights admitting a uniformly controlled finite/partial-summation/Mellin decomposition with total transform norm `Q^{o(1)}`. This is the class produced by the hostile-certified Route125 smooth separation and is sufficient for the intended component.

This is a precision repair to the theorem statement, not a refutation of the component application.

---

## 6. Grouped `W4` exponent ledger

For `n~Q^ell`, after grouping `t=rm` the combined scale is

\[
T\asymp \frac{RP}{Q^\ell}=Q^{1+h-\ell}.
\]

Corollary 2.6 applies as soon as `T<=Q`, i.e. `ell>=h`; G366 uses the stronger saving condition below.

The two powers are

\[
\boxed{
G_1(\ell)=2+\frac34h-\frac14\ell,
\qquad
G_2(\ell)=\frac74+\frac34h+\frac14\ell.
}
\tag{378.8}
\]

Hence grouped `W4` has a fixed power saving exactly in

\[
\boxed{3h<\ell<1-3h.}
\tag{378.9}
\]

The residual family is already inside `gamma_t`; there is no later factor `R` to restore.

---

## 7. Vaughan split and the claimed collar

Take

\[
U=Q^c,\qquad V=Q^\zeta,
\]

with `zeta>0` smaller than every fixed exponent margin. The direct `W2` range must remain valid through `ell<=c+zeta`, while grouped `W4` begins above `ell=c`.

Ignoring the arbitrarily small `zeta`, it is enough to have

\[
3h<c<\min\!\left(\sigma-4h,\frac{1-6h}{2}\right),
\tag{378.10}
\]

plus

\[
\sigma<1-3h.
\]

Such a `c` exists iff

\[
\boxed{h<\frac1{12},\qquad \sigma>7h}
\]

and the independent upper condition is `sigma<1-3h`. This proves (378.1).

The `W1` trivial bound is

\[
QRU=Q^{2+h-\sigma+c+o(1)},
\]

and is already saving because `c<sigma-4h` is stronger than the needed `c<sigma-h`.

A valid fixed-margin power gap is the minimum of

\[
\frac{1-6h-2c}{8},\quad
\frac{\sigma-4h-c}{4},\quad
\frac{1-3h-\sigma}{4},\quad
\frac18-h,\quad
\frac{c-3h}{4},\quad
\sigma-h-c,
\tag{378.11}
\]

minus the arbitrarily small Mellin/Vaughan epsilons.

`outputs/G378/CHECKER.py` verifies the complete rational algebra. At

\[
\beta=\frac{10}{19},\qquad \tau=\frac14,
\]

one has

\[
h=\frac1{19},\qquad \sigma=\frac12,\qquad c=\frac{17}{76},
\]

and the smallest displayed exact gap is

\[
\boxed{\frac5{304}>0}.
\]

---

## 8. Prime powers and `p|r` restoration

These two errors do not break the collar.

### Proper prime powers

Replacing the prime sum by the von Mangoldt sum adds proper prime powers. Per material nonzero Poisson frequency,

\[
\ll Q R P^{1/2+o(1)}
=Q^{2+h-\sigma/2+o(1)}.
\tag{378.12}
\]

Since `sigma>7h>2h`, this is fixed-power below `Q^2`.

### Restored diagonal `p|r`

Before Vaughan, restore the omitted coprimality `(p,r)=1` and bound the added diagonal absolutely. Since `r` is squarefree and `|kappa(r)|<=tau(r)`,

\[
\sum_{r\sim R}|\kappa(r)|
\sum_{p\sim P\atop p\mid r}\log p
\ll R(\log R)^{O(1)}.
\]

After the modulus family,

\[
\ll Q R Q^{o(1)}
=Q^{2+h-\sigma+o(1)},
\tag{378.13}
\]

which saves because `sigma>7h>h`.

So it is legal to remove the `(p,r)=1` coupling before running Vaughan.

---

## 9. Full `q`, Poisson-frequency, `r`, `p` family restoration

For the primitive Route125 cell

\[
A=Q=N^{1/2},\qquad M=Q^{1+h},\qquad F=N/M=Q^{1-h}.
\]

The nonzero Poisson prefactor is

\[
F/A=Q^{-h},
\]

while the number of material nonzero frequencies is

\[
H\asymp AM/N=Q^h.
\]

Therefore their power-level product is exactly

\[
\boxed{Q^{-h}\cdot Q^h=1.}
\tag{378.14}
\]

The complete `q~Q` family is already inside the FS average. The complete `r` and `p` families are theorem variables, not restored outside. Smooth dyadic/Mellin partitions and logarithmic prime-peel weights cost only `Q^{o(1)}`.

Thus no hidden polynomial `q`, frequency, residual, or prime family has been omitted in the primitive component normalization.

The zero frequency is separate and remains closed by Route135.

---

## 10. Fixed adversarial even `N`, primitive residue, and `max_a`

The component must be restricted to the primitive phase.

After absorbing invertible Route125/139 factors, the numerator is the fixed target `N` times the Poisson frequency, multiplied by units modulo `q`. On the subfamily

\[
(Nj,q)=1,
\]

Fouvry--Shparlinski's

\[
\max_{(a,q)=1}
\]

dominates the exact numerator for every individual `q` and every fixed adversarial even `N`. There is no average over `N`.

When a Vaughan variable `n` is frozen in `W2/W3`, `(n,q)=1`, so replacing the numerator by `a\bar n` preserves primitivity.

The crucial order is:

1. keep the residual `r` signed;
2. perform Vaughan;
3. use the FS double-sum coefficient slot / grouped coefficient;
4. only then invoke the already-existing primitive `max_a`.

Freezing `r` first and then taking a separate `max_a` for each `r` recreates the old linear `R` loss and is precisely what the reopened proof avoids.

For

\[
(Nj,q)>1,
\]

the proof above does **not** apply. Descending to a smaller primitive modulus changes the modulus scale and must be audited separately. G378 certifies no such descent.

---

## 11. Reusable certified component lemma

### Lemma G378-A — primitive smooth joint prime × signed-residual FS collar

Fix `eta>0`. Let

\[
RP=Q^{1+h},\qquad P=Q^\sigma,
\]

with

\[
0<h\le\frac1{12}-\eta,\qquad
7h+\eta\le\sigma\le1-3h-\eta.
\]

Let `c_r` be a q-independent sequence supported on `r~R` with

\[
|c_r|\ll_\varepsilon r^\varepsilon,
\]

and impose `(r,q)=1` in the summation. Assume the smooth amplitude has a finite/partial-summation/Mellin separated representation with total transform norm `Q^{o(1)}` uniformly in all child parameters. Then there is `delta=delta(eta)>0` such that

\[
\sum_{q\sim Q}\max_{(a,q)=1}
\left|
\sum_{r\sim R\atop(r,q)=1}c_r
\sum_{p\sim P\atop(p,q)=1}
(\log p)W(p,r,q)e_q(a\overline{rp})
\right|
\ll Q^{2-\delta+o(1)}.
\tag{378.15}
\]

The Route139 squarefree residual `c_r=kappa(r)` is admissible.

**Status:** `proved_lemma`, using only primary FS Lemmas 2.3/2.4, Corollary 2.6, Vaughan's identity as deployed in the same source, standard Mellin/partial summation for the stated controlled smooth class, and elementary divisor estimates.

When attached to the primitive Route125 nonzero-frequency cell, all material frequency restoration is absorbed by (378.14).

---

## 12. Scope classification

| Claim | G378 verdict |
|---|---|
| FS Lemma 2.4 arbitrary coefficient slot | **PRIMARY-SOURCE CERTIFIED** |
| G366 symmetric averaged Lemma A | **CERTIFIED** |
| direct `beta_r=kappa(r)` in W2/W3 | **CERTIFIED** |
| no hidden q/outer-variable dependence in that slot | **CERTIFIED** |
| grouped `t=rm` with `gamma_t` | **CERTIFIED after explicit controlled Mellin separation** |
| `gamma_t<<d4(t)` | **CERTIFIED** |
| arbitrary vague smooth-weight reading | **REPAIRED / must require controlled separated Mellin norm** |
| prime-power error | **CERTIFIED negligible in collar** |
| restored `p|r` error | **CERTIFIED negligible in collar** |
| all q-family restoration | **CERTIFIED** |
| all material nonzero Poisson frequencies | **CERTIFIED via exact prefactor cancellation** |
| fixed adversarial `N` in primitive cell | **CERTIFIED via source `max_a`** |
| exponent collar (378.1) | **CERTIFIED** |
| N-scale collar (378.2) | **CERTIFIED** |
| `beta=10/19, tau=1/4` | **CERTIFIED interior test cell** |
| nonprimitive phase descent | **OPEN / NOT CERTIFIED** |
| squarepart/gcd/`u=1` layers | **OPEN / NOT CERTIFIED** |
| whole lower-prime region | **OPEN / NOT CERTIFIED** |
| whole H5 exterior | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The hostile audit did **not** find a proof-stage defect in G366's intended primitive squarefree smooth component. The residual sign can genuinely survive into the Fouvry--Shparlinski/Vaughan reciprocal-bilinear stage; grouping with the Vaughan coefficient is legal once the Route125 smooth separation is stated precisely; all material Poisson frequencies restore without a polynomial loss; and the exact collar

\[
0<h<1/12,\qquad 7h<\sigma<1-3h
\]

is correct.

The only repair is to narrow the theorem's weight clause to the controlled separated/Mellin class actually used by Route125. Nothing in this audit promotes the result beyond the primitive component. Nonprimitive descent, squarepart/gcd anatomy, and whole-H5 completion remain open.

Goldbach remains **OPEN**.
