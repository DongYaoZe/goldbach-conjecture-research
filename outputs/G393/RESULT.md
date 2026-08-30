# G393 RESULT — selector × squarepart × nonprimitive descent are simultaneously compatible

Date: 2026-08-30  
Durable child: `goldbach-g393-260830`

## Verdict

**POSITIVE COMBINED INTEGRATOR LEMMA on the reduced Route153 root. Goldbach remains OPEN.**

The three favorable mechanisms can be used simultaneously:

1. Route153/G381 direct Fouvry–Shparlinski Lemma-2.4 signed-residual attachment;
2. G383 arbitrary numerator gcd descent `d=(Nj,q)`, `q'=q/d`;
3. G385 theorem-good-prime selector;

while also restoring the squarepart decomposition
\[
m=u v^2,
\qquad u,v\text{ squarefree},\quad(u,v)=1.
\]

No new exponent loss appears, provided one makes one crucial interface choice:

\[
\boxed{\text{the theorem-good prime set }G\text{ is frozen on the physical }(\beta,\nu)\text{ dyadic block before descent}.}
\]

Do **not** redefine `G` as the descended modulus `q'` changes. With a fixed physical `G`, the selector coefficient remains residual-only and the exact theorem-facing inner sequence for fixed squarepart `v` and descent divisor `d` is
\[
\boxed{
 c_{v,d,G}(r)
 =\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)}
 1_{(r,vd)=1}1_{r\sim R},
 \qquad \kappa=\mu*\mu.
}
\tag{1}
\]
It has
\[
|c_{v,d,G}(r)|\le\tau(r)=N^{o(1)}
\]
and, for fixed `(v,d)`, has **no outer-prime, modulus, or frequency dependence**.

The exact Route125 post-Poisson smooth weight is handled exactly as in G381: bounded variation in `r` plus Abel summation converts all `(q,p,j,v,N)` analytic dependence into the source's permitted variable cutoffs `M_l`. Thus the arithmetic coefficient (1) remains legal.

---

## 1. Combined geometry

At the reduced root
\[
Q=A=N^{1/2},
\qquad M=N^\beta,
\]
write
\[
V=N^\nu,
\qquad P=N^\tau,
\qquad R=N^\rho,
\]
with
\[
\boxed{\rho=\beta-2\nu-\tau.}
\tag{2}
\]
The full physical `m` scale is still `N^beta`, so the Route125 material frequency length is
\[
H\asymp N^{\beta-1/2+o(1)}.
\]

For squarefree `u` with at least one theorem-good prime divisor, G385 gives the exact selected peel. If `u=pr` and `p in G`, then
\[
\boxed{
\lambda_p(pr)=\frac1{1+\Omega_G(r)}.
}
\tag{3}
\]
This is why the selector does not contaminate the outer-prime interface.

---

## 2. Squarepart and numerator descent commute

The phase is
\[
e_q(Nj\overline{prv^2}).
\]
Because `(v,q)=1`, multiplication by `\overline{v^2}` does not change the numerator gcd:
\[
\boxed{(Nj\overline{v^2},q)=(Nj,q).}
\tag{4}
\]
Set
\[
d=(Nj,q),\qquad q=dq',\qquad K'=Nj/d.
\]
Then `(K',q')=1` and
\[
\boxed{
e_q(Nj\overline{prv^2})
=e_{q'}(K'\overline{v^2}\,\overline{pr}).}
\tag{5}
\]
Thus the descended numerator is primitive modulo `q'` and the squarepart does not create a new descent divisor.

The extra original coprimality with `q=dq'` becomes:
- `(r,vd)=1`, retained in the coefficient (1);
- outer restrictions `p\nmid vd`;
- the ordinary FS coprimalities `(p,q')=(r,q')=1`.

The outer restrictions may be enlarged only after the signed inner absolute value. The coupled `p\nmid r` condition is restored by a separate power-saving diagonal.

---

## 3. Good descent family

Put
\[
D_*\asymp\frac{Q}{\max(P,R)}.
\tag{6}
\]
For
\[
d\le D_*,
\]
one has `P,R<=q'~Q/d`, so Fouvry–Shparlinski Lemma 2.4 is legal at the descended modulus.

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), Lemmas 2.3–2.4 and Corollaries 2.5–2.6, printed pp.294–296.

Child-owned primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

For fixed `(v,j,d)`, the two averaged FS branches at modulus scale `X=Q/d` are
\[
B_A(X)=X^{5/4}P^{1/2}R^{3/4}+XPR^{3/4},
\tag{7}
\]
\[
B_B(X)=X^{5/4}P^{3/4}R^{1/2}+XP^{3/4}R.
\tag{8}
\]
The descent divisor contributes only `d^{-5/4}` or `d^{-1}`. Since `d|Nj`, the complete `d` family costs only `N^{o(1)}`. The material-frequency count is canceled at power scale by the Route125 Poisson prefactor.

Restoring all `v~V` gives exactly the G384 exponents
\[
\boxed{
E_1=\frac58+\frac34\beta-\frac12\nu-\frac14\tau,
\qquad
E_2=\frac12+\frac34\beta-\frac12\nu+\frac14\tau,
}
\tag{9}
\]
\[
\boxed{
E_3=\frac58+\frac12\beta+\frac14\tau,
\qquad
E_4=\frac12+\beta-\nu-\frac14\tau.
}
\tag{10}
\]
Therefore combining selector + squarepart + nonprimitive descent creates **no new main-term exponent**.

---

## 4. Exact combined windows

The first FS orientation is legal and power-saving when
\[
\boxed{
\max\!\left(
0,\beta-2\nu-\frac12,
3\beta-2\nu-\frac32
\right)
<\tau<
\min\!\left(
\frac12,\beta-2\nu,
2-3\beta+2\nu
\right).
}
\tag{11}
\]

The second orientation is legal and power-saving when
\[
\boxed{
\max\!\left(
0,\beta-2\nu-\frac12,
4\beta-4\nu-2
\right)
<\tau<
\min\!\left(
\frac12,\beta-2\nu,
\frac32-2\beta
\right).
}
\tag{12}
\]

Every inequality is understood with fixed positive margin.

The source target margins are
\[
\Delta_A
=\frac14\min\left\{
\tau-(3\beta-2\nu-3/2),
(2-3\beta+2\nu)-\tau
\right\},
\tag{13}
\]
\[
\Delta_B
=\frac14\min\left\{
\tau-(4\beta-4\nu-2),
(3/2-2\beta)-\tau
\right\}.
\tag{14}
\]
Literal source-length and positivity margins from (11)–(12) must also remain fixed.

Projecting over the peeled-prime scale, the combined direct-FS selector has a nonempty prime window precisely in the already-derived squarepart region
\[
\boxed{
\frac12<\beta<\frac34,
\qquad
0\le\nu<\frac\beta2,
\qquad
\nu>\frac32\beta-\frac78.
}
\tag{15}
\]
No new projection condition arises from descent or selection.

---

## 5. Large descent divisor: exact transition is harmless

When
\[
d>D_*,
\]
at least one of `P,R` exceeds `q'`, so the averaged Lemma-2.4 attachment need not be legal. Isolate that exact gcd sector first and estimate it absolutely.

After restoring the complete squarepart family,
\[
\boxed{
T_{\rm bad}
\ll
V(PR)\max(P,R)N^{o(1)}
=N^{\beta-\nu+\max(\tau,\rho)+o(1)}.
}
\tag{16}
\]
This saves exactly when
\[
\boxed{
2\beta-3\nu-1<\tau<1-\beta+\nu.
}
\tag{17}
\]

A direct inequality check shows that **every point of (11) or (12) automatically satisfies (17)**. Hence arbitrary nonprimitive descent adds no new exponent collar to the squarepart direct-FS windows.

This is already enough for the combined theorem.

---

## 6. Long residual `R>q'`, `P<q'`

Pointwise periodization is **compatible but not needed**.

If
\[
R>q',\qquad P<q',
\]
fix one descended modulus and split
\[
r=bq'+m,\qquad1\le m\le q'.
\]
Then
\[
\bar r\equiv\bar m\pmod{q'}.
\]
The selector/squarepart/descent coefficient on one period is
\[
\boxed{
 c_m^{(q',b,v,d)}
 =\mu^2(bq'+m)
 \frac{\kappa(bq'+m)}{1+\Omega_G(bq'+m)}
 1_{(bq'+m,vd)=1},
}
\tag{18}
\]
which has sup norm `N^{o(1)}` and still has no outer-prime dependence.

Because this coefficient depends on the individual modulus and period, the clean legal implementation is G389's **pointwise Corollary 2.5**, not a single averaged periodized coefficient. Abel summation inside each period handles the exact Route125 weight and any outer-prime-dependent partial intersection through the source cutoffs.

Write
\[
q'=N^\gamma,
\qquad \tau<\gamma<\rho.
\]
After restoring `V`, pointwise periodization gives
\[
E_{\rm per,A}
=\beta-\nu-\frac{\tau}{16}+\frac{15\gamma}{16}
\qquad(P\ge(q')^{1/3}),
\tag{19}
\]
\[
E_{\rm per,B}
=\beta-\nu-\frac\tau2+\gamma
\qquad(P\le(q')^{1/3}).
\tag{20}
\]
In this long-residual sector `rho>tau`, hence
\[
E_{\rm bad}=\beta-\nu+\rho.
\]
Since `gamma<rho`,
\[
\boxed{
E_{\rm per,A}
<E_{\rm bad}-\frac{\beta-2\nu}{16},
}
\tag{21}
\]
\[
\boxed{
E_{\rm per,B}
<E_{\rm bad}-\frac\tau2.
}
\tag{22}
\]
Thus periodization is strictly sharper than the already-sufficient trivial large-`d` estimate.

So the answer to the task's transition question is:

\[
\boxed{\text{pointwise periodization is legal and stronger, but not required to preserve the combined exponent region.}}
\]

A naive aggregated periodization **after** the G381 Abel cutoff should not be used, because the cutoff can depend on the outer prime and would then make the period coefficient outer-prime-dependent. The safe order is: fix period, keep the arithmetic coefficient independent of `p`, then use Abel/variable cutoffs and pointwise FS.

---

## 7. Coupled error/family ledger

### Fake `p|r` diagonal

After restoring squareparts and all descent layers,
\[
\boxed{
T_{p|r}
\ll VQRN^{o(1)}
=N^{1/2+\beta-\nu-\tau+o(1)}.
}
\tag{23}
\]
Every combined FS cell gives
\[
\boxed{
\Delta_{p|r}=\frac12-\beta+\nu+\tau>0.
}
\tag{24}
\]

### Other coprimalities

- `p\nmid v` and `p\nmid d`: outer restrictions, discarded only after inner absolute value;
- `(r,v)=1` and `(r,d)=1`: retained inside (1);
- `(p,q')=(r,q')=1`: exactly the FS inverse support.

### Family counts

- `v~V`: explicit factor `V` already included in (9)–(10);
- `d|Nj`: only `N^{o(1)}` after the negative `d` powers;
- material frequencies: canceled by the Poisson prefactor at power scale;
- `q'`: already inside the FS modulus average on good descent;
- dyadic `nu,tau` cells and the deterministic good set `G`: only logarithmically many;
- selector factor `1/(1+Omega_G(r))`: bounded by 1.

No target average over `N` is introduced.

---

## 8. Reusable combined anatomy lemma

### Lemma G393-A — selected-good squarepart anatomy survives arbitrary numerator descent

Fix a sufficiently large even `N`, a reduced Route153 root box with
\[
Q=A=N^{1/2},\qquad M=N^\beta,
\]
and a squarepart dyadic scale `V=N^nu`. Let `G_{beta,nu}` be a deterministic union of prime dyadic cells lying with fixed margin in either (11) or (12).

Then the complete nonzero-frequency family with
\[
m=u v^2,
\qquad v\sim V,
\qquad \Omega_{G_{beta,nu}}(u)>0,
\]
is power-saving after:

- exact G385 selector reassembly;
- arbitrary nonprimitive descent `d=(Nj,q)`;
- complete `v,d,j,q'` family restoration;
- exact Route125 bounded-variation weights;
- all stated coprimality and `p|r` corrections.

Equivalently, the **whole squarefree `u`-fiber containing at least one theorem-good prime divisor** is deleted on that squarepart dyadic block. This is stronger than a tagged-prime estimate.

The theorem leaves the no-good core
\[
\Omega_{G_{beta,nu}}(u)=0
\]
uncontrolled. It is not a whole-H5 theorem. The `u=1` squarepart-only layer remains separately easy as in G384.

---

## 9. What was the actual compatibility risk?

The only serious new interaction risk was a moving selector:

> choose the theorem-good set separately after each descent, so `G=G(q')`.

That makes `Omega_G(r)` vary with the descended modulus and destroys the clean fixed-residual-sequence formulation used by Route153/G381.

It is unnecessary. The physical prime cells that satisfy the squarepart windows are already uniform over every good descent divisor; large descent divisors are handled separately by (16). Freezing `G` before descent therefore gives both an exact selector identity and a legal FS coefficient.

No other hidden dependence survives the audit.

---

## 10. Exact checker

`outputs/G393/CHECKER.py` verifies:

- the selector partition of unity and selected `kappa` identity;
- formula `lambda_p(pr)=1/(1+Omega_G(r))`;
- invariance of descent gcd under multiplication by `v^{-2}`;
- exact finite phase descent;
- all four squarepart FS exponent formulas;
- automatic positivity of the large-`d` tail margin and `p|r` margin on **5,513 exact rational exponent cells**;
- pointwise long-residual periodization is strictly stronger than the crude bad-tail exponent.

It exits:

`OK: selector/descent/squarepart algebra and 5513 exact exponent cells verified`

---

## Classification

| Claim | G393 status |
|---|---|
| FS Lemmas 2.3–2.4 / Corollaries 2.5–2.6 | **literature, primary checked** |
| selector coefficient remains outer-prime independent after squarepart/descent | **proved lemma** |
| squarepart does not alter descent gcd | **proved lemma** |
| good-descent FS powers remain G384 powers | **proved integration lemma** |
| large-`d` tail creates no new combined collar | **proved lemma** |
| pointwise long-`R` periodization with selector/squarepart | **legal and stronger; optional** |
| selected-good `u`-fiber anatomy deletion on one squarepart block | **proved component/anatomy lemma** |
| no-good squarefree core | **OPEN** |
| nonreduced gcd anatomy beyond the stated reduced root | **outside scope** |
| whole H5 / Goldbach | **OPEN** |

## Bottom line

The interaction audit is positive. Route153, G383, G384 and G385 are not merely pairwise compatible: on the reduced root they compose into one exact selected-good squarepart anatomy theorem with the **same direct-FS exponent windows as G384**.

The combined proof requires only one discipline: freeze the good-prime set before descent. Once that is done, the residual coefficient remains legal, all descent and squarepart families restore without polynomial loss, and the long-residual transition is already killed by a trivial exact gcd tail; G389-style pointwise periodization remains available as a strictly stronger optional estimate.

**Goldbach remains OPEN.**
