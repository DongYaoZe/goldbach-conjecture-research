# G725 RESULT — unsplit U1 Stage-A/Stage-B recombination before singular-series separation

Date: 2026-08-31  
Durable child: `goldbach-g725-260831`  
Logical session: `s_1a421d8661e3d87313dab908`

## Executive verdict

**STRUCTURAL POSITIVE / ANALYTIC NEGATIVE.** G725 finds an exact and useful architecture invariant, but no new fixed-log estimate.

The high-risk pivot is legitimate: on the nonzero-shift U1 affine packet one does **not** logically have to prove Stage A and Stage B separately. One may instead attack their exact unsplit sum directly before singular-series separation. However, the apparent Stage-A/Stage-B cancellation is not itself a new source of arithmetic saving. It is an exact centering identity which returns the already-existing principal-centered physical covariance.

For every legal cell `omega`, with exact physical signed/complex coefficient `W_omega`, exact affine prime-pair incidence `I_omega`, matching conditioned uniform model `V_{E,omega}`, and any auxiliary centering multiplier `M_omega`, one has the cellwise identity

\[
\boxed{
W_\omega(M_\omega-1)V_{E,\omega}
+
W_\omega(I_\omega-M_\omega V_{E,\omega})
=
W_\omega(I_\omega-V_{E,\omega}).
}
\tag{725.1}
\]

Taking `M_omega=S_{E,omega}` is exactly Route342. Thus

\[
\boxed{
\mathcal M_{arith}^{E}+\mathcal R_{SS}^{E}
=
\mathcal U^{E}
:=
\sum_\omega W_\omega(I_\omega-V_{E,\omega}).
}
\tag{725.2}
\]

G725 calls (725.1) **centering-gauge invariance**: changing the inserted arithmetic model merely moves an equal and opposite term between “Stage A” and “Stage B”; it does not change the unsplit physical object.

This resolves the specific constant-projection question exactly. For a finite low-prime set `P`, write the affine singular product as

\[
\mathfrak S_{\mathcal P,\omega}
=
\mathfrak A_{\mathcal P}(c_\omega)
+F_{\mathcal P,\omega}^{\circ},
\]

where `A_P(c)` is the hostile-certified constant material projection and `F_P^circ` has zero **uniform primitive-residue** mean. Then, cellwise,

\[
\begin{aligned}
&\underbrace{(\mathfrak A_{\mathcal P}(c)-1)V}_{\text{Stage-A constant}}
+\underbrace{F_{\mathcal P}^{\circ}V}_{\text{Stage-A centered}}\\
&\qquad
+\underbrace{I-\mathfrak A_{\mathcal P}(c)V-F_{\mathcal P}^{\circ}V}_{\text{Stage B}}
=I-V.
\end{aligned}
\tag{725.3}
\]

More sharply,

\[
\boxed{
(\mathfrak A_{\mathcal P}(c)-1)V
-\mathfrak A_{\mathcal P}(c)V=-V,
}
\tag{725.4}
\]

while

\[
\boxed{F_{\mathcal P}^{\circ}V-F_{\mathcal P}^{\circ}V=0.}
\tag{725.5}
\]

So the constant material projection does **not** annihilate to a small remainder against Stage B. Its exact opposite copy restores the original uniform principal subtraction `-V`. The entire singular-series correction cancels because it was inserted and subtracted by hand as an exact bookkeeping device. No fifth logarithm is created.

This does nevertheless yield a parent-useful architectural alternative. Instead of proving both

\[
\mathcal M_{arith}^{E}\ll Q_0P L^{-4-\delta}
\quad\text{and}\quad
\mathcal R_{SS}^{E}\ll Q_0P L^{-4-\delta},
\]

one may seek the strictly weaker single theorem

\[
\boxed{
\mathcal U^{E}
=
\sum_\omega W_\omega(I_\omega-V_{E,\omega})
\ll Q_0P L^{-4-\delta}
}
\tag{725.6}
\]

for some fixed `delta>0`, uniformly at one fixed adversarial even `N`. This theorem would allow genuine cancellation between the arithmetic-main and centered-fluctuation pieces and would discharge both obligations on the same nonzero-shift packet without estimating them separately.

But (725.6) is not a new easy theorem. It is precisely the invariant pre-centering signed covariance that the project was already trying to control before the singular-series split. The exact character projector, the Stage-A phase-collapse audit, and the Stage-B positive-diagonal audits show that no existing algebraic manipulation supplies the missing logarithm:

- after exact incidence, the physical reciprocal pair phase collapses to the slow common factor `e(-Nk/(q_1q_2))`; there is no opposite fast Stage-A/Stage-B phase;
- centered local modes are orthogonal only for the **uniform CRT residue measure**, not for the actual signed physical measure `W_omega V_omega`; hence there is no exact Pythagorean/conditional-expectation identity forcing a favorable cross term;
- the original nonprincipal character identity already packages the unsplit covariance before singular-series centering, and subtracting the proportional zero shift produces the known indefinite off-zero quadratic form rather than a new positive norm;
- after a standard positive norm, Route330/335 and G707's exact product diagonal barriers return. Thus any benefit from (725.6) must be obtained by a genuinely signed joint theorem **before positivity**.

Accordingly G725 does **not** prove U1 equality or a fixed-log gain. It proves that the Stage-A/Stage-B split is a theorem-engineering choice, not a mathematical necessity, and that the only non-tautological version of the proposed cancellation pivot is the direct unsplit signed covariance theorem (725.6).

**U1 remains OPEN. Goldbach remains OPEN.**

---

## 1. Exact inherited nonzero-shift packet

Work at one fixed adversarial even `N` and one compact strict U1 equality cell. Put

\[
Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=N^{\beta-1/2},
\]

\[
R=H^2=N^{2\beta-1},
\qquad G=N^{3/2-2\beta},
\qquad RG=Q_0,
\qquad HRG=P,
\tag{725.7}
\]

with

\[
\frac9{16}<\beta<\frac7{12}.
\]

On the prime-residual component,

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime}.
\]

The exact nonzero-shift incidence is

\[
h_2q_1-h_1q_2=kn,
\qquad n\asymp P\text{ prime},
\qquad 0<|k|=O(1)
\tag{725.8}
\]

on the actual compact material packet. Exact material gcd descent gives

\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad(a_1,a_2)=1,
\qquad c=k/e\ne0,
\]

and

\[
a_2q_1-a_1q_2=cn.
\tag{725.9}
\]

Fixing the material/residual data and writing

\[
A=a_2r_1,
\qquad B=a_1r_2,
\qquad C=cn,
\]

gives

\[
Ap_1-Bp_2=C,
\qquad(A,B)=1,
\qquad(AB,C)=1.
\tag{725.10}
\]

The exact pre-positive physical coefficient remains jointly

\[
W_{12}
=c_{h_1}\overline{c_{h_2}}
\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)
\overline{w_n(h_2,r_2,p_2)},
\tag{725.11}
\]

with all one-count, smooth, gcd, target-dependent and reciprocity factors retained. On the prime-residual pair the Möbius product is `+1`; it is not credited as cancellation.

The zero-shift proportional Gram is a separate physical component and is **not** modified by G725. Everything below concerns the legally isolated nonzero-shift affine packet.

Classification: **hostile-certified project input / exact bookkeeping**.

---

## 2. Route342 as one choice of centering gauge

Let `I_omega` denote the exact weighted affine two-giant-prime incidence on a legal cell, and `V_{E,omega}` the matching flat uniform/archimedean principal model with exactly the same conditioned local-prime set `E`. Keep `W_omega` outside only as notation; if the physical weight does not tensor, all formulas mean the corresponding joint signed weighted volume.

Route342 inserts the conditioned singular series `S_{E,omega}` and writes

\[
I_\omega-V_{E,\omega}
=
(S_{E,\omega}-1)V_{E,\omega}
+
(I_\omega-S_{E,\omega}V_{E,\omega}).
\tag{725.12}
\]

The first term is Stage A and the second Stage B.

G725 observes that no property of the singular series is needed for this algebra. Let `M_omega` be **any** scalar/model multiplier. Then

\[
I_\omega-V_\omega
=(M_\omega-1)V_\omega
+(I_\omega-M_\omega V_\omega).
\tag{725.13}
\]

Multiplying by `W_omega` and summing proves (725.1)--(725.2).

### Gauge-change formula

If `M'_omega=M_omega+Delta_omega`, then

\[
\mathcal A[M']-\mathcal A[M]
=\sum_\omega W_\omega\Delta_\omega V_\omega,
\]

while

\[
\mathcal B[M']-\mathcal B[M]
=-\sum_\omega W_\omega\Delta_\omega V_\omega.
\tag{725.14}
\]

Thus the total is invariant:

\[
\boxed{\mathcal A[M']+\mathcal B[M']
=\mathcal A[M]+\mathcal B[M].}
\tag{725.15}
\]

This is what G725 calls **centering-gauge invariance**.

The terminology is only organizational. The mathematical content is the exact identity (725.14): an inserted model cannot create physical cancellation by itself because its contribution is copied with the opposite sign into the complementary remainder.

Classification: **new proved algebraic lemma / exact**.

---

## 3. Exact fate of the constant material projection

For a finite set `P` of unconditioned odd low primes, hostile-certified Route359 gives

\[
\boxed{
\mathfrak A_{\mathcal P}(c)
=2
\prod_{\substack{\ell\in\mathcal P\\\ell\mid c}}
\frac\ell{\ell-1}
\prod_{\substack{\ell\in\mathcal P\\\ell\nmid c}}
\frac{\ell^2}{\ell^2-1}.
}
\tag{725.16}
\]

Write the finite singular product exactly as

\[
\mathfrak S_{\mathcal P,\omega}
=\mathfrak A_{\mathcal P}(c_\omega)
+F_{\mathcal P,\omega}^{\circ},
\tag{725.17}
\]

where `F_P^circ` has zero mean under the uniform primitive material residue measure for fixed `c`.

Stage A is

\[
(\mathfrak A_{\mathcal P}(c)-1)V
+F_{\mathcal P}^{\circ}V.
\tag{725.18}
\]

Stage B is

\[
I-\mathfrak A_{\mathcal P}(c)V-F_{\mathcal P}^{\circ}V.
\tag{725.19}
\]

Combining terms gives the two exact cancellations (725.4)--(725.5).

### Interpretation

The tempting statement

> “the Stage-A constant projection cancels against Stage B”

is algebraically true only in the following precise sense:

\[
+(\mathfrak A-1)V
\quad\text{and}\quad
-\mathfrak A V
\]

combine to `-V`.

They do **not** combine to zero and do not become smaller by a logarithm. The same-order arithmetic enhancement `A V` disappears, but what remains is the same-order uniform principal subtraction already present before arithmetic centering.

Meanwhile the nonconstant local part `+F^circ V` cancels its deliberately inserted copy `-F^circ V` exactly. After both cancellations one is simply back at `I-V`.

Thus the finite constant projection does not by itself furnish the desired signed gain. It identifies which part of the inserted model is being undone when one returns to the unsplit packet.

Classification: **proved exact algebra / direct answer to G725's constant-projection question**.

---

## 4. Why there is no exact local-mode orthogonality under the physical weight

A second possible hope is that the finite local projection behaves like a conditional expectation, so that Stage A and Stage B might be orthogonal and a variance identity could improve their joint estimate.

The project does **not** possess such an identity.

For `ell not dividing c`, the centered one-prime mode from Route359/G703 has zero mean under the **uniform primitive residue measure**. At `ell=3,c=1`, for example, the primitive domain has eight points. The local singular factor has uniform mean

\[
\frac98,
\]

and the centered values sum to exactly zero.

But zero uniform mean is not zero mean against an arbitrary physical signed weight. Weighting only the one-zero material states already gives a nonzero exact centered sum. `checker.py` records the rational example

\[
\boxed{\text{uniform centered sum}=0,
\qquad\text{weighted centered sum}=3/2.}
\tag{725.20}
\]

This example is not asserted to equal the actual U1 weight. Its role is logical: it disproves any **coefficient-uniform algebraic** claim that local centering automatically annihilates the physical weighted mode.

The actual `W_omega V_omega` contains material coefficients, one-count restrictions, smooth selectors and gcd data. No hostile-certified theorem says that this physical signed measure is exactly uniform on every finite CRT residue space. Consequently one cannot assert

\[
\langle\text{constant local mode},\text{centered physical fluctuation}\rangle=0
\]

or any Pythagorean law solely from the definition of `F_P^circ`.

Likewise, after squaring

\[
|\mathcal M_{arith}+\mathcal R_{SS}|^2,
\]

the cross term

\[
2\Re(\mathcal M_{arith}\overline{\mathcal R_{SS}})
\tag{725.21}
\]

has no algebraically fixed sign. It can be positive, negative or zero for generic complex data. A useful negative cross term would therefore itself be a new analytic theorem about the physical coefficient, not a consequence of centering.

Classification: **proved no-go for coefficient-uniform orthogonality; physical cancellation remains open**.

---

## 5. The exact character duality already sees the unsplit object

Before affine singular-series separation, the hostile-certified equality packet has a clean exact character coordinate. With the joint physical coefficient

\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\]

define

\[
T_n(\chi)
=\sum_{h,r,p}a_n(h,r,p)
\chi(h)\overline{\chi(rp)}.
\tag{725.22}
\]

Elementary character orthogonality gives

\[
\boxed{
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{1,2}a_{n,1}\overline{a_{n,2}}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}
-\frac1{n-1}
\right).
}
\tag{725.23}
\]

This identity is exact and precedes any singular-series main.

The congruent pairs split into the proportional zero shift and bounded nonzero shifts

\[
h_1r_2p_2-h_2r_1p_1=kn.
\]

Let `G_n` be the exact proportional Gram. Route330's exact off-zero principal-centered quadratic form is

\[
\boxed{
\mathfrak D_n
=
\mathfrak E_n^\circ
-
\left(1-\frac1{n-1}\right)\mathfrak G_n.
}
\tag{725.24}
\]

Algebraically, if `K_n` denotes the nonzero-shift congruent covariance and `All_n` all ordered pairs, then

\[
\mathfrak D_n
=K_n-rac1{n-1}(All_n-G_n).
\tag{725.25}
\]

Thus the project already had an exact dual description of the unsplit nonzero-shift principal-centered covariance. Inserting `S_E V_E` later does not create a new character mode or a new dual frequency. It only splits this physical object into an arithmetic model plus a centered remainder.

Route330/335 further hostile-certify the key chronology: `D_n` is indefinite, and converting it back to a coefficient-uniform positive Cauchy-compatible form restores the proportional/diagonal cost. G725 does not alter that conclusion.

Classification: (725.23)--(725.25) **elementary/project-certified exact identities**; no new positive estimate.

---

## 6. The reciprocal phase does not differentiate Stage A from Stage B

G706 proves that on the exact live incidence the two-copy reciprocal phases reduce to

\[
\boxed{
\Phi_{N,k}(q_1,q_2)
=e\!\left(-\frac{Nk}{q_1q_2}\right).
}
\tag{725.26}
\]

The hard-prime modular phase cancels exactly, and (725.26) has only `O_k(1)` variation on a dyadic `q_i~N^{1/2}` box.

For G725 the important observation is that the **same** physical coefficient `W_omega`, including this phase, multiplies both `I_omega` and every inserted model `M_omega V_omega`. Therefore Stage A and Stage B do not carry opposite high-frequency phases. Under recombination, (725.26) simply remains as a common slowly varying coefficient of

\[
I_\omega-V_\omega.
\]

The root-number chronology is likewise already spent in exact reassembly/unitary pairing. No new root-number sign emerges from undoing arithmetic centering.

Hence an unsplit theorem cannot obtain its fixed logarithm from a hidden relative phase between the two stages.

Classification: **exact consequence of G706 + gauge identity**.

---

## 7. What happens after positivity

The point of the G725 pivot is to delay positivity. Once a standard positive norm is taken, the known barriers reappear.

### Character-side positivity

Equation (725.23) is a positive nonprincipal character energy before the proportional zero shift is removed. Removing the exact proportional floor yields the indefinite form (725.24). Route330/335 prove that positive regularization sufficient for a coefficient-uniform Cauchy bound restores the lost energy cost. The algebraic subtraction does not control the original signed linear root-number packet by itself.

### Stage-B slope positivity

On the anisotropic affine equation

\[
Ap_1-Bp_2=cn,
\qquad A,B\asymp D=P/G,
\]
G707 proves that

\[
Ap=A'p'
\]
with `A,A'~D` and giant primes `p,p'~G` forces the exact diagonal

\[
A=A',\qquad p=p'.
\]

Thus a one-sided positive `L^2` dispersion over `(A,p)` contains no useful off-diagonal covariance.

### Circle Cauchy

The direct ternary circle method opens exactly

\[
A(p_1-p_1')=B(p_2-p_2'),
\]
so

\[
p_1-p_1'=Bt,
\qquad p_2-p_2'=At,
\qquad |t|\ll T=G^2/P.
\]

The power ledger is exactly critical:

\[
\sqrt P\,G\sqrt T=G^2.
\]

Therefore simply recombining Stage A and Stage B and then applying these positive methods does not create the missing logarithm. The possible advantage of (725.6) exists only if a theorem exploits the signed joint covariance **before** these positive placements.

Classification: **inherited hostile-certified barriers / exact consequence for the G725 architecture**.

---

## 8. A genuine architectural gain: one unsplit theorem may replace two separate estimates

Although no free cancellation is proved, the G725 pivot changes the logical target in a useful way.

The separated route asks for two estimates:

1. Stage A: signed smallness of
   \[
   \mathcal M_{arith}^{E}
   =\sum W(S_E-1)V_E;
   \]
2. Stage B: fixed-log local-distribution error
   \[
   \mathcal R_{SS}^{E}
   =\sum W(I-S_EV_E).
   \]

By triangle inequality these imply the unsplit bound.

But the converse is false: `M_arith` and `R_SS` can be individually large and cancel in their sum. Therefore a direct proof of (725.6) is **strictly weaker as a theorem obligation** than proving both separated estimates.

This is the real reason the G725 architecture remains worth pursuing. A future method that naturally sees the original signed covariance need not first identify and control the singular-series arithmetic main. It may prove the correct principal-centered result directly, provided it never silently replaces `I` by a conjectural Hardy--Littlewood main.

### Parent-safe unsplit successor theorem

For each fixed compact strict U1 nonzero-shift cell and each bounded nonzero `c`, prove for some fixed `delta>0`

\[
\boxed{
\left|
\sum_{\omega:c_\omega=c}
W_\omega
(\mathcal I_\omega-\mathcal V_{E,\omega})
\right|
\ll
Q_0P(\log N)^{-4-\delta}.
}
\tag{725.27}
\]

The conditioning in `V_E` must exactly match the already-spent local conditions. Because only `O(1)` bounded values of `c` occur, summing over `c` costs no fixed logarithm.

A theorem for the complete nonzero-shift family without freezing `c` is equally acceptable if it preserves the actual signed coefficient and one-count structure.

If (725.27) is proved directly from the physical packet, **no separate Stage-A estimate for `X_c` and no separate Stage-B singular-series-centered estimate are needed for that same packet**. The singular series may then be used only afterward to interpret where the cancellation came from.

This theorem does not address the separate `k=0` proportional Gram, nor does G725 claim that it automatically closes every other U1 prescribed-window component.

Classification: **new sharpened theorem architecture / open analytic target**.

---

## 9. No exact “conditional expectation” shortcut

One might try to make (725.27) easier by declaring `S_E V_E` to be the conditional expectation of `I` with respect to low-prime residue data. That would give a martingale/variance decomposition with orthogonal increments.

G725 rejects this as an unjustified step.

The singular series is an exact arithmetic **local-density model**. G674's finite local projector identity exactly counts allowed residue classes of the affine forms, but it does not state that the actual prime incidence with physical weights equals its conditional expectation on each residue sigma-algebra. Turning the local density into such an expectation is precisely a prime-distribution theorem.

In particular:

- the local factor can be computed exactly;
- its uniform residue projection can be computed exactly;
- its Euler/Ramanujan expansion can be written exactly;
- but the discrepancy between actual primes and that model is Stage B itself.

Therefore no exact law-of-total-variance identity is available which would force Stage-A/Stage-B cross cancellation. Any such theorem would amount to proving the missing local distribution estimate in another language.

Classification: **logical/theorem-interface no-go; no conjectural main is used as an identity**.

---

## 10. Exact diagnostics

`outputs/G725/checker.py` is dependency-free and checks:

1. 5,000 random complex instances of centering-gauge invariance (725.1), maximum numerical discrepancy below `1.3e-14`;
2. exact rational one-prime constant projection for several primes and both `ell|c` / `ell not|c` cases;
3. an exact `ell=3,c=1` example where a centered local mode has uniform mean zero but nonzero weighted mean;
4. exact rational recombination of the constant and centered Stage-A/Stage-B pieces in (725.3)--(725.5);
5. that the quadratic cross term between two arbitrary complex stage contributions has no forced sign.

Current final line:

`ALL G725 CHECKS PASSED`

These finite checks are diagnostic only. The promoted G725 claims are algebraic identities proved above.

---

## 11. Source and evidence classification

G725 imports **no external analytic theorem positively**. Therefore no new literature theorem requires a primary-source attachment in this child. All positive claims are exact algebra on frozen/hostile-certified project inputs plus elementary character orthogonality.

Frozen/project evidence used:

- Route253: hostile-certified equality centered-incidence structure;
- Route316: hostile-certified affine singular-series obstruction;
- Route330/335: hostile-certified positive-regularization and signed-linear barriers;
- Route342: hostile-certified exact arithmetic centering;
- Route359: hostile-certified constant material projection;
- Route360: hostile-certified Stage-B anisotropic geometry;
- G562 + blind G575: pre-centering character incidence and proportional zero shift;
- G674: exact arithmetic-centering/divisor-Ramanujan bookkeeping;
- G688 + strict-blind G703: constant projection;
- G689 + hostile G704: Stage-B geometry/source interface;
- G706: exact reciprocal phase collapse;
- G707: exact critical circle energy and positive slope-product diagonal.

Hashes are recorded in `SOURCE_MANIFEST.txt`.

At the time of the audit, G720 had only a frozen `PROVISIONAL.md` and no final `RESULT.md`; G725 did not use its mathematical claims as certified evidence. No G722/G723/G724/G726 result existed and none was used.

No Lean/lake command was run. No push was performed.

---

## 12. Claim ledger

| Claim | G725 status |
|---|---|
| Route342 Stage-A/Stage-B decomposition | **hostile-certified input** |
| centering-gauge invariance (725.1) | **PROVED exact algebra** |
| changing inserted model only transfers equal/opposite model mass between stages | **PROVED exact** |
| Stage-A constant projection cancels the Stage-B `-A_P V` to zero | **NO; exact remainder is `-V`** |
| centered local inserted model cancels on full recombination | **YES, exact tautological cancellation** |
| full singular-series model cancels on recombination | **YES, exact; returns `I-V`** |
| this cancellation alone gives a fixed logarithm | **NO** |
| finite centered local mode is orthogonal to arbitrary physical weight | **NO; coefficient-uniform claim refuted by exact finite example** |
| Stage-A/Stage-B quadratic cross term has forced favorable sign | **NO** |
| character orthogonality supplies an exact unsplit dual coordinate | **YES / inherited elementary identity** |
| singular-series recombination creates a new dual frequency | **NO** |
| G706 reciprocal phase supplies relative Stage-A/Stage-B oscillation | **NO; same slow phase multiplies both** |
| standard positive character/slope/circle norm benefits automatically from recombination | **NO; certified barriers reappear** |
| one direct unsplit theorem can replace separate Stage-A and Stage-B estimates on the same packet | **YES, exact logical implication** |
| unsplit theorem (725.27) proved | **OPEN** |
| nonzero-shift U1 equality closed | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 13. Parent-facing reusable statement

> **G725 unsplit-centering lemma and theorem target.** On the hostile-certified nonzero-shift U1 affine packet, for any inserted arithmetic model `M_omega` and the matching conditioned uniform principal volume `V_omega`, one has cellwise
> \[
> W_\omega(M_\omega-1)V_\omega+W_\omega(I_\omega-M_\omega V_\omega)=W_\omega(I_\omega-V_\omega).
> \]
> Hence the Route342 singular-series Stage-A/Stage-B split is a centering gauge: changing or refining the arithmetic main only transfers an equal and opposite model term between the two stages. In particular, with the finite constant material projection `A_P(c)` and centered mode `F_P^circ`, the Stage-A constant plus Stage-B constant equals `-V`, while the inserted centered modes cancel exactly; the full recombination is simply `I-V`. This is an exact cancellation but not an analytic saving. There is no coefficient-uniform orthogonality because `F_P^circ` is centered only under the uniform primitive CRT measure, not under the actual signed physical weight. The exact character projector already represents the same unsplit principal-centered covariance before singular-series separation, and the known positive-regularization / one-sided slope-diagonal barriers remain after positivity. Therefore the legitimate architecture pivot is to prove directly, before positivity, a fixed-log bound for the unsplit signed covariance
> \[
> \sum_{\omega:c_\omega=c}W_\omega(I_\omega-V_\omega),
> \]
> which is logically weaker than separately proving Stage A and Stage B and would allow genuine cross cancellation if a new signed theorem can see it. No such theorem is proved by G725.

**U1 remains OPEN. Goldbach remains OPEN.**
