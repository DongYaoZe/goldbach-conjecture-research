# G59 RESULT — 2025–26 bilinear Kloosterman theorems do **not** directly close the surviving j=2 Goldbach cell

Date: 2026-08-29  
Durable child: `goldbach-g59-260829`  
Logical session: `s_2c81a3a9908cccce560df2b9`

## Executive verdict

The hostile audit is **negative for direct insertion**, with one useful refinement of where a future theorem would have to act.

For the surviving balanced four-effective-factor / `j=2` model

\[
m_1,m_2\asymp x^{1/5},\qquad n_1,n_2\asymp x^{3/10},\qquad q=pr,\quad p,r\asymp x^{1/4},
\]

I find:

1. **Lichtman's two `theta` losses are genuinely different.** The MainProp factor `a^theta` is produced by the ABL/newform Fourier-coefficient factorization and is explicitly a **finite-place Hecke/Ramanujan loss**. The other term, schematically `(CS sqrt(R))^(2 theta)`, is the **exceptional-spectrum large-sieve loss**. In Lichtman's proof the finite-place factorization occurs before the regular/exceptional spectral split.

2. Therefore **replacing only the exceptional-spectrum large sieve by Pascadi/Blomer–Pascadi cannot make `nu=1/5` or `nu=3/10` legal.** Even deleting the exceptional-spectrum condition entirely leaves the active non-spectral and finite-place constraints unchanged.

3. There is a real formal insertion point **before** the finite-place `a^theta` is created: after Lichtman's Cauchy/reciprocity step, Poisson completion of the `b`-sum produces fixed-modulus bilinear Kloosterman sums. For the only relevant endpoint `nu=3/10`, their lengths are

\[
M_K\asymp x^{1/4},\qquad N_K\asymp x^{7/20},\qquad c\asymp x^{11/20}.
\]

Thus the Kloosterman modulus is **not** the original balanced semiprime `pr`; it is a new moving modulus of the form `c\sim n_1 r_2 s_0` (here, in the relevant `R=1` orientation, `c\sim n_1s_0`).

4. If one optimistically preserves the known factor `s_0\asymp x^{1/4}` of `c`, removes negligible rough squarefull/gcd exceptional sets, and applies Pascadi's factor-sensitive Theorem 7.1, the best per-fixed-`c` saving at `nu=3/10` is only

\[
\boxed{x^{-1/60+o(1)}}.
\]

Blomer–Pascadi's squarefree-sensitive Theorem 5.2 gives only `x^{-3/320+o(1)}` here, Theorem 5.7 only `x^{-1/80+o(1)}`, and its fully general Theorem 5.5 gives no power saving at these unequal lengths.

5. **Restoring the outer moving-modulus and Cauchy/Poisson factors kills the apparent gain.** The direct fixed-modulus strategy needs a relative saving `x^{-1/5+o(1)}` at the internal `W4` stage. Pascadi supplies `x^{-1/60}`. The resulting optimistic bound is

\[
W_{\rm off}\ll x^{23/15+o(1)},
\]

while Lichtman's required target is

\[
W_4\ll x^{27/20-o(1)}.
\]

The gap is still

\[
\boxed{x^{11/60+o(1)}}.
\]

Even **granting** the advertised same-size savings outside their actual hypotheses would not suffice: `c^{-1/12}` leaves a gap `x^{37/240}`, and `c^{-1/32}` leaves a gap `x^{117/640}`.

6. Pascadi's average-modulus Corollary 7.9 is **not a missing free `q`-average**. It averages over `c` divisible by one fixed large divisor `q`. Fixing the known factor `s_0` makes the theorem applicable in an optimistic model, but its best branch is again `x^{-1/60}`; restoring the `s_0` choices reproduces the same failure scale. The theorem does not average over the original moving balanced-semiprime modulus in the manner the Goldbach cell would require.

7. Consequently the 2025–26 theorems provide **no theorem-supported new power saving for the complete surviving j=2 cell** under a direct insertion into the existing Lichtman/ABL reduction. The strongest currently established cell-level estimate remains G58's all-gap bound

\[
\boxed{O\!\left(x(\log x)^{-8/5+o(1)}\right)},
\]

which misses Route006's local `o(x/log^2 x)` target by `log^{2/5}x`.

8. This is **not** a proof that the new Kloosterman technology is irrelevant to Goldbach. It identifies the missing interface: one needs a genuinely **moving-modulus / coupled** bilinear Kloosterman estimate (or a different pre-Cauchy reorganization) that retains cancellation across the `c`-family. A pointwise fixed-`c` theorem, even with the current best savings, is insufficient.

Goldbach remains open.

---

## 1. Exact MainProp windows and what creates each endpoint

Use Lichtman's Proposition `proposition:MainProp` with

\[
N=x^\nu,\qquad Q_i=x^{u_i},\qquad |a|\asymp x,
\]

and Lichtman's doubled Ramanujan exponent

\[
\theta=\frac7{32}.
\]

Ignoring the fixed source epsilon margins for one moment, its exponent conditions are

\[
\begin{aligned}
(A)&\quad u_1<\nu,\\
(B)&\quad 2\nu+u_2+2u_3<1,\\
(C)&\quad \theta+\nu+u_1+5u_2+2u_3<2,\\
(D)&\quad 2\theta(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3<2.
\end{aligned}
\]

The source-level theorem has `Q1<N/x^epsilon`, `N^2Q2Q3^2<x^(1-8epsilon)`, and `x^(2-15epsilon)` on the right in C/D. G58 already audited the resulting strict windows.

### 1.1 Put the balanced primes in `Q1,Q2`

Take

\[
(u_1,u_2,u_3)=\left(\frac14,\frac14,0\right).
\]

Then

- A: `nu>1/4`;
- B: `nu<3/8`;
- C: `nu<1/2-theta=9/32`;
- D: `nu<39/92`, hence non-limiting.

Thus the useful zero-slack window is

\[
\boxed{\frac14<\nu<\frac9{32}}.
\]

At source epsilon, G58 gives

\[
\boxed{\frac14+\epsilon<\nu<\frac9{32}-15\epsilon}
\]

for the Goldbach-sized residue normalization (with the usual freedom to take a smaller theorem epsilon to absorb harmless `x^{o(1)}` residue slack).

**Endpoint provenance:**

- lower endpoint `1/4`: **non-spectral dispersion geometry**, specifically `Q1<N/x^epsilon`;
- upper endpoint `9/32`: **finite-place `a^theta`**, condition C;
- exceptional-spectrum condition D is slack throughout the useful interval.

Therefore

- `nu=1/5` fails before any spectral issue because `1/4>1/5`;
- `nu=3/10` passes A/B/D but fails C by
  \[
  \frac3{10}-\frac9{32}=\frac3{160}.
  \]

This makes `nu=3/10` the only serious endpoint for a theorem that bypasses the finite-place step.

### 1.2 Put the balanced primes in `Q1,Q3`

Take

\[
(u_1,u_2,u_3)=\left(\frac14,0,\frac14\right).
\]

Then A requires `nu>1/4`, while B requires `nu<1/4`. At zero slack they touch only at `1/4`; the source epsilon makes the assignment empty.

This failure is entirely **non-spectral**.

### 1.3 Put the balanced primes in `Q2,Q3`

Take

\[
(u_1,u_2,u_3)=\left(0,\frac14,\frac14\right).
\]

Then

- A: `nu>0` (source: `nu>epsilon`);
- B: `nu<1/8`;
- C: `nu<1/4-theta=1/32`;
- D: `nu<4/23`, non-limiting.

Hence

\[
\boxed{0<\nu<\frac1{32}},
\]

or source-level `epsilon<nu<1/32-15epsilon`.

Again the active upper endpoint is **finite-place C**, not exceptional D.

Bundling both balanced primes into one MainProp slot also fails, as already audited in G58.

---

## 2. Why the `a^theta` loss is not an exceptional-spectrum loss

This distinction is explicit in Lichtman's primary TeX, not an interpretation imposed afterward.

### 2.1 The finite-place factor

In the discussion before the dispersion theorems, after Kuznetsov one encounters Fourier coefficients of the form

\[
\rho_{j,1/s}(an).
\]

Lichtman explains that the ABL/newform factorization needed to separate the residue factor `a` ultimately incurs a bound of `a^theta`; the accompanying footnote says this comes from bounding **Hecke eigenvalues at the finite places**.

The dedicated ABL factorization lemma has a factor schematically

\[
(an'')^{\theta/2}
\]

before one estimates the remaining spectral sum. Lichtman's `theta=7/32` is twice the common individual exceptional-parameter normalization `theta_j<=7/64` used in Pascadi/Blomer–Pascadi.

### 2.2 The exceptional-spectrum factor

Separately, Lichtman's DI-style spectral large sieve contributes a term of the shape

\[
(CS\sqrt R)^{2\theta}\times(\text{remaining size factors}).
\]

This is the genuine exceptional-spectrum loss.

In the proof, the ABL Fourier-coefficient factorization is made **before** the regular/exceptional spectral split. Thus improving only the exceptional basis average cannot retroactively remove the finite-place factor.

### 2.3 The two terms are still separate at the end

In the proof of `lemma:Factorable`, after restoring the coefficient norms, Lichtman obtains schematically

\[
\mathcal J^2
\ll x^\epsilon
\left[
 a^\theta xY
 + CBZ(C/Z)^{2\theta}
\right]Z(HS)^2F.
\]

The first term yields MainProp condition C;

\[
a^\theta NQ_1Q_2^5Q_3^2<x^{2-15\epsilon}.
\]

The second yields condition D;

\[
(NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\epsilon}.
\]

This source-level split is decisive for G59.

---

## 3. Replacing only the exceptional large sieve cannot rescue either j=2 endpoint

Make the strongest possible hypothetical assumption: replace Lichtman's exceptional-spectrum estimate by a perfect theorem that deletes condition D altogether.

The remaining slot geometry is still:

- `Q1,Q2`: `1/4<nu<9/32`, controlled by A and C;
- `Q1,Q3`: empty, controlled by A and B;
- `Q2,Q3`: `0<nu<1/32`, controlled by C.

Therefore

\[
\boxed{\nu=1/5\text{ remains impossible}},
\qquad
\boxed{\nu=3/10\text{ remains impossible}}.
\]

Blomer–Pascadi 2026 Theorem 1.6 is an improved exceptional-Maass large sieve. It is relevant to the **D-type** mechanism, but even a lossless transplantation would not address C. A literal transplantation into Lichtman's multi-parameter cusp/level average would in addition require its own bookkeeping; G59 does not need to settle that secondary interface because the stronger hypothetical “delete D entirely” already fails.

---

## 4. The actual pre-`a^theta` expression and the only plausible direct Kloosterman insertion

Lichtman's `lemma:Factorable` is the right place to look because it precedes the DI/ABL step that generates the finite-place loss.

After dispersion, reciprocity and a first simplification, the phase becomes

\[
e\!\left(
\frac{ahf\,\overline{r_1s_1n_2}}{n_1r_2s_2}
\right).
\]

After Cauchy, write

\[
B\asymp NR,\qquad C\asymp NRS.
\]

Lichtman's internal quantity is

\[
\mathcal W_4
=
\sum_b\sum_{(b,c)=1}g(b,c)
\sum_{f\sim F}
\left|
\sum_{s\sim S}\sum_{|h|\le H'}
\lambda_s'
 e\!\left(\frac{ahf\overline{bs}}c\right)
\right|^2.
\]

Expand the square and set

\[
z=s_1s_2,\qquad k=h_1s_1-h_2s_2,\qquad y=fk.
\]

For `k!=0`, the phase is

\[
e\!\left(\frac{ay\overline{zb}}c\right),
\]

with

\[
Z\asymp S^2,
\qquad
Y\ll x^{o(1)}\frac{NR^2S^3}{M}.
\]

Lichtman at this point invokes his DI12-type theorem, and the ABL finite-place factor appears downstream.

### 4.1 Poisson-complete `b` first

For a fixed `c,z,y`, a smooth completion gives schematically

\[
\sum_b g(b,c)e\!\left(\frac{A\bar b}{c}\right)
=
\frac1c\sum_m \widehat g_c(m/c)S(m,A;c),
\]

with dual length

\[
M_K\asymp\frac{C}{B}\asymp S.
\]

When `(az,c)=1`, Kloosterman scaling converts

\[
S(m,ay\bar z;c)
=
S((a\bar z)m,y;c),
\]

which is exactly the formal shape of the 2025–26 bilinear theorems.

This is the strongest legitimate “direct insertion before `a^theta`” candidate I found.

### 4.2 Gcd/unit issues do not save the route

Lichtman's combined `c` is not automatically coprime to the Goldbach residue `a`, because it contains an integer-side factor `n_1`. However, in the relevant rough-variable support one can optimistically discard `(a,n_1)>1` at an arbitrarily strong logarithmic cost: every prime divisor involved is at least the roughness threshold, while a fixed `a` has only very few such prime divisors. Likewise, the rough nonsquarefree subset can be discarded at arbitrary logarithmic cost.

Thus G59 grants the favorable reduction `(a,c)=1` and, where useful, squarefree `c`. The route still fails by a fixed power. The negative verdict therefore does not depend on a fragile gcd technicality.

---

## 5. Exact `nu=3/10` Kloosterman geometry

The only MainProp orientation that reaches the finite-place obstruction while passing the earlier conditions is

\[
Q=Q_1=x^{1/4},\qquad R=Q_3=1,\qquad S=Q_2=x^{1/4},
\]

with

\[
N=x^{3/10},\qquad M=x^{7/10}.
\]

Then

\[
\begin{aligned}
B&=NR=x^{3/10},\\
C&=NRS=x^{11/20},\\
Z&=S^2=x^{1/2},\\
F&=N/Q=x^{1/20},\\
H&\asymp QR^2S^2/M=x^{1/20},\\
Y&=NR^2S^3/M=x^{7/20},\\
M_K&=C/B=S=x^{1/4}.
\end{aligned}
\]

Thus the new fixed Kloosterman modulus is

\[
\boxed{c\asymp x^{11/20}},
\]

and the two bilinear lengths are

\[
\boxed{x^{1/4}\quad\text{and}\quad x^{7/20}}.
\]

They are not both `sqrt(c)=x^(11/40)`.

This already blocks a literal use of the headline `c^{-1/12}` or `c^{-1/32}` square-root-length statements.

---

## 6. What the 2025–26 fixed-modulus theorems actually give here

### 6.1 Pascadi 2511.08445v2

Pascadi's Theorem 7.1 gives, for fixed

\[
c=dd'e,\qquad d'\mid d,\qquad(d,e)=1,
\]

and `f` maximal with `f^2|cd`, the bilinear factor

\[
\left(
\frac{dM^3N}{c^3}
+
\frac{fM^2}{c^2}
+
\frac f{d^2}
\right)^{1/6}.
\]

In the favorable reconstruction of Lichtman's uncombined modulus at `nu=3/10`, take

\[
c=n_1s_0,\qquad s_0\asymp x^{1/4},
\]

with `n_1` restricted to its negligible-complement squarefree rough support. Then one may optimistically take

\[
d=f=s_0=x^{1/4}.
\]

Ordering the Kloosterman lengths as

\[
M=x^{7/20},\qquad N=x^{1/4},
\]

the three exponents inside the sixth root are

\[
-\frac1{10},\qquad -\frac3{20},\qquad -\frac14.
\]

Hence the factor is

\[
\boxed{x^{-1/60+o(1)}}.
\]

For comparison, at `nu=1/5` the same optimistic calculation would give `x^{-1/40}`, but the upstream condition `Q1<N/x^epsilon` is already false, so that endpoint never reaches this insertion in the existing reduction.

### 6.2 Blomer–Pascadi 2607.24311

At the same `nu=3/10` lengths:

- Theorem 5.2, granting squarefree `c`, gives best factor
  \[
  x^{-3/320+o(1)}.
  \]
- The fully general Theorem 5.5 has a positive term `x^{1/150}` in its `H(M,N,c)` envelope, so it gives **no power saving** here.
- Theorem 5.7, after the favorable orientation, gives
  \[
  x^{-1/80+o(1)}.
  \]

Thus among the directly applicable fixed-modulus bounds checked here, the optimistic Pascadi factor

\[
\boxed{x^{-1/60}}
\]

is strongest for the only relevant endpoint.

The exact rational arithmetic is preserved in `kloosterman_exponent_audit.py` and `.txt`.

---

## 7. Restoring every outer factor: the decisive failure

This is where a tempting “fixed modulus gives a power saving, therefore the Goldbach cell is solved” argument breaks.

Retain the signed coefficient in `y` before Lichtman's triangle inequality and write it as `B_{z,y}`. Lichtman's own multiplicity calculation gives

\[
\sum_{z,y}|B_{z,y}|^2
\ll x^{o(1)}(HS)^2F.
\]

At `nu=3/10`,

\[
\|B\|_2\ll x^{13/40+o(1)}.
\]

Therefore

\[
\sum_z\|B_z\|_2
\le Z^{1/2}\|B\|_2
\ll x^{23/40+o(1)}.
\]

The Poisson coefficient `c^{-1}\widehat g_c(m/c)` has `l2` norm

\[
\ll (B/C)^{1/2}x^{o(1)}.
\]

A fixed-`c` bilinear theorem with relative factor `x^{-\delta}` consequently costs, for each `c`,

\[
(BC)^{1/2}\|B_z\|_2x^{-\delta+o(1)}.
\]

But `c` is still moving through `c\asymp C=x^{11/20}`. Without a theorem that couples different moduli, one must sum these fixed-modulus estimates, giving

\[
\mathcal W_{\rm off}
\ll
x^{C+(B+C)/2+23/40-\delta+o(1)}
=
\boxed{x^{31/20-\delta+o(1)}}.
\]

Lichtman's `W4` target is

\[
N^2R^2S^3
=x^{27/20}.
\]

Hence a pointwise fixed-modulus insertion needs

\[
\boxed{\delta>\frac15}
\]

before epsilon margins.

### 7.1 Actual Pascadi saving

Take `delta=1/60`. Then

\[
\mathcal W_{\rm off}
\ll x^{31/20-1/60+o(1)}
=x^{23/15+o(1)}.
\]

The target gap is

\[
\frac{23}{15}-\frac{27}{20}
=\boxed{\frac{11}{60}}.
\]

### 7.2 Even the advertised same-size headline savings are far too small

The actual lengths are not same-size, but grant the stronger headline savings anyway.

Since `c=x^(11/20)`,

\[
c^{-1/12}=x^{-11/240},
\]

leaving target gap

\[
\frac15-\frac{11}{240}
=\boxed{\frac{37}{240}}.
\]

Similarly

\[
c^{-1/32}=x^{-11/640},
\]

leaving

\[
\frac15-\frac{11}{640}
=\boxed{\frac{117}{640}}.
\]

So the negative conclusion is not a delicate endpoint effect. A pointwise fixed-modulus theorem would need vastly more cancellation, or more importantly, one must avoid paying the full outer modulus family by coupling it analytically.

---

## 8. Pascadi's average-modulus corollary does not manufacture the required averaging

Pascadi Corollary 7.9 has the shape

\[
\sum_{\substack{c\sim C\\q\mid c}}
\left|
\sum_{m,n}\alpha_m(c)\beta_n(c)S(m,n;c)
\right|,
\]

where **one fixed `q`** is given a favorable factorization.

In the optimistic Goldbach mapping, fix the known modulus factor

\[
q=s_0\asymp x^{1/4},
\]

and average `c=n_1q\asymp x^{11/20}`. Put

\[
M=x^{7/20},\qquad N=x^{1/4},\qquad d=f=q=x^{1/4}.
\]

The two branches of Corollary 7.9 give respectively the factors

\[
x^{-1/60+o(1)}
\qquad\text{and}\qquad
x^{1/30+o(1)}.
\]

Thus the useful branch is exactly the same `x^{-1/60}` as before. After summing over the `s_0` choices, the full outer exponent is again

\[
\boxed{x^{23/15+o(1)}}.
\]

The corollary therefore does not supply a hidden average over the original balanced semiprime `pr`, nor a free cancellation over the varying large divisor itself.

This distinction is essential: **fixed modulus**, **moduli divisible by one fixed factor**, and **the moving Goldbach modulus family** are three different interfaces.

---

## 9. Why the original balanced semiprime cannot be substituted for the new Kloosterman modulus

The headline examples in Pascadi include `c=pq` with `p\asymp q`, and it is tempting to identify that `c` with the Goldbach modulus `pr`.

That identification is wrong in the actual Lichtman reduction.

The original semiprime factors enter the MainProp variables `Q1,Q2,Q3`. After dispersion, change of variables, Cauchy and combination, the Kloosterman denominator in the candidate pre-ABL sum is

\[
c=n_1r_2s_0,
\]

not `q_1q_2`.

In the relevant `(Q1,Q2)` orientation, `R=1`, so

\[
c=n_1s_0\asymp x^{11/20}.
\]

One original prime factor survives as the divisor `s_0`; the other original prime factor `Q1` has already been absorbed by the congruence/change-of-variable geometry and controls `F=N/Q1`. Thus the special theorem for a balanced two-prime fixed modulus is **not** directly the special theorem for the Goldbach semiprime modulus.

---

## 10. What happens at `nu=1/5`

For completeness, take the same `(Q1,Q2)` orientation with

\[
N=x^{1/5}.
\]

The prospective post-Poisson parameters would be

\[
c\asymp x^{9/20},\qquad M_K=x^{1/4},\qquad Y=x^{3/20}.
\]

The new fixed-modulus theorems can indeed show pointwise savings in this formal geometry; for example Pascadi gives `x^{-1/40}` and BP Theorem 5.7 gives an even larger `x^{-3/80}` factor.

But this does **not** produce a valid insertion into Lichtman's proof, because the proof reaches this stage only after the GeneralDispersion/MainProp requirement

\[
Q_1<N/x^\epsilon.
\]

Here

\[
Q_1=x^{1/4}>x^{1/5}=N.
\]

The other balanced slot assignments at `nu=1/5` fail the non-spectral B geometry. Hence `nu=1/5` is not a hidden rescue route.

---

## 11. Strongest theorem-supported cell bound after G59

Because the direct Kloosterman insertion fails the **internal** `W4` target by a fixed power, it does not yield a valid improved complete-cell estimate that can be appended to G58.

Therefore the strongest sourced estimate for the surviving all-gap four-factor cell remains

\[
\boxed{
E_{j=2,\,\mathrm{all-gap}}
\ll x(\log x)^{-8/5+o(1)}
}
\]

with Route037's current gap-sieve parameters and the two explicit logarithmic losses restored.

Route006 requires

\[
o(x/\log^2x).
\]

Thus the remaining cell-level shortfall is still

\[
\boxed{\log^{2/5}x}.
\]

No fixed power has been gained at the complete-cell level from a direct use of Pascadi 2025/26 or Blomer–Pascadi 2026.

---

## 12. The sharp new analytic target exposed by this audit

The pre-`a^theta` route is not structurally dead; it needs a theorem with the **correct moving-modulus interface**.

At the exact `nu=3/10` point, after retaining signed coefficients and Poisson-completing `b`, the desired object is schematically

\[
\sum_{z\sim x^{1/2}}
\sum_{c\sim x^{11/20}}
\left|
\sum_{m\sim x^{1/4}}
\sum_{y\sim x^{7/20}}
\alpha_{m,c}\,B_{z,y}\,
S(a\bar z m,y;c)
\right|,
\]

subject to

\[
\|\alpha_{\cdot,c}\|_2\ll x^{-1/8+o(1)},
\qquad
\sum_{z,y}|B_{z,y}|^2\ll x^{13/20+o(1)},
\]

plus the inherited roughness/coprimality and the known factorization `c=n_1s_0` in the relevant orientation.

A theorem used pointwise in `c` needs relative saving `x^{-1/5}`. If one first takes the best optimistic Pascadi pointwise gain `x^{-1/60}`, a genuinely coupled moving-`c` estimate still needs approximately

\[
\boxed{x^{-11/60+o(1)}}
\]

of additional aggregate saving to hit the existing `W4` target.

The realistic research direction is therefore **not** “insert `c^{-1/32}` into MainProp.” It is one of:

- prove a bilinear/trilinear Kloosterman theorem with averaging over the specific moving moduli `c=n_1s_0` and coefficients inherited from the dispersion step;
- reorganize before the Cauchy/triangle step so that the `c`-average survives into the new Kloosterman theorem;
- exploit the two Möbius signs or cross-HB-cell cancellation before absolute values;
- find a different pre-HB/switching architecture that never creates the finite-place `a^theta` factor.

Any such result would be genuinely new input beyond a direct black-box use of the cited 2025–26 theorems.

---

## 13. Classification table

| Claim | G59 verdict |
|---|---|
| MainProp high balanced window is `(1/4,9/32)` at zero slack | **verified** |
| high-window lower endpoint comes from exceptional spectrum | **refuted**; it is `Q1<N` |
| high-window upper endpoint comes from exceptional spectrum | **refuted**; it is finite-place `a^theta` |
| low balanced window is `(0,1/32)` at zero slack | **verified** |
| low-window upper endpoint is finite-place `a^theta` | **verified** |
| Lichtman `a^theta` is merely another notation for the exceptional large-sieve loss | **refuted by primary source** |
| improving/deleting condition D alone makes `nu=1/5` legal | **refuted** |
| improving/deleting condition D alone makes `nu=3/10` legal | **refuted** |
| there is no pre-`a^theta` Kloosterman insertion point at all | **refuted**; Poisson completion of `b` gives one |
| the fixed Kloosterman modulus there is the original `pr` | **refuted** |
| actual `nu=3/10` Kloosterman lengths are both `sqrt(c)` | **refuted**; they are `x^(1/4),x^(7/20)` with `c=x^(11/20)` |
| Pascadi factor-sensitive theorem gives some fixed-`c` saving there | **verified**, optimistically `x^-1/60` |
| BP general fixed-modulus Theorem 5.5 gives a power saving there | **refuted** at the exact lengths |
| BP squarefree/other unbalanced theorems help pointwise | **yes**, but less than Pascadi here |
| a fixed-`c` saving can be inserted and all outer factors ignored | **refuted** |
| required pointwise saving after restoring outer factors is only logarithmic | **refuted**; this direct route requires `x^-1/5` |
| advertised `c^-1/12` would suffice if granted | **refuted** |
| advertised `c^-1/32` would suffice if granted | **refuted** |
| Pascadi Cor. 7.9 supplies a free average over the moving Goldbach semiprime modulus | **refuted** |
| direct 2025–26 insertion closes the j=2 all-gap cell | **refuted** |
| strongest complete-cell estimate is improved beyond G58 | **no** |
| current surviving complete-cell bound | `x log^(-8/5+o(1))` |
| remaining Route006 logarithmic deficit | `log^(2/5)` |
| a new coupled moving-modulus theorem could still change the conclusion | **open / plausible research direction** |
| Goldbach conjecture | **open** |

---

## 14. Sources and reproducibility

Project material audited:

- `00_RESEARCH_PROTOCOL.md`
- Routes 006, 019, 020, 021, 022, 025, 032, 033, 036, 037
- G51, G52, G55, G56, G58 results/traces
- Lichtman primary source: `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`; project-recorded SHA-256 `A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`
- Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445v2, especially Theorems 1.2/7.1, Corollary 7.9, and exceptional-spectrum application
- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, especially Theorems 1.1, 1.6, 5.2, 5.5, 5.7

Task-local artifacts:

- `TRACE.md`
- `RESULT.md`
- `kloosterman_exponent_audit.py`
- `kloosterman_exponent_audit.txt`

No Lean/lake compilation was used. No push was performed.
