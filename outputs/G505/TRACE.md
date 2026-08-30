# G505 TRACE — blind hostile duplicate of G489 tensor-CRT residual splitting

Date: 2026-08-31
Durable child: `goldbach-g505-260830`
Logical session: `s_8dd7d58d7b43de31036230ee`

## 0. Protocol / blindness ledger

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G505.md` first. The task required a blind derivation before opening G489, Route217, or Route220. That fence was obeyed.

Before unblinding I read only the permitted ancestry needed to reconstruct the physical packet:

- `PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`;
- `PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`;
- `PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`;
- the already-certified G451 balanced Type-III anatomy, and G442 only for source-location/provenance cross-checks.

The blind provisional was written to `outputs/G505/PROVISIONAL.md`, then frozen read-only before any blinded material was opened. Its SHA-256 is

`1A6C4891311F7E1E7E1459BC335AF7E3F09086FE3B0E9B70687D024B60917971`.

Only after that freeze did I read `outputs/G489/RESULT.md`, Route217, and Route220.

The provisional contained one integration overclaim discovered by the unblind comparison: it treated the tensor prime saving as if it could be multiplied into Route213's obstructing Irving branch. G489 correctly warns that the tensor estimate is a second direct estimate on the original Type-III packet. The final result repairs this and uses the direct Route200 threshold.

No Lean/lake command was run. No push was performed. All writes are confined to `outputs/G505`.

## 1. Exact inherited packet

Route200/205 gives, on the primitive squarefree residual-free balanced Type-III off-zero component,

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad
\frac9{16}<\beta<\frac7{12}.
\]

After Route205's factorable-modulus deletion the structural complement has

\[
q=pr\asymp N^{1/2},\qquad
r\asymp N^\rho,\qquad
0\le \rho\le\lambda:=2\beta-1,
\]

with giant prime

\[
p\asymp N^{1/2-\rho}.
\]

The balanced Type-III factor length is

\[
T=P^{1/3}=N^{\beta/3},
\]

and on a fixed Route125 material-frequency/gcd-descent layer the literal sum is

\[
\mathcal T_{pr}(K)=
\sum_{d\asymp T}
\sum_{\ell\asymp T}
\sum_{k\asymp T}
\mu(d)\Lambda(\ell)c(k)
 e_{pr}\!\left(K\overline{d\ell k}\right).
\tag{1}
\]

Here `c(k)` is bounded after smooth localization (equal to one before localization), `q` is primitive squarefree, the inverse support has `(d ell k,q)=1`, and `K=Nh` on each material-frequency layer.

The residual satisfies `r<T` uniformly with a fixed power margin:

\[
\frac\beta3-\rho
\ge \frac\beta3-(2\beta-1)
=1-\frac{5\beta}{3}.
\]

At the hostile top `beta=7/12`, this margin is exactly `1/36`.

## 2. Primary-source audit of Bourgain--Garaev Theorem 13

Primary source independently recovered from the arXiv e-print source, not from G489:

J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184, published in Izvestiya: Mathematics 78 (2014), 656--707.

The arXiv gzip bytes inspected in memory had SHA-256

`DABDF86E005B532BAB1DECE7663D577AD61545C824952C42C75D69EE0BFAA4D9`,

and the decompressed TeX had SHA-256

`47E6937D6B75D7ED5A0652929AF65A87D37D9F667B67939A097C58CC95D76B82`.

The theorem labelled `thm:Kloost 1/2` (Theorem 13 in the paper) states for a prime modulus `p` that if intervals `I_1,...,I_n` satisfy

\[
|I_1|\cdots |I_n|>p^{1/2+\varepsilon},
\]

then, for arbitrary separate complex coefficients `|alpha_i(x)|<=1`, one has

\[
\left|
\sum_{x_i\in I_i}
\alpha_1(x_1)\cdots\alpha_n(x_n)
 e_p(a x_1^{-1}\cdots x_n^{-1})
\right|
< p^{-\delta}|I_1|\cdots |I_n|
\]

for `(a,p)=1` and some `delta=delta(epsilon,n)>0`.

I also read the proof in the primary TeX. It permits unequal interval lengths, refines/wrap-splits intervals as needed, and uses the unary coefficients only through their modulus bounds. Therefore restrictions such as `mu(d)`, normalized `Lambda(ell)`, the bounded `c(k)`, unit masks, and separate smooth unary weights are source-legal.

The theorem's saving exponent is existential. No numerical lower bound for `delta(epsilon,3)` is printed.

## 3. CRT identity

For `(x,pr)=1` and `(p,r)=1`, elementary CRT gives

\[
\boxed{
 e_{pr}(K\bar x)
 =e_p(K\bar r\,\bar x_p)
  e_r(K\bar p\,\bar x_r).}
\tag{2}
\]

The identity and the translated formulas below were checked by 2000 randomized exact modular tests.

## 4. Blind rederivation of G489's full three-variable tensor split

Write

\[
d=a_1+rm_1,\qquad
\ell=a_2+rm_2,\qquad
k=a_3+rm_3,
\]

with each `a_i` a reduced residue modulo `r`. In `F_p` put

\[
y_i=m_i+a_i r^{-1}.
\]

Since `d=r y_1`, `ell=r y_2`, `k=r y_3` modulo `p`, (2) gives exactly

\[
\boxed{
 e_{pr}(K\overline{d\ell k})
 =e_r(K\bar p\,\bar a_1\bar a_2\bar a_3)
 e_p(Kr^{-4}\bar y_1\bar y_2\bar y_3).}
\tag{3}
\]

The `r`-phase is constant on a residue triple. Each `y_i` is a translated prime-field interval of length

\[
M_i(a_i)=T/r+O(1)\asymp T/r.
\]

A modular wrap costs at most a constant number of ordinary intervals. Because `T<p` uniformly, no long-interval pathology appears.

### Exact volume restoration

Let

\[
M_i(a)=\#\{x\in I_i:x\equiv a\pmod r,(x,r)=1\}.
\]

Then exactly

\[
\sum_{a_1,a_2,a_3\in r^\times}
M_1(a_1)M_2(a_2)M_3(a_3)
=
\prod_{i=1}^3 \#\{x\in I_i:(x,r)=1\}
\le T^3.
\tag{4}
\]

Thus a blockwise relative saving `p^{-eta}` restores to `p^{-eta}T^3`, not `r^3` times a worst-case block. There is no new positive `r`-power loss. Finite exact checks for several composite squarefree `r` and interval placements confirmed (4).

The BG entropy condition is

\[
(T/r)^3=P/r^3>p^{1/2+\varepsilon_{BG}},
\]

i.e.

\[
\beta-3\rho>
(1/2+\varepsilon_{BG})(1/2-\rho).
\tag{5}
\]

At zero margin,

\[
\boxed{\rho<\rho_3(\beta):=\frac{4\beta-1}{10}.}
\tag{6}
\]

Endpoint checks:

\[
\rho_3(9/16)=1/8=\lambda,
\qquad
\rho_3(7/12)=2/15<1/6=\lambda.
\]

Therefore G489's core tensor-CRT lemma, no-`r^c` ledger, and entropy line were reproduced blind: **PASS**.

## 5. New strengthening: split only two variables

The blind derivation found that splitting all three variables is unnecessary. Split only

\[
d=a+rm,\qquad \ell=b+rn,
\]

and leave `k` unsplit. Put

\[
y_1=m+a r^{-1},\qquad y_2=n+b r^{-1}
\]

in `F_p`. Then

\[
\boxed{
 e_{pr}(K\overline{d\ell k})
 =e_r(K\bar p\,\bar a\bar b\,\bar k)
 e_p(Kr^{-3}\bar y_1\bar y_2\bar k).}
\tag{7}
\]

This is the decisive observation: the surviving residual `r`-phase depends only on the **single unsplit variable `k`**. It can therefore be incorporated into Bourgain--Garaev's permitted unary coefficient,

\[
\alpha_3(k)
=c(k)1_{(k,r)=1}
 e_r(K\bar p\,\bar a\bar b\,\bar k),
\qquad |\alpha_3(k)|\le1.
\tag{8}
\]

The first two coefficients are similarly

\[
\alpha_1(y_1)=\mu(a+rm)W_1(a+rm),
\]

and normalized

\[
\alpha_2(y_2)=\frac{\Lambda(b+rn)}{\log(2T)}W_2(b+rn),
\]

so the prime-field theorem remains literal.

The exact block volume is now

\[
(T/r)^2T=P/r^2,
\]

and summing the actual two-residue volumes gives the same total `<=T^3`. Hence this partial split also has **no positive power of `r` restoration cost**.

Its entropy condition is

\[
\boxed{
P/r^2>p^{1/2+\varepsilon_{BG}}.}
\tag{9}
\]

At zero margin,

\[
\boxed{
\rho<\rho_2(\beta):=\frac{4\beta-1}{6}.}
\tag{10}
\]

But

\[
\boxed{
\rho_2(\beta)-\lambda
=\frac{5-8\beta}{6}>0
}
\tag{11}
\]

for every `beta<7/12`. Thus **the entire Route213 physical residual strip `0<=rho<=lambda` is entropy-legal under the two-variable split**.

In fact the entropy ratio

\[
R_2(\beta,\rho)
:=\frac{\beta-2\rho}{1/2-\rho}
\]

is minimized on the target closure at `beta=7/12`, `rho=lambda=1/6`, where

\[
R_2=3/4.
\tag{12}
\]

Therefore one may fix once and for all, for example,

\[
\varepsilon_{BG}=1/5,
\]

since `1/2+1/5=7/10<3/4`. Theorem 13 then supplies one uniform existential

\[
\eta_0:=\delta_{BG}(1/5,3)>0
\tag{13}
\]

throughout the entire residual strip. After logs/subpower losses, use any fixed `0<eta_*<eta_0` with slack.

This two-variable split does **not** appear in G489, Route217, or Route220. It removes G489's entropy obstruction for arbitrary squarefree residuals; it does not by itself make the unknown BG exponent numerical.

## 6. Why one-variable splitting is not source-free

If only `d` is split modulo `r`, then the residual factor is of the form

\[
e_r(C\bar\ell\bar k),
\tag{14}
\]

which is a joint function of the two unsplit variables. Bourgain--Garaev Theorem 13 allows a product of **unary** coefficients, not an arbitrary joint mask.

Separating (14) by multiplicative characters brings back square-root character mass. For prime `r`, with

\[
F(u)=e_r(c\bar u),
\]

the multiplicative Fourier transform has principal magnitude `1` and every nonprincipal magnitude `sqrt(r)` by the Gauss-sum identity. Hence

\[
\frac1{r-1}\sum_{\chi\bmod r}|\widehat F(\chi)|
=\frac{1+(r-2)\sqrt r}{r-1}
=r^{1/2}(1+o(1)).
\tag{15}
\]

This was independently checked numerically for prime residuals `11,17,23,29`.

Therefore **two variables are the minimal no-positive-power residue split under the printed unary-coefficient theorem**. A one-variable split would require a genuinely new joint-coefficient or signed character-average theorem.

## 7. Correct prime-saving threshold after unblinding

This is where the blind provisional required repair.

Route200's balanced Type-III bilinear-shadow deficit is

\[
\Delta_{200}(\beta)=\frac{16\beta-9}{24}.
\tag{16}
\]

The tensor theorem gives a direct second estimate on the same Type-III packet. A prime saving `p^{-eta}` therefore directly deletes only when

\[
\eta(1/2-\rho)>\Delta_{200}(\beta),
\]

i.e.

\[
\boxed{
\eta>\eta_{\rm direct}(\beta,\rho)
:=\frac{16\beta-9}{24(1/2-\rho)}.}
\tag{17}
\]

G489's threshold (17) is correct and passes the hostile duplicate.

Route213's hard Irving branch has the smaller/larger depending on location target

\[
\boxed{
\eta_{213}^{\rm ideal}(\beta,\rho)
:=\frac{2\beta-1-\rho}{4(1/2-\rho)}.}
\tag{18}
\]

But (18) is only the threshold **if a theorem can be inserted inside that Irving branch**. The present direct tensor theorem does not establish such an insertion. The blind provisional's use of (18) to claim an automatic collar near `rho=lambda` is therefore withdrawn.

The direct and ideal thresholds cross at

\[
\boxed{
\rho_\times(\beta)=\frac{3-4\beta}{6}.}
\tag{19}
\]

At the hostile top,

\[
\rho_\times=1/9,
\qquad
\eta_{\rm direct}(0)=1/36,
\qquad
\eta_{\rm direct}(1/9)=1/28,
\qquad
\eta_{\rm direct}(2/15)=5/132,
\qquad
\eta_{\rm direct}(1/6)=1/24.
\]

Since the printed BG exponent is not quantified, none of these fixed numerical top cells is certified by Theorem 13 alone.

## 8. New qualitative consequence of the two-variable strengthening

Although no explicit endpoint follows, the two-variable split makes the BG entropy margin **uniform over the whole residual strip**. Let `eta_*>0` be a fixed downgraded version of the uniform exponent in (13). The worst direct threshold over `0<=rho<=lambda` occurs at `rho=lambda`, so it is

\[
\eta_{\max}(\beta)
=
\frac{16\beta-9}
{24(3/2-2\beta)}.
\tag{20}
\]

As `beta downarrow 9/16`,

\[
\eta_{\max}(\beta)\to0.
\]

Hence there exists a fixed, generally non-effective `c=c(eta_*)>0` such that for

\[
\boxed{
\frac9{16}<\beta<\frac9{16}+c,
}
\tag{21}
\]

the **entire Route213 residual exponent strip** of this balanced Type-III structural core satisfies the direct threshold simultaneously.

Equivalently, if one writes an implicit upper boundary using the unknown `eta_*`, then

\[
\boxed{
\beta<
\frac{9+36\eta_*}{16+48\eta_*}
}
\tag{22}
\]

suffices, subject of course to the ambient `beta<7/12` and all inherited structural-transition guards.

This is stronger than G489's stated fixed-`rho_0` qualitative component: the two-split entropy surplus allows the same one fixed BG theorem to be used uniformly for all `rho<=lambda`. However (21)--(22) remain **non-effective literature-dependent candidate component statements**, not a numerical certified parent polygon, because `eta_*` is unquantified and the new two-split strengthening itself has not yet received an independent post-G505 hostile duplicate.

## 9. Scope audit

### 9.1 Arbitrary squarefree residual

Neither full split nor two split needs a divisor of prescribed size inside `r`; both work with the complete residual modulus. Thus the two-split extension applies equally to prime residuals and arbitrary squarefree residuals. No factorability assumption on `r` is introduced.

### 9.2 Nonunit residue classes

The inherited reciprocal packet already imposes `(d ell k,pr)=1`. Residue blocks are only over units modulo `r`; nonunit classes are absent, not assigned a fictitious inverse. Since `T<p` by a large power margin, the giant-prime unit condition is likewise harmless on the supported intervals.

### 9.3 Smooth weights and arithmetic coefficients

BG13 allows arbitrary bounded unary coefficients. The restrictions of `mu`, `c(k)`, and separate smooth weights remain unary after residue splitting. `Lambda(ell)` is divided by `log(2T)` to make it bounded, paying only a logarithm. Prime powers in `Lambda` are therefore included exactly rather than silently discarded.

### 9.4 Fixed adversarial target and material frequencies

The target `N` is never averaged. Material frequencies satisfy

\[
|h|\ll H=N^{\beta-1/2},
\qquad K=Nh.
\]

On the entire residual strip,

\[
p\asymp N^{1/2-\rho}\ge N^{3/2-2\beta},
\]

and

\[
(1/2-\rho)-(\beta-1/2)
\ge 2-3\beta>1/4.
\]

Thus `H<p` with fixed power margin. For nonzero `h`, `p` cannot divide `h`; if `p` also does not divide `N`, the BG numerator is a unit modulo `p` as required.

The exceptional giant primes `p|N` are only `O_beta(1)` choices for fixed `N` at this scale and are isolated/trivially restored as in G489; they are not fed illegally into the prime theorem.

### 9.5 Zero/principal component

BG13 requires a nonzero unit numerator. The `h=0`/principal packet is not controlled here. Route205 is an off-zero balanced Type-III component theorem, and G505 makes no whole-U1 claim.

### 9.6 Physical signs and family counts

On squarefree `q=pr`,

\[
\mu(q)=\mu(p)\mu(r)=-\mu(r).
\]

The `mu(r)` sign is preserved through the CRT split. The proof does not take cancellation credit from it, but it does not replace the physical signed family by a different unsigned object. “No `r^c` restoration” refers only to the new residue-class tensorization; all pre-existing `r`, `p`, frequency, and modulus-family ledgers remain those of Route200/213.

### 9.7 Prime powers and transition collars

The modulus core is squarefree and `p` is an actual prime, so no modulus prime powers arise. Equality/factorization collars left by Route205/216 are outside the strict structural core and are not claimed deleted by G505.

## 10. Exact computational guardrails

The following were checked locally with exact integer/Fraction arithmetic:

1. 2000 random CRT phase identities for `q=pr`;
2. 2000 translated three-split and two-split prime-phase identities;
3. exact block-volume restoration for multiple squarefree composite `r` and shifted intervals;
4. `rho_3(9/16)=1/8`, `rho_3(7/12)=2/15`;
5. `rho_2-lambda=(5-8beta)/6>0` and hostile-top entropy ratio `3/4`;
6. `T/r` hostile-top margin `1/36`;
7. `p/H` hostile-top exponent margin `1/4`;
8. direct/ideal crossover `rho_x=(3-4beta)/6`;
9. prime-residual multiplicative-Fourier `L1 ~ sqrt(r)` obstruction.

These are finite algebra checks, not substitutes for the cited infinite prime-field theorem.

## 11. Unblind comparison / verdict

### G489

- full CRT identity: **PASS**;
- three-variable residue splitting: **PASS**;
- actual block-volume ledger / no positive `r` power: **PASS**;
- BG13 coefficient and interval interface: **PASS**;
- full-split entropy line `(4 beta-1)/10`: **PASS**;
- direct prime-saving threshold (17): **PASS**;
- warning that the tensor estimate cannot simply multiply into Route213's Irving branch: **PASS and repairs G505 provisional**;
- claim that the full-split entropy edge is the end of zero-cost residue splitting: **not false for the full split, but non-optimal**. G505 strengthens it by the two-variable split.

### Route217 / Route220

Both accurately summarize G489's full-split theorem interface, but neither records the two-variable split. Their statement that the tensor entropy range stops at `(4 beta-1)/10` should therefore be updated at the theorem-interface level: the printed BG theorem remains source-legal with zero positive residual power throughout the whole physical Route213 strip by splitting only two Type-III variables.

This does **not** promote an explicit numerical deletion polygon because the unknown BG exponent still controls (17).

## 12. Classification

| Statement | G505 status |
|---|---|
| G489 full three-split CRT identity | **proved_lemma / hostile PASS** |
| full-split no-`r^c` block restoration | **proved_lemma / hostile PASS** |
| full-split entropy line `rho<(4beta-1)/10` | **proved_lemma from literature hypothesis / PASS** |
| G489 direct threshold `(16beta-9)/(24(1/2-rho))` | **proved_lemma / PASS** |
| multiply tensor saving into Route213 hard Irving branch | **refuted as an unsupported black-box insertion** |
| two-variable split identity (7) | **proved_lemma** |
| two-split no-`r^c` restoration | **proved_lemma** |
| two-split entropy line `rho<(4beta-1)/6` | **proved_lemma from BG13 hypothesis** |
| BG entropy legal on every `rho<=lambda` | **proved_lemma** |
| one-variable split free of residual loss | **refuted for the current unary-coefficient interface** |
| uniform existential `p^{-eta_*}` on whole residual strip | **literature-dependent** |
| non-effective whole-core post-9/16 component interval (21) | **candidate_breakthrough / literature-dependent, needs independent promotion audit** |
| explicit numerical endpoint from BG13 | **OPEN** |
| whole U1 / Goldbach | **OPEN** |

Goldbach remains OPEN.
