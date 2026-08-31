# G652 RESULT — blind hostile duplicate PASS for affine-E2 singular-series arithmetic-main obstruction

Date: 2026-08-31
Durable child: `goldbach-g652-260831`
Logical session: `s_197049e48dd89b72b6367962`

## Verdict

**BLIND HOSTILE DUPLICATE PASS, with one normalization clarification. No U1 deletion. Goldbach remains OPEN.**

G652 independently reproduced the central G646/Route307 obstruction **before reading G646, Route307, Route310, or any synthesis known to depend on them**. The independent derivation was frozen read-only in `PROVISIONAL.md` with SHA-256

```text
dbd6adad1cb93e77121a25cd4d7fcf186e30672391ef311732651ac7aad24f05
```

After lifting the blindness fence, the comparison found the G646 structural theorem correct:

1. the two giant-prime affine forms have exact local forbidden-residue count
   \[
   \nu(\ell)=1\quad(\ell\mid ABC),\qquad
   \nu(\ell)=2\quad(\ell\nmid ABC);
   \]
2. the natural two-prime singular series is
   \[
   \boxed{
   \mathfrak S(A,B,C)
   =2C_2\prod_{\substack{\ell\mid ABC\\\ell>2}}
   \frac{\ell-1}{\ell-2};
   }
   \]
3. on every admissible cell,
   \[
   \boxed{\mathfrak S(A,B,C)>33/32>1;}
   \]
4. therefore the project's flat principal/uniform centering is not the natural affine prime-pair arithmetic centering;
5. a coefficient-blind positive Selberg refinement, or even an ideal positive Hardy--Littlewood asymptotic followed only by uniform-main subtraction, leaves an order-one arithmetic main and cannot by itself supply the missing fixed logarithm.

The needed successor theorem is genuinely signed: cancel/compensate the singular-series arithmetic main with the exact physical material/root-number coefficient, and then prove a fixed-log saving for the singular-series-centered fluctuation.

The normalization clarification is important but does not alter the PASS: if one first divides by the **individual affine progression densities** `|A|/phi(|A|)` and `|B|/phi(|B|)`, the resulting relative covariance ratio can lie above or below `1`. G646's uniform fixed-gap statement is about the project's flat principal/uniform mode, not about this alternative marginal normalization. This distinction further protects against an invalid inference from the positive local no-go to a positive lower bound for the actual signed physical packet.

---

## 1. Hostile-certified starting geometry

Work on a fixed strict U1 equality cell with

\[
\frac9{16}<\beta<\frac7{12},
\]

\[
Q_0=N^{1/2},\qquad
P=N^\beta,\qquad
H=N^{\beta-1/2},
\]

\[
R=H^2=N^{2\beta-1},\qquad
G=N^{3/2-2\beta},
\]

and

\[
RG=Q_0,\qquad HRG=P.
\]

On the prime-residual component,

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime},
\]

and for a bounded nonzero equality shift

\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad 0<|k|\ll1,
\qquad n\asymp P\text{ prime}.
\tag{1}
\]

Set

\[
g=(h_2r_1,h_1r_2).
\]

Route262 hostile-certifies

\[
g\mid k.
\]

After division define

\[
\boxed{
A=\frac{h_2r_1}{g},\qquad
B=\frac{h_1r_2}{g},\qquad
C=\frac{k}{g}n.}
\tag{2}
\]

On nonempty support,

\[
\boxed{(A,B)=1},\qquad
\boxed{(AB,C)=1}.
\tag{3}
\]

The two giant primes satisfy

\[
\boxed{Ap_1-Bp_2=C.}
\tag{4}
\]

This is the exact local affine prime-pair packet to be audited.

---

## 2. Exact affine parameterization

Choose one integral solution `(u,v)` to

\[
Au-Bv=C.
\]

Since `(A,B)=1`, every integral solution of (4) is

\[
\boxed{
p_1(t)=u+Bt,
\qquad
p_2(t)=v+At,
}
\tag{5}
\]

for one integer parameter `t`.

The parameter interval inherited from the giant-prime boxes has a fixed positive-power length on every strict compact U1 cell. No asymptotic prime-pair theorem is asserted here; (5) is exact algebra.

**Classification:** `proved_lemma`.

---

## 3. Exact local congruence density

For a prime `ell`, define

\[
\nu(\ell)
:=\#\{t\bmod\ell:\ell\mid p_1(t)p_2(t)\}.
\tag{6}
\]

Then

\[
\boxed{
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}}
\tag{7}
\]

### Proof when `ell|A`

Then `ell∤B` and, by `(AB,C)=1`, `ell∤C`. The first form `u+Bt` has one root modulo `ell`. The second form is constant modulo `ell`:

\[
v+At\equiv v\pmod\ell.
\]

The base equation gives

\[
-Bv\equiv C\pmod\ell,
\]

so `v` is nonzero. Thus only the first form vanishes and `nu(ell)=1`.

The case `ell|B` is symmetric.

### Proof when `ell∤AB`

Both affine forms have one root. Their roots coincide iff

\[
A u-Bv\equiv0\pmod\ell,
\]

which is exactly

\[
C\equiv0\pmod\ell.
\]

Hence the two roots coalesce when `ell|C` and are distinct otherwise, proving (7).

**Classification:** `proved_lemma`.

---

## 4. Exact parity admissibility

The giant primes are odd for all sufficiently large `N`. Reducing (4) modulo `2` gives

\[
C\equiv A-B\pmod2.
\]

Since `(A,B)=1`, they cannot both be even.

- If `A,B` are both odd, then `C` is even.
- If one of `A,B` is even, then `2|AB`.

Therefore every populated cell satisfies

\[
\boxed{2\mid ABC.}
\tag{8}
\]

So the local root count at `2` is always one and the affine pair is locally admissible at parity.

**Classification:** `proved_lemma`.

---

## 5. Exact singular series

The standard local-density Euler product attached to the two affine forms is

\[
\boxed{
\mathfrak S(A,B,C)
:=
\prod_{\ell}
\frac{1-\nu(\ell)/\ell}{(1-1/\ell)^2}.}
\tag{9}
\]

For odd `ell`:

- if `ell|ABC`, the local factor is
  \[
  \frac{1-1/\ell}{(1-1/\ell)^2}
  =\frac{\ell}{\ell-1};
  \]
- if `ell∤ABC`, it is
  \[
  \frac{1-2/\ell}{(1-1/\ell)^2}
  =\frac{\ell(\ell-2)}{(\ell-1)^2}
  =1-\frac1{(\ell-1)^2}.
  \]

At `ell=2`, (8) gives factor `2`.

Let

\[
C_2
:=\prod_{\ell>2}
\left(1-\frac1{(\ell-1)^2}\right).
\]

Replacing the generic odd factor by the exceptional one at every odd prime divisor of `ABC` yields

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2}.}
\tag{10}
\]

This is an exact Euler-product identity for the local density. It is **not** a Hardy--Littlewood asymptotic for the physical packet.

**Classification:** `proved_lemma`.

---

## 6. Independent proof of the uniform fixed gap

Every exceptional factor in (10) exceeds `1`, so

\[
\mathfrak S(A,B,C)\ge2C_2.
\tag{11}
\]

The `ell=3` factor in `C_2` is `3/4`, hence

\[
C_2
=\frac34
\prod_{\ell\ge5\text{ prime}}
\left(1-\frac1{(\ell-1)^2}\right).
\]

For nonnegative `x_j<1`,

\[
\prod_j(1-x_j)\ge1-\sum_jx_j.
\]

Also

\[
\sum_{\ell\ge5\text{ prime}}
\frac1{(\ell-1)^2}
\le
\sum_{m=4}^{\infty}\frac1{m^2}
<\frac5{16}.
\]

Therefore

\[
C_2>
\frac34\left(1-\frac5{16}\right)
=\frac{33}{64},
\]

and so

\[
\boxed{
\mathfrak S(A,B,C)>
\frac{33}{32}.}
\tag{12}
\]

Equivalently,

\[
\boxed{
\mathfrak S(A,B,C)-1>\frac1{32}}
\tag{13}
\]

uniformly on every admissible affine cell.

This reproduces the main numerical G646 gap without using G646's proof before the blind freeze.

**Classification:** `proved_lemma`.

---

## 7. Principal/uniform centering does not equal arithmetic centering

The project's principal/uniform mode is the flat independent residue prediction. In the standard prime-pair normalization, this is the Euler-product mode `1`.

Equation (13) shows that the natural affine local arithmetic main is never that mode: the singular series differs from `1` by a fixed positive amount on every admissible cell.

Thus, as an ideal comparison only, if a source-legal Hardy--Littlewood-strength affine asymptotic had the form

\[
\mathcal I(A,B,C)
=
\mathfrak S(A,B,C)\mathcal V(A,B,C)
+O(\mathcal V L^{-\delta}),
\tag{14}
\]

then subtracting only the uniform principal main would give

\[
\boxed{
\mathcal I-\mathcal V
=
(\mathfrak S-1)\mathcal V
+O(\mathcal V L^{-\delta}).}
\tag{15}
\]

The first term remains at the original two-prime scale. An ideal **positive** asymptotic would therefore expose the arithmetic bias; it would not provide the missing fifth logarithm.

Equation (14) is not imported as a theorem. It is a conditional/heuristic comparison used to identify what positive local-density information could and could not accomplish.

---

## 8. Exact Ramanujan/divisor decomposition

Let

\[
m=\operatorname{rad}(AB).
\]

For `ell∤AB`, the local factor can be written

\[
1+\frac{c_\ell(C)}{(\ell-1)^2},
\]

where `c_ell(C)` is the Ramanujan sum: it equals `ell-1` when `ell|C` and `-1` otherwise.

For `ell|AB`, the local factor is `ell/(ell-1)`. Multiplying the Euler products gives the exact identity

\[
\boxed{
\mathfrak S(A,B,C)
=
\frac m{\phi(m)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.}
\tag{16}
\]

Because `m` is squarefree,

\[
\frac m{\phi(m)}
=\sum_{s\mid m}\frac{\mu^2(s)}{\phi(s)},
\]

so

\[
\boxed{
\mathfrak S(A,B,C)
=
\sum_{s\mid m}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.}
\tag{17}
\]

The unique `(s,d)=(1,1)` term is exactly the flat uniform mode `1`; every other term is arithmetic covariance not removed by principal centering.

The parity obstruction is already explicit:

- if `2|AB`, the nonuniform divisor mode `s=2,d=1` occurs with coefficient `+1`;
- if `2∤AB`, then (8) forces `2|C`, and the nonuniform Ramanujan mode `s=1,d=2` occurs with coefficient `+1`.

Thus there is always a same-scale nonuniform parity mode before the remaining odd-prime factors renormalize the full positive gap (13).

**Classification:** `proved exact identity`.

---

## 9. Coherence in the large prime target modulus

Write

\[
C=c n,
\qquad c=k/g=O(1)\setminus\{0\},
\qquad n\asymp P\text{ prime}.
\]

For every fixed/small `d<n` with `(d,n)=1`, Ramanujan sums depend only on the gcd with the argument, hence

\[
\boxed{c_d(cn)=c_d(c).}
\tag{18}
\]

Therefore the dominant low arithmetic modes in (17) do **not** oscillate merely because the prime `n` changes inside its macroscopic box. Any cancellation of the arithmetic main must come from the retained signed physical coefficient or another nontrivial joint coordinate, not from automatic prime-modulus averaging.

The macroscopic primes `r_1,r_2,n` themselves change (10) only by factors `1+o(1)`; the coherent bias is controlled predominantly by parity and the bounded/small prime anatomy of the material coefficients and bounded shift.

**Classification:** `proved elementary reduction`.

---

## 10. Why a coefficient-blind positive Selberg refinement cannot supply the missing log

Route262 already supplies a dimension-two positive upper sieve for the two giant-prime affine forms. The exact local computation (7)--(10) shows what a sharper local sieve can change:

- it can replace rough local-factor bounds by the exact singular factor;
- it can improve constants and iterated-log losses attached to small divisors;
- it **does not create a third independent primality condition**.

The local sieve dimension remains two. The exact singular series is order one up to divisor/local factors and is uniformly separated from the flat principal mode by (13).

Consequently a coefficient-blind positive architecture cannot get the missing fixed `L^{-delta}` merely by making the Selberg/Hardy--Littlewood local analysis more accurate. A genuine extra logarithm must enter through an essentially different theorem: signed covariance, arithmetic-main cancellation, or singular-series-centered fluctuation cancellation.

This is an architecture no-go, not a theorem ruling out every possible positive method after additional nonlocal input.

---

## 11. Physical coefficient guardrail

The actual U1 packet is not a positive unweighted count. Let

\[
\Omega_{\rm phys}(N;n,k,h_1,h_2,r_1,r_2)
\]

denote the exact inherited material coefficient on a legal cell, including all smooth `c_h/Gamma` factors, surviving Möbius/kappa bookkeeping, one-count restrictions, and normalized root-number phase.

The arithmetic main in the physical packet is schematically

\[
\Omega_{\rm phys}
\bigl(\mathfrak S(A,B,C)-1\bigr)
\mathcal V(A,B,C).
\tag{19}
\]

Even though `mathfrak S-1` is pointwise positive under the flat uniform normalization, `Omega_phys` is signed/complex and may cancel across cells. Therefore G652 does **not** infer a positive lower bound for the physical U1 covariance, the Goldbach representation function, or any larger packet.

The correct conclusion is only:

> after the physical coefficient has been erased by positivity/Cauchy, local singular-series refinement cannot recover the missing logarithm. A successful theorem must retain or exactly restore the signed coefficient in the arithmetic-main stage.

This is exactly the guardrail required by the task.

---

## 12. Hostile normalization clarification

There is another natural normalization which should not be confused with the project's flat principal mode.

Each affine form separately has progression-density multiplier

\[
\mathfrak S_{p_1}=\frac{|B|}{\phi(|B|)},
\qquad
\mathfrak S_{p_2}=\frac{|A|}{\phi(|A|)}
\]

(with only prime divisors relevant). Define the marginal-normalized ratio

\[
\boxed{
\mathfrak R(A,B,C)
:=
\frac{\mathfrak S(A,B,C)}{(|A|/\phi(|A|))(|B|/\phi(|B|))}.}
\tag{20}
\]

Its local factors are

\[
\boxed{
\mathfrak R_\ell=
\begin{cases}
1,&\ell\mid AB,\\
\ell/(\ell-1),&\ell\mid C,\ \ell\nmid AB,\\
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC.
\end{cases}}
\tag{21}
\]

Thus `R-1` can have either sign. Finite diagnostic Euler products, for example, give approximately

\[
\mathfrak R(202,103,107)\approx0.6666,
\qquad
\mathfrak R(101,103,214)\approx1.3332.
\]

These numbers are diagnostics only, not asymptotic counts.

This does **not** contradict (12): `mathfrak S>33/32` is a statement in the standard flat prime-pair normalization, which is the normalization relevant to G646's principal/uniform centering argument. Equation (20) merely warns against rephrasing G646 as “the true covariance is pointwise positive relative to every possible independent marginal normalization.” That stronger statement would be false and is not needed.

This clarification strengthens the sign discipline of the parent result while leaving its intended structural obstruction unchanged.

---

## 13. The sharpened two-stage theorem target

G652 agrees with G646 that the Route293 missing logarithm splits naturally into two stages.

### Stage A — signed arithmetic-main cancellation or exact compensation

A sufficient theorem is, for some fixed `delta>0`,

\[
\boxed{
\left|
\sum_{\rm legal\ cells}
\Omega_{\rm phys}
\bigl(\mathfrak S(A,B,C)-1\bigr)
\mathcal V(A,B,C)
\right|
\ll
Q_0P L^{-4-\delta}.}
\tag{22}
\]

By (17), this is cancellation of the full nontrivial divisor/Ramanujan spectrum against the actual physical coefficient.

### Stage B — singular-series-centered fluctuation

After separating the arithmetic main, prove

\[
\boxed{
\left|
\sum_{\rm legal\ cells}
\Omega_{\rm phys}
\Bigl(
\mathcal I(A,B,C)-
\mathfrak S(A,B,C)\mathcal V(A,B,C)
\Bigr)
\right|
\ll
Q_0P L^{-4-\delta}.}
\tag{23}
\]

A single theorem may handle (22)--(23) jointly, but a correct proof cannot silently replace `mathfrak S` by `1`.

Neither stage is proved here.

---

## 14. Current primary-source comparison

G652 independently checked the primary arXiv record for Natalie Evans, *Correlations of Almost Primes*, arXiv:2102.12297. Its main E2--E2 theorem is an almost-all **additive-shift** asymptotic in a range of shifts, under factor-size restrictions. It does not furnish the fixed-adversarial-target, growing-unequal-slope, physically weighted theorem (22)--(23).

A current arXiv search through 2026-08-31 did not identify a source whose stated interface supplies this exact fixed-target affine-E2 covariance saving. This is a literature-search statement, not an impossibility claim.

No external theorem is used positively in G652's central proof: the singular-series formulas and fixed gap are derived directly from the hostile-certified project geometry.

---

## 15. Blind comparison with G646 / Route307 / Route310

After the provisional freeze, G652 opened the forbidden comparison sources.

### Agreement

G652 independently matches G646 on:

- the exact affine equation `Ap1-Bp2=C`;
- `(A,B)=1`, `(AB,C)=1`;
- the local root count (7);
- parity `2|ABC`;
- singular series (10);
- the uniform gap `S>33/32`;
- the Ramanujan/divisor decomposition;
- the coherent low modes in `C=cn`;
- the conclusion that flat principal centering leaves a same-order arithmetic main;
- the need for signed arithmetic-main cancellation plus singular-series-centered covariance;
- the prohibition on converting the local positive obstruction into a physical positive lower bound.

Route307 is therefore supported by an independent hostile duplicate and is eligible for parent promotion subject to the parent workflow.

### Clarification only

G652 adds Section 12: the fixed positivity `S-1>1/32` is tied to the **flat principal/uniform normalization**. After factoring the two individual affine progression densities, the relative covariance ratio can change sign. Nothing in G646/Route307 requires the stronger false statement, so this is a wording/normalization clarification rather than a repair to the main theorem.

Route310 correctly keeps Route307 as a candidate and does not claim a U1 deletion.

---

## 16. Classification

| Claim | G652 verdict |
|---|---|
| strict blind fence before provisional freeze | **PASS** |
| affine parameterization | **proved independently** |
| local root count `nu(ell)` | **proved independently** |
| parity `2|ABC` | **proved independently** |
| singular series formula | **proved independently** |
| uniform fixed gap `S>33/32` | **proved independently** |
| exact divisor/Ramanujan nonuniform-mode expansion | **proved independently** |
| flat principal/uniform centering equals affine arithmetic centering | **NO** |
| coefficient-blind positive local-sieve refinement automatically gives fixed extra log | **NO in this architecture** |
| ideal positive HL asymptotic + flat uniform subtraction gives fixed-log remainder | **NO; leaves `(S-1)V`** |
| `S>1` means marginal-normalized covariance is always positive | **NO; normalization clarification** |
| local positive gap is a positive lower bound for physical signed packet | **NO / forbidden inference** |
| G646 central structural obstruction | **BLIND DUPLICATE PASS** |
| Route307 candidate summary | **PASS with normalization clarification** |
| signed arithmetic-main cancellation | **OPEN** |
| singular-series-centered fixed-log covariance | **OPEN** |
| whole U1 equality | **OPEN** |
| Goldbach | **OPEN** |

## Bottom line

G652 independently confirms the decisive local obstruction:

\[
\boxed{
\text{principal/uniform mode }1
\neq
\text{natural affine arithmetic main }\mathfrak S(A,B,C),
\qquad
\mathfrak S(A,B,C)>33/32.
}
\]

Hence improving the positive two-prime Selberg/Hardy--Littlewood local analysis cannot itself manufacture the missing logarithm; the natural arithmetic main remains at full scale. The next theorem must retain the exact physical sign/root-number coefficient long enough either to cancel/compensate that main, or to subtract it exactly and then prove a genuinely singular-series-centered covariance saving.

No such theorem is proved here. **Goldbach remains OPEN.**
