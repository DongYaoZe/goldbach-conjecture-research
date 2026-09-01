# G790 RESULT — coherent full-prime-Fourier contraction gives a power-saving prime-reciprocal theorem

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g790-260901`  
Logical session: `s_099b30027d7f42ebea39de9a`

## Verdict

\[
\boxed{\textbf{NEW EXACT COHERENT FULL-FOURIER / FULL-SHELL CONTRACTION}}
\]

and, for the physical smooth-prime coefficient class of G679/G742,

\[
\boxed{\textbf{SOURCE-LEGAL FIXED-POWER SAVING ON THE G742 NEAR-PRIMITIVE M2 PACKET}}
\]

The key point is that the G742 full additive Fourier vector must **not** be divided into independent positive blocks. If the complete `a mod r` vector is contracted first with the complete signed G742 Kloosterman divisor shell, the whole object collapses exactly to a primitive-centered reciprocal-prime kernel.

For odd squarefree `r` and `(u,r)=1`, define

\[
\mathcal K_r(u)
:=
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\chi(u).
\tag{0.1}
\]

Then

\[
\boxed{
\mathcal K_r(u)
=
\mu(r)
\sum_{d\mid r}
\frac{1}{\phi(r/d)}
 e_d\!\left(\overline{r/d}\,\bar u\right).
}
\tag{0.2}
\]

This is an exact CRT factorization of the **whole primitive projector**, not a shellwise estimate. Its divisor coefficients have the exact `l1` mass

\[
\boxed{
\sum_{d\mid r}\frac1{\phi(r/d)}
=
\frac r{\phi(r)}.
}
\tag{0.3}
\]

Thus proper-shell restoration costs only `r/phi(r)`, i.e. `O(log log r)` at worst, rather than `tau(r)` or a positive power.

For the physical M2 variables

\[
u=s p_1p_2\overline{Nh}\pmod r,
\]
so every divisor phase in (0.2) is a homogeneous inverse-prime phase

\[
 e_d(A_d\bar p_1),
\qquad
A_d\equiv
\overline{r/d}\,Nh\,\overline{s p_2}\pmod d,
\tag{0.4}
\]
with `(A_d,d)=1` on the inherited unit support.

Korolev--Changa's published 2020 Theorem 1 gives a fixed-power estimate for

\[
\sum_{n\le X\atop(n,d)=1}\Lambda(n)e_d(A\bar n)
\]
for **arbitrary integer modulus `d`** already from `X>=d^(1/2+epsilon)`. In M2,

\[
P=Q^\beta,
\qquad
\frac47<\beta<\frac7{12},
\qquad
r=Q^{1-o(1)},
\]
so `P` lies a fixed distance above the square-root threshold of every large divisor `d|r`.

Writing

\[
\alpha_K:=\frac{29-5\sqrt{33}}8=0.034648\ldots,
\tag{0.5}
\]
G790 extracts the uniform corollary

\[
T_d(X)\ll Xd^{-\alpha_K/20}
\qquad
(d^{17/30}\le X\le d^{3/2}),
\tag{0.6}
\]
by fixing the theorem parameters `epsilon=1/30` and `delta=alpha_K/60`.

Split the **already coherently contracted** divisor expansion only after (0.2), at

\[
D=P^{3/4}.
\]

- For `d>=D`, (0.6), Abel summation, and (0.3) give
  \[
  \ll \frac P{\log P}
  P^{-3\alpha_K/80}
  \frac r{\phi(r)}L^{O(1)}.
  \]
- For `d<D`, trivial prime counting is multiplied by
  \[
  \sum_{d|r,\ d<D}\frac1{\phi(r/d)}
  \ll \frac Dr\,Q^{o(1)},
  \]
  which is a much larger fixed-power saving because `D<=Q^(7/16)` and `r=Q^(1-o(1))`.

Consequently, uniformly in every fixed legal G742 lift/descendant/tensor cell,

\[
\boxed{
\sum_{p_1\asymp P}b_1(p_1)
\mathcal K_r\!\left(s p_1p_2\overline{Nh}\right)
\ll
\frac P{\log P}\,Q^{-c_0},
}
\tag{0.7}
\]

for some absolute fixed `c_0>0`; a deliberately conservative choice after fixed-log and `Q^{o(1)}` restoration is

\[
\boxed{c_0=\alpha_K/1000>3\times10^{-5}.}
\tag{0.8}
\]

The exact mask `(h,s)=1` is untouched: the estimate is pointwise in `s,h,p_2` and all fixed legal descendant labels. The physical Möbius/root-number phase is retained through the coherent contraction; it is spent only after (0.2), when the already power-saving divisor terms are bounded.

Therefore the specific G742 obstruction

> full conductor-width prime Fourier vector + signed Kloosterman divisor shell

is **not** a genuine barrier for the physical smooth-prime tensor. The full vector should be inverted first, after which the current arbitrary-modulus prime-Kloosterman theorem is already strong enough.

This is a major change to the G742 status, but it is not promoted here to a globally verified M2 deletion without hostile duplication of the physical attachment/restoration ledger. The appropriate project status is

\[
\boxed{\textbf{candidate_breakthrough for the G742 near-primitive M2 packet}.}
\]

No claim about the unresolved corrected cross-`Omega`/active-subset siblings is imported. Binary Goldbach remains OPEN.

---

## 1. Starting point: exact G742 shell, with no Fourier block splitting

G742 gives, on one fixed legal lift/descendant/tensor cell,

\[
H_{s,\chi}
=
\sum_{h\asymp H\atop(h,s)=1}
a_h\overline{\chi(h)},
\qquad
P_{i,\chi}
=
\sum_{p_i\asymp P}b_i(p_i)\chi(p_i),
\tag{1.1}
\]

inside

\[
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
\chi(s)
H_{s,\chi}P_{1,\chi}P_{2,\chi}.
\tag{1.2}
\]

The exact inducing lift, Route125/`kappa` coefficient, target/numerator descendants, unit/squarefree masks and localizers remain external legal cell data. In particular G790 never removes

\[
(h,s)=1.
\]

G742 dualizes the first physical prime polynomial by

\[
B_r(a)=\sum_{p_1\asymp P}b_1(p_1)e_r(ap_1)
\tag{1.3}
\]

and obtains the exact signed divisor shell

\[
\mathscr S_r(a;h,s,p_2)
=
\frac1{r\phi(r)}
\sum_{d\mid r}
\mu(d)\phi(d)
S\!\left(
1,
-Nha\overline{s p_2}\,\overline{(r/d)}^{\,2};d
\right).
\tag{1.4}
\]

The G742 no-go applied a fixed-modulus Kloosterman theorem to short `a` blocks and then restored all blocks by positive Cauchy. G790 does not do that. It retains

\[
\sum_{a\bmod r\atop(a,r)=1}
B_r(a)\mathscr S_r(a;h,s,p_2)
\tag{1.5}
\]

as one coherent vector contraction.

**Classification:** frozen G742 exact input.

---

## 2. Exact coherent inversion of the entire G742 Fourier vector

### Theorem 2.1 — primitive-centered reciprocal kernel

Let `r` be odd and squarefree and let `(u,r)=1`. Then (0.2) holds:

\[
\mathcal K_r(u)
=
\mu(r)
\sum_{d\mid r}
\frac1{\phi(r/d)}
 e_d(\overline{r/d}\,\bar u).
\tag{2.1}
\]

### Proof

Open the Gauss sum in (0.1):

\[
\mathcal K_r(u)
=
\frac{\mu(r)}{\phi(r)}
\sum_{x\bmod r}^{\times}e_r(x)
\sum_{\chi\bmod r}^{*}\chi(ux).
\tag{2.2}
\]

For squarefree `r`, primitive characters are exactly the CRT products of nonprincipal characters at every prime `q|r`. Hence

\[
\sum_{\chi\bmod r}^{*}\chi(z)
=
\prod_{q\mid r}
\left((q-1)\mathbf 1_{z\equiv1\ (q)}-1\right).
\tag{2.3}
\]

Write

\[
\lambda_q:=\overline{r/q}\pmod q.
\]

CRT factorizes

\[
e_r(x)=\prod_{q\mid r}e_q(\lambda_q x_q).
\]

Since

\[
\frac{\mu(r)}{\phi(r)}
=
\prod_{q\mid r}-\frac1{q-1},
\]

(2.2) factors prime by prime. The local factor is

\[
-\frac1{q-1}
\sum_{x_q\ne0}
e_q(\lambda_qx_q)
\left((q-1)\mathbf1_{ux_q=1}-1\right).
\]

Using

\[
\sum_{x_q\ne0}e_q(\lambda_qx_q)=-1,
\]

this equals

\[
-\left(
e_q(\lambda_q\bar u)+\frac1{q-1}
\right).
\tag{2.4}
\]

Therefore

\[
\mathcal K_r(u)
=
\mu(r)
\prod_{q\mid r}
\left(
e_q(\lambda_q\bar u)+\frac1{q-1}
\right).
\tag{2.5}
\]

Expand the product. If a subset of prime factors has product `d`, its scalar coefficient is

\[
\prod_{q\mid r/d}\frac1{q-1}
=
\frac1{\phi(r/d)}.
\]

Moreover

\[
\prod_{q\mid d}e_q(\lambda_q\bar u)
=
e_d(\overline{r/d}\,\bar u),
\tag{2.6}
\]

because for each `q|d`,

\[
\lambda_q(d/q)
\equiv
\overline{r/d}\pmod q.
\]

This proves (2.1). ∎

### Corollary 2.2 — exact shell `l1` mass

For squarefree `r`,

\[
\sum_{d\mid r}\frac1{\phi(r/d)}
=
\sum_{e\mid r}\frac1{\phi(e)}
=
\prod_{q\mid r}\left(1+\frac1{q-1}\right)
=
\frac r{\phi(r)}.
\tag{2.7}
\]

This is the crucial restoration identity. The proper divisor family is not an uncontrolled `tau(r)`-sized collection after coherent contraction.

**Classification:** new proved exact lemmas.

---

## 3. Exact relation to the G742 Kloosterman shell

Fix legal `(r,s,h,p_2)` and descendant labels. In (1.2), after expanding `P_{1,chi}` first, the character attached to one physical prime `p_1` is

\[
\tau_r(\chi)
\chi\!\left(s p_1p_2\overline{Nh}\right).
\]

Hence by definition

\[
\sum_{a\bmod r}^{\times}
B_r(a)\mathscr S_r(a;h,s,p_2)
=
\sum_{p_1\asymp P}
b_1(p_1)
\mathcal K_r\!\left(s p_1p_2\overline{Nh}\right).
\tag{3.1}
\]

Equation (3.1) can also be obtained by reversing G742's one-prime Gauss dualization. No estimate has been used.

Now use (2.1). Since inherited nonzero character support implies

\[
(Nhsp_1p_2,r)=1,
\]

every divisor `d|r` has

\[
A_d
:=
\overline{r/d}\,Nh\,\overline{s p_2}\pmod d,
\qquad
(A_d,d)=1,
\tag{3.2}
\]

and

\[
\boxed{
\sum_{a}^{\times}B_r(a)\mathscr S_r(a)
=
\mu(r)
\sum_{d\mid r}
\frac1{\phi(r/d)}
\sum_{p_1\asymp P}
b_1(p_1)e_d(A_d\bar p_1).
}
\tag{3.3}
\]

This is the exact theorem-facing form for G790.

For `r=q` prime, (2.1) reduces to the particularly transparent identity

\[
\mathcal K_q(u)
=
-e_q(\bar u)-\frac1{q-1}.
\tag{3.4}
\]

Thus the full Fourier vector is not random extra dimension: its coherent inverse is the original reciprocal-prime phase, centered by the primitive projector.

**Classification:** new proved exact contraction.

---

## 4. Primary theorem: arbitrary-modulus prime reciprocal cancellation

G790 directly audited the current published primary source:

M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mathematical Notes 108 (2020), 87–93, Theorem 1.

For

\[
T_q(X)
=
\sum_{n\le X\atop(n,q)=1}
\Lambda(n)e_q(a\bar n),
\qquad(a,q)=1,
\tag{4.1}
\]

Theorem 1 applies to arbitrary integer modulus `q` for

\[
q^{1/2+\varepsilon}\le X\le q^{3/2}
\tag{4.2}
\]

and gives a piecewise fixed-power saving. The exact source statement and parameters are recorded in `SOURCE_AUDIT.md`.

For G790 choose

\[
\varepsilon=1/30,
\qquad
\delta=\alpha_K/60.
\]

Checking the five printed branches gives the simple uniform consequence

\[
\boxed{
T_q(X)\ll Xq^{-\kappa},
\qquad
\kappa:=\alpha_K/20,
}
\tag{4.3}
\]

throughout

\[
q^{17/30}\le X\le q^{3/2}.
\tag{4.4}
\]

The minimum occurs in the first branch at `X=q^(17/30)`:

\[
\alpha_K\left(\frac{17}{30}-\frac12\right)
-
\frac{\alpha_K}{60}
=
\frac{\alpha_K}{20}.
\]

All later branches have more saving.

**Classification:** literature theorem + proved elementary specialization.

---

## 5. Physical smooth-prime weights are legal

The source theorem is a `Lambda`-weighted prefix theorem; it is **not** an arbitrary-coefficient theorem. That distinction matters.

The frozen G679 physical tensor, inherited by G742, uses normalized smooth prime weights. On one legal tensor/localizer cell, `b_1(p)` has fixed smooth complexity, up to the declared fixed logarithmic restoration budget. Therefore standard partial summation applied to (4.3) on the support of one dyadic prime box gives

\[
\boxed{
\sum_{p\asymp P\atop(p,d)=1}
b_1(p)e_d(A\bar p)
\ll
\frac P{\log P}d^{-\kappa}L^{O(1)}
}
\tag{5.1}
\]

whenever all prefixes on the support satisfy (4.4).

Prime powers in converting `Lambda` to primes contribute only

\[
O(P^{1/2}\log P),
\]

which is fixed-power smaller than the physical prime count.

The original character polynomial also imposes `(p,r)=1`, whereas (5.1) only needs `(p,d)=1`. The discrepancy consists of primes `p` dividing `r/d`; in a dyadic interval `p~P` there are only `O(log r/log P)=O(1)` such prime values. They are power-negligible and may be subtracted exactly.

Thus the published theorem attaches to the **physical** G742 prime coefficient class. G790 makes no assertion for arbitrary adversarial coefficients on the primes.

**Classification:** proved standard theorem interface using frozen physical coefficient class.

---

## 6. M2 scale check: every large divisor lies in the theorem range

Recall

\[
P=Q^\beta,
\qquad
\frac47<\beta<\frac7{12},
\qquad
r=Q^{1-o(1)}.
\tag{6.1}
\]

Because

\[
\frac47>\frac{17}{30},
\]

for all sufficiently large `Q`, uniformly in the near-primitive family,

\[
P\ge r^{17/30}.
\tag{6.2}
\]

Set

\[
D=P^{3/4}.
\tag{6.3}
\]

If `d|r` and `d>=D`, then

\[
P\ge d^{17/30}
\]

because `d<=r`, while for every prefix `X<=2P` in a fixed dyadic box,

\[
X\le2P\le d^{3/2}
\]

for sufficiently large `P`, since

\[
d^{3/2}\ge P^{9/8}.
\]

Therefore (5.1) is legal uniformly for every `d>=D`.

**Classification:** proved scale attachment.

---

## 7. Large divisors: source theorem + exact shell mass

From (3.3), (5.1), and (2.7),

\[
\begin{aligned}
&\sum_{d|r\atop d\ge D}
\frac1{\phi(r/d)}
\left|
\sum_{p_1\asymp P}
b_1(p_1)e_d(A_d\bar p_1)
\right|\\
&\qquad\ll
\frac P{\log P}L^{O(1)}
D^{-\kappa}
\sum_{d|r}\frac1{\phi(r/d)}\\
&\qquad=
\frac P{\log P}L^{O(1)}
P^{-3\kappa/4}
\frac r{\phi(r)}.
\end{aligned}
\tag{7.1}
\]

Since

\[
\frac r{\phi(r)}\ll\log\log r
\]

and `P>=Q^(4/7)`, the fixed-power exponent before fixed-log restoration is at least

\[
\frac47\cdot\frac34\cdot\kappa
=
\boxed{\frac{3\alpha_K}{140}}
=0.000742\ldots.
\tag{7.2}
\]

This is already much stronger than the single missing negative logarithm.

**Classification:** literature-dependent positive estimate + proved restoration ledger.

---

## 8. Small divisors are power-small without cancellation

For `d<D`, use the trivial smooth-prime bound. Put `e=r/d`. Then `e>r/D`, and

\[
\sum_{d|r\atop d<D}\frac1{\phi(r/d)}
=
\sum_{e|r\atop e>r/D}\frac1{\phi(e)}.
\]

For `e|r`, standard

\[
\frac e{\phi(e)}\ll\log\log r
\]

gives

\[
\frac1{\phi(e)}
\ll
\frac{D}{r}\log\log r.
\]

There are `tau(r)=r^{o(1)}` divisors, hence

\[
\boxed{
\sum_{d|r\atop d<D}\frac1{\phi(r/d)}
\ll
\frac Dr Q^{o(1)}.
}
\tag{8.1}
\]

Now

\[
D=P^{3/4}
\le
Q^{(7/12)(3/4)}
=
Q^{7/16},
\]

while `r=Q^(1-o(1))`. Therefore

\[
\frac DrQ^{o(1)}
\le
Q^{-9/16+o(1)}.
\tag{8.2}
\]

The small-divisor part is vastly below the required scale.

**Classification:** proved elementary bound.

---

## 9. Pointwise full-vector theorem for one physical G742 cell

Combining Sections 7 and 8 gives the requested coherent theorem.

### Theorem 9.1 — G790 physical full-prime-Fourier shell bound

On the G742 M2 scale, let `r` be odd squarefree with `r=Q^(1-o(1))`. Fix the adversarial even target `N`, one legal inducing lift `s`, one material variable `h~H` satisfying the exact mask `(h,s)=1`, one physical prime `p_2~P`, and all exact G742 target/numerator/coprimality descendant labels. Assume the inherited unit support, so the relevant inverses exist. Let `b_1` be one inherited normalized smooth prime localizer.

Then

\[
\boxed{
\left|
\sum_{a\bmod r}^{\times}
B_r(a)\mathscr S_r(a;h,s,p_2)
\right|
\ll
\frac P{\log P}Q^{-c_0},
}
\tag{9.1}
\]

with a fixed absolute `c_0>0`; after allowing all declared fixed logarithmic and `Q^{o(1)}` losses one may take conservatively

\[
c_0=\frac{\alpha_K}{1000}.
\tag{9.2}
\]

No additive-Fourier block is normed separately. No target average is used. The estimate is pointwise in all retained lift/descendant coordinates.

**Classification:** proved from frozen G742 algebra + published Korolev--Changa Theorem 1 + elementary restoration.

---

## 10. Sign and one-count ledger

1. **Fixed adversarial target.** `N` is fixed throughout. There is no target averaging.
2. **Full Fourier coherence.** The entire `a mod r` vector is contracted in (3.1) before any positive norm or triangle inequality. G742's block-restoration no-go is therefore not invoked.
3. **Physical Möbius sign.** `mu(r)` remains in `K_r` through the exact CRT identity (2.1). It is not reused after the final absolute bound.
4. **Root number.** The G742 `epsilon_chi^2` shell is not treated as random. It is exactly inverted back to the primitive-centered reciprocal kernel.
5. **Proper shells.** They are not dropped. Their exact aggregate coefficient mass is (2.7). Only after coherent inversion are individual reciprocal-divisor terms bounded.
6. **Inducing lift.** `s` remains in `A_d`; no `s=1` simplification is made.
7. **Mask-aware lift.** `(h,s)=1` is retained literally, since the estimate is pointwise in `h,s`.
8. **Numerator/coprimality descendants.** They remain fixed legal cell labels. The source theorem is uniform in the unit multiplier `A_d`; inherited unit exclusions only remove support or finitely many prime divisors.
9. **One-count structure.** The first physical prime is transformed once and then recovered once. There is no duplicate prime factor.
10. **Positive norm spending.** Triangle inequality is first used only on the divisor expansion after (2.1), where every large divisor already has a fixed-power prime-Kloosterman saving and the total coefficient mass is controlled by (2.7).

---

## 11. What this does and does not promote

### What is proved here

- G742's full-width additive Fourier vector is exactly invertible to (2.1).
- The divisor-shell `l1` restoration cost is exactly `r/phi(r)`.
- Every large divisor of the coherently inverted M2 packet lies in the published arbitrary-modulus prime-Kloosterman range.
- The physical smooth-prime G742 cell gains a fixed power `Q^{-c_0}` uniformly through the mask-aware lift labels.

### Project-level interpretation

G742 had identified the missing theorem as a full-vector/cross-shell estimate giving merely one extra fixed negative logarithm. G790 supplies something stronger for the physical prime coefficient class: a fixed power.

Because this changes a central M2 bottleneck and has not yet received a hostile/blind duplicate, G790 labels the promotion

\[
\boxed{\texttt{candidate_breakthrough}.}
\]

A parent integrator should independently verify:

- the exact matching of every restored physical tensor/localizer cell to the smooth-prime class used in Section 5;
- that no later corrected M2 packet introduces a genuinely arbitrary `p_1` coefficient outside G742's product-cell form;
- the final inherited global normalization/restoration ledger.

G790 does **not** use unfinished G789/G791 outputs and therefore does not claim to settle their distinct corrected active-subset or cross-`Omega` hard-divisor questions.

Binary Goldbach remains OPEN.

---

## 12. Diagnostics

`CHECKER.py` verifies, diagnostically:

```text
PASS coherent shell/Fourier contraction cases=104 maxerr=8.647e-16
PASS divisor-shell l1 identity
PASS Korolev-Changa uniform exponent margin min=0.001732417 at theta=0.566666667; alpha/20=0.001732417
PASS restoration margin large-divisor Q exponent=0.000742465, safe claimed c=0.000034648
G790 diagnostics PASS (finite checks are diagnostic only)
```

The finite checks are not proofs of the infinite statements. The exact contraction is proved in Section 2; the exponent bound follows from the printed theorem branches and the displayed inequalities.

---

## 13. Claim ledger

| Claim | G790 status |
|---|---|
| G742 epsilon-squared/Kloosterman divisor-shell normal form | **frozen input** |
| full `a mod r` contraction equals primitive-centered reciprocal kernel | **NEW PROVED LEMMA** |
| exact CRT formula (2.1) | **NEW PROVED LEMMA** |
| divisor coefficient `l1` mass equals `r/phi(r)` | **NEW PROVED LEMMA** |
| Korolev--Changa 2020 applies to arbitrary modulus homogeneous inverse-prime sum from square-root-plus-epsilon length | **PRIMARY-SOURCE PASS** |
| uniform corollary `T_q(X)<<X q^{-alpha_K/20}` on `q^(17/30)<=X<=q^(3/2)` | **PROVED from source theorem** |
| physical smooth prime weight preserves source saving by partial summation | **PROVED interface** |
| all `d>=P^(3/4)` are source-legal on M2 | **PROVED** |
| `d<P^(3/4)` aggregate is power-small | **PROVED** |
| G742 physical full-Fourier cell gains fixed `Q^{-c_0}` | **PROVED from stated inputs** |
| arbitrary adversarial prime coefficient arrays gain the same bound | **NO / not claimed** |
| corrected G789/G791 sibling packets are automatically solved | **NO / not claimed** |
| globally integrated M2 deletion | **candidate pending hostile/integrator audit** |
| binary Goldbach | **OPEN** |

---

## 14. Provenance

Frozen/current project inputs directly used:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
d105bdbcec01f3dca2798cd0fbcd64ee9ac9d980331ded89e6ee742d73b44852  tasks/G790.md
3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e  outputs/G742/RESULT.md
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  outputs/G679/RESULT.md
492530726645317a9817a6ef7a7a758e9f24279d5e1c50f581b3cdfcfdd0b76a  outputs/G695/RESULT.md
56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  outputs/G718/RESULT.md
b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624  outputs/G571/RESULT.md
```

Task-owned source audit and checker are under `outputs/G790/`.

Positive literature source:

- M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mathematical Notes 108 (2020), 87–93, Theorem 1; directly read from the current MathNet full-text PDF on 2026-09-01.

No withdrawn/corrected theorem is used positively. No target average, Lean/lake, or push is used.

---

## Bottom line

G742 found the right Kloosterman kernel but concluded that short-block Kloosterman technology could not pay for positive restoration of the full additive Fourier width. G790 changes the architecture rather than strengthening that block estimate.

The complete Fourier vector and complete signed divisor shell should first be contracted **exactly**. The result is the primitive-centered reciprocal kernel (2.1), whose proper-divisor weights have total mass only `r/phi(r)`. At that point Korolev--Changa's existing arbitrary-modulus prime Kloosterman theorem applies directly because the physical prime length satisfies `P>r^(4/7)>r^(1/2+epsilon)`.

This yields a fixed power saving on every physical G742 smooth-prime cell, far more than the requested extra logarithm, while preserving the fixed target and mask-aware lift through the cancellation step.

\[
\boxed{\textbf{G742 full-Fourier wall: crossed at candidate-breakthrough level.}}
\]

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
