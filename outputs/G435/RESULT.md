# G435 RESULT — blind hostile duplicate of reopened-Baker later-U1 upper-collar deletion

Date: 2026-08-30
Durable child: `goldbach-g435-260830`
Logical session: `s_704a228a5e6877650a972d08`

## Verdict

\[
\boxed{\textbf{PASS}}
\]

The G428 / Route180 reopened-Baker later-U1 candidate survives an independent blind hostile replay. The exact fixed-margin window is

\[
\boxed{
\frac{13}{24}<\beta<\frac{21}{38},
\qquad
5\beta-\frac94<\tau<3-\frac92\beta.
}
\tag{1}
\]

The exact Route175 upper-collar crossover remains

\[
\boxed{\beta=\frac{23}{42},}
\tag{2}
\]

and the reopened window collapses at

\[
\boxed{\beta=\frac{21}{38}.}
\tag{3}
\]

No endpoint/equality collar is promoted. Goldbach remains **OPEN**.

The blind derivation was frozen in `PROVISIONAL.md`, SHA-256

`f45062eab3430908e0a68100417f3b5e0ffc56b3184e3a17d3eeaa2bd4d3a236`

**before** `outputs/G428/*` or Route180 was read. The post-freeze comparison found the same window, ceiling, crossover, Type-II exponents, and physical deletion map.

There is one source-interface clarification, but it does not alter the theorem region: Baker's displayed Type-I Case-1 simplification to a pure `q^(1/2+o(1))` incomplete reciprocal bound should not be interpreted as globally independent of the original `x<=2Q` setup. The primary Fouvry--Shparlinski Lemma 2.1 contains a complete-period term. On the present G435 cells that term is still swallowed by the square-root remainder because

\[
P\le N^{21/38-o(1)}=Q^{21/19-o(1)}\ll Q^{3/2},
\]

so the G428/Route180 Case-1 estimate is valid on the claimed range. If one retains the complete-period contribution explicitly, it produces only the harmless physical term `PR=N^beta`.

---

## 1. Blind protocol and comparison discipline

Task requirement: before freezing `PROVISIONAL.md`, do not read `outputs/G428/*` or Route180.

The blind phase read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G435.md`;
- hostile-certified Routes173 and 175;
- Route125;
- certified G381 smooth-weight/material-frequency interface;
- G404/G405 supporting hostile-certified derivations;
- primary Baker 2012 text;
- primary Fouvry--Shparlinski 2011 text.

The blind provisional was then frozen. Only afterward were

- `outputs/G428/RESULT.md`, SHA-256 `bca6c8fc7ea84cc7dfd562dcf7e2ae41721b45124919e2ec4b6c235724e01502`;
- `outputs/G428/TRACE.md`, SHA-256 `5dc8d70eadfdd4ab8b27e23e08e126c3bf924f4b66fdebb6bcb6d1a9a8aaceec`;
- `synthesis/PARENT_ROUTE_180_reopened_Baker_later_U1_upper_candidate.md`, SHA-256 `c24df704db236f26efd523b677c5f3b4eb99edd20cb2d34f211f98c63fe4028c`

read for hostile comparison.

The final classification is therefore a genuine blind duplicate rather than a paraphrase of G428.

---

## 2. Starting later-U1 geometry

At the reduced primitive-squarefree root,

\[
Q=N^{1/2},\qquad u=pr\asymp N^\beta,
\qquad P=N^\tau,\qquad R=N^{\beta-\tau}.
\]

Route175 leaves the upper U1 collar beginning at

\[
h:=1-\beta.
\]

For

\[
\frac{13}{24}<\beta<\frac{11}{20},
\]

the physical upper endpoint is

\[
d:=6\beta-\frac{11}{4},
\]

and the surviving upper collar is

\[
\boxed{h\le\tau\le d.}
\tag{4}
\]

For

\[
\frac{11}{20}<\beta<\frac{7}{12},
\]

the upper collar is

\[
\boxed{h\le\tau\le\beta.}
\tag{5}
\]

The task is to determine whether Baker can be reopened below Theorem 2 when `P` may exceed `Q`, while maintaining the literal theorem-facing factor hypotheses.

---

## 3. Baker 2012: what is legal to reopen

Primary source:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351--372.

Cached primary text SHA-256:

`a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

Relevant source locations:

- equations (2.24)--(2.25), printed pp.361--362: Heath--Brown decomposition;
- Section 3 setup / Theorem 2: `Q^(1/2)<=x<=2Q`;
- Lemma 9, printed p.363: reciprocal Type-II estimate requiring the two bilinear lengths `<=q`;
- Lemma 10, printed p.363: average fourth reciprocal energy;
- Lemma 11 and proof of Theorem 2, pp.363--364;
- explicit Type-I Case 1 / Case 2 split.

Thus Theorem 2 itself may **not** be quoted as a black box when `P>2Q`. The proof is instead reopened below Theorem 2.

---

## 4. Type II: absorb the complete signed residual before energy

A Type-II HB block writes

\[
p=mn,
\qquad M_0N_0\asymp P,
\qquad M_0\le N_0,
\]

with

\[
P^{1/2}\lesssim N_0\lesssim P^{2/3}.
\]

Put

\[
N_0=N^\eta,
\qquad
\frac\tau2\le\eta\le\frac{2\tau}{3}.
\tag{6}
\]

The reciprocal phase is

\[
e_q(A_j\overline{rmn}).
\]

Absorb the entire signed residual into the shorter HB variable:

\[
\boxed{u=rm,\qquad U=RM_0,\qquad V=N_0.}
\tag{7}
\]

Then

\[
UV=RP=N^\beta.
\]

After the certified Route125 smooth/tensor separation, the merged coefficient is a divisor convolution

\[
c_u=\sum_{rm=u}\kappa(r)a_m\omega(r,m),
\]

with

\[
\boxed{|c_u|\le u^{o(1)}.}
\tag{8}
\]

There is no absolute restoration of the residual family before the theorem; hence no lost `R` factor.

Baker Lemmas 9--10 plus Hölder give the four-term estimate

\[
\boxed{
Q^{9/8}(UV)^{3/4}
+Q U^{3/4}V
+Q UV^{3/4}
+Q^{7/8}UV
}
\tag{9}
\]

up to `N^{o(1)}`.

Substituting

\[
U=N^{\beta-\eta},\qquad V=N^\eta
\]

gives

\[
E_A=\frac9{16}+\frac{3\beta}{4},
\tag{10A}
\]

\[
E_B(\eta)=\frac12+\frac{3\beta}{4}+\frac\eta4,
\tag{10B}
\]

\[
E_C(\eta)=\frac12+\beta-\frac\eta4,
\tag{10C}
\]

\[
E_D=\frac7{16}+\beta.
\tag{10D}
\]

Using the hostile HB endpoints (6),

\[
E_B\le\frac12+\frac{3\beta}{4}+\frac\tau6<1
\]

is equivalent to

\[
\boxed{\tau<3-\frac92\beta.}
\tag{11}
\]

Likewise

\[
E_C\le\frac12+\beta-\frac\tau8<1
\]

requires

\[
\tau>8\beta-4.
\tag{12}
\]

The other two terms require respectively

\[
\beta<\frac7{12},
\qquad
\beta<\frac9{16}.
\tag{13}
\]

The final window lies below `21/38<9/16`, so (13) is automatic.

### Literal Lemma-9 lengths

The theorem-facing factors, not the original prime length `P`, are what Baker Lemma 9 requires to be at most the active modulus.

For `V`,

\[
V\le N^{2\tau/3}<N^{1/2}=Q
\]

throughout the final window.

For `U`, the hostile endpoint is

\[
U\le N^{\beta-\tau/2}.
\]

Using the final Type-I line below,

\[
\tau>5\beta-\frac94,
\]

one gets

\[
\beta-\frac\tau2
<\frac98-\frac{3\beta}{2}
<\frac5{16}<\frac12
\]

for `beta>13/24`. Thus

\[
\boxed{U,V<Q}
\tag{14}
\]

with a fixed power margin, even when `P>Q`.

This is the core reason the Type-II proof legitimately reopens beyond the black-box Theorem-2 range.

---

## 5. Type I: literal Case 1 / Case 2 audit

Baker's Type-I long HB factor is at least `P^(2/3)` at the power scale.

The Case-1 threshold is

\[
N_0>Q^{2/5}P^{1/5}.
\]

All Type-I blocks are therefore automatically in Case 1 if

\[
P^{2/3}>Q^{2/5}P^{1/5},
\]

which is

\[
\boxed{\tau>\frac37.}
\tag{15}
\]

On the final G435 window,

\[
\tau>5\beta-\frac94
>5\cdot\frac{13}{24}-\frac94
=\frac{11}{24}
>\frac37.
\]

Hence:

\[
\boxed{\text{Case 2 is empty on every claimed G435 cell.}}
\tag{16}
\]

This is stronger than merely observing that Case 2 is impossible when `P>Q`.

### Hidden `P<=2Q` issue inside Case 1

Baker's displayed Case-1 proof simplifies the incomplete reciprocal inner sum to `q^(1/2+o(1))`. The primary Fouvry--Shparlinski Lemma 2.1, printed p.292, actually gives a general interval estimate containing a complete-period term as well as a square-root remainder.

For a Type-I long interval of length at most `P`, the complete-period part is of scale `P/q`. On the G435 range

\[
P\le N^{21/38-o(1)}=Q^{21/19-o(1)}.
\]

Therefore

\[
\frac{P}{Q}\le Q^{2/19-o(1)}\ll Q^{1/2},
\]

so the full Lemma-2.1 estimate still simplifies to

\[
q^{1/2+o(1)}
\]

on every claimed cell.

Equivalently, if one refuses this simplification and carries the complete-period term explicitly, the summed physical Type-I contribution acquires only

\[
PR=N^\beta=o(N),
\]

which is harmless.

Thus G428/Route180's Case-1 use is valid **locally on the claimed region**, although the phrase should not be interpreted as a global theorem for arbitrarily large `P/Q`.

The critical Case-1 term after restoring `r` absolutely is

\[
Q^{11/10}P^{4/5}R.
\]

Its exponent is

\[
E_I=\frac{11}{20}+\beta-\frac\tau5,
\]

so Type I is power-saving exactly when

\[
\boxed{\tau>5\beta-\frac94.}
\tag{17}
\]

The hypothetical Case-2 extra lower line

\[
\tau>4\beta-\frac74
\]

is weaker anyway, but (16) shows it is not actually used on the claimed window.

---

## 6. Exact reopened Baker window

The lower Type-II condition (12) is weaker than the Type-I line (17) because

\[
\left(5\beta-\frac94\right)-(8\beta-4)
=\frac74-3\beta>0
\]

for `beta<7/12`.

The length and prime-power lower constraints are also weaker.

Hence the exact window reduces to

\[
\boxed{
5\beta-\frac94<\tau<3-\frac92\beta.
}
\tag{18}
\]

It is nonempty precisely when

\[
5\beta-\frac94<3-\frac92\beta,
\]

or

\[
\boxed{\beta<\frac{21}{38}.}
\tag{19}
\]

At the limiting meeting point

\[
\beta=\frac{21}{38},
\qquad
\tau=\frac{39}{76},
\]

both critical inequalities are equalities. Therefore no fixed power saving survives at the ceiling.

The candidate birth line meets the old upper-collar lower edge at

\[
5\beta-\frac94=1-\beta
\iff
\boxed{\beta=\frac{13}{24}.}
\tag{20}
\]

Thus the complete new candidate range is exactly (1).

---

## 7. Exact Route175 upper-collar intersection

Let

\[
L_B:=5\beta-\frac94,
\qquad
U_B:=3-\frac92\beta,
\qquad
h:=1-\beta,
\qquad
d:=6\beta-\frac{11}{4}.
\]

For every `beta>13/24`, `L_B>h`.

In the first later-U1 band, `U_B=d` exactly when

\[
3-\frac92\beta=6\beta-\frac{11}{4},
\]

i.e.

\[
\boxed{\beta=\frac{23}{42}.}
\tag{21}
\]

Therefore the exact fixed-margin deletion map is:

### `13/24<beta<23/42`

Since `d<U_B`, Baker deletes

\[
\boxed{L_B<\tau\le d,}
\tag{22}
\]

where inclusion of the physical endpoint `d` means only that `d` lies a fixed distance from the Baker theorem boundary for each fixed beta in this open beta interval. The theorem equality `tau=L_B` remains excluded.

### `beta=23/42`

Here

\[
U_B=d=\frac{15}{28}.
\]

The Baker upper theorem margin vanishes at `tau=d`, so only

\[
L_B<\tau<d
\]

is covered.

### `23/42<beta<11/20`

Baker deletes

\[
\boxed{L_B<\tau<U_B,}
\tag{23}
\]

leaving upper-collar pieces

\[
[h,L_B]\cup[U_B,d]
\]

including the equality collars.

### `11/20<beta<21/38`

The physical upper collar is `[h,beta]`. Baker deletes

\[
\boxed{L_B<\tau<U_B,}
\tag{24}
\]

leaving

\[
\boxed{[h,L_B]\cup[U_B,\beta].}
\tag{25}
\]

At `beta=21/38`, `L_B=U_B=39/76`; the new open deletion disappears.

Thus both requested landmarks are independently certified unchanged:

\[
\boxed{
\beta_{\rm crossover}=\frac{23}{42},
\qquad
\beta_{\rm ceiling}=\frac{21}{38}.
}
\]

---

## 8. Why the P>Q reopening is genuinely necessary

The lower Baker line crosses `tau=1/2` at

\[
5\beta-\frac94=\frac12
\iff
\boxed{\beta=\frac{11}{20}.}
\]

Therefore for

\[
\frac{11}{20}<\beta<\frac{21}{38},
\]

every point in the reopened Baker window has

\[
\tau>\frac12,
\qquad P>Q.
\]

The second band cannot be obtained by merely rephrasing Baker Theorem 2; the below-Theorem proof reopening is essential.

---

## 9. Selector restoration

Route175/G405 certifies the whole-U1 selector: a U1 fiber has exactly one upper prime in the relevant upper-prime range. On a selected Baker-good prime cell the exact selector weight of that genuine prime is therefore `1`.

Consequently the selector is discharged before extending the prime sum to `Lambda` for the Heath--Brown decomposition.

No factor `omega(u)` and no multiplicity of alternative prime tags is restored. The residual `r` remains the complete signed residual until it is absorbed in Type II.

---

## 10. Smooth weights and full Route125 frequency family

The exact Route125 post-Poisson amplitude has the hostile-certified smoothness/tensor properties of Route125/G381.

Before the HB grouping, separate the analytic amplitude into one-variable/tensor pieces at only `N^{o(1)}` cost. After `u=rm`, the residual and the shorter HB coefficient remain in the same divisor-bounded merged coefficient. Mellin twists behave harmlessly, e.g.

\[
m^{it}=(u/r)^{it},
\]

so no forbidden dependence on the other theorem-facing HB variable is created.

The material frequency length is

\[
H=N^{\beta-1/2+o(1)},
\]

and the Poisson prefactor is `H^{-1}` at power scale. Applying the Baker estimate separately to material frequencies `|j|<=HN^eta` and restoring them costs only `N^eta`, chosen below the fixed theorem margin. The farther smooth Fourier tail is arbitrary-power small.

Thus the complete Route125 nonzero material-frequency family is restored; there is no target/shift averaging substitute.

---

## 11. Prime powers

The HB identity is applied to a `Lambda` extension of the genuine selected prime sum. Proper prime powers are then subtracted.

Their support has cardinality `P^(1/2+o(1))`, so trivial restoration gives

\[
QRP^{1/2}N^{o(1)}.
\]

Its exponent is

\[
E_{pp}=\frac12+\beta-\frac\tau2.
\]

On the later upper collar `tau>=1-beta`,

\[
E_{pp}\le\frac{3\beta}{2}<1
\]

throughout `beta<21/38`. Proper prime powers therefore introduce no new boundary.

---

## 12. Arbitrary numerator descent

For a nonzero material frequency let

\[
D=(A_j,q),\qquad q=Dq',
\]

so the numerator is primitive modulo `q'`.

### Source-good descended layers

If the Type-II factors `U,V` remain at most `q'`, the same Baker Lemmas 9--10 apply to the descended modulus family. Every positive modulus-length power improves.

Type-I Case 1 remains source-legal: the full FS Lemma-2.1 interval estimate is valid at arbitrary interval length, and the Case-1 threshold only decreases when `Q` is replaced by `Q/D`.

### Source-bad descended layers

If

\[
q'<\max(U,V),
\]

then on the Baker window both theorem-facing factors are in fact at most `N^(1-beta-o(1))`. Hence source failure forces

\[
\lambda:=\log_N D>\beta-\frac12+o(1).
\]

The complete descended family can then be bounded trivially by

\[
(Q/D)PRN^{o(1)}
=N^{1/2-\lambda+\beta+o(1)}
=o(N).
\]

Thus deep descent is power-saving and no source-bad descended collar appears.

The fixed even Goldbach target is pointwise throughout.

---

## 13. Residual-free endpoint guardrail

The reopened Baker window never reaches the genuine residual-free U1 atom

\[
r=1,\qquad \tau=\beta,
\]

which occurs for `beta>11/20`.

Indeed on that atom the Baker Type-II critical term is `QP^(11/12)`, saving only for

\[
\beta<\frac6{11}<\frac{11}{20}.
\]

Thus G435 certifies the same partial upper-collar deletion as G428/Route180, not a complete later-U1 theorem. The residual-free endpoint remains a separate prime-average obstruction.

---

## 14. Hostile target checklist

| hostile target | G435 finding |
|---|---|
| hidden use of `P<=2Q` | **found and neutralized**: Theorem 2 is not extrapolated; FS Lemma 2.1 complete-period term is explicitly checked and harmless on the claimed window |
| HB factor endpoints | **PASS**: Type II uses `tau/2<=eta<=2tau/3`; merged `U,V<Q` with fixed margin |
| Baker Case 1 vs Case 2 | **PASS, strengthened**: every claimed cell has `tau>11/24>3/7`, hence every Type-I block is Case 1; Case 2 is empty |
| coefficient norms after residual absorption | **PASS**: divisor convolution remains `N^{o(1)}` |
| lost residual family | **none**: full signed `kappa(r)` is absorbed before Type-II energy |
| selector restoration | **PASS** via unique U1 upper-prime whole-fiber selector |
| full material frequency family | **PASS** via Route125/G381 prefactor-frequency cancellation and smooth tail |
| smooth weights | **PASS** via certified tensor/bounded-variation interface |
| prime powers | **PASS**: `QRP^(1/2)=o(N)` |
| numerator descent | **PASS**: source-good layers improve; source-bad deep descent is trivial-power-saving |
| equality collars | **remain open** |
| `21/38` ceiling | **unchanged** |
| `23/42` crossover | **unchanged** |

---

## 15. Classification

- Baker HB decomposition / Lemmas 9--10: **literature, primary checked**.
- FS Lemma 2.1 incomplete reciprocal estimate used in the Type-I hostile repair: **literature, primary checked**.
- residual-absorbed four-term Type-II estimate: **proved from Baker Lemmas 9--10 + Hölder; independently rederived**.
- exact Type-I line `tau>5beta-9/4`: **proved source map**.
- exact Type-II upper line `tau<3-9beta/2`: **proved source map**.
- fixed-margin window (1): **PASS**.
- Route175 intersection and crossovers: **proved algebra, PASS**.
- full smooth/frequency/selector/prime-power/descent restoration on the attached certified primitive-squarefree interface: **PASS**.
- complete later-U1 upper collar: **NOT PROVED**.
- H5 as a whole: **NOT PROVED**.
- Goldbach conjecture: **OPEN**.

## Parent-facing statement

> **G435 blind hostile certification of Route180.** On the hostile-certified reduced primitive-squarefree later-U1 anatomy, reopen Baker 2012 below Theorem 2. Keep the complete signed residual through Heath--Brown Type II and absorb it into the shorter factor before Lemmas 9--10. Check Type I directly from Case 1 and the full incomplete reciprocal estimate. Then every fixed-margin cell satisfying
> \[
> 13/24<\beta<21/38,
> \qquad
> 5\beta-9/4<\tau<3-(9/2)\beta
> \]
> is power-saving after complete Route125 smooth-weight, material-frequency, selector, prime-power, and numerator-descent restoration. The Route175 physical crossover remains `23/42`; the theorem window collapses at `21/38`. Equality collars and the genuine `r=1` atom remain open. The candidate is independently hostile-certified at this component level.

**Goldbach remains OPEN.**
