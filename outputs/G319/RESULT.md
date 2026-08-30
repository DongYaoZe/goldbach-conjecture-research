# G319 RESULT — Routes123/124/125 common-coordinate integration

Date: 2026-08-30  
Durable child: `goldbach-g319-260830`  
Logical session: `s_35b2ce05d76f17f3f161f61b`  
Session run: `r_702c902c61b914ff286ef047`

## Verdict

**Partial positive integration + exact no-switch certificate.**

The three mechanisms are not three interchangeable decompositions of one packet.

- **Route124** is a complete estimate for an original smooth dyadic affine block
  \[
  S_{A,B,Y}(N)=\sum_{ab+y=N}\mu(a)\mu(y)\log b\,W,
  \qquad AB\asymp N,
  \]
  in the fixed-target polygon
  \[
  \boxed{11\alpha+2\gamma<6},
  \qquad A=N^\alpha,\ Y=N^\gamma,\ \alpha\ge1/2.
  \]
- **Route125** first replaces `mu(y)` by the exact log-lift `y=rf` and controls only the resulting Poisson **off-zero** modes. Its zero mode remains open.
- **Route123** is not a zeroth-order estimate of the same packet at all. It is the exact first q-log derivative observable
  \[
  \mathcal B_1(N)=\sum_{ab<N}\mu(a)\log b\,D_R(N-ab),
  \]
  where
  \[
  D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q,
  \qquad
  D_R(y)\ne0\Rightarrow R<s_R(y)\le R^2.
  \]

There is one genuine new cross-route gain:

> **Route124 extends to the Route123 coefficient.** Since Bettin--Chandee/Wright allows arbitrary dyadic coefficient sequences and
> \[
> |D_R(y)|\le (\log y)\tau_3(y),
> \]
> the same Route124 exponent ledger applies, up to `N^{o(1)}`, to dyadic pieces of `B_1`. Hence
> \[
> \boxed{
> 11\alpha+2\gamma\le6-\delta
> \Longrightarrow
> \mathcal B_{1;A,B,Y}(N)=O_\delta(N^{1-\eta})
> }
> \]
> for some `eta>0`. At `alpha=1/2`, all Route123 derivative packets with numerical reflected length `Y<N^{1/4-epsilon}` are power-saving.

But the hoped-for mode switching fails at the first exact bookkeeping test. For the same original block,

\[
S=Z_{124}+H_{124}=Z_{125}+H_{125}.
\]

`Z_124` and `H_125` are pieces of **different Poisson decompositions**. Knowing both are small gives no estimate for `S`; the missing identity is exactly

\[
H_{124}-H_{125}=Z_{125}-Z_{124},
\]

and no current route controls either cross-difference. Thus Route124's small zero mode cannot simply be paired with Route125's controlled off-zero term.

Goldbach remains OPEN.

## Common-coordinate ledger

### Original q=1/master block

\[
S_{A,B,Y}(N)
=\sum_{ab+y=N}\mu(a)\mu(y)(\log b)W_AW_BW_Y.
\]

This is the common input of Routes124 and 125.

### Route124

Set
\[
d=(a,y),\qquad a=dm,\qquad y=dn,\qquad K=N/d.
\]
Then `d|N`, `(m,n)=1`, and exactly
\[
mb+n=K.
\]
The quotient-isolating representation followed by Poisson/reciprocity gives
\[
e(-Kh\bar n/m).
\]
The complete block, including zero mode, is power-saving for
\[
11\alpha+2\gamma<6
\]
with fixed margin.

### Route125

Use
\[
\mu(y)=-\frac1{\log y}\sum_{rf=y}(\mu*\mu)(r)\log f.
\]
Then
\[
ab+rf=N.
\]
After `g=(a,r)`, `a=ga_0`, `r=gr_0`, Poisson in `f` produces
\[
e\!\left((N/g)h\overline{r_0}/a_0\right),
\qquad H\asymp AM/(gN),
\]
with `M=N^beta`. For `h!=0`, Route125 gives the exponents
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta),
\]
and saves whenever both are `<1` with fixed margin; if `alpha+beta<1` with fixed margin the off-zero terms are rapidly small by smooth Poisson decay. The `h=0` mode is not controlled.

### Route123

Route123 differentiates the full selector q-aggregate, giving
\[
D_R(y)=((c_R\log)*\mu)(y).
\]
Its theorem-facing packet is
\[
\mathcal B_1(N)=\sum_{ab<N}\mu(a)\log b\,D_R(N-ab).
\]
It is therefore an auxiliary first-order observable, not a third partition of the original zeroth-order block.

## Safe staging / no double counting

Routes124 and 125 can be used on one global argument only in the following order.

1. Partition the **original** `(A,Y)` dyadic blocks.
2. On `11 alpha+2 gamma<=6-delta`, use Route124 and delete the whole original block.
3. Only on the complementary original blocks apply Route125's exact log-lift.
4. Delete only Route125's proved `h!=0` factor boxes and retain its zero mode plus the unbalanced off-zero remainder.

This is double-count-free because a Route124-deleted block is never subsequently counted in the Route125 decomposition.

At `alpha=1/2`, the resulting ledger is:

- `gamma<1/4-epsilon`: whole block deleted by Route124;
- `1/4+epsilon<=gamma<10/19-epsilon`: every Route125 off-zero factor box is controlled, but the Route125 zero mode remains;
- `gamma>=10/19+epsilon`: Route125 controls `beta<10/19-epsilon`, while its zero mode and `beta>=10/19` off-zero boxes remain.

Thus the two routes are complementary, but their proven pieces do not cover the same projector and cannot be added across decompositions.

## Exact zero-mode/off-zero obstruction

Suppose one tries to use Route124's zero-mode estimate and Route125's off-zero estimate on the same original block. The two exact Poisson decompositions satisfy

\[
S=Z_{124}+H_{124}=Z_{125}+H_{125}.
\]

The known estimates are of the form
\[
Z_{124}=\text{small},\qquad H_{125}=\text{small}.
\]
They imply nothing about `S` without a bound for
\[
Z_{125}-Z_{124}
\]
or equivalently
\[
H_{124}-H_{125}.
\]
No such comparison is supplied by Routes123-125.

The structural reason is exact: Route124 Poissonizes the quotient variable after
\[
mb+n=K,
\]
where `n=y/d`, while Route125 first factorizes `y=rf` and Poissonizes `f` in
\[
a_0b+r_0f=N_0.
\]
A short `f` is not a short Route124 reflected share. Absorbing `r_0f` back into one reflected variable restores the original length `Y`. Therefore replacing Route124's `Y` by Route125's `F` is an illegal coordinate substitution.

This is the first exact no-switch obstruction.

## Route123-to-Route124 transfer lemma

Consider the generalized reflected-coefficient block

\[
S_w(N)=\sum_{ab+y=N}\mu(a)w(y)(\log b)W_AW_BW_Y.
\]

After the Route124 gcd split the n-coefficient is simply
\[
\beta_n=w(dn)W_Y(dn).
\]
Bettin--Chandee/Wright permits arbitrary complex dyadic coefficients. Hence the Route124 proof and exponent polygon remain valid whenever
\[
\|w(d\cdot)\|_{2,n\asymp Y/d}
\le N^{o(1)}(Y/d)^{1/2}
\]
uniformly for `d|N`.

For `w=D_R`,
\[
|c_R(q)|\le\tau(q)
\]
and therefore
\[
|D_R(y)|
\le (\log y)\sum_{q\mid y}\tau(q)
=(\log y)\tau_3(y).
\]
Using
\[
\sum_{n\le X}\tau_3(n)^2\ll X(\log X)^8
\]
and `tau_3(d)=N^{o(1)}` for `d|N`,
\[
\left(\sum_{n\asymp Y/d}|D_R(dn)|^2\right)^{1/2}
\ll N^{o(1)}(Y/d)^{1/2}.
\]
The zero mode also stays within `N^{o(1)}Y/d` by Cauchy. Thus the same binding Route124 term
\[
N^{1/4}A^{11/8}Y^{1/4}N^{o(1)}
\]
applies to `B_1`.

**Reusable statement.** For fixed `delta>0`, every smooth dyadic Route123 boundary packet with `A=N^alpha`, `Y=N^gamma`, `alpha>=1/2`, and
\[
11\alpha+2\gamma\le6-\delta
\]
is `O_delta(N^{1-eta})` for some `eta>0`, uniformly in fixed even `N`.

This does not solve `B_1(N)` globally. Route123's support
\[
R<s_R(y)\le R^2
\]
constrains the **small radical**, not the size of `y`; macroscopic `y` can satisfy it.

## Route123 versus Route125

There is no direct current switching identity.

The q=1 term has `log 1=0`, so Route123's derivative `D_R` has no q=1 contribution. It is created only after the q>R correction band is restored. Route125, however, is a transform of the q=1/master core.

Hence Route125's zero mode cannot be reinterpreted as Route123's first derivative. If one retains q and log-lifts before q-isolation, G252 still boundaryizes only the derivative of the **recombined whole q-kernel**:
\[
T'(0)=Z'(0)+H'(0).
\]
It gives no separate boundary theorem for `Z'(0)`.

Expanding `D_R` and then applying the Route125 log-lift produces the new coupled equation
\[
ab+qrf=N,
\]
which requires fresh q/gcd/coefficient norm bookkeeping. That is not covered by the existing Route125 lemma, so G319 does not claim it.

## Averaging source and fixed-N audit

`N` remains fixed everywhere.

- Route124 creates the genuine internal Poisson frequency average `h`; fixed `N` appears as `K=N/d` in the reciprocal phase.
- Route125 creates the internal `(h,r_0,a_0)` reciprocal family; fixed `N` appears only as the allowed phase parameter `N/g`.
- Route123 does not create a target average; its boundary correlation remains fixed-target.

No ordinary q/b localization or positive Cauchy/BDH shortcut is used. The q=1/b=2 no-free-lunch obstruction from Route126 remains intact outside the proved regions.

## Quantitative ledger

For Route124 / the Route123 transfer:

\[
A=N^\alpha,\quad Y=N^\gamma,\quad \alpha\ge1/2,
\]
with complete power saving if
\[
11\alpha+2\gamma\le6-\delta.
\]
The binding term is
\[
N^{1/4}A^{11/8}Y^{1/4}N^{o(1)}
\le N^{1-\delta/8+o(1)}.
\]
The `D_R` coefficient costs only `N^{o(1)}` in L2 and zero-mode L1 norms.

For Route125, with `M=N^beta`, the off-zero exponents are `E_1,E_2` above. At `alpha=1/2` the first BC boundary is
\[
\beta=10/19.
\]
The square-root point `alpha=beta=1/2` is
\[
N^{39/40+o(1)}.
\]

All dyadic/gcd/smooth partitions cost only `N^{o(1)}` or powers of `log N`; fixed margins absorb them.

## Primary-source ledger

### Bettin--Chandee

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

Primary source was independently inspected from the cached gzip TeX.

- **Theorem 1 (`thm:boundTri`), pp. 2--3:** arbitrary complex coefficients on dyadic `a,m,n`; sum restricted by `(m,n)=1`; fixed nonzero `vartheta`; explicit conductor factor `1+|vartheta|A/(MN)`.
- **Remark 1, p.3:** controlled smooth phase perturbations are allowed by partial summation.
- No Goldbach-target average and no AP primitive/nonprimitive residue hypothesis; the only inverse condition is `(m,n)=1`.

### Wright 2026

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, **Theorem 2.1, p.4** (`BCimprovement` in the primary TeX).

- Arbitrary coefficient sequences on dyadic `a,m,n`;
- `(m,nR)=1`;
- `M<<N^2`, `R<<M^C` for a fixed polynomial exponent;
- explicit five-term asymmetric bound;
- the source states that `R=1` is Bettin--Chandee (7.2).

G319 uses `R=1`. The fixed Goldbach target appears only through a nonzero phase such as `vartheta=-N/d`, allowed by the theorem. The generalized `D_R(dn)` coefficient is admissible because the theorem is coefficient-agnostic apart from support/norms.

No further external analytic theorem is required for the cross-route conclusion.

## Finite checker

`outputs/G319/common_coordinate_check.py` passed exact finite tests for:

- Route123 support and the bound `|D_R(y)|<=log(y)tau_3(y)`;
- Route125's log-lift identity;
- the exact gcd-coordinate bijection taking the Route123 correlation into Route124 coordinates;
- examples with large numerical `y` but small-radical boundary support, confirming that Route123 boundaryization does not imply Route124 endpoint size.

The checker is corroboration, not the proof of the infinite estimates.

## Reusable integration rule

1. Use Route124 as a **whole-original-block** deletion first.
2. Apply Route125 only to original blocks not deleted by Route124; retain its zero mode explicitly.
3. Treat Route123 as a separate first-derivative observable, not as a zeroth-order sector deletion.
4. Route124 may be reused on Route123 derivative packets because `D_R` has acceptable coefficient norms.
5. Never combine a zero mode from one Poisson coordinate with off-zero modes from another unless a new theorem controls the cross-projector difference.

This is the strongest legal cross-cancellation ledger found. No current route makes one transform's hard zero mode literally become another transform's controlled off-zero term.

## Goldbach

**OPEN.** The new Route123-to-Route124 endpoint transfer is a partial lemma only; Route125's zero mode, its unbalanced off-zero remainder, the macroscopic Route123 boundary, and the fixed-target q=1/two-Möbius core remain unresolved.
