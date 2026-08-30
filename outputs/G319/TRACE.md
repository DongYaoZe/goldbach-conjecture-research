# G319 TRACE — integrator for Routes123/124/125

Date: 2026-08-30
Durable child: `goldbach-g319-260830`
Logical session: `s_35b2ce05d76f17f3f161f61b`
Session run: `r_702c902c61b914ff286ef047`

## 0. Scope, discipline, and sources

Task: independently compare Route123's selector first-log-moment boundaryization, Route124's quotient-isolating endpoint transform, and Route125's log-lift Bettin--Chandee transform; determine legal common-coordinate staging, double-counting risks, and whether a hard mode of one transform is a controlled mode of another.

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G319.md`;
- current parent `PARENT_ROUTE_116` through `PARENT_ROUTE_126` synthesis notes;
- `outputs/G252/RESULT.md` (primary child behind Route123);
- `outputs/G279/RESULT.md` (primary child behind Route124);
- `outputs/G273/RESULT.md` (primary child behind Route125);
- Bettin--Chandee primary source archive `literature/bettin_chandee_1502.00769_source`, decompressed in memory and inspected at Theorem 1 and the proof/completion lines giving the asymmetric form;
- Wright 2026 primary TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, including the theorem labelled `BCimprovement` (Theorem 2.1 in the paper), whose `R=1` specialization is stated by Wright to be Bettin--Chandee (7.2).

No sibling-independent-duplicate prohibition is stated in G319. No Lean/lake command was run. No push was performed. All G319 project writes are confined to `outputs/G319`.

## 1. Common zeroth-order packet

The two transforms Route124 and Route125 begin from the same smooth dyadic q=1/master-core packet

\[
S_{A,B,Y}(N)
=\sum_{ab+y=N}\mu(a)\mu(y)(\log b)
W_A(a)W_B(b)W_Y(y),
\qquad AB\asymp N.
\tag{1.1}
\]

Write
\[
A=N^\alpha,\qquad Y=N^\gamma,
\qquad \alpha\ge 1/2
\]
in the post-BV high-a range.

Route123 is different already at the observable level. It concerns the first q-log derivative of the full selector aggregate. Its exact coefficient is

\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q,
\tag{1.2}
\]
and the theorem-facing correlation is

\[
\mathcal B_1(N)
=\sum_{ab<N}\mu(a)(\log b)D_R(N-ab).
\tag{1.3}
\]

Thus Route123 is **not** a third decomposition of (1.1). It is a first-derivative observable which can occur only after a legal deformation/comparison produces a factor `1/log N`. Treating the support of `D_R` as if it deletes corresponding terms of the zeroth-order core changes the quantity.

## 2. Route124 coordinate

For (1.1), let
\[
d=(a,y),\qquad a=dm,\qquad y=dn,\qquad K=N/d.
\]
Then `d|N`, `(m,n)=1`, and exactly
\[
mb+n=K.
\tag{2.1}
\]

The quotient-isolating cutoff in G279 keeps (2.1) exact rather than relaxing it to a congruence. Poisson creates a frequency h, and reciprocity yields the nonzero phase

\[
e(-Kh\bar n/m).
\tag{2.2}
\]

With the asymmetric Bettin--Chandee/Wright `R=1` estimate, the whole dyadic block, including the zero mode, is power-saving whenever

\[
\boxed{11\alpha+2\gamma<6}
\tag{2.3}
\]
with fixed margin. The zero mode itself is bounded by
\[
\ll (Y/d)\log N
\]
for the original Möbius coefficient.

## 3. Route125 coordinate

Use the exact identity, for `y>1`,

\[
\mu(y)=-\frac1{\log y}
\sum_{rf=y}(\mu*\mu)(r)\log f.
\tag{3.1}
\]

Then (1.1) becomes a sum on
\[
ab+rf=N.
\tag{3.2}
\]
After smooth separation, set
\[
g=(a,r),\quad a=ga_0,\quad r=gr_0,
\quad N=gN_0.
\]
The exact equation is
\[
a_0b+r_0f=N_0,
\tag{3.3}
\]
and Poisson in the smooth f variable gives
\[
e\!\left((N/g)h\overline{r_0}/a_0\right),
\qquad
H\asymp AM/(gN),
\tag{3.4}
\]
where `M=N^beta` is the dyadic r-length.

Route125 proves power saving only for `h!=0`, with
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta),
\tag{3.5}
\]
provided both are `<1` with fixed margin; when `alpha+beta<1` with fixed margin the nonzero frequencies are rapidly small before BC. Its zero mode is an independent unresolved sum with no reciprocal oscillation.

## 4. Legal no-double-count staging

A safe use of Routes124 and 125 is hierarchical, not additive.

1. First partition the **original** dyadic blocks (1.1) by `(A,Y)`.
2. If `11 alpha+2 gamma<=6-delta`, apply Route124 and remove the entire block.
3. Only on the complementary original blocks apply the exact log-lift (3.1), dyadically split `r~M`, and invoke Route125 on its `h!=0` components.
4. Retain Route125's zero mode and all Route125 off-zero boxes outside its exponent region as explicit remainder.

Because a block deleted by Route124 is never log-lifted for the bookkeeping, there is no double counting.

At `alpha=1/2` this gives the transparent ledger:

- `gamma<1/4-epsilon`: Route124 deletes the whole original block;
- `1/4+epsilon<=gamma<10/19-epsilon`: Route125 controls every off-zero r-factor box (`beta<=gamma<10/19`) on the surviving original block, but its zero mode remains;
- `gamma>=10/19+epsilon`: Route125 controls only `beta<10/19-epsilon`; its zero mode and large-r off-zero boxes remain.

This union is genuine progress only at the component level; it is not a closure because the Route125 zero mode persists on every block not wholly deleted by Route124.

## 5. Exact no-switch obstruction: Poisson modes from different transforms are not common projectors

For one original block, Route124 and Route125 give two exact decompositions

\[
S=Z_{124}+H_{124}=Z_{125}+H_{125},
\tag{5.1}
\]
where `Z` denotes the corresponding Poisson zero mode and `H` the sum of nonzero frequencies.

The tempting patch is to combine a small `Z_124` with a small `H_125`. This is logically invalid. From (5.1),

\[
H_{124}-H_{125}=Z_{125}-Z_{124}.
\tag{5.2}
\]

No current route bounds either cross-difference. Therefore estimates for `Z_124` and `H_125` alone give **no bound at all** for `S`.

This is not merely notation. The projectors differ structurally:

- Route124 Poissonizes the quotient/progression variable in `mb+n=K` after `d=(a,y)`;
- Route125 first factorizes `y=rf` and Poissonizes `f` in `a_0b+r_0f=N_0`.

A short f in Route125 is not the Route124 reflected variable. To turn (3.3) into the Route124 form with coefficient 1 on the reflected variable one must absorb `r_0f` back into `y`, which restores the original numerical length Y. Thus the Route124 inequality cannot be re-run with `F` substituted for `Y`.

In particular, even on the Route124 boundary `11 alpha+2 gamma=6`, where Route124's zero mode is harmless and its BC off-zero term is critical, Route125's small off-zero term cannot be paired with Route124's zero mode. A new estimate for one side of (5.2) would be required.

This is the first exact obstruction to the hoped-for zero-mode/off-zero switching.

## 6. Route123 cannot be identified with Route125's q=1 zero mode

Route123 differentiates the **full selector q-aggregate**. The q=1 term contributes
\[
\log 1=0
\]
identically to `D_R`. Therefore the first derivative coefficient is created entirely by restoring the q>R correction band on selector-excluded fibers.

Route125, as currently certified, acts on the naked q=1/master core. Hence its zero mode cannot equal the Route123 first derivative. To recover `D_R`, one must restore the q>R band, which undoes the q=1 isolation used in Route125.

Even if one first retains q and then log-lifts the inner Möbius factor, G252 boundaryizes only the derivative of the **recombined full q-kernel**. If a Poisson decomposition is written as
\[
T(\eta)=Z(\eta)+H(\eta),
\]
G252 identifies the arithmetic support of
\[
T'(0)=Z'(0)+H'(0),
\]
not of `Z'(0)` separately. Thus Route123 supplies no legal estimate or support theorem for the Route125 zero-mode derivative in isolation.

## 7. New legal cross-transfer: Route124 accepts the Route123 coefficient

The quotient-isolating algebra of Route124 does not require the reflected coefficient to be exactly `mu(y)`. Let

\[
S_w(N)=\sum_{ab+y=N}\mu(a)w(y)(\log b)W_AW_BW_Y.
\tag{7.1}
\]

After `d=(a,y)`, the theorem-facing n-sequence is simply
\[
\beta_n=w(dn)W_Y(dn),
\tag{7.2}
\]
while `(m,n)=1` remains exact by the gcd definition. Bettin--Chandee/Wright permits arbitrary complex dyadic coefficients. Therefore the G279 exponent ledger is unchanged whenever, uniformly for `d|N`,

\[
\|w(d\cdot)\|_{2,n\asymp Y/d}
\le N^{o(1)}(Y/d)^{1/2}.
\tag{7.3}
\]

The zero mode is also harmless under (7.3), since Cauchy gives
\[
\|w(d\cdot)\|_1
\le (Y/d)^{1/2}\|w(d\cdot)\|_2
\le N^{o(1)}Y/d.
\tag{7.4}
\]

Now `D_R` satisfies a strong enough divisor bound. Since
\[
|c_R(q)|\le\tau(q),
\]
we have
\[
|D_R(y)|
\le (\log y)\sum_{q\mid y}\tau(q)
=(\log y)\tau_3(y).
\tag{7.5}
\]
Using submultiplicativity of `tau_3`, the standard second moment
\[
\sum_{n\le X}\tau_3(n)^2\ll X(\log X)^8,
\]
and `tau_3(d)=N^{o(1)}` for `d|N`,
\[
\boxed{
\left(\sum_{n\asymp Y/d}|D_R(dn)|^2\right)^{1/2}
\ll N^{o(1)}(Y/d)^{1/2}.
}
\tag{7.6}
\]

Hence Route124 applies verbatim, up to `N^{o(1)}` coefficient loss, to dyadic pieces of Route123's boundary correlation (1.3). We obtain the new transfer lemma:

\[
\boxed{
A=N^\alpha,\ Y=N^\gamma,\ \alpha\ge1/2,
\quad 11\alpha+2\gamma\le6-\delta
\Longrightarrow
\mathcal B_{1;A,B,Y}(N)=O_\delta(N^{1-\eta})
}
\tag{7.7}
\]
for some `eta>0`, after smooth dyadic localization.

At `alpha=1/2`, every Route123 derivative packet with numerical reflected length
\[
Y<N^{1/4-\epsilon}
\]
is therefore power-saving.

This is a genuine Route123-to-Route124 compatibility result. It does not solve `B_1(N)=o(N)` globally because Route123's support condition
\[
R<s_R(y)\le R^2
\]
is an arithmetic small-radical condition, **not** a numerical small-Y condition. For example at `R=5`, `D_R(y)` is nonzero for arbitrarily large squarefree values of the form `6p` with `p>5`; the finite checker finds nonzero examples near 2000 with `s_R(y)=6,10,15`.

## 8. Why Route125 does not similarly accept D_R for free

Route125's key first step is the exact logarithmic lift (3.1), which is special to `mu(y)`. There is no corresponding identity in G273 replacing an arbitrary coefficient `w(y)`, and in particular no direct log-lift of `D_R(y)` into a separated `(mu*mu)(r) log f/log(rf)` coefficient.

One may expand `D_R` back into its q-divisor definition and then log-lift `mu(y/q)`, but this introduces the coupled equation
\[
ab+qrf=N
\]
with q in the multiplicative coefficient and gcd. That is a new full-selector transform, not Route125 as presently proved, and all q-family norms/gcd layers would need a fresh theorem ledger. G319 does not claim such an extension.

## 9. q=1/b=2 no-go audit

No step above uses ordinary q- or b-localization to claim selector cancellation. The q=1 atom remains the master fixed-target obstruction outside the positive regions. The safe staging works on whole original dyadic packets and preserves signs until Bettin--Chandee is invoked.

The generalized Route124 transfer also does not localize q: it works on the already-defined Route123 derivative coefficient `D_R(y)` as one signed arithmetic coefficient. Thus it does not contradict Route126's no-free-lunch guardrail.

## 10. Primary theorem audit used in the positive transfer

### Bettin--Chandee

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

Primary source inspected directly from the local gzip archive.

- Exact result: Theorem 1 (`thm:boundTri`), printed pp. 2--3 in the paper/source mapping.
- Sum: arbitrary dyadic complex coefficients `alpha_m,beta_n,nu_a`, with `(m,n)=1` and `vartheta!=0`.
- Bound is explicit in `(1+|vartheta|A/(MN))^{1/2}`.
- No target average or AP primitive-residue condition is present; only the inverse condition `(m,n)=1`.
- Remark 1 permits controlled smooth perturbations by partial summation.
- The proof completion contains the asymmetric intermediate form later identified by Wright as BC equation (7.2).

### Wright 2026

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026), Theorem 2.1, p.4 (`BCimprovement` in the primary TeX).

- Sum: arbitrary coefficients on `a~A,m~M,n~N`, with `(m,nR)=1`, phase `e(vartheta a \bar m/(nR))`.
- Hypotheses: `M<<N^2` and `R<<M^C` for a fixed polynomial exponent; G319 uses only `R=1`.
- The five-term asymmetric bound is exactly the form used in Route124; the source states that `R=1` is Bettin--Chandee (7.2).
- Fixed `N` enters only through the allowed nonzero phase `vartheta=-N/d`; no averaging over the Goldbach target is used.
- The generalized reflected coefficient `D_R(dn)` is legal because the theorem coefficients are arbitrary and only their L2 norms enter.

No other external theorem is used substantively in the G319 positive transfer. The divisor second-moment estimate for `tau_3` is standard elementary Dirichlet-series bookkeeping and only contributes `N^{o(1)}`.

## 11. Finite exact checker

`outputs/G319/common_coordinate_check.py` independently checks on finite ranges:

1. the exact Route123 support facts `s_R(y)<=R => D_R(y)=0` and `D_R(y)!=0 => R<s_R(y)<=R^2`;
2. the crude bound `|D_R(y)|<=log(y) tau_3(y)`;
3. the Route125 log-lift identity (3.1);
4. equality of the direct Route123 correlation with its Route124 gcd-coordinate form
   \[
   a=dm,\ y=dn,\ (m,n)=1,\ mb+n=N/d;
   \]
5. explicit large-y examples showing boundary support is not a numerical endpoint condition.

The checker passed. It is corroboration only; the infinite statements above are proved algebraically plus the cited theorem.

## 12. Final integration map

- **Route124 + Route125 on the same zeroth-order block:** compatible only by an original-block partition; never mix their zero/off-zero components on one block without a new cross-difference theorem.
- **Route123 + Route124:** genuinely compatible. Route124 extends to the `D_R` coefficient and deletes the small-numerical-Y portion of the Route123 boundary correlation in the same polygon `11 alpha+2 gamma<6`.
- **Route123 + Route125:** no direct current compatibility. Route123 is a full-q derivative; Route125 is a q=1 log-lift. Expanding `D_R` before log-lift creates a new q-coupled transform requiring a fresh proof.
- **Zero-mode switching:** no legal instance found. The first exact obstruction is that the Poisson projectors are coordinate-dependent; current bounds control different components of different exact decompositions.

Goldbach remains OPEN.
