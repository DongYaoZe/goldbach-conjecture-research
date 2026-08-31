# G577 RESULT — hostile audit of the fixed `m=3`, `N=2^j` 2-adic localization and the current nearly-balanced frontier

Date: 2026-08-31  
Durable child: `goldbach-g577-260831`  
Logical session: `s_0e9404ee7f2b9124543d97b3`

## Executive verdict

**REPAIR/PASS on the 2-adic localization; NO current-theorem deletion of the surviving fixed-`m=3` M2 collar. Goldbach remains OPEN.**

G577 independently rederives the arithmetic assertions in G565 from the hostile-certified Route243/G559 coordinate. For the mandatory fixed target

\[
m_0=3,\qquad N_0=2^j,
\]

with

\[
Q=N_0^{1/2},\qquad H=N_0^{\beta-1/2},\qquad P=N_0^{\beta/2},
\qquad U=P^2=QH,
\]

\[
D=Q/3,\qquad K=D/H,
\qquad \frac47<\beta<\frac7{12},
\]

the corrected G559 Poisson incidence is

\[
\boxed{d'\mid 2^j\mp3kp_1p_2},
\tag{0.1}
\]

with `d=cd'`, `h=ct`, exact coefficient `mu(d')`, Poisson amplitude `H/c`, dual scale `K=D/H` independent of `c`, and a live near-top collar

\[
K(\log N_0)^{-B(A)}\lesssim |k|
\lesssim K(\log N_0)^{C(A)}.
\tag{0.2}
\]

The following three G565 arithmetic claims are exact on the whole live collar:

1. every soluble incidence automatically has
   \[
   \boxed{(kp_1p_2,d')=1};
   \]
2. exact resonance `2^j=\pm3kp_1p_2` is impossible;
3. for every live nonzero `k`,
   \[
   \boxed{v_2(2^j\mp3kp_1p_2)=v_2(k)}.
   \tag{0.3}
   \]

The high-2-adic tail conclusion also survives, but G565's displayed `+1` endpoint remainder needs a bookkeeping repair. Directly retaining the literal G559 `U/d'+1` count and **all `c` layers**, the family `2^T|k` satisfies, up to fixed powers of `log N_0`,

\[
\boxed{
\begin{aligned}
\mathcal C_3(v_2(k)\ge T)
\ll{}& D^2H\,2^{-T}L^{C_1}
      +D^2\,2^{-T}L^{C_2}\\
&+DH^2L^{C_3}+DHL^{C_4},
\qquad L=\log N_0.
\end{aligned}}
\tag{0.4}
\]

The last two terms are the literal integer-count endpoint terms. In particular the dominant endpoint scale is `D H^2 polylog`, not merely `QH` as written in G565 (25). This is still fixed-power smaller than the target `D^2H\asymp Q^2H`, because

\[
\frac{DH^2}{D^2H}=\frac HD=N_0^{\beta-1+o(1)}
\le N_0^{-5/12+o(1)}.
\tag{0.5}
\]

Hence for every `A>0`, choosing

\[
2^T=L^{B_2(A)}
\]

with `B_2(A)` large enough gives

\[
\boxed{\mathcal C_3(v_2(k)\ge T)
\ll_A D^2H L^{-A}.}
\tag{0.6}
\]

So the G565 structural conclusion is unchanged: all high-`v_2` layers are arbitrary-log negligible, while the odd and bounded-`v_2` near-top collar remains critical. The repair is to the endpoint ledger, not to the reduction.

G577 also performs the requested current-source audit of Thomas Wright's *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1. The full current v1 TeX source is accessible and was inspected directly. Wright's actual Theorem 2.2 is stronger/more flexible than the abstract-only shorthand recorded by G565: for the same hypotheses as Fouvry--Radziwill's nearly-balanced theorem it proves arbitrary-log discrepancy uniformly in

\[
\boxed{N_1^{34}X^{-17+\varepsilon}\le Q_1\le N_1X^{-\varepsilon},}
\tag{0.7}
\]

where `X=M_1N_1`; it requires real dyadic coefficient sequences, fixed divisor-function bounds, and the longer `beta` sequence to be Siegel--Walfisz.

For the G577 convolution,

\[
X:=(3K)U=Q^2=N_0,
\]

\[
3K=X^{1/2-\delta},\qquad U=X^{1/2+\delta},
\qquad \boxed{\delta=\beta-\frac12\in\left(\frac1{14},\frac1{12}\right)}.
\tag{0.8}
\]

Already on the main `c=1` layer, `Q_1\asymp d'\asymp X^{1/2}`. Wright's lower bound in (0.7) then requires

\[
34\delta+\varepsilon<\frac12,
\]

so, with fixed margins,

\[
\boxed{\delta<\frac1{68}.}
\tag{0.9}
\]

There is therefore **no overlap at all** with (0.8). The full theorem does include square-root moduli; the obstacle is the allowed imbalance, not a requirement that the modulus be literally `X^{1/2+epsilon}`. For a pointwise `c=X^\gamma` descendant with `d'\asymp X^{1/2-\gamma}`, the same lower-range condition becomes

\[
34\delta+\gamma+\varepsilon<\frac12.
\tag{0.10}
\]

At the deepest formal scale `c\asymp H=X^\delta` this would force `delta<1/70` before any restoration over the `c` family. This is only a source-interface diagnostic: the main `c=1` layer already fails by a wide fixed margin.

Finally, even inside Wright's exponent range a positive attachment to the complete G577 physical sum would require one more theorem-facing reduction. The theorem assumes two **modulus-independent real dyadic sequences** with `|alpha_m|,|beta_n|<=tau_k` for one fixed `k`, and the longer sequence must satisfy the precise Fouvry--Radziwill Siegel--Walfisz condition. A bare semiprime indicator can plausibly be organized into such a divisor-bounded long coefficient, but the full inherited Route243 post-Poisson localizer can couple `c,d',k,p_1,p_2`; G577 does not assume without proof that this coupled amplitude has already been separated into a bounded-mass family of Wright-legal coefficient pairs. Since the exponent range fails anyway, no positive theorem claim depends on resolving this auxiliary attachment.

Thus the fixed `m=3`, `N=2^j` arithmetic is cleaner than the generic fixed-small quotient, but its surviving low-2-adic collar remains at the same conductor-square frontier. No current Wright theorem deletes it.

---

## 1. Certified starting coordinate

Route243, incorporating G551, blind G558, and hostile G559, gives the following fixed-small proper-projector coordinate.

For a fixed admissible squarefree proper quotient `m_0>1`, write

\[
Q=N_0^{1/2},\quad H=N_0^{\beta-1/2},\quad P=N_0^{\beta/2},
\quad U=P^2=QH,
\]

\[
D=Q/m_0,\qquad K=D/H.
\]

After the exact `h`-coprimality expansion

\[
1_{(h,d)=1}=\sum_{c\mid(h,d)}\mu(c),
\]

write

\[
d=cd',\qquad h=ct.
\]

Because `d` is squarefree,

\[
(c,d')=1,
\qquad
\boxed{\mu(d)\mu(c)=\mu(d')}.
\tag{1.1}
\]

The reciprocal phase descends from modulus `cd'` to `d'`, Poisson in `t` has amplitude

\[
\boxed{H/c},
\tag{1.2}
\]

and dual scale

\[
\frac{D/c}{H/c}=\boxed{K=D/H},
\tag{1.3}
\]

independent of `c`. The exact dual congruence is

\[
\boxed{d'\mid N_0\mp m_0kp_1p_2}.
\tag{1.4}
\]

G559 also proves the precise low-frequency count

\[
\mathcal C_{m_0}(|k|\le K_0)
\ll Q^2H\frac{K_0}{K}L^C,
\tag{1.5}
\]

while smooth Fourier decay gives an arbitrary-log upper truncation. Therefore the live region is (0.2), not a single constant-ratio dyadic `k~K` block.

All `c` descendants are retained in G577; no main-layer-only theorem is silently promoted to the full physical statement.

---

## 2. Automatic unit support for `m_0=3`, `N_0=2^j`

The physical proper quotient is `m_0=3`. Since the full modulus `q=3d` is squarefree,

\[
(d,6)=1.
\tag{2.1}
\]

Hence every `c` and `d'` is odd and prime to `3`. The prime variables satisfy `p_i\asymp P\to\infty`, so for all sufficiently large targets they are odd.

Suppose a tuple satisfies

\[
d'\mid 2^j\mp3kp_1p_2.
\]

Let `r|d'` be prime. If `r` divided any of `k,p_1,p_2`, then

\[
3kp_1p_2\equiv0\pmod r,
\]

and the incidence would force

\[
2^j\equiv0\pmod r.
\]

But `r` is odd. Contradiction. Thus

\[
\boxed{(kp_1p_2,d')=1.}
\tag{2.2}
\]

This is an exact local support simplification. It does not introduce cancellation or a family-size saving.

Modulo `3`, independently,

\[
2^j\mp3kp_1p_2\equiv2^j\equiv\pm1\pmod3,
\]

so the full difference is also prime to `3`.

**Classification:** `proved_lemma`.

---

## 3. Exact resonance absence

If

\[
2^j=\pm3kp_1p_2,
\]

then `3|2^j`, impossible. Thus

\[
\boxed{2^j\mp3kp_1p_2\ne0}
\tag{3.1}
\]

throughout the physical family.

As G559 emphasizes, the mechanism is not special to powers of two: on the retained primitive-numerator layer `(N_0,m_0)=1`, while a resonance would force `m_0|N_0`. The power-of-two target simply makes the contradiction immediate.

**Classification:** `proved_lemma`.

---

## 4. Exact 2-adic valuation throughout the live collar

Let `k` be nonzero in (0.2) and set

\[
t=v_2(k),\qquad k=2^t k_0,
\]

with `k_0` odd.

Because

\[
K=N_0^{1-\beta+O(1/\log N_0)},
\qquad 1-\beta<\frac12,
\]

and the upper collar is only polylogarithmically larger than `K`,

\[
|k|<2^j=N_0
\]

by a fixed power for all sufficiently large `N_0`. Therefore

\[
t<j.
\tag{4.1}
\]

Both prime variables are odd, so for either Fourier sign

\[
2^j\mp3kp_1p_2
=2^t\left(2^{j-t}\mp3k_0p_1p_2\right).
\tag{4.2}
\]

The parenthesis is even plus/minus odd and hence odd. Consequently

\[
\boxed{v_2(2^j\mp3kp_1p_2)=t=v_2(k).}
\tag{4.3}
\]

Since `d'` is odd, the divisor incidence is equivalently

\[
\boxed{d'\mid 2^{j-t}\mp3k_0p_1p_2.}
\tag{4.4}
\]

Thus a fixed low 2-adic layer is the same divisor geometry with the target exponent shifted from `j` to `j-t`.

G577 also checked (4.3) exactly on 409,600 finite coprime/odd sample tuples for diagnostic purposes. The finite check is not the proof; (4.2) is.

**Classification:** `proved_lemma`.

---

## 5. High-`v_2` tail with the literal `+1` endpoint and all `c` layers

This is the one place where G565 needs a quantitative repair.

Fix an arbitrary-log upper Fourier truncation

\[
|k|\le K L^{C_0},\qquad L=\log N_0.
\tag{5.1}
\]

The count of integers in this collar divisible by `2^T` is

\[
\#\{k:|k|\le KL^{C_0},\ 2^T|k\}
\ll \frac{KL^{C_0}}{2^T}+1.
\tag{5.2}
\]

For one gcd layer `c`, G559's exact absolute incidence ledger is

\[
\frac Hc\cdot\frac Dc\cdot
\#\{k\}\cdot(cH+1)
\tag{5.3}
\]

up to inherited logarithmic/localizer factors. Here `cH` is the `U/d'` contribution and the literal `1` is the progression-count endpoint.

Insert (5.2) and `K=D/H`. The four resulting terms for fixed `c` are

\[
\frac{D^2H}{c\,2^T}L^{C_0},
\qquad
\frac{D^2}{c^2\,2^T}L^{C_0},
\qquad
\frac{DH^2}{c},
\qquad
\frac{DH}{c^2}.
\tag{5.4}
\]

Summing the literal `c\ll H` family absolutely and absorbing inherited smooth/divisor losses into powers of `L` yields (0.4).

The important point is that the `+1` in the **number of allowed `k` values** multiplies the main `cH` progression count. Its resulting all-layer scale is therefore

\[
DH^2L^{O(1)},
\tag{5.5}
\]

not `QH N^{o(1)}`. Thus G565 equation (25) understated this harmless endpoint remainder by a factor comparable to `H`.

No obstruction is created. Since `D\asymp N_0^{1/2}` and `H=N_0^{\beta-1/2}`,

\[
\frac HD=N_0^{\beta-1+o(1)}
\]

has a fixed saving between `N_0^{-3/7+o(1)}` and `N_0^{-5/12+o(1)}` across M2. Similarly `DH/(D^2H)=1/D` and the `D^2 2^{-T}` term carries an additional `1/H` relative to the leading tail.

Therefore, given any requested `A`, choose `B_2(A)` larger than the total logarithmic exponent in (0.4) plus `A`. Then

\[
2^T=L^{B_2(A)}
\]

gives (0.6).

This uses only counting and the hostile-certified G559 ledger. It does not use target averaging, Möbius randomness, or a sign after an absolute norm.

**Classification:** high-`v_2` arbitrary-log deletion = `proved_lemma`; G565 endpoint formula = `repaired`.

---

## 6. Why odd and bounded-`v_2` layers remain critical

The odd layer `t=0` has constant density in every long integer collar. It is exactly

\[
d'\mid2^j\mp3k_0p_1p_2,
\qquad k_0\ \text{odd},
\tag{6.1}
\]

with unchanged power lengths.

More generally, if `t=O_A(log log N_0)`, replacing `k` by `2^t k_0` changes its length by at most a polylogarithmic factor and replaces `j` by `j-t`. There is no fixed-power collapse.

On the main `c=1` character shadow,

\[
K P^2=DQ=3D^2.
\tag{6.2}
\]

After fixing a low `t`, the `k_0` length is `K/2^t`, so

\[
(K/2^t)P^2=3D^2/2^t.
\tag{6.3}
\]

For `t=O(log log N_0)` this is only a polylogarithmic change, and at `t=0` it is exactly conductor-square. Thus the 2-adic localization alone cannot produce a fixed power on the surviving core.

This is a structural no-deletion statement, not a lower bound for the signed physical sum.

**Classification:** `proved structural reduction`; analytic deletion remains `open`.

---

## 7. Current Thomas Wright theorem — full primary-source audit

G565 could inspect only the then-available abstract-facing statement. G577 fetched and read the current full arXiv v1 HTML and TeX source directly.

Primary source:

Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1.

The current arXiv record lists v1 as submitted **27 August 2026**, not 31 August. No later version is currently listed.

Wright restates the Fouvry--Radziwill input hypotheses in Theorem 1.1:

- `M_1,N_1>=1`, `X=M_1N_1`;
- `alpha_m`, `beta_n` are **real** sequences supported on `[M_1,2M_1]`, `[N_1,2N_1]`;
- for one fixed integer `k>=1`,
  \[
  |\alpha_m|\le\tau_k(m),\qquad |\beta_n|\le\tau_k(n);
  \]
- the longer theorem-facing sequence `beta` is **Siegel--Walfisz**.

Wright's Theorem 2.2 proves, for every fixed `epsilon>0` and `A>0`,

\[
\sum_{\substack{Q_1\le q\le2Q_1\\(q,a)=1}}
\left|
\sum_{mn\equiv a\ (q)}\alpha_m\beta_n
-\frac1{\phi(q)}\sum_{(mn,q)=1}\alpha_m\beta_n
\right|
\ll_A X(\log X)^{-A}
\tag{7.1}
\]

uniformly in

\[
\boxed{N_1^{34}X^{-17+\varepsilon}\le Q_1\le N_1X^{-\varepsilon}}
\tag{7.2}
\]

and

\[
1\le |a|\le X.
\tag{7.3}
\]

Thus the abstract's special case `Q_1=X^{1/2+epsilon}`, `delta<1/68` is a corollary, not the whole theorem.

The exact Siegel--Walfisz definition inherited from Fouvry--Radziwill is also stronger than the informal phrase “equidistributed for small moduli”: there must exist a fixed integer `k` such that for every `A>0`, uniformly in `x>=2`, `q>|a|>=1`, `r>=1`, `(a,q)=1`,

\[
\sum_{\substack{x<n\le2x\\n\equiv a\ (q)\\(n,r)=1}}\beta_n
-
\frac1{\phi(q)}
\sum_{\substack{x<n\le2x\\(n,qr)=1}}\beta_n
=O_A\!\left(\tau_k(r)x(\log x)^{-A}\right).
\tag{7.4}
\]

This coefficient hypothesis matters for any attempted positive attachment.

**Classification:** `literature`, full primary text source-checked.

---

## 8. Exact comparison with the G577 imbalance

For the fixed `m=3` incidence combine the prime pair into

\[
u=p_1p_2\asymp U.
\]

Take the positive and negative `k` signs separately and absorb the factor `3` into the short multiplicative variable. At central scale

\[
M_1:=3K,\qquad N_1:=U.
\]

Then, using `D=Q/3`,

\[
M_1N_1=(3K)U
=3\frac{D}{H}\,QH
=Q^2
=N_0.
\tag{8.1}
\]

So one can take

\[
X=N_0
\]

at the exponent level (and after ordinary fixed dyadic adjustments), and the residue is `a=\pm N_0`; the theorem's `|a|<=X` endpoint is therefore the natural one. Since all physical `d'` are odd, `(a,d')=1` is automatic.

Now

\[
M_1=X^{1-\beta}=X^{1/2-\delta},
\qquad
N_1=X^\beta=X^{1/2+\delta},
\]

where

\[
\boxed{\delta=\beta-\frac12\in\left(\frac1{14},\frac1{12}\right).}
\tag{8.2}
\]

On `c=1`, the physical modulus is

\[
Q_1\asymp D\asymp X^{1/2}.
\]

The lower half of Wright's condition (7.2) is

\[
X^{34(1/2+\delta)-17+\varepsilon}
=X^{34\delta+\varepsilon}
\le X^{1/2+o(1)}.
\]

Therefore a fixed-margin attachment requires

\[
\boxed{\delta<1/68.}
\tag{8.3}
\]

But

\[
\frac1{14}>\frac1{68}.
\]

The gap is large and fixed. No point of the hostile M2 interval is covered.

For a fixed `c=X^gamma` descendant, `d'\asymp X^{1/2-gamma}`. Pointwise source legality of (7.2) would require

\[
34\delta+\gamma+\varepsilon<\frac12.
\tag{8.4}
\]

At the formal deepest scale `c\asymp H=X^delta`, this becomes

\[
35\delta+\varepsilon<\frac12,
\]

or `delta<1/70` with fixed margin. Moreover a theorem applied separately in `c` would still need the exact outer `c` restoration; (8.4) alone does not prove that restoration.

Thus G565's **no-overlap conclusion is correct**, but its abstract-level description can be sharpened:

- Wright II is not restricted to a literal `Q=X^{1/2+epsilon}` line;
- its full modulus interval contains square-root moduli;
- after the true lower-bound inequality is imposed, the main G577 layer still requires `delta<1/68`, far below `delta>1/14`.

**Classification:** exact theorem comparison = `proved from literature statement`; no G577 deletion = `open`.

---

## 9. Coefficient attachment audit

Even if the exponent range were enlarged, G577 cannot simply cite Wright II without checking the coefficient interface.

A natural binary packaging is

\[
\alpha_m\quad\text{for }m=3|k|,
\qquad
\beta_n\quad\text{for }n=p_1p_2.
\]

Splitting the signs of `k` turns the target into `a=\pm2^j`; this costs only two packets.

The following requirements would then have to be proved for each theorem-facing packet:

1. **modulus independence:** `alpha_m` and `beta_n` must not depend on the varying modulus `d'`;
2. **real coefficients:** any complex Fourier/localizer weights must be split or otherwise reduced to real coefficient pairs;
3. **fixed divisor bound:** both sequences must obey one fixed `tau_k` majorant after any log-weight normalization/partial summation;
4. **Siegel--Walfisz:** the longer semiprime coefficient must satisfy (7.4), including the auxiliary `(n,r)=1` uniformity;
5. **dyadic support:** the polylog near-top `k` collar and smooth prime supports must be decomposed/restored at logarithmic cost only.

For the bare unweighted semiprime indicator, divisor boundedness is straightforward, and a suitable Siegel--Walfisz statement is plausible from standard prime-distribution inputs. But the physical Route243/G559 amplitude is a coupled smooth coefficient `alpha_{c,d',k,p_1,p_2}`. G577 has not proved that this complete amplitude separates into a bounded-mass collection of modulus-independent Wright-legal binary coefficient pairs.

Because (8.3) already fails by a fixed exponent, G577 does not need to resolve this auxiliary coefficient attachment and does **not** use Wright II positively.

**Classification:** coefficient attachment to the full G577 localizer = `open / unnecessary for the present no-overlap verdict`.

---

## 10. Current obstruction after the audit

After deleting high 2-adic layers, the remaining fixed-`m=3` object can be stated, for each requested `A`, as the full all-`c` near-top collar

\[
\begin{aligned}
&\sum_{c\ll H}\frac Hc
\sum_{d'\asymp D/c}^{sf}\mu(d')
\sum_{p_1,p_2\asymp P}
\sum_{\substack{k\in\mathcal K_A\\v_2(k)<T_A\\
d'\mid2^j\mp3kp_1p_2}}
\alpha_{c,d',k,p_1,p_2},
\end{aligned}
\tag{10.1}
\]

where

\[
K L^{-B(A)}\lesssim|k|\lesssim K L^{C(A)},
\qquad
2^{T_A}=L^{B_2(A)}.
\]

A sufficient successor theorem would give

\[
(10.1)\ll_A Q^2H L^{-A}
\tag{10.2}
\]

uniformly for each fixed power-of-two target. Any fixed-power saving is stronger and sufficient.

The main `c=1` same-character shadow remains

\[
\sum_{d\asymp D}^{sf}\frac{\mu(d)}{\phi(d)}
\sum_{\chi\ne\chi_0}
\overline{\chi(2)}^{\,j}\chi(3)
K_\chi P_{1,\chi}P_{2,\chi},
\tag{10.3}
\]

at conductor-square product length. The deterministic target twist `overline{chi(2)}^j` cannot be averaged away because the target is adversarial and fixed.

The arithmetic specializations remove nuisance modes but do not produce the missing covariance estimate.

---

## 11. Classification table

| Claim | G577 verdict |
|---|---|
| Route243/G559 fixed-small-m Poisson coordinate | **hostile-certified input** |
| live set is one literal dyadic `k~K` block | **NO; polylog/subpower near-top collar** |
| `m=3,N=2^j` automatic unit support | **PASS / proved lemma** |
| exact resonance | **ABSENT / proved lemma** |
| `v2(2^j∓3kp1p2)=v2(k)` on whole live collar | **PASS / proved lemma** |
| G565 main `2^{-T}` tail density | **PASS** |
| G565 displayed `+1` endpoint remainder `QH N^{o(1)}` | **REPAIR: literal all-c ledger gives `DH^2 polylog + DH`** |
| `2^T=(log N)^B` deletes high-`v2` tail arbitrarily logarithmically | **PASS / proved lemma after repair** |
| odd / bounded-`v2` collar | **STILL CRITICAL structurally** |
| low-`v2` shift `j->j-t` creates fixed power | **NO** |
| Wright II full primary text available | **YES; source-checked v1** |
| Wright II submitted 31 Aug 2026 | **REPAIR: arXiv v1 record says 27 Aug 2026** |
| Wright II only applies at literal `Q=X^(1/2+eps)` | **NO; true range is (7.2)** |
| Wright II main square-root layer allows imbalance | **only `delta<1/68`** |
| G577 `delta in (1/14,1/12)` overlaps Wright II | **NO** |
| full all-c Wright attachment automatic | **NO; modulus range and coefficient/restoration hypotheses remain** |
| fixed `m=3` M2 deleted | **NO / OPEN** |
| primitive `m=1` M2 | **OPEN / outside this child** |
| Goldbach | **OPEN** |

---

## 12. Provenance and exact checks

Project sources:

- `tasks/G577.md`, SHA-256 `4534a7741d29d5b9c910094039f377bc8beb186f897540642f9409a4f238822f`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Parent Route243, SHA-256 `810e612796e112c59d042662e88a7f4e759b0786876514d43923fc55213a659b`;
- G565 RESULT, SHA-256 `a19b9b50681bdebf3e7aa93eee6217ada020c3c58787e1c17e89733186132dfc`;
- G559 RESULT, SHA-256 `df0f251948f6505a2e79127b1f90a808716574b9da612005de7e8b47e6fcc06b`;
- G551 RESULT, SHA-256 `c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22` (consulted for exact theorem-facing localizer structure).

Current primary literature:

1. Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1. G577 cached the current primary source under its own output directory:
   - HTML: `sources/wright_2608.27732v1.html`, SHA-256 `c4a7a7cdf816e7a1b788a7c053c18d114fb6bcd5c910c0395e930ab9dfdb5450`;
   - arXiv source archive: `sources/wright_2608.27732v1_source.tar`, SHA-256 `493e1e72fd66dce080f5e24cef7f358ae729e270bb65bec53b568f117477eee8`;
   - extracted TeX: `sources/b-c_subdyadic_6_8-19.tex`, SHA-256 `9ff5963ea621d44d980bd8d07a2994e93e9e0f66ef2a3e69c5a33efc28b24769`.
2. Étienne Fouvry and Maksym Radziwiłł, *Another application of Linnik's dispersion method*, arXiv:1812.00562v2 / Chebyshevskii Sbornik 19:3 (2018), for the exact Siegel--Walfisz definition inherited by Wright.

Exact diagnostic computation independently verified:

- `delta=beta-1/2` maps `(4/7,7/12)` to `(1/14,1/12)`;
- the Wright main-layer threshold is `1/68`;
- the formal deepest `c~H` pointwise threshold is `1/70`;
- the endpoint ratio `DH^2/(D^2H)=H/D` has fixed exponent `beta-1`;
- 409,600 exact odd-prime sample tuples satisfy (4.3).

Finite computation is diagnostic only; the arithmetic proofs above are exact.

## Bottom line

G577 strengthens the reliability of the fixed-`m=3`, power-of-two hostile witness without solving it. The exact 2-adic identity is valid throughout the repaired near-top collar, and high `v_2(k)` is genuinely arbitrary-log negligible after the literal endpoint/all-`c` ledger is restored. The only repair is that G565 understated the harmless integer-count endpoint term by a factor `H`.

The surviving odd/low-`v_2` family remains conductor-square. Wright's current full nearly-balanced theorem is now source-audited rather than abstract-inferred, but its exact square-root-modulus boundary still stops at `delta<1/68`, far below the required `delta>1/14`; its coefficient hypotheses also prevent an automatic attachment to an inseparable coupled localizer.

\[
\boxed{\text{Fixed }m=3\text{ M2 remains OPEN. Goldbach remains OPEN.}}
\]
