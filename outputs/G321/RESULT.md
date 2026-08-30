# G321 — Certified phase-diagram integrator

Date: 2026-08-30
Status: **exact integrator / negative coverage certificate with candidate overlays; Goldbach OPEN.**

## Verdict

The current hostile-certified parent machinery does **not** cover the full centered/ordinary master core.

The exact phase picture is:

1. **Ordinary giant-boundary sector:** hostile-certified Route115 deletes exactly the symmetric Baker polygon
   \[
   \frac{17}{33}<S\le T<\frac9{17},\qquad T+\frac{11}{12}S<1,
   \]
   and leaves the positive-area exterior
   \[
   \boxed{
   \frac{17}{33}<S\le T<\frac9{17},\qquad T+\frac{11}{12}S\ge1.
   }
   \tag{321.1}
   \]
   This exterior is the first certified ordinary gap.

2. **Centered two-Mobius sector:** after hostile-certified/corrected BV collars and endpoint deletion, the power-scale survivor remains a full two-dimensional transformed square, including highly unbalanced corners and the fixed small-slope atom. No hostile-certified route among the allowed inputs deletes a nonempty fixed-power subregion of that survivor.

3. **Candidate Route124:** its entire claimed endpoint polygon is already contained in the certified Route117 endpoint deletion, so it adds **zero new post-endpoint power-space coverage**.

4. **Candidate Route125:** it gives a genuine candidate **off-zero** region around the square-root core, with exact central inequality
   \[
   \boxed{14\min(\alpha,\beta)+19\max(\alpha,\beta)<17,}
   \tag{321.2}
   \]
   but its distinct Poisson zero mode is unresolved. Therefore Route125 does not yet delete any complete centered dyadic block.

5. **Candidate Route123:** it boundaryizes an actual first `log q` derivative coefficient onto the subpower one-toggle set `R<s_R(y)<=R^2`; it is not an original power-box deletion.

The first exact obstructions are therefore an ordinary Baker-exterior reciprocal-prime family, the centered fixed-target two-Mobius aggregate (including the q=1/b=2 atom under ordinary localization), and—inside the candidate Route125 off-zero polygon—the unresolved zero mode.

No hidden averaging over the Goldbach target `N` is used anywhere below.

---

## 1. Status gate: what is allowed to count as coverage

G321 uses only the following hostile-certified/hostile-corrected parent inputs as **certified** coverage:

- Route115 — hostile-certified Baker deletion in the ordinary giant-boundary sector;
- Route116 — hostile-certified reduction of centered nonboundary ordinary classes to one reflected prime-selector face;
- Route117 — hostile-corrected endpoint deletion plus transformed Type-I deletion;
- Route118 — hostile-certified selector compression, high-q tail deletion, and actual-modulus Type-I deletion;
- Route121 — hostile-certified q=1/core unification and localization-atom no-go.

Routes123, 124, 125 are shown only as **candidate overlays**, exactly as requested; each is pending an independent hostile duplicate.

Routes114, 119, 120, and 122 were read because they lie in the current synthesis neighborhood, but they are not promoted into certified coverage here. In particular, the ordinary exterior geometry below is rederived directly from Route115 rather than imported from Route119.

Route126 is used only as a synthesis/guardrail checklist, not as an independent theorem.

---

## 2. Ordinary master core: exact certified Baker coverage

Write
\[
T=\max(t_1,t_2),\qquad S=\min(t_1,t_2).
\]
The hostile-certified Route115 corridor is
\[
\frac{17}{33}<S\le T<\frac9{17}.
\tag{321.3}
\]
Its complete block deletion, including the correctly retained and estimated zero mode, is exactly
\[
\boxed{T+\frac{11}{12}S<1.}
\tag{321.4}
\]
The second Baker exponent
\[
E_2=T+\frac{11}{12}S
\tag{321.5}
\]
is the binding one throughout this narrow corridor; the first exponent
\[
E_1=\frac{11}{10}T+\frac45S
\]
is smaller there.

Hence the exact uncovered ordinary set is (321.1).

### Exact frontier points

The frontier `E_2=1` has the following exact intersections:

- diagonal `S=T`:
  \[
  \boxed{S=T=\frac{12}{23}};
  \tag{321.6}
  \]
- lower corridor edge `S=17/33`:
  \[
  \boxed{T=\frac{19}{36}};
  \tag{321.7}
  \]
- top diagonal `S=T=9/17` has
  \[
  E_2=\frac{23}{12}\frac9{17}=\frac{69}{68},
  \qquad E_2-1=\frac1{68}.
  \tag{321.8}
  \]

Thus the closure of the first uncovered ordinary corner has vertices
\[
\boxed{
\left(\frac{17}{33},\frac{19}{36}\right),
\left(\frac{17}{33},\frac9{17}\right),
\left(\frac9{17},\frac9{17}\right),
\left(\frac{12}{23},\frac{12}{23}\right).
}
\tag{321.9}
\]
The strict/open edges are inherited from Route115's theorem margins.

### Exact missing bound on an uncovered ordinary cell

For a fixed exponent box `(S,T)` with
\[
\Delta_{\rm ord}(S,T):=T+\frac{11}{12}S-1\ge0,
\tag{321.10}
\]
the current dominant Baker-scale term is `N^{1+Delta_ord+o(1)}` after the parent restoration ledger. To obtain a fixed power saving it is enough to replace that term by a bound gaining
\[
\boxed{N^{-\Delta_{\rm ord}(S,T)-\eta}}
\tag{321.11}
\]
for some `eta>0` on that fixed cell, after all small cofactors, gcd layers, frequencies, and dyadic families are restored.

On the frontier `Delta_ord=0`, any genuine fixed power gain suffices. Uniformly through the hardest top diagonal, one needs a gain strictly stronger than `N^{-1/68}`. Since there `Q=N^{9/17}`, the threshold gain `Q^{-1/36}` is exactly `N^{-1/68}`; an additional margin is required for a uniform power saving.

This is an exact theorem-interface statement, not a claim that such a bound is known.

---

## 3. Centered master core after certified BV collars and endpoints

Route116 reduces the centered nonboundary ordinary classes to the reflected selector face
\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N),
\tag{321.12}
\]
and Routes117/121 identify the same hard q=1 core in affine two-Mobius coordinates.

### 3.1 Original high-divisor coordinate

Route117 begins from
\[
\sum_b(\log b)\sum_a\mu(a)\mu(N-ab),
\]
with
\[
a>N^{1/2}L^{-B_0}.
\]
After certified endpoint deletion, both additive shares can be restricted to
\[
x=ab>N/L^C,\qquad y=N-ab>N/L^C.
\tag{321.13}
\]
Therefore at any fixed-power scale the additive complement has exponent `1`; every fixed exponent `gamma<1` lies inside an already deleted endpoint range.

If
\[
A=N^{\alpha},\qquad B=N^{u},
\]
then on the central product share
\[
\alpha+u=1+o(1),\qquad \alpha\ge\frac12,
\tag{321.14}
\]
so
\[
0\le u\le\frac12.
\]
Fixed/small slopes correspond to the edge `u=0`, not to a negligible exponent sector.

### 3.2 Exact transformed Route117 exponent square

Route117's legal proper-divisor transform writes the survivor in variables `(b,d,m)` with
\[
dm>N^{1/2}L^{-B_0},\qquad bd>N^{1/2}L^{-B_*},\qquad bdm\asymp N
\]
at central power scale.

Set
\[
u=\log_N b,\qquad v=\log_N d,\qquad w=\log_N m.
\]
Then the power-scale constraints are
\[
u+v+w=1,
\qquad v+w\ge\frac12,
\qquad u+v\ge\frac12.
\tag{321.15}
\]
Using `u+v+w=1`, these are exactly
\[
\boxed{0\le u\le\frac12,\qquad 0\le w\le\frac12,\qquad v=1-u-w\ge0.}
\tag{321.16}
\]
Thus the certified transformed survivor is a full square in `(u,w)` with closure vertices
\[
\boxed{
(0,0,1),\quad(1/2,0,1/2),\quad(0,1/2,1/2),\quad(1/2,1/2,0)
}
\tag{321.17}
\]
written as `(u,w,v)`.

This makes the hostile correction to the earlier “pure balanced Type II” picture completely explicit: large-`d`/fixed-`b,m` and other highly unbalanced corners remain.

No hostile-certified allowed route deletes a nonempty fixed-power subregion of (321.16) after these collars.

### 3.3 Selector q is not a power axis

Route118 gives
\[
q=1
\quad\text{or}\quad
R<q\le Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\tag{321.18}
\]
Therefore every surviving selector modulus has power exponent zero. The q-family is arithmetically important but does **not** create a positive-width exponent direction.

After the hostile-certified actual-modulus Type-I deletion, the exact global missing estimate is still
\[
\boxed{
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\d/(d,q)>\sqrt{N/q}/(\log(N/q))^B}}
\mu(d)\mu(m)\log k
=o(N/\log N).
}
\tag{321.19}
\]
This is the correct non-localized selector theorem interface.

---

## 4. Atom audit: ordinary localization does not shrink the centered gap

Route121 proves that on selector-retained shares the q>R correction terms vanish termwise. Since `c_R(q)=0` for `2<=q<=R`, an ordinary smooth q-localizer can isolate q=1.

If one also localizes the quotient to `k=2`, the fixed atom is
\[
\boxed{
-(\log2)
\sum_{N^{1/2}L^{-B}<d<N/2}
\mu(d)\mu(N/2-d)
1_{N/2-d\ \mathrm{odd}}.
}
\tag{321.20}
\]
Any localization-stable theorem strong enough to close the centered core must therefore imply
\[
\boxed{(321.20)=o(N/\log N).}
\tag{321.21}
\]
No certified input used by G321 supplies this every-target bound.

This does **not** rule out one specially weighted signed aggregate such as (321.19) that is not stable under isolating q=1/b=2. It only forbids counting ordinary localization or positive q/b norms as new coverage.

---

## 5. Candidate Route124 overlay: completely redundant after certified endpoints

Candidate Route124 uses
\[
A=N^\alpha,\qquad Y=N^\gamma,\qquad \alpha\ge\frac12
\]
and claims a complete dyadic deletion, including its zero mode, in
\[
11\alpha+2\gamma<6.
\tag{321.22}
\]
But from `alpha>=1/2`,
\[
\gamma<\frac{6-11/2}{2}=\frac14.
\tag{321.23}
\]
Every fixed `gamma<1` is already inside the hostile-certified Route117 endpoint deletion (321.13). Hence
\[
\boxed{\text{candidate Route124 contributes no new post-endpoint power box.}}
\tag{321.24}
\]
This is a coverage-redundancy statement only. Route124 remains a meaningful candidate transform and may matter in architectures where the earlier endpoint deletion is unavailable, but it must not be double-counted in the present master-core phase diagram.

---

## 6. Candidate Route125 overlay: exact off-zero polygon, but no complete block deletion

Candidate Route125 factorizes the **other additive share** after the logarithmic lift. Its factorization variable below is not the Route117 proper-divisor variable `m` from Section 3.2; the coordinates must not be identified termwise.

Write
\[
A=N^\alpha,\qquad M=N^\beta,
\]
where `A` is the original high divisor and `M` is the log-lift factor of the complementary share.

The candidate nonzero-frequency exponents are
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\tag{321.25}
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta).
\tag{321.26}
\]
For `alpha+beta<1` with fixed margin, the nonzero frequencies are rapidly negligible by smooth Poisson decay.

For `alpha+beta>=1`, put
\[
m_0=\min(\alpha,\beta),\qquad M_0=\max(\alpha,\beta).
\]
Then
\[
E_1<1
\iff
14m_0+19M_0<17.
\tag{321.27}
\]
Moreover, in this central region (321.27) automatically implies `E_2<1`. Indeed `m_0+M_0>=1` and (321.27) imply `M_0<3/5`; also
\[
E_2=\frac78m_0+M_0
<\frac{17-19M_0}{16}+M_0
=\frac{17}{16}-\frac{3M_0}{16}
\le\frac{31}{32}<1.
\tag{321.28}
\]
Thus the exact candidate central off-zero region is (321.2).

### First candidate off-zero frontier

In the half-plane `alpha>=1/2`, the first boundary has exact vertices
\[
\boxed{
\left(\frac12,\frac{10}{19}\right),
\left(\frac{17}{33},\frac{17}{33}\right),
\left(\frac35,\frac25\right).
}
\tag{321.29}
\]
At the square-root point
\[
(\alpha,\beta)=\left(\frac12,\frac12\right),
\qquad E_1=\frac{39}{40}.
\tag{321.30}
\]

### Why this is not certified/full coverage

Route125 explicitly leaves its Poisson zero mode unresolved. Therefore even inside (321.2) the complete dyadic block is not known to be `o(N/log N)`.

The first exact missing bound at the square-root box is therefore
\[
\boxed{Z_0(N;\alpha=1/2,\beta=1/2)=o(N/\log N),}
\tag{321.31}
\]
where `Z_0` denotes Route125's zero-frequency contribution after all gcd and dyadic layers are restored.

More generally, throughout the candidate off-zero polygon, the missing completion is
\[
\boxed{Z_0(N;\alpha,\beta)=o(N/\log N)}
\tag{321.32}
\]
uniformly on fixed compact subregions.

Outside the candidate off-zero region, let
\[
E(\alpha,\beta)=\max(E_1,E_2).
\]
For a fixed cell with `E>1`, continuation of the same reciprocal-fraction architecture would need at least an additional factor
\[
\boxed{N^{-(E-1)-\eta}}
\tag{321.33}
\]
on the off-zero bound, plus the separate zero-mode estimate (321.32). On the first frontier `E_1=1>E_2`, any fixed power gain in the off-zero family suffices, but the zero mode remains independently fatal.

---

## 7. Candidate Route123 overlay: no original exponent-box deletion

Route123 defines the actual first q-log derivative coefficient
\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q
\]
and candidate-proves
\[
D_R(y)\ne0\implies R<s_R(y)\le R^2.
\tag{321.34}
\]
Since `R^2=N^{o(1)}`, this support has no positive fixed-power width. Route123 therefore does not remove a box from Sections 2 or 3.

If a future **legitimate** Mellin/smoothing comparison creates a `1/L` first-order perturbation, its exact candidate theorem-facing remainder is
\[
\mathcal B_1(N)
=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk),
\]
and the needed estimate is
\[
\boxed{\mathcal B_1(N)=o(N).}
\tag{321.35}
\]
This is narrower than the original core but remains a fixed-target two-sign boundary correlation.

---

## 8. No-double-count / zero-mode audit

The phase diagram above deliberately avoids four common double counts.

1. **Route115 ordinary Baker blocks:** counted as complete deletions because Route115 separately restores and proves its zero mode `o(N/log N)`. Route114's off-zero strip is not added on top.

2. **Route124 candidate endpoint polygon:** not counted because it lies inside an already certified endpoint deletion.

3. **Route125 candidate central bridge:** counted only as an off-zero overlay. Its zero mode is not silently borrowed from Route115, Route124, or any centered theorem.

4. **Selector q correction band:** not counted as an independent hard-support cancellation region. On retained shares q>R correction terms vanish, and the q family is subpower anyway.

Likewise, the symmetry `t_1<->t_2` in Route115 is used exactly through `(S,T)`; no analogous unproved symmetry is imposed on the centered factorization variables.

---

## 9. Quantitative ledger

### Ordinary

- corridor: `17/33<S<=T<9/17`;
- certified complete region: `T+11S/12<1`;
- first diagonal failure: `S=T=12/23`;
- lower-edge failure: `(S,T)=(17/33,19/36)`;
- hardest top-diagonal excess: `1/68`;
- target per restored block/family: `o(N/log N)`.

### Centered certified core

- original high divisor: `A>=N^(1/2)L^{-B}`;
- central endpoints: both additive shares `>N/L^C`;
- transformed Route117 power survivor: `u,w in [0,1/2]`, `v=1-u-w`;
- selector family: `q=1` or `R<q<=Q_A=N^{o(1)}`;
- actual-modulus Type-I range deleted: `d/(d,q)<=sqrt(N/q)/log^B(N/q)`;
- remaining exact target: selector-weighted aggregate (321.19) `=o(N/log N)`.

### Candidate Route125

- nonzero modes rapidly negligible for `alpha+beta<1-delta`;
- central candidate off-zero region: `14 min+19 max<17`;
- square-root exponent: `39/40`;
- first `alpha=1/2` failure: `beta=10/19`;
- diagonal failure: `alpha=beta=17/33`;
- `alpha+beta=1` endpoint: `(3/5,2/5)` in the inherited `alpha>=1/2` half-plane;
- zero mode remains at target scale `o(N/log N)`.

No family-count factor larger than `N^{o(1)}` is suppressed in the stated exponent comparisons; where the parent theorem requires fixed margin, all displayed positive regions are strict.

---

## 10. Primary-source ledger

### Möbius Bombieri--Vinogradov collar

**Murty--Vatwani, Proposition 3** (printed p.115, citing Siebert--Wolke Corollary 1). Primary extracted text SHA-256:
`3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

For every `A>0` there is `B=B(A)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\,(q)}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{321.36}
\]

- residues: **all** `a mod q`, primitive or nonprimitive;
- endpoint: maximal in `y`;
- modulus: up to square root with logarithmic loss;
- coefficients: Möbius exactly;
- averaging variable: modulus `q`; fixed Goldbach `N` only selects a residue class and is absorbed by the maximum;
- use in G321: only through hostile-certified Routes117/118.

### Baker prime-variable Kloosterman average

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), **Theorem 2**, printed p.352; interval version in proof equation (3.1), printed p.362. Primary text SHA-256:
`a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

For
\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p),
\]
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\quad Q^{1/2}\le x\le2Q.
\tag{321.37}
\]

- modulus family: all integers `q~Q`; restriction to the parent prime/cofactor subfamily loses nothing in the absolute outer sum;
- numerator: primitive after Route115's hostile-certified gcd/orientation repair;
- prime variable: the inner averaging family;
- interval/smooth weights: proof equation (3.1) supplies `x<p<=(1+beta)x`, enabling fixed smooth partial summation;
- fixed target: Baker does not average `N`; Route115 retains fixed `N` in the numerator separately for each modulus/frequency.

### Bettin--Chandee trilinear fractions — candidate Route125 only

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, **Theorem 1** (`label thm:boundTri`, primary source lines 200--206). Source SHA-256:
`2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

The coefficients `alpha_m,beta_n,nu_a` are arbitrary L2 sequences on dyadic intervals, `(m,n)=1`, `vartheta!=0`, and
\[
\mathcal B(M,N,A)
\ll \|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
+(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\tag{321.38}
\]

There is no target average or residue-class average in the theorem; the averaging is over its three dyadic variables. G321 counts only the **candidate** Route125 mapping of the fixed-target Poisson family into this theorem.

### Wright fixed-factor trilinear theorem — candidate Route124 only

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions* (2026), **Theorem 2.1** (`label BCimprovement`, primary source lines 119--124). Source SHA-256:
`dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`.

For
\[
\mathcal B(M,N,A;R)
=\sum_{a\sim A,m\sim M,n\sim N\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\theta\frac{a\bar m}{nR}\right),
\]
with `M<<N^2`, `R<<M^A` for fixed large `A`, Wright gives the L2-norm bound with five explicit terms recorded in the primary source. At `R=1` the paper states it is Bettin--Chandee equation (7.2).

- coefficients: arbitrary L2 sequences;
- coprimality: `(m,nR)=1`;
- numerator: nonzero integer `theta`;
- averaging family: trilinear dyadic variables;
- fixed target: not averaged by Wright; candidate Route124 retains `N` through the Poisson numerator `K=N/d` before application.

---

## 11. Reusable phase-diagram statement

### Lemma G321.A — certified ordinary/centered coverage and first gaps

Assume exactly the hostile-certified/corrected parent inputs Routes115–118 and 121.

1. In the ordinary giant-boundary corridor, after symmetry `S=min(t1,t2)`, `T=max(t1,t2)`, the complete certified deletion set is precisely
   \[
   T+\frac{11}{12}S<1,
   \]
   and its complement inside the corridor is precisely (321.1).

2. In the centered Route117 transformed central survivor, after passing to power exponents `(u,v,w)` of `(b,d,m)`, the certified surviving set is exactly (321.16). In particular it includes exponent-zero small-factor corners and is not a balanced Type-II strip.

3. The selector q-family has power exponent zero and does not enlarge the phase dimension. Ordinary localization can isolate q=1 and b=2, so localization-stable closure implies the fixed-target atom bound (321.21).

**Status: proved_lemma from status-gated parent inputs and exact algebra.**

### Lemma G321.B — candidate-overlay non-double-count statement

Assume candidates Routes123–125 exactly as stated, without promoting their status.

1. Route124's complete polygon is contained in the already certified fixed-power endpoint deletion, hence adds no post-endpoint box.
2. Route125's central off-zero positive set is exactly (321.2); its first frontier in `alpha>=1/2` is (321.29). Because the zero mode remains unresolved, no complete centered block is deleted by Route125 alone.
3. Route123's first q-log derivative support is subpower and therefore not a positive-width power-exponent region.

**Status: exact integrator consequence conditional on the candidate route statements.**

An exact rational checker for all displayed frontier fractions is preserved as `outputs/G321/phase_checker.py`; its final run exits 0 with `checks=PASS`.

---

## Goldbach

**OPEN.** G321 is an exact coverage/no-double-count integrator. It does not close the ordinary Baker exterior, the centered fixed-target two-Mobius master core, the Route125 zero mode, or the candidate Route123 boundary correlation.
