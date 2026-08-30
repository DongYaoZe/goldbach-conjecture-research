# G435 PROVISIONAL — blind reopened-Baker later-U1 upper-collar audit

Date: 2026-08-30
Durable child: `goldbach-g435-260830`

**BLIND FREEZE.** This file was written before reading `outputs/G428/*` or Route180, exactly as required by `tasks/G435.md`.

## Provisional verdict

**PASS, with an important proof-level correction to how Baker is reopened. Goldbach remains OPEN.**

The later-U1 upper collar can be attacked by reopening Baker 2012 below Theorem 2 even when the selected prime length `P` exceeds the physical modulus scale `Q=N^(1/2)`. One must **not** quote Theorem 2 outside its stated `Q^(1/2)<=P<=2Q` range. Instead:

1. Type II is rebuilt directly from Baker Lemmas 9–10 after absorbing the complete signed residual into the shorter Heath–Brown factor, as in the hostile-certified Route173 mechanism;
2. Type I Case 1 is rebuilt from the full incomplete reciprocal estimate (Fouvry–Shparlinski Lemma 2.1), retaining the complete-period term that Baker could suppress under `P<=2Q`;
3. Type I Case 2 is checked literally and is in fact **empty whenever `P>Q`**; when it is nonempty, it automatically lies in the source-safe regime and its extra term is weaker than the Case-1 boundary.

The exact reopened fixed-margin Baker window is

\[
\boxed{
5\beta-\frac94<\tau<3-\frac92\beta.
}
\tag{P1}
\]

It is nonempty exactly for

\[
\boxed{\beta<\frac{21}{38}.}
\tag{P2}
\]

Thus the claimed ceiling `21/38` does **not** move.

Intersecting (P1) with the hostile-certified Route175 later-U1 upper collar gives the crossover

\[
\boxed{\beta=\frac{23}{42},}
\tag{P3}
\]

where the Baker upper line meets the first-band U1 endpoint `d=6 beta-11/4`. Thus the claimed crossover `23/42` also does **not** move.

All statements are strict/fixed-margin theorem statements. Equality collars remain open.

---

## 1. Inputs read before this blind freeze

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G435.md`;
- `synthesis/PARENT_ROUTE_173_hostile_certified_Baker_residual_one_medium_closure.md`;
- `synthesis/PARENT_ROUTE_175_hostile_certified_later_U1_FS27.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `outputs/G381/RESULT.md` and `TRACE.md` for the certified smooth-weight/material-frequency interface;
- `outputs/G404/RESULT.md` for the already-hostile-certified Baker residual-absorption lemma;
- `outputs/G405/RESULT.md` for the whole-U1 selector/descent interface underlying Route175;
- primary Baker 2012 text, cached at `outputs/G206/sources/baker_2012.txt`;
- primary Fouvry–Shparlinski 2011 text, cached at `outputs/G381/fouvry_shparlinski_2011.txt`.

Explicitly **not read before this freeze**:

- `outputs/G428/*`;
- any Route180 synthesis file.

Source hashes:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- task G435: `ede82a3953325ce70509184c9523f6790886e8ce9ef1b881f1f9471abf3398af`;
- Route173: `efc84aee443c92f96350235221ea61a8975b6a7d2118f3ad29577d3a72c669e4`;
- Route175: `e4ed9acf6b2355444889157f7f4c0232aa3b16080db046014926afd7b5c58303`;
- Route125: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`;
- G381 RESULT: `c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9`;
- G404 RESULT: `e98baa3c356c1f12d04ddee55d85791d1093c6ad2d0dcae4e1ed76daa24364e0`;
- G405 RESULT: `6d97e59f48637a6479c250d27efaa7d4f1a3fcb05c8d910081a03321ccd3877f`;
- Baker text: `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`;
- FS text: `4f95dcf7284f77c7a7b933b9520500f1d08e3d661b300b6f1ed8dd03eea6d578`.

---

## 2. Geometry to be attacked

At the reduced primitive-squarefree later-U1 root,

\[
Q=N^{1/2},\qquad u=pr\asymp N^\beta,
\qquad P=N^\tau,\qquad R=N^{\beta-\tau}.
\]

Route175 leaves an upper collar beginning at

\[
h:=1-\beta.
\]

For

\[
\frac{13}{24}<\beta<\frac{11}{20},
\]

the U1 fiber range is

\[
b\le\tau\le d,
\qquad
b=\frac32-2\beta,
\qquad
d=6\beta-\frac{11}{4},
\]

and Route175 deletes `tau<h`, leaving

\[
\boxed{h\le\tau\le d.}
\tag{P4}
\]

For

\[
\frac{11}{20}<\beta<\frac{7}{12},
\]

the later upper collar is

\[
\boxed{h\le\tau\le\beta.}
\tag{P5}
\]

The present task concerns this upper collar, especially the region where `tau>1/2`, hence `P>Q`.

---

## 3. Primary Baker source: what may and may not be reused

Primary source:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372.

### 3.1 Theorem 2 itself cannot be extrapolated

Baker Section 3 begins with the explicit standing hypothesis

\[
Q^{1/2}\le x\le2Q.
\]

Theorem 2 then yields

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
Q^{11/10}x^{4/5}+Qx^{11/12}
\]

up to `Q^epsilon`.

For G435, `x=P`. If `tau>1/2`, then `P>Q`, and eventually `P` may exceed `2Q`; therefore citing Theorem 2 as a black box is illegal.

The proof ingredients below Theorem 2, however, have broader literal interfaces.

### 3.2 Heath–Brown blocks

Baker equations (2.24)–(2.25), printed pp.361–362, use Heath–Brown's identity with `lambda=1/3`.

The Type-II blocks may be arranged as

\[
p=mn,\qquad M_0N_0\asymp P,\qquad
P^{1/2}\lesssim N_0\lesssim P^{2/3},\qquad M_0\le N_0.
\tag{P6}
\]

Writing

\[
N_0=N^\eta
\]

gives

\[
\boxed{\frac\tau2\le\eta\le\frac{2\tau}{3}.}
\tag{P7}
\]

For Type I the theorem-facing long factor satisfies the usual HB endpoint

\[
N_0\gtrsim P^{2/3}.
\tag{P8}
\]

This endpoint is decisive for the literal Case-1/Case-2 audit below.

### 3.3 Lemmas 9–10

Baker Lemma 9, printed p.363, applies to a reciprocal bilinear block whenever **each theorem-facing factor is at most the modulus**. Baker Lemma 10 averages the reciprocal fourth-energy quantity `J_K(q)` over `q~Q`.

Combining Lemmas 9–10 directly with Hölder gives, for `U,V<=Q`,

\[
\boxed{
Q^{9/8}(UV)^{3/4}
+Q U^{3/4}V
+Q UV^{3/4}
+Q^{7/8}UV
}
\tag{P9}
\]

up to `N^{o(1)}`. This is the exact pre-envelope form needed beyond the stated Theorem-2 range.

---

## 4. Type II with complete signed residual absorption

Keep the complete signed residual `kappa(r)` until theorem use. In a Type-II HB block, absorb it into the shorter HB variable:

\[
\boxed{u=rm,\qquad U=RM_0,\qquad V=N_0.}
\tag{P10}
\]

Then

\[
UV=RP=N^\beta.
\]

The new coefficient is

\[
c_u=\sum_{rm=u}\kappa(r)a_m\,\omega(r,m),
\]

where `omega` denotes the already-certified one-variable/tensor pieces of the Route125 analytic weight. Since `|kappa(r)|<=tau(r)` and the HB coefficient `a_m` is divisor-bounded,

\[
\boxed{|c_u|\le u^{o(1)}.}
\tag{P11}
\]

Thus there is no lost residual family and no coefficient-norm explosion.

From (P7),

\[
V=N^\eta,\qquad U=N^{\beta-\eta}.
\]

Substitution into (P9) gives the four physical exponents

\[
E_A=\frac9{16}+\frac{3\beta}{4},
\tag{P12A}
\]

\[
E_B(\eta)=\frac12+\frac{3\beta}{4}+\frac\eta4,
\tag{P12B}
\]

\[
E_C(\eta)=\frac12+\beta-\frac\eta4,
\tag{P12C}
\]

\[
E_D=\frac7{16}+\beta.
\tag{P12D}
\]

Using the hostile endpoints in (P7),

\[
E_B\le\frac12+\frac{3\beta}{4}+\frac\tau6,
\]

so `E_B<1` requires

\[
\boxed{\tau<3-\frac92\beta.}
\tag{P13}
\]

Similarly

\[
E_C\le\frac12+\beta-\frac\tau8,
\]

so

\[
\tau>8\beta-4.
\tag{P14}
\]

The remaining terms require only

\[
\beta<\frac7{12}
\quad\text{and}\quad
\beta<\frac9{16}.
\tag{P15}
\]

The eventual G435 beta range lies below `21/38<9/16`, so (P15) is automatic.

### 4.1 Literal Lemma-9 lengths even when P>Q

The full prime length `P` need not be at most `Q`. Only `U` and `V` in (P10) must be at most the active modulus.

For `V`,

\[
\eta\le\frac{2\tau}{3}<\frac12
\]

throughout the final window.

For `U`, the hostile endpoint is

\[
\beta-\frac\tau2.
\]

The final Type-I lower line will be

\[
\tau>5\beta-\frac94.
\]

Therefore

\[
\beta-\frac\tau2
<\frac98-\frac{3\beta}{2}
<\frac5{16}<\frac12
\]

as soon as `beta>13/24`.

Hence

\[
\boxed{U,V<Q}
\tag{P16}
\]

with a large fixed power margin. This is why the reopened Type-II argument is legal even on cells with `P>Q`.

---

## 5. Type I: the hidden P<=2Q use and its repair

Baker's proof of Theorem 2 splits Type I at

\[
N_0>Q^{2/5}P^{1/5}
\tag{P17}
\]

(Case 1) versus

\[
P^{2/3}\lesssim N_0\le Q^{2/5}P^{1/5}
\tag{P18}
\]

(Case 2).

### 5.1 Case 1: keep the complete-period term

Baker cites the standard incomplete reciprocal estimate. The primary Fouvry–Shparlinski Lemma 2.1, printed p.292, is valid for arbitrary interval length and contains both

- a complete-period contribution of size essentially `N_0/q`, and
- a square-root remainder of size `q^(1/2+o(1))`

for primitive numerator.

Under Baker's original `P<=2Q`, the complete-period contribution can be hidden in the `q^(1/2)` remainder. When `P>Q`, that simplification must not be copied blindly.

For one Type-I block, summing first over the short HB factor gives instead

\[
\sum_{q\sim Q}|S_I(q,a)|
\ll N^{o(1)}
\left[
P+\frac{Q^{3/2}P}{N_0}
\right].
\tag{P19}
\]

Case 1 (P17) turns the second term into

\[
Q^{11/10}P^{4/5}.
\]

Restoring the residual `r` absolutely therefore gives

\[
\boxed{
PR+Q^{11/10}P^{4/5}R.
}
\tag{P20}
\]

The new complete-period term is simply

\[
PR=N^\beta=o(N)
\]

for every beta in the project range. It is not a new obstruction.

The critical Type-I exponent is

\[
E_{I,1}
=\frac{11}{20}+\beta-\frac\tau5,
\]

hence

\[
\boxed{\tau>5\beta-\frac94.}
\tag{P21}
\]

### 5.2 Case 2 is impossible when P>Q

A nonempty Case 2 requires the HB lower endpoint in (P18) not exceed the case threshold:

\[
P^{2/3}\lesssim Q^{2/5}P^{1/5}.
\]

Ignoring harmless fixed constants, this means

\[
P^{7/15}\lesssim Q^{2/5},
\]

or

\[
\boxed{P\lesssim Q^{6/7}.}
\tag{P22}
\]

Therefore if `P>Q`, Case 2 is automatically empty. This is the literal Case-1/Case-2 answer requested by the task.

When Case 2 is nonempty, it lies strictly inside `P<Q`, so Baker's original source-length simplifications are legal. The extra pre-envelope term is

\[
Q^{9/8}P^{3/4}R,
\]

with exponent

\[
E_{I,2}=\frac9{16}+\beta-\frac\tau4<1
\iff
\tau>4\beta-\frac74.
\tag{P23}
\]

For every `beta>1/2`, (P21) is strictly stronger:

\[
\left(5\beta-\frac94\right)
-\left(4\beta-\frac74\right)
=\beta-\frac12>0.
\]

Thus Case 2 never changes the G435 lower boundary.

---

## 6. Exact reopened-Baker window

Collecting the independent inequalities:

- Type-I critical lower line: `tau>5beta-9/4`;
- Type-II critical upper line: `tau<3-9beta/2`;
- Type-II companion lower line: `tau>8beta-4`;
- Lemma-9 factor lengths;
- prime-power and trivial complete-period errors.

On `beta<7/12`, the Type-I lower line dominates the Type-II companion lower line because

\[
\left(5\beta-\frac94\right)-(8\beta-4)
=\frac74-3\beta>0.
\]

It also dominates the `U<Q` length condition `tau>2beta-1` and the prime-power condition.

Hence the exact fixed-margin theorem window reduces to

\[
\boxed{
5\beta-\frac94<\tau<3-\frac92\beta.
}
\tag{P24}
\]

This interval is nonempty exactly when

\[
5\beta-\frac94<3-\frac92\beta,
\]

i.e.

\[
\boxed{\beta<\frac{21}{38}.}
\tag{P25}
\]

At the limiting ceiling,

\[
\beta=\frac{21}{38},
\qquad
\tau=\frac{39}{76},
\]

and both critical exponents equal `1`; no fixed power saving remains. Therefore `21/38` is a strict ceiling, not an included endpoint.

---

## 7. Exact intersection with the Route175 upper U1 collar

Define

\[
L_B:=5\beta-\frac94,
\qquad
U_B:=3-\frac92\beta.
\]

For every `beta>13/24`,

\[
L_B>h=1-\beta,
\]

with equality only at `beta=13/24`.

### 7.1 First later-U1 band: 13/24<beta<11/20

The Route175 upper collar is `[h,d]` where

\[
d=6\beta-\frac{11}{4}.
\]

The Baker upper line meets `d` when

\[
3-\frac92\beta=6\beta-\frac{11}{4},
\]

namely

\[
\boxed{\beta=\frac{23}{42}.}
\tag{P26}
\]

Thus:

#### 13/24<beta<23/42

Here `d<U_B`. Baker deletes, with fixed margin at the lower theorem line,

\[
\boxed{L_B<\tau\le d.}
\tag{P27}
\]

The only upper-collar survivor is the thin lower strip

\[
\boxed{h\le\tau\le L_B}
\]

with the equality line `tau=L_B` itself still a theorem collar.

#### beta=23/42

Here `U_B=d=15/28`. The endpoint has zero Baker margin, so only

\[
\boxed{L_B<\tau<d}
\]

is deleted. The equality point `tau=d` remains.

#### 23/42<beta<11/20

Here `U_B<d`. Baker deletes

\[
\boxed{L_B<\tau<U_B,}
\tag{P28}
\]

leaving two upper-collar pieces

\[
[h,L_B]\cup[U_B,d]
\]

with theorem equality lines retained.

### 7.2 Second later-U1 band: 11/20<beta<21/38

The Route175 upper collar is `[h,beta]`. Baker again deletes

\[
\boxed{L_B<\tau<U_B,}
\tag{P29}
\]

leaving

\[
\boxed{[h,L_B]\cup[U_B,\beta].}
\tag{P30}
\]

At `beta=21/38`, `L_B=U_B=39/76`, so the open deletion interval collapses.

This proves independently that both project landmarks requested in the task remain exactly

\[
\boxed{\beta_{\rm cross}=23/42,
\qquad \beta_{\rm ceiling}=21/38.}
\]

---

## 8. P>Q is genuinely used, not merely formal

The lower Baker line crosses `tau=1/2` at

\[
5\beta-\frac94=\frac12
\iff
\boxed{\beta=\frac{11}{20}.}
\]

Therefore:

- for `13/24<beta<11/20`, the Baker deletion can straddle the old `P=Q` line;
- for `11/20<beta<21/38`, **every point of the reopened Baker window has `tau>1/2`, hence `P>Q`**.

So the reopening is essential for the second band; it is not a cosmetic reformulation of Baker Theorem 2.

---

## 9. Selector, smooth weights, frequency family, and residual bookkeeping

### 9.1 Whole-U1 selector

Route175/G405 certifies that a U1 fiber has a unique upper prime. On a selected Baker-good prime dyadic cell the exact whole-fiber selector has weight `1` on the genuine prime term. Therefore the selector is discharged **before** extending the prime sum to a `Lambda` sum.

No `omega(u)` multiplicity is restored and no residual tag is lost.

### 9.2 Smooth Route125 weights

The exact post-Poisson Route125 amplitude has polylogarithmically controlled derivatives on every fixed-margin central/macroscopic cell. Use the already-certified smooth tensor/Mellin separation before HB grouping. After `u=rm`, twists and one-variable pieces remain divisor-bounded in the merged coefficient; for example `m^{it}=(u/r)^{it}` is absorbed into the `u` coefficient together with the residual factor.

Thus the coefficient bound (P11) survives the exact smooth weight.

### 9.3 Full material-frequency restoration

At the primitive root the Route125 Poisson prefactor and material frequency length satisfy

\[
\frac{F}{Q}\cdot H\asymp1,
\qquad H\asymp Q/F=N^{\beta-1/2+o(1)}.
\]

As in the G381-certified interface, material frequencies through `HN^eta` cost only `N^eta`, chosen below the fixed exponent margin, while the remaining Fourier tail is arbitrary-power small.

No frequency family is omitted.

---

## 10. Prime powers

To use Heath–Brown's identity, extend the genuine prime sum to a `Lambda` sum and subtract proper prime powers.

The prime-power support has cardinality `P^(1/2+o(1))`. Restoring the complete `q` and signed residual families trivially gives

\[
QRP^{1/2}N^{o(1)},
\]

with exponent

\[
E_{pp}=\frac12+\beta-\frac\tau2.
\]

The later upper collar already has `tau>=1-beta`, so

\[
E_{pp}\le\frac{3\beta}{2}<1
\]

throughout `beta<21/38`. Proper prime powers are therefore harmless.

---

## 11. Arbitrary numerator descent

Let

\[
D=(K_j,q)=N^{\lambda+o(1)},
\qquad q=Dq',
\]

so the reciprocal numerator is primitive modulo `q'`.

### 11.1 Source-good descended layers

If the two Type-II theorem-facing factors `U,V` remain at most `q'`, apply the same Lemmas 9–10 to the descended modulus family. Every positive power of the modulus length improves relative to the primitive layer. Type I Case 1 remains valid for arbitrary interval length because FS Lemma 2.1 already includes complete periods. Type I Case 2, if nonempty, automatically forces `P<q'` strongly enough for its theorem factors to be legal.

Thus no condition `P<=q'` is required.

### 11.2 Source-bad descended layers

Suppose instead

\[
q'<\max(U,V).
\]

On the reopened Baker window both theorem-facing Type-II factors satisfy

\[
U,V\le N^{1-\beta-o(1)}.
\]

Indeed `V<=N^(2tau/3)` is much shorter, while

\[
U\le N^{\beta-\tau/2}
<N^{\beta-(5\beta-9/4)/2}
=N^{9/8-3\beta/2}
\le N^{1-\beta-o(1)}
\]

for the present beta range.

Hence source failure implies

\[
\lambda>\beta-\frac12+o(1).
\]

Now bound the complete descended `q',p,r` family trivially:

\[
(Q/D)PRN^{o(1)}
=N^{1/2-\lambda+\beta+o(1)}
=o(N).
\]

So deep numerator descent is power-saving and creates no new beta/tau collar.

The fixed even Goldbach target is never averaged.

---

## 12. Equality collars and exact classification

Every analytic inequality used above must have a fixed positive exponent margin. Consequently the following are **not** included:

- `tau=L_B`;
- `tau=U_B`;
- `beta=21/38`;
- the first-band endpoint `tau=d` at exactly `beta=23/42` where `d=U_B`;
- any other anatomy boundary unless a separate certified route covers it.

Finite exact-rational checks performed before this freeze verified:

\[
L_B(13/24)=h(13/24)=11/24,
\]

\[
U_B(23/42)=d(23/42)=15/28,
\]

\[
L_B(11/20)=1/2,
\]

\[
L_B(21/38)=U_B(21/38)=39/76.
\]

They also verified that the Type-I lower line dominates the Case-2, Type-II companion-lower, length, and prime-power lower constraints throughout the claimed beta range.

## Blind provisional classification

\[
\boxed{\textbf{PASS}}
\]

with the explicit proof correction that the extension is a **reopened proof below Baker Theorem 2**, not an extrapolation of Theorem 2 itself. The hidden `P<=2Q` use in Type-I incomplete sums must retain a harmless complete-period `PR` term, and `P>Q` makes Baker Type-I Case 2 empty rather than invalid.

No claim of complete H5 deletion is made. Goldbach remains **OPEN**.
