# G508 RESULT — joint residual–Vaughan convolution removes the G486 residual-family loss below beta=4/7

Date: 2026-08-31  
Durable child: `goldbach-g508-260830`  
Logical session: `s_f56871834da68cd4a4b664f8`

## Verdict

**POSITIVE LITERATURE-DEPENDENT COMPONENT CANDIDATE / NEW REDUCTION. Independent hostile duplication is still required. Goldbach remains OPEN.**

Assume the hostile-certified Route205/216 giant-prime × tiny-residual structural core

\[
q=pr\asymp N^{1/2},\qquad p\text{ prime},\qquad r\asymp R=N^\rho,
\]
with
\[
\frac9{16}<\beta<\frac7{12},\qquad
\lambda:=2\beta-1,\qquad
0\le \rho\le\lambda,
\]
and the Route205 additive-reciprocity orientation in which the grouped Vaughan/Type-III product
\[
n\asymp C:=N^\beta
\]
is the varying reciprocal modulus.

G486 fixed the physical residual `r`, ran the fixed-numerator Irving/Vaughan argument in the giant prime `p`, and only afterwards restored all `r~R` absolutely. Its binding exponent therefore contained a full extra factor `R`, leading to the ceiling
\[
\rho<\frac{4-7\beta}{6}.
\]

G508 finds that this outer `R` is **not structurally mandatory**. In every Vaughan Type-II block, sum the residual `r` together with one Vaughan factor **before** invoking Irving Lemma 3.2, by grouping at the product
\[
t=rm.
\]
For Type I, group `r` with the coefficient-bearing short factor, leaving Irving Lemma 3.4's long coefficient literally equal to `1`. Every fixed product has only divisor-many `(r,m)` or `(r,l)` representations, so the resulting coefficients remain `N^{o(1)}` after normalization. There is no outer polynomial residual-family restoration.

The complete resulting exponents are
\[
A(u)=\beta+\frac12-\frac\rho2-\frac u2,
\tag{1}
\]
\[
B(\rho)=\frac\beta2+\frac{11}{16}+\frac\rho8,
\tag{2}
\]
\[
I(u)=\frac{3\beta}{2}+\rho+u,
\tag{3}
\]
plus the harmless `RX=N^{1/2}` Type-I term, where `U=N^u` is the Vaughan cutoff.

Balancing (1) and (3) gives
\[
\boxed{u_* = \frac{1-\beta-3\rho}{3}}
\tag{4}
\]
and, whenever this is source-admissible,
\[
\boxed{A(u_*)=I(u_*)=\frac{7\beta}{6}+\frac13.}
\tag{5}
\]
The remarkable point is that the leading exponent is now **independent of `rho`**.

On the entire structural residual interval `0<=rho<=lambda`, the cutoff (4) is positive for every cell by fixed margin exactly when
\[
\boxed{\beta<\frac47.}
\tag{6}
\]
The upper Vaughan cap is automatic. The secondary term (2) is strictly smaller than `1` throughout this region. Hence every fixed-margin cell
\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho\le2\beta-1
}
\tag{7}
\]
has the complete nonzero Route205 structural-core contribution
\[
\boxed{
O\!\left(N^{1-\delta_{508}+o(1)}\right),
\qquad
\delta_{508}=\frac{4-7\beta}{6}>0.
}
\tag{8}
\]

Thus, on the hostile-certified giant-prime × tiny-residual structural core, G508 removes **all of the residual band above the G486 ceiling** whenever `beta<4/7`; it in fact covers the full interval `0<=rho<=lambda`. This strictly subsumes the G486 triangle on that beta-range.

This is not a whole-U1 theorem: Route216's non-structural factorization transition collars remain separate, `beta=4/7` is a genuine critical line for this new architecture, and `4/7<=beta<7/12` remains open.

---

## 1. Exact theorem-facing packet

After Route205 reciprocity, one inherited nonzero material-frequency packet has the shape
\[
\mathcal S_h
=
\sum_{n\asymp C}\eta_n
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp X\atop p\text{ prime}}
W_{n,r,h}(p)
 e_n\!\left(A\overline{rp}\right),
\tag{9}
\]
where
\[
C=N^\beta,
\qquad
R=N^\rho,
\qquad
X=N^{1/2-\rho},
\qquad
A=-Nh,
\tag{10}
\]
and `|eta_n|<=N^{o(1)}` is the grouped Type-III coefficient.

On the squarefree structural core the giant prime is unique and
\[
\mu(pr)=-\mu(r).
\tag{11}
\]
The sign is retained in (9). G508 does not assume cancellation in an unphased Mertens sum.

The Route125/205 material-frequency scale is
\[
|h|\ll N^{\beta-1/2+o(1)},
\]
so
\[
|A|\ll N^{\beta+1/2+o(1)}.
\tag{12}
\]
Since
\[
RXC=N^{\rho}N^{1/2-\rho}N^\beta=N^{\beta+1/2},
\tag{13}
\]
Irving Lemma 3.2's conductor factor
\[
\left(1+\frac{|A|}{LMC}\right)^{1/2}
\]
remains `N^{o(1)}` after the joint grouping below. The inherited material-frequency count cancels the Route125 Poisson prefactor at fixed-power scale exactly as in hostile-certified Route205; no extra `H` gain is claimed.

The zero/principal component is not re-opened: G508 is an attachment only to the inherited Route205/216 nonzero structural-core packet.

---

## 2. Type II — convolve the residual before Irving Lemma 3.2

Replace the prime indicator by `Lambda` and apply the same standard Vaughan decomposition used in Irving Theorem 1.3. In a Type-II block write
\[
p=\ell m,
\qquad
LM\asymp X,
\qquad
X^{1/2}\ll L\ll X/U,
\tag{14}
\]
after interchanging the two divisor-bounded factors if necessary.

Instead of fixing `r`, define
\[
\Gamma_{\ell,t}
:=
\sum_{\substack{r\asymp R,\ m\asymp M\\rm=t}}
\mu(r)\,\alpha_\ell\beta_m\,[\text{inherited localizers}],
\qquad t=rm.
\tag{15}
\]
For every fixed `(ell,t)`, the number of represented pairs `(r,m)` is at most `tau(t)`, and the Vaughan/localizer coefficients are divisor/log bounded. Hence
\[
|\Gamma_{\ell,t}|\le N^{o(1)}.
\tag{16}
\]
After dividing by this harmless bound, Irving Lemma 3.2 applies to the two physical lengths
\[
L,\qquad RM,
\tag{17}
\]
because the phase is literally
\[
e_n(A\overline{\ell t}),
\tag{18}
\]
and the inverse condition becomes `(ell t,n)=1`, exactly Irving's coprimality condition. The positive-integer-numerator form of Lemma 3.2 does not require `(A,n)=1`.

The lemma therefore gives
\[
T_{II}(L)
\ll N^{o(1)}
\left(
C R^{1/2}X^{1/2}L^{1/2}
+
C^{1/2}R^{3/2}X^{3/2}L^{-1/4}
\right).
\tag{19}
\]
Uniformly for (14),
\[
\boxed{
T_{II}
\ll N^{o(1)}
\left(
C R^{1/2}XU^{-1/2}
+
C^{1/2}R^{3/2}X^{11/8}
\right).
}
\tag{20}
\]

Compare this with G486: the internal powers of the fixed residual scale are the same, but there is **no subsequent multiplication by the number `R` of residuals**. The residual family has already been incorporated into the theorem-facing variable `t`.

This is a dimension/grouping gain, not an assumed Möbius cancellation: even replacing `mu(r)` by arbitrary bounded residual coefficients would leave (16) divisor-bounded.

---

## 3. Type I — preserve the literal unit coefficient in Lemma 3.4

For Type I write again
\[
p=\ell m,
\qquad L\le U,
\tag{21}
\]
where the long variable `m` has the literal coefficient `1` required by Irving Lemma 3.4.

Group the residual with the **coefficient-bearing short variable**:
\[
t=r\ell,
\qquad
\alpha'_t
=
\sum_{\substack{r\asymp R,\ell\asymp L\\r\ell=t}}
\mu(r)\alpha_\ell[\text{localizers}].
\tag{22}
\]
Again
\[
|\alpha'_t|\le N^{o(1)}
\tag{23}
\]
by the divisor bound. The long `m` coefficient remains exactly `1`. Applying the positive-numerator form of Irving Lemma 3.4 with lengths `RL` and `M` gives
\[
\boxed{
T_I
\ll N^{o(1)}
\left(
RX+C^{3/2}RU
\right).
}
\tag{24}
\]

The product cutoff `pr~N^{1/2}`, dyadic prime localization, and the smooth Archimedean reciprocity factor are reduced to such boxes by the same bounded-variation/partial-summation or Mellin separation already audited in Route205/G483 and Route214/G501. No polynomial family is created, and the unit coefficient on the Lemma-3.4 long variable is preserved after the standard coprimality divisor expansion.

---

## 4. Exact exponent optimization and the full `beta<4/7` residual deletion

Write
\[
U=N^u.
\]
From (20) and (24), the four power exponents are
\[
A(u)=\beta+\frac12-\frac\rho2-\frac u2,
\tag{25}
\]
\[
B(\rho)=\frac\beta2+\frac{11}{16}+\frac\rho8,
\tag{26}
\]
\[
I(u)=\frac{3\beta}{2}+\rho+u,
\tag{27}
\]
\[
RX=N^{1/2}.
\tag{28}
\]

Balance `A=I`. This gives (4), and substitution gives (5).

The standard Vaughan cutoff requires
\[
0\le u\le\frac{1/2-\rho}{3}.
\tag{29}
\]
The upper inequality for `u_*` is automatic because `beta>1/2`. On the whole structural core `rho<=lambda`, the lower inequality is worst at `rho=lambda` and becomes
\[
\frac{1-\beta-3\lambda}{3}
=
\frac{4-7\beta}{3}\ge0.
\tag{30}
\]
Thus every fixed-margin `beta<4/7` cell admits the balanced cutoff uniformly through the complete residual range.

The leading common exponent satisfies
\[
1-\left(\frac{7\beta}{6}+\frac13\right)
=
\boxed{\frac{4-7\beta}{6}}.
\tag{31}
\]

The secondary Type-II term is harmless. Its maximum on `rho<=lambda` is
\[
B(\lambda)
=
\frac{3\beta}{4}+\frac9{16},
\tag{32}
\]
and at `beta=4/7` this is only
\[
\frac{111}{112}<1.
\tag{33}
\]
Hence (31) is the binding saving throughout (7).

At the lower Route205 wall,
\[
\beta=\frac9{16}\quad\Longrightarrow\quad
\frac{7\beta}{6}+\frac13=\frac{95}{96},
\qquad
\delta_{508}=\frac1{96}.
\tag{34}
\]
Unlike G486, this `1/96` saving persists all the way from `rho=0` to `rho=lambda=1/8`.

---

## 5. Why `beta=4/7` is the exact wall of this Irving-3.2/3.4 joint-convolution architecture

One need not use the balanced cutoff to see the barrier. The two potentially critical conditions are simply
\[
A(u)<1
\iff
u>2\beta-1-\rho=\lambda-\rho,
\tag{35}
\]
and
\[
I(u)<1
\iff
u<1-\frac{3\beta}{2}-\rho.
\tag{36}
\]
A legal `u` exists exactly when
\[
2\beta-1-\rho
<
1-\frac{3\beta}{2}-\rho,
\]
i.e.
\[
\boxed{\beta<\frac47.}
\tag{37}
\]
The residual exponent cancels. Therefore no alternative choice of Vaughan cutoff within **this same Lemma-3.2 + Lemma-3.4 architecture** can cross `beta=4/7`.

Higher positive Irving moments do not repair this: the audited Lemma-3.1 moment family is already weaker than Lemma 3.2 on the critical fixed-numerator branch in the relevant geometry. G508 therefore treats `4/7` as the exact architecture wall, not as a universal impossibility theorem for all future methods.

---

## 6. Sharp remaining deficit for `4/7 <= beta < 7/12`

Although the new joint bound is no longer subcritical beyond `4/7`, it still improves the size of the theorem gap on the low/intermediate residual side.

Its balanced excess is
\[
D_J(\beta)=\frac{7\beta-4}{6}.
\tag{38}
\]
Route213's hostile-certified Irving orientation has residual-dependent excess
\[
D_I(\beta,\rho)=\frac{\lambda-\rho}{4}.
\tag{39}
\]
The two cross at
\[
\boxed{
\rho_\times(\beta)=\frac{5-8\beta}{3}.
}
\tag{40}
\]
Whenever `D_J<D_I`, one has `rho<rho_x`, and then the balancing cutoff (4) is still nonnegative; indeed
\[
\rho_\times\le\frac{1-\beta}{3}
\iff
\beta\ge\frac47.
\]
Thus the two estimates can be combined honestly into the exact currently certified/candidate gap profile
\[
\boxed{
D_{\rm best}(\beta,\rho)
=
\min\left\{
\frac{7\beta-4}{6},
\frac{2\beta-1-\rho}{4}
\right\},
\qquad
\frac47\le\beta<\frac7{12}.
}
\tag{41}
\]

At the hostile top,
\[
\beta\to\frac7{12},\qquad
D_J\to\frac1{72},\qquad
\rho_\times\to\frac19,
\tag{42}
\]
while `D_I` decreases from `1/24` to `0` as `rho` runs from `0` to `1/6`. Hence after G508 the **worst remaining fixed-power deficit anywhere on the structural core is at most `N^{-1/72+o(1)}`** near the hostile top.

A future theorem only needs to beat (41), not the original Route200 wall.

Equivalent exact sufficient gains are:

- residual-family gain `R^{-eta}`:
  \[
  \boxed{\eta>D_{\rm best}/\rho}\qquad(\rho>0);
  \tag{43}
  \]
- giant-prime gain `p^{-sigma}`:
  \[
  \boxed{\sigma>\frac{D_{\rm best}}{1/2-\rho}};
  \tag{44}
  \]
- direct `N`-scale gain: any `N^{-D_best-epsilon}`.

These replace Route213's larger one-branch target on the portion where the joint convolution is stronger.

---

## 7. Vector-valued Baker / residual large sieve / signed Möbius status

G487's desired vector-valued Baker theorem would pay the structured residual coefficient family by `||c||_2` and would delete
\[
\rho>\frac{11\beta-6}{3}.
\tag{45}
\]
G508 does not find such a published theorem. More importantly, below `beta=4/7` the new joint convolution makes (45) unnecessary by treating the complete residual family directly.

For `beta>=4/7`, (45) remains a legitimate future target. Current scalar Baker/Irving `max_a` estimates followed by Cauchy restore the second square root and return the old `R` cost; complete numerator Parseval gives
\[
N^{3\beta/2+1/4+o(1)},
\tag{46}
\]
which is supercritical throughout the strip.

Likewise, no audited current theorem gives a fixed `R^{-eta}` improvement on the actual signed varying-modulus family. Classical Mertens cancellation is only `N^{-o(1)}` at fixed `R=N^rho`, while any fixed cell with positive (41) requires a genuine fixed power.

The physical Möbius sign is therefore preserved but not used as an unproved cancellation source.

---

## 8. Two-axis tensor-CRT reduction — the entropy obstruction can be removed from the whole structural band

G489 split **all three** balanced Type-III variables into residues modulo `r`. That eliminated the complementary Fourier cost but shortened every prime-field interval from `T=N^{beta/3}` to `T/r`; Bourgain--Garaev Theorem 13 then required
\[
\beta-3\rho>
\left(\frac12+\varepsilon\right)(1/2-\rho),
\]
leaving a high-residual entropy gap.

G508 observes that the third residue split is unnecessary. Starting from CRT
\[
e_{pr}(K\overline{d\ell k})
=
e_p(K\overline r\,\overline{d\ell k})
 e_r(K\overline p\,\overline{d\ell k}),
\tag{47}
\]
split only `d` and `ell` into residue classes modulo `r`:
\[
d=a+rx,\qquad \ell=b+ry.
\tag{48}
\]
For fixed `(a,b)`, the residual factor in (47) becomes an **arbitrary bounded unary coefficient in `k`**:
\[
e_r(c_{a,b,p}\overline k),
\tag{49}
\]
which is legal in Bourgain--Garaev Theorem 13. The giant-prime phase is a three-inverse prime-field sum on interval lengths
\[
\frac Tr,\qquad \frac Tr,\qquad T.
\tag{50}
\]

Summing the actual residue-block volumes produces no positive power of `r`:
\[
\sum_{a,b}|I_{d,a}||I_{\ell,b}|\,T\asymp T^3.
\tag{51}
\]
Thus any uniform prime-field relative saving `p^{-eta}` restores with no complementary residual cost.

The exact BG13 entropy condition is now
\[
\boxed{
\beta-2\rho>
\left(\frac12+\varepsilon_{BG}\right)(1/2-\rho).
}
\tag{52}
\]
At zero theorem margin its edge is
\[
\boxed{
\rho<\frac{4\beta-1}{6}.
}
\tag{53}
\]
But throughout the complete Route213 structural core,
\[
\frac{4\beta-1}{6}-(2\beta-1)
=
\frac{5-8\beta}{6}>0
\qquad(\beta<7/12).
\tag{54}
\]
Therefore **two-axis splitting makes the Bourgain--Garaev entropy hypothesis source-legal on the entire giant-prime × residual exponent interval**, with fixed margin on every compact `beta<7/12` strip.

This is a real structural improvement over G489. It does not yet give a new explicit numerical polygon, because BG13 states only an existential
\[
\eta=\eta(\varepsilon_{BG},3)>0.
\]
A direct Route200 deletion from this tensor bound requires
\[
\boxed{
\eta>
\frac{16\beta-9}{24(1/2-\rho)}.
}
\tag{55}
\]
The printed theorem provides no numerical lower bound with which to certify (55).

The older explicit trilinear bounds remain insufficient even after the improved two-axis split. Relative to the original Type-III volume, the Bourgain--Garaev explicit bound gives
\[
N^{f_{BG,2}+o(1)},
\qquad
\boxed{
f_{BG,2}=\frac5{36}-\frac{3\beta}{16}+\frac{7\rho}{72}>0,}
\tag{56}
\]
and the Petridis--Shparlinski bound gives
\[
N^{f_{PS,2}+o(1)},
\qquad
\boxed{
f_{PS,2}=\frac18-\frac{5\beta}{24}+\frac\rho8>0.}
\tag{57}
\]
Both are already losses rather than savings at the easiest post-`9/16` corner. For example at `(beta,rho)=(9/16,0)`,
\[
f_{BG,2}=\frac{77}{2304},
\qquad
f_{PS,2}=\frac1{128}.
\tag{58}
\]
So no explicit current finite-field theorem extends (7) beyond `beta=4/7`.

---

## 9. Trace functions, complementary divisor switching, and whole-cell guardrails

### Fixed-prime trace/Möbius theorems

The strongest audited fixed-prime Möbius–trace interfaces require residual length beyond approximately the square root of the prime modulus. Here
\[
R=N^\rho,\qquad p=N^{1/2-\rho},
\]
so even the formal threshold
\[
R>p^{1/2+\varepsilon}
\]
would force `rho>1/6+epsilon'`. But every strict structural Route205 residual satisfies
\[
\rho\le\lambda<1/6.
\]
Thus these fixed-prime trace theorems do not attach to a whole residual cell.

### Complementary divisor switching

The successful G508 grouping `t=rm` is itself the useful divisor-switching move: it preserves the entire residual family and only pays divisor multiplicity.

By contrast, any further strategy that requires a nontrivial factorization of `r` cannot be a whole-cell theorem, because every dyadic residual cell contains prime residuals. Such a strategy may still delete a factorable-residual component but cannot close the structural band by itself.

### Transition collars

Route216 distinguishes the structural giant-prime × tiny-residual core from fixed-margin factorization transition collars. G508 assumes the structural `q=pr` anatomy. It does **not** claim that every Route205 transition modulus has such a representation with the required exponent geometry. Those collars remain separate parent work.

---

## 10. Error and source-hypothesis audit

1. **Irving coefficient hypotheses.** Lemma 3.2 permits arbitrary bounded coefficients in both bilinear variables. The joint coefficients (15) are divisor-bounded and hence become bounded after an `N^{o(1)}` normalization. Lemma 3.4 requires the second/long coefficient to equal `1`; G508 groups `r` with the short coefficient-bearing variable precisely to preserve this.
2. **Numerator gcd.** The positive-integer-numerator forms of Irving Lemmas 3.2/3.4 are used; no primitive `(A,n)=1` hypothesis is inserted.
3. **Coprimality.** The inherited inverse condition `(rp,n)=1` becomes exactly the bilinear inverse condition after product grouping. Extra fixed coprimality restrictions are removed by divisor expansion at `N^{o(1)}` cost.
4. **Conductor.** Equation (13) shows the complete material numerator range keeps Irving's conductor factor bounded.
5. **Smooth weights.** Dyadic localization and bounded-variation/Mellin separation reduce the physical product cutoffs to theorem-facing boxes with only logarithmic/subpower cost; no polynomial family is restored.
6. **Prime powers.** Replacing primes by `Lambda` contributes at most
   \[
   C R X^{1/2}N^{o(1)}
   =N^{\beta+1/4+\rho/2+o(1)}.
   \]
   On `rho<=lambda` this is at most `N^{2beta-1/4+o(1)}`, which is `<N^{11/12+o(1)}` throughout `beta<7/12`; hence power-negligible.
7. **Physical sign.** `mu(pr)=-mu(r)` is retained inside the joint coefficient. G508 takes no Mertens cancellation credit.
8. **Family count.** The giant prime is unique. Product grouping has only divisor multiplicity, `N^{o(1)}`. Material frequencies cancel only against the inherited Route125 prefactor.
9. **Zero/principal component.** Not re-deleted sectorwise; the hostile-certified global Route125/135 bookkeeping remains inherited.
10. **Fixed adversarial `N`.** No averaging over the target integer is introduced.

---

## 11. Primary/project source ledger

Controlling sources read directly in this child include:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G508.md`, SHA-256 `216FFA2DE24B48EEE3938BCBEC9E713C9AAA2F7F114A62CD25EC6A45C2CDE32B`.
- Route205 synthesis, SHA-256 `3178364AEF9FD62DA2F2E5DBA5C7B01DCB081B6BBA441C4D52023B21C389A5D6`.
- Route213 synthesis, SHA-256 `27D258E8BEF74D3D51AEE927C6AE5D85C900B9E50425516DBE3EE24E19CD3E20`.
- Route216 synthesis, SHA-256 `D1C1D41CD3AA5A4B2ACC9BC5D600FA11893E6708425B0B6819DD6032409FDFF9`.
- G471 RESULT, SHA-256 `F67830DC522B3D3FBE577CA1B7564736D69650920CB0D5F1A821EE81117725BC`.
- G485 RESULT, SHA-256 `62FD7D2DDFA17317AF6A45054C66FCF232A6E8BE784C8F282D5080FA94BDF819`.
- G486 RESULT, SHA-256 `77582A5A3C59C0F9AED77A16248FA06C7EC02D08E6D0ECF3037CF2B7A2792250`.
- G487 RESULT, SHA-256 `3D0C9E8E36283A574B843D45DBFCFC7BDB351EDC9DD23F890111FF78F49E730D`.
- G489 RESULT, SHA-256 `2C8B9B153B5DE72F4830D9E46F392FB26F821A7162CE1FF6B124890A0490AC84`.
- G473 RESULT, SHA-256 `95FB0049BD849BA6565EA4CCA14A64525910E0EDD5635FB9BE4082D0439B1766`.
- G474 RESULT, SHA-256 `806757EBE9EE4E9D2BA3ADAFF87D1BC15FE8C29699CADC0B2057B849C076173E`.
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, extracted primary text used for Lemmas 3.1/3.2/3.4 and the proof of Theorem 1.3, SHA-256 `2A11E879CE470B9119A0CD1A50CE0C65E758F7D09853D261287D2139C3D10100`.
- J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184v1, local PDF SHA-256 `937F881BD7DE4BD5937618543A3516EA876232A1EA87E44F89E16D5FE711474D`; Theorem 13 was read directly.

The primary Irving statement used here is stronger than a scalar max-over-residue theorem in exactly the needed way: Lemma 3.2 accepts arbitrary bounded bilinear coefficient arrays with a fixed integer numerator, and Lemma 3.4 has the special unit-coefficient Type-I interface explicitly preserved above.

---

## 12. Classification and parent-facing reusable statements

### G508.A — joint residual–Vaughan convolution lemma

On the Route205 structural core, sum the complete residual family into a Vaughan factor before applying Irving:

- Type II: `t=rm`, use Lemma 3.2 on lengths `L` and `RM`;
- Type I: `t=r ell` on the short coefficient-bearing factor, preserving unit long coefficient for Lemma 3.4.

The resulting complete-family bound is
\[
\ll N^{o(1)}
\left(
C R^{1/2}XU^{-1/2}
+C^{1/2}R^{3/2}X^{11/8}
+RX+C^{3/2}RU
\right).
\tag{59}
\]

**Status:** internally proved reduction from the literal Irving source interface, but because it yields a major new positive component region it should receive an independent hostile duplicate before parent promotion.

### G508.B — full residual structural-core deletion below `4/7`

For every fixed-margin cell
\[
9/16<\beta<4/7,\qquad0\le\rho\le2\beta-1,
\]
choose `u=u_*` from (4). Then (59) is
\[
\boxed{O(N^{1-(4-7\beta)/6+o(1)})}.
\]

**Status:** positive literature-dependent component candidate on hostile-certified Route205 ancestry.

### G508.C — exact post-`4/7` theorem deficit

For
\[
4/7\le\beta<7/12,
\]
the best currently available combination of the new joint convolution and Route213 has excess (41). At the hostile top the maximum missing power is `1/72`.

**Status:** proved exponent reduction / theorem target from stated inputs.

### G508.D — two-axis tensor-CRT lemma

Split only two Type-III variables modulo the residual. The third residual CRT phase becomes a legal unary coefficient, so BG13 sees interval product `T^3/r^2` and is entropy-legal throughout the complete structural residual band. No positive residual restoration cost occurs.

**Status:** proved algebra/source-interface lemma; current BG13 quantitative exponent is non-explicit, so no new explicit post-`4/7` numerical region is certified from it.

---

## 13. What remains open

G508 substantially changes the U1 structural-core map, but does not close it:

- `9/16<beta<4/7`: the **giant-prime × tiny-residual structural core** is a new complete residual-band candidate deletion, pending hostile duplicate;
- `4/7<=beta<7/12`: structural core remains live, with exact deficit (41), never worse than `1/72` at the hostile top;
- Route205/216 factorization transition collars remain separate;
- no current explicit BG/PS tensor theorem closes the post-`4/7` band;
- no current vector-valued Baker or signed residual-Möbius theorem matching the exact varying-modulus family was found in the audited source set;
- M1, M2, H4 and other Goldbach anatomy are untouched here.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
