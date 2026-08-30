# Parent route 005 — repairing the missing triangular cutoff in Huang–Li equation (18)

Date: 2026-08-28

Status: **[independently_audited_repair]**. The finite algebra identity identifying the missing wedge is verified exactly. G35 independently audited the complementary-divisor algebra, tails, and full-EH two-endpoint error; G36 independently audited the wedge main term, infinite-`b` extension, Euler product, and Abel summation. After the parameter correction `B=(log N)^(A+4)`, both audits support the analytic repair under Huang–Li's original full ordinary-EH hypothesis. This repairs the identified equation-(18) proof gap only; Huang–Li's theorem remains conditional on its unproved EH/EH_mu hypotheses. G36 also found that the same wedge is not controlled by Cantarini's stated endpoint-only diagonal inputs for general `theta>=1/2`, so this repair does **not** validate that displayed weakening.

## 1. The algebraic issue

Let `N` be even, `0<theta<1`, `alpha=N^theta`, and

\[
K:=\frac{N-1}{\alpha}.
\]

Huang–Li define

\[
S_2(\alpha)=\sum_{n<N}\Lambda(n)\mu^2(N-n)
\sum_{\substack{d\mid N-n\\d>\alpha}}\mu(d)\log(1/d).
\]

Putting `m=N-n` and `k=m/d`, the exact condition `d>alpha` is

\[
k<m/\alpha=(N-n)/\alpha.
\]

For squarefree `m`,

\[
\mu^2(m)\mu(m/k)=\mu(m)\mu(k),
\]

so the exact complementary-divisor form is

\[
S_2(\alpha)=
\sum_{n<N}\Lambda(n)
\sum_{\substack{k\mid N-n\\k<(N-n)/\alpha}}
\mu(N-n)\mu(k)\log\frac{k}{N-n}.
\tag{T}
\]

In displayed equation (18) of arXiv:2005.03811v2, the inner triangular restriction is replaced by the rectangular region

\[
k<K,\qquad n<N,\qquad n\equiv N\pmod k,
\]

without retaining `n<N-alpha k`. Define that rectangular expression by `Rect_2(alpha)`. Then the exact discrepancy is

\[
\boxed{Rect_2(\alpha)-S_2(\alpha)=W_\alpha(N),}
\tag{W0}
\]

where

\[
\boxed{
W_\alpha(N)=
\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_{k<K}\mu^2(dk)\Lambda(N-dk).
}
\tag{W1}
\]

The identity follows by parameterizing the omitted wedge by `d=(N-n)/k<=alpha`. Since

\[
\mu(dk)\mu(k)=\mu(d)\mu^2(dk),
\]

all nonsquarefree/overlapping cases are automatically zero.

The script `outputs/PARENT/huang_li_eq18_identity_check.py` verifies (W0) and (W1) over many finite samples. The correct triangular form agrees with the original high-divisor sum to numerical roundoff, while the displayed rectangular form can differ by order `N` at finite scales.

## 2. Interval-progression form of the wedge

Use

\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b).
\]

Writing `n=N-dk`, the condition `k<K` is `N-dK<n<N`. Hence exactly

\[
W_\alpha(N)=
\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_{b<\sqrt N}\mu(b)
\sum_{\substack{N-dK<n<N\\n\equiv N\pmod{[b^2,d]}}}\Lambda(n).
\tag{W2}
\]

Endpoint/floor conventions alter this by at most a negligible `N^theta polylog(N)` term and can be fixed explicitly in a formal version.

This formula is the key observation: the missing wedge is an **ordinary prime-distribution** object, not a Möbius-twisted one.

## 3. Truncate the square divisor

Let

\[
B=(\log N)^{A+C_0}
\]

with `C_0` an absolute safety margin (e.g. 6 or larger).

The `b>B` contribution is bounded by the same absolute-value calculation used for the `b>B` tail of Huang–Li's `S_1(alpha)`, since (W2) only restricts the `n`-interval further. Thus, after increasing `C_0` if needed,

\[
W_{>B}\ll_A N(\log N)^{-A}.
\tag{W3}
\]

Likewise the terms with `(bd,N)>1` are supported on prime powers whose underlying prime divides `N`; the argument used after Huang–Li equation (15) gives

\[
W_{(bd,N)>1}\ll \alpha B(\log N)^2
=o_A(N(\log N)^{-A})
\tag{W4}
\]

for fixed `theta<1` after choosing the asymptotic range sufficiently large.

Therefore it remains to treat `b<=B` and `(bd,N)=1`.

## 4. Ordinary EH controls the interval error

Put

\[
q=[b^2,d].
\]

For `b<=B`, `d<=alpha=N^theta`,

\[
q\le \alpha B^2=N^\theta(\log N)^{2A+2C_0},
\]

which is inside the ordinary-EH range assumed by Huang–Li after harmlessly enlarging their logarithmic parameter.

For `(q,N)=1`, write

\[
E(y;q,N):=
\sum_{\substack{n\le y\\n\equiv N\pmod q}}\Lambda(n)-\frac{y}{\varphi(q)}.
\]

Then

\[
\sum_{\substack{N-dK<n<N\\n\equiv N\pmod q}}\Lambda(n)
=
\frac{dK}{\varphi(q)}
+E(N^-;q,N)-E((N-dK)^+;q,N)
+O(\log N),
\tag{W5}
\]

where the endpoint notation only records the strict inequalities.

The crucial point is that Huang–Li's ordinary EH contains `max_{y<=N}`. Hence both endpoint discrepancies in (W5) are covered by the same hypothesis. Grouping pairs `(b,d)` by `q=[b^2,d]`, using the same `tau_3(q)` multiplicity bound and Cauchy–Schwarz as in their estimate of `E_1(alpha)`, gives

\[
\boxed{E_W(\alpha)\ll_A N(\log N)^{-A}.}
\tag{W6}
\]

This is essentially the Huang–Li `E_1` argument with `E(N)-E(N-dK)` in place of `E(N)`; the `max_y` makes the extra endpoint free up to a factor 2.

## 5. Main term

The main term from (W5) is

\[
M_W
=K\sum_{d\le\alpha}\mu(d)\log(1/d)d
\sum_{\substack{b\le B\\(bd,N)=1}}
\frac{\mu(b)}{\varphi([b^2,d])}.
\tag{W7}
\]

Extending the `b`-sum to infinity still costs an admissible amount, but the extra factor `dK` must be tracked explicitly. From Huang–Li's identity

\[
\frac1{\phi([b^2,d])}=\frac{\phi((b,d))}{b\phi(b)\phi(d)}
\]

for squarefree `b,d`, the absolute tail before multiplication by `K` is at most

\[
\log N\sum_{d\le\alpha}\frac{\mu^2(d)d}{\phi(d)}
\sum_{b>B}\frac{\mu^2(b)(b,d)}{b\phi(b)}.
\]

Repeat Huang–Li's decomposition `(b,d)=sum_{r|(b,d)}phi(r)` and substitute `b=rb_1`, `d=rd_1`. Their Lemma-3 majorant acquires exactly the factor `rd_1`, giving

\[
\ll \log N\sum_{r\le\alpha}\frac1{\phi(r)}
\left(\sum_{d_1\le\alpha/r}\frac{d_1}{\phi(d_1)}\right)
\left(\sum_{b_1>B/r}\frac1{b_1\phi(b_1)}\right).
\]

Using the standard bounds

\[
\sum_{m\le X}\frac m{\phi(m)}\ll X,
\qquad
\sum_{m>Y}\frac1{m\phi(m)}\ll \min(1,Y^{-1}),
\qquad
\sum_{r\le X}\frac1{\phi(r)}\ll\log X,
\]

and `min(1,r/B)<=r/B`, this is

\[
\ll \frac{\alpha\log N\log\alpha}{B}.
\]

After multiplying by `K`,

\[
\boxed{\text{extended-}b\text{ tail}\ll
\frac{K\alpha\log N\log\alpha}{B}
\ll\frac{N(\log N)^2}{B}}
\tag{W8}
\]

since `K alpha asymp N`. Thus `B=(log N)^{A+C_0}` with `C_0>=4` gives `O_A(N/log^A N)`. This explicit extra-`d` calculation is one of the main points for independent review.

Huang–Li's Euler-product calculation then gives

\[
M_W
=K\mathcal A(N)
\sum_{\substack{d\le\alpha\\(d,N)=1}}
\frac{\mu(d)\log(1/d)d\,g_N(d)}{\varphi(d)}
+O_A(N(\log N)^{-A}).
\tag{W9}
\]

## 6. Weighted consequence of Huang–Li Lemma 2

Define

\[
a_N(d):=
\mathbf 1_{(d,N)=1}
\frac{\mu(d)\log(1/d)g_N(d)}{\varphi(d)},
\qquad
A_N(x):=\sum_{d\le x}a_N(d).
\]

Huang–Li Lemma 2 proves, uniformly for `x` with `log N << log x`,

\[
\mathcal A(N)A_N(x)
=\mathfrak S(N)+O(e^{-c\sqrt{\log x}}).
\tag{HL2}
\]

We need the weighted sum `sum d a_N(d)`. Abel/partial summation gives

\[
\sum_{d\le R}d a_N(d)
=R A_N(R)-\int_1^R A_N(t)\,dt.
\tag{PS}
\]

Take `R=alpha=N^theta` and split the integral at `R_0=R^{1/2}`. On `[R_0,R]`, `log N << log t` with a constant depending only on fixed `theta`, so (HL2) applies uniformly. The constant term `S(N)/A(N)` cancels between `R A_N(R)` and the integral over `[R_0,R]` **up to the expected boundary remainder** `S(N)R_0/A(N)`. We do not need Lemma 2 below `R_0`: from `|a_N(d)|<<log^2(d)/d`,

\[
\int_1^{R_0}|A_N(t)|dt\ll R_0(\log R)^2.
\]

Also `S(N)<<log log N` and `A(N)` is bounded below by the positive full Euler product, so the boundary constant contributes only `O(R_0 log log N)`. The Lemma-2 errors on `[R_0,R]` contribute

\[
\ll R e^{-c'\sqrt{\log R}}.
\]

Since

\[
R_0(\log R)^2=R^{1/2}(\log R)^2=o\!\left(R e^{-c'\sqrt{\log R}}\right),
\]

all small-range and boundary terms are absorbed. Therefore

\[
\boxed{
\mathcal A(N)
\sum_{\substack{d\le\alpha\\(d,N)=1}}
\frac{\mu(d)\log(1/d)d\,g_N(d)}{\varphi(d)}
\ll
\alpha e^{-c'\sqrt{\log\alpha}}.
}
\tag{W10}
\]

Since `K alpha asymp N` and `log alpha asymp log N`, (W9) yields

\[
\boxed{M_W\ll_A N(\log N)^{-A}}
\tag{W11}
\]

for every fixed `A`.

Combining (W3), (W4), (W6), and (W11),

\[
\boxed{W_\alpha(N)\ll_A N(\log N)^{-A}.}
\tag{W12}
\]

## 7. Candidate repaired Huang–Li theorem

If (W12) is correct, then the displayed rectangular equation (18) differs from the exact triangular high-divisor sum only by an admissible error under the **same full ordinary-EH assumption already present in Huang–Li's theorem**. Their subsequent `EH_mu` treatment of the rectangular `S_3-S_4` then goes through.

Thus the original conditional theorem appears repairable as follows:

> **Candidate repair.** Assume the same ordinary EH and Möbius-twisted EH hypotheses as Huang–Li, with harmless additional logarithmic slack. Then the missing triangular cutoff in equation (18) contributes `W_alpha(N)=O_A(N/log^A N)`, so their equations (17), (22), and eventual Goldbach consequence remain valid.

This is a repair of a proof step, **not** an unconditional Goldbach result.

## 8. Why Cantarini Theorem 7 is different

Cantarini 2026 replaces the ordinary-EH input by the endpoint diagonal hypothesis

\[
\sum_{q\le N^\theta\log^C N,(q,N)=1}
\left|\sum_{n<N,n\equiv N(q)}\Lambda(n)-\frac{N}{\varphi(q)}\right|
\ll_A N(\log N)^{-A},
\]

and replaces twisted EH by endpoint diagonal `dEH_{mu,log}`. His proof then imports the same rectangular split

\[
S_2=S_3-S_4+O_A(N/\log^A N).
\]

The repair above needs the lower endpoint `y=N-dK` in (W5). Endpoint-only diagonal control at the single target `N` does **not** directly control these varying lower endpoints. Applying the diagonal conjecture separately at a different target for each modulus does not provide a summed bound over those moduli.

Therefore, at present:

- Huang–Li full-EH theorem: **candidate repaired** by (W12).
- Cantarini Theorem 7 under only endpoint diagonal classical input: **proof gap remains** unless an additional argument controls `W_alpha` from the stated diagonal hypotheses.

No claim is made here that Cantarini's theorem is false; only that the displayed proof does not presently justify the missing wedge from the stated endpoint-only assumptions.

## 9. Consequence for Parent Route 004

`PARENT_ROUTE_004_signed_diagonal_modulus.md` used the rectangular Huang–Li/Cantarini high-divisor identity as exact. That status must be withdrawn. Any future signed complementary-modulus criterion must either:

1. retain the exact triangular cutoff `n<N-alpha k`, or
2. add a separate wedge hypothesis/estimate.

The attractive endpoint-only scalar `E_sc` from Route 004 is therefore not yet a proved sufficient criterion in its current form.

## 10. Parent self-audit of the two most dangerous estimates (continuation)

The following strengthens Sections 5–6 but does **not** replace independent G33/G34 review.

### 10.1 The `b>B` extension with the extra factor `dK`

After using the squarefree identity

\[
\phi([b^2,d])=\frac{b\phi(b)\phi(d)}{\phi((b,d))},
\]

the absolute tail that must be controlled in (W8), apart from the outside factor `K log N`, is

\[
T(B,\alpha):=
\sum_{d\le\alpha}\frac{d}{\phi(d)}
\sum_{b>B}\frac{(b,d)}{b\phi(b)}.
\]

Squarefree restrictions may be discarded for an upper bound. Use

\[
(b,d)=\sum_{r\mid(b,d)}\phi(r).
\]

Writing `d=r d_1`, `b=r b_1` and using the elementary inequality
`phi(rs)>=phi(r)phi(s)` gives

\[
T(B,\alpha)
\ll
\alpha\sum_{r\ge1}\frac{1}{r\phi(r)}
U(B/r),
\qquad
U(x):=\sum_{m>x}\frac1{m\phi(m)}.
\]

The standard bounds

\[
\sum_{m\le x}\frac{m}{\phi(m)}\ll x,
\qquad
U(x)\ll \frac{\log\log(3x)}{x}\quad(x\ge1),
\]

and `U(x)=O(1)` for `0<x<1`, together with

\[
\sum_{r\le B}\frac1{\phi(r)}\ll\log B,
\qquad
\sum_{r>B}\frac1{r\phi(r)}\ll\frac{\log\log(3B)}{B},
\]

yield

\[
\boxed{
T(B,\alpha)
\ll
\frac{\alpha\log B\log\log(3B)}{B}.
}
\tag{W8a}
\]

Therefore, since `K alpha <= N`, the actual extension error is

\[
\boxed{
\ll
\frac{N\log N\log B\log\log(3B)}{B}.
}
\tag{W8b}
\]

With Huang–Li's original `B=(log N)^{A+4}`, this is `O_A(N/log^A N)` with more than two spare powers of `log N`. Thus the extra `dK` does **not** force a stronger ordinary-EH range or a larger value of `B`.

### 10.2 Uniform Abel summation from Huang–Li Lemma 2

Let

\[
a_N(d)=1_{(d,N)=1}\frac{\mu(d)\log(1/d)g_N(d)}{\phi(d)},
\quad
A_N(x)=\sum_{d\le x}a_N(d),
\quad
C_N=\frac{\mathfrak S(N)}{\mathcal A(N)}.
\]

For fixed `theta>0`, take `R=alpha=N^theta` and `R_0=R^{1/2}`. On the whole interval `R_0<=t<=R`, the hypothesis `log N << log t` in Huang–Li Lemma 2 holds with constants depending only on `theta`. Reading their proof shows that its exponential remainder may therefore be chosen uniformly on this interval (after an asymptotic threshold depending on `theta`):

\[
A_N(t)=C_N+O_\theta(e^{-c_\theta\sqrt{\log t}}).
\tag{W10a}
\]

Here `1/A(N)=O(1)` uniformly because

\[
\mathcal A(N)\ge
\prod_{p>2}\left(1-\frac1{p(p-1)}\right)>0.
\]

Partial summation gives

\[
\sum_{d\le R}d a_N(d)=R A_N(R)-\int_1^R A_N(t)\,dt.
\]

On `[R_0,R]` the constant term `C_N` cancels except for the boundary contribution `C_N R_0`. On `[1,R_0]`, the pointwise estimate from Huang–Li's proof

\[
|a_N(d)|\ll \frac{(\log d)^2}{d}
\]

gives `A_N(t)=O((log(2t))^3)`. Also `C_N=O(log log(3N))` from the standard upper bound for the Goldbach singular series. Hence

\[
\mathcal A(N)\sum_{d\le R}d a_N(d)
\ll_\theta
R e^{-c'_\theta\sqrt{\log R}}
+R^{1/2}(\log R)^3\log\log(3N).
\tag{W10b}
\]

Multiplying by `K<=N/R` gives

\[
K\mathcal A(N)\sum_{d\le R}d a_N(d)
\ll_\theta
N e^{-c'_\theta\sqrt{\log N}}
+N R^{-1/2}(\log N)^3\log\log(3N)
\ll_{A,\theta}\frac{N}{(\log N)^A}
\tag{W10c}
\]

for every fixed `A`. This supplies the missing uniformity details in (W10)–(W11). The earlier phrase “the constant main term cancels” should be read with the harmless `C_N R_0` boundary term retained as above.

### 10.3 Current source check

The current arXiv HTML for Huang–Li is v2 dated 2022-08-28. Lines around their displayed (18) still pass from the condition `k<(N-n)/alpha` to the rectangular sum `k<(N-1)/alpha`, `n<N`, without `n<N-alpha k`. No erratum/correction was found in a targeted web search on 2026-08-28.

Cantarini arXiv:2607.09110v1, Section 2, Theorem 7 assumes only the endpoint classical diagonal discrepancy (his (2.1)). Its proof explicitly says “Continuing to follow [13], we split S_2(alpha)” and imports the same rectangular `S_3-S_4` formula. The current arXiv version found on 2026-08-28 is still v1.

The wedge repair above uses

\[
E(N;q,N)-E(N-dK;q,N),
\]

so Huang–Li's full ordinary EH, with `max_{y<=N}`, directly supplies both endpoints. Cantarini's endpoint-only (2.1) directly supplies only the first endpoint. No identity deriving the varying second endpoint from (2.1) has yet been found. Thus the current parent verdict remains:

- Huang–Li original theorem: **candidate repair strengthened substantially; awaiting independent audit**.
- Cantarini Theorem 7 from the stated endpoint-only inputs: **the displayed proof still has an unfilled wedge-control step**; this is a statement about proof support, not a claim that the theorem itself is false.

## 11. Required adversarial checks

Before promoting (W12), independently verify:

1. exact strict-boundary/floor handling in (W0)–(W2);
2. `b>B` tail with the extra wedge restriction;
3. `(bd,N)>1` prime-power contribution;
4. grouping `[b^2,d]` and EH error in an interval with two endpoints;
5. the explicit tail estimate (W8a)–(W8b);
6. uniformity and the retained `C_N R_0` boundary term in (W10a)–(W10c);
7. whether any source already contains a correction/erratum or a different proof of the diagonal theorem.
