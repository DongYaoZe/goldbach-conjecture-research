# G322 RESULT — 2025–2026 theorem mining finds a new bilinear Kloosterman-fraction extension of H5

Date: 2026-08-30  
Durable child: `goldbach-g322-260830`  
Logical session: `s_681e98cdfc9c2c1830b3c176`  
Session run: `r_3750a3c60c9db457f51452c3`

## Verdict

**POSITIVE PARTIAL-REGION THEOREM + NEGATIVE INTEGRATOR FOR THE OTHER LIVE INTERFACES.**

A fresh primary-source search found one genuinely useful 2026 theorem that is not represented in the Route126 live map:

> **Dong–Robles–Zeindler, arXiv:2601.00292v1, Theorem 1.6 (p. 4)** gives a stronger bilinear estimate for *incomplete Kloosterman fractions* with arbitrary complex coefficients. Attached frequency-by-frequency to the already exact fixed-target Poisson transforms of Routes124 and 125, it enlarges both certified H5 power-saving regions.

The two new consequences are:

### New H5-A: complete Route124 endpoint deletion

For a smooth Route124 dyadic block
\[
S_{A,B,Y}(N)
=
\sum_{ab+y=N}\mu(a)\mu(y)(\log b)W(a,b,y),
\qquad AB\asymp N,
\]
write
\[
A=N^\alpha,\qquad Y=N^\gamma,\qquad \alpha\ge \tfrac12.
\]
Then, for every fixed \(\delta>0\), the exact quotient-isolating transform followed by Dong–Robles–Zeindler gives
\[
\boxed{
\alpha+\gamma\le \frac9{10}-\delta
\quad\Longrightarrow\quad
S_{A,B,Y}(N)
\ll_{\delta,\varepsilon}
N^{1-5\delta/6+\varepsilon}(\log N)^{O(1)}.
}
\tag{G322.1}
\]
In particular this is \(o(N/\log N)\) after fixing \(\varepsilon<5\delta/12\).

At the Route111 square-root edge \(\alpha=1/2\), the complete endpoint deletion improves from
\[
\gamma<\frac14
\]
(Route124/Bettin–Chandee) to
\[
\boxed{\gamma<\frac25.}
\tag{G322.2}
\]
At \(\gamma=0\), the fixed-\(N\) reciprocal transform now reaches
\[
\boxed{\alpha<\frac9{10},}
\tag{G322.3}
\]
whereas the Route124 BC polygon only reached \(\alpha<6/11\).

The Route124 Poisson zero mode remains negligible throughout this enlarged region, so (G322.1) is a **complete dyadic deletion**, not merely an off-zero estimate.

### New H5-B: stronger Route125 central off-zero theorem

For the Route125 logarithmic lift, let
\[
A=N^\alpha,\qquad M=N^\beta,
\qquad
u=\min(\alpha,\beta),\quad
v=\max(\alpha,\beta).
\]
For the nonzero Poisson frequencies, Dong–Robles–Zeindler gives
\[
\boxed{
13\nu+10v<12
\quad\Longrightarrow\quad
\mathcal C_{A,M}^{\ne0}(N)=o(N/\log N),
}
\tag{G322.4}
\]
with a fixed power saving on every compact subregion. More precisely,
\[
\boxed{
\mathcal C_{A,M}^{\ne0}(N)
\ll_\varepsilon
N^{\frac{13}{12}\nu+\frac56v+\varepsilon}
(\log N)^{O(1)}.
}
\tag{G322.5}
\]
At the central root
\[
\alpha=\beta=\frac12,
\]
this is
\[
\boxed{N^{23/24+o(1)},}
\tag{G322.6}
\]
improving the Route125 Bettin–Chandee exponent \(39/40\).

At \(\alpha=1/2\) on the large-\(M\) side, the first new critical exponent is
\[
\boxed{\beta=\frac{11}{20}=0.55,}
\tag{G322.7}
\]
so the power-saving region improves from
\[
\beta<\frac{10}{19}=0.526315\ldots
\]
to
\[
\boxed{\beta<\frac{11}{20}.}
\]

This does **not** control the Route125 zero mode. Therefore it enlarges H5 substantially but does not close H5 or Goldbach.

For H1–H4, and for H3's one specially weighted non-localization-stable aggregate, the fresh 2025–2026 source search found no legal fixed-\(N\) theorem. The first obstructions remain the Route126 ones: wrong target/shift averaging, completion into modulus-dependent coefficient arrays, or positive quadraticization/localization that exposes the \(q=1\)/\(b=2\) atom.

**Goldbach remains OPEN.**

---

# 1. Exact external theorem newly attached

Let
\[
\mathcal B_{a,b}(M_1,N_1)
:=
\sum_{M_1<m\le2M_1}
\sum_{N_1<n\le2N_1\atop(m,n)=1}
\alpha_m\beta_n
 e\!\left(\frac{a\overline m}{bn}\right),
\tag{1.1}
\]
where \(\overline m\) is the inverse of \(m\pmod{bn}\).

Dong–Robles–Zeindler define exactly (1.1) for arbitrary complex sequences \(\alpha_m,\beta_n\), and explicitly note that they do **not** assume \((a,b)=1\).

Their combined main estimate is:

> **Dong–Robles–Zeindler Theorem 1.6 (p. 4).** For every positive integers \(a,b,M_1,N_1\),
> \[
> \boxed{
> \mathcal B_{a,b}(M_1,N_1)
> \ll_\varepsilon
> \|\alpha\|_2\|\beta\|_2
> (a+bM_1N_1)^{1/4}
> (M_1+N_1)^{1/6}
> \min(M_1,N_1)^{1/3}
> \max(M_1,N_1)^{-1/12}
> (M_1N_1)^\varepsilon.
> }
> \tag{1.2}
> \]

The source statement has **no averaging over \(a\)** and no requirement that \(a\) be bounded independently of the lengths. The dependence on \(a\) is explicitly present in (1.2). Thus an integer phase parameter such as
\[
a=\frac Nd |h|
\quad\text{or}\quad
a=\frac Ng |h|
\tag{1.3}
\]
is legal for each fixed Goldbach target \(N\).

Negative \(h\) is handled by complex conjugation, so it suffices to apply (1.2) with positive \(a\).

### Primary-source provenance

Anji Dong, Nicolas Robles, Dirk Zeindler, *Bilinear forms with Kloosterman fractions and applications*, arXiv:2601.00292v1, 1 January 2026.

Cached primary arXiv source archive:
`literature/dong_robles_zeindler_2601.00292v1_source`

SHA-256:
`614cfbc06261ce6ee27d40aa3090ec8ad9b03e4a36438e83c1d7af98795843a8`.

The local `arxiv_v1.tex` was inspected directly. The theorem counter is section-numbered; the relevant sequence is DFI Theorems 1.1–1.2, BC Theorem 1.3, then DRZ Theorems 1.4, 1.5 and combined Theorem 1.6.

---

# 2. Why the Route126 atom guardrail is not violated

Route126 correctly forbids the following shortcut:

1. localize the original selector/slope family in \(q\) or \(b\);
2. isolate \(q=1\) or \(b=2\);
3. take a positive norm/Cauchy estimate;
4. claim selector-family cancellation.

G322 does **not** do that.

The starting point of both new attachments is already the exact fixed-target \(q=1\)/affine core after the parent reductions. Routes124 and 125 perform algebraic identities, gcd extraction and Poisson summation **before** any theorem application and create a genuinely new Fourier variable \(h\). DRZ is then applied to the exact two-variable reciprocal sum at fixed \(h\), retaining the original Möbius coefficients as arbitrary complex sequences.

Thus the averaging variable that defeats the affine rigidity is:

\[
\boxed{\text{the Poisson frequency }h,\text{ created at fixed }N,}
\]

not an average over targets and not an original selector/slope localization.

It is legal to sum the \(h\)-blocks absolutely afterwards because the DRZ estimate already gives enough cancellation inside each exact \((m,n)\)-block. The full cost of that absolute \(h\)-sum is included below.

---

# 3. New Route124 attachment in full detail

## 3.1 Exact fixed-N transform inherited from Route124

For a smooth dyadic block
\[
S_{A,B,Y}(N)
=
\sum_{ab+y=N}
\mu(a)\mu(y)(\log b)
W_A(a)W_B(b)W_Y(y),
\qquad AB\asymp N,
\tag{3.1}
\]
put
\[
d=(a,y),\qquad a=dm,\qquad y=dn,\qquad K=N/d.
\tag{3.2}
\]
On nonzero Möbius support,
\[
(m,n)=1,
\]
and the equation becomes
\[
mb+n=K.
\tag{3.3}
\]

Route124's quotient-isolating cutoff makes the progression representation exact; Poisson summation and reciprocity give the nonzero phase
\[
\boxed{e(-Kh\overline n/m).}
\tag{3.4}
\]
The frequency range is
\[
1\le |h|\ll A/d
\tag{3.5}
\]
up to rapid smooth tails.

The Poisson \(1/n\) and the Fourier Jacobian \(n/m\) leave a \(1/m\) coefficient. After the same finite smooth separation already legal in Route124, for a fixed \(h\) the coefficient norms are
\[
\|\alpha_n\|_2\ll (Y/d)^{1/2},
\qquad
\|\beta_m\|_2\ll (d/A)^{1/2}(\log N)^{O(1)},
\tag{3.6}
\]
so
\[
\boxed{\|\alpha\|_2\|\beta\|_2
\ll (Y/A)^{1/2}(\log N)^{O(1)}.}
\tag{3.7}
\]

## 3.2 Exact DRZ variable map

For a dyadic frequency block
\[
|h|\asymp U,
\qquad 1\le U\le A/d,
\]
use DRZ Theorem 1.6 with
\[
M_1=Y/d\quad(\text{DRZ first variable }=n),
\]
\[
N_1=A/d\quad(\text{DRZ second variable }=m),
\]
\[
a_{\rm DRZ}=K|h|=(N/d)|h|,
\qquad b_{\rm DRZ}=1.
\tag{3.8}
\]
Then DRZ's inverse of its first variable modulo its second is exactly \(\overline n\pmod m\), matching (3.4).

The only coprimality hypothesis is
\[
(n,m)=1,
\]
which is exactly the gcd-split condition. There is no primitive-residue or \((a,N_1)=1\) requirement.

## 3.3 Quantitative ledger

In the region ultimately proved below,
\[
A\ge Y,
\qquad AY\le N^{9/10-\delta}.
\tag{3.9}
\]
Thus for every \(U\ge1\),
\[
\frac{NU/d}{AY/d^2}
=
\frac{NUd}{AY}
\gg N^{1/10+\delta},
\tag{3.10}
\]
so the DRZ conductor factor satisfies
\[
(a_{\rm DRZ}+M_1N_1)^{1/4}
\ll (NU/d)^{1/4}.
\tag{3.11}
\]
Also
\[
(M_1+N_1)^{1/6}\asymp(A/d)^{1/6},
\]
\[
\min(M_1,N_1)^{1/3}=(Y/d)^{1/3},
\]
\[
\max(M_1,N_1)^{-1/12}=(A/d)^{-1/12}.
\tag{3.12}
\]

There are \(O(U)\) frequencies in the block. Applying DRZ **before** summing them yields
\[
\begin{aligned}
T_{d,U}^{\ne0}
&\ll
N^\varepsilon(\log N)^C
U
(Y/A)^{1/2}
(NU/d)^{1/4}
(A/d)^{1/6}
(Y/d)^{1/3}
(A/d)^{-1/12}.
\end{aligned}
\tag{3.13}
\]
The \(U\)-dependence is \(U^{5/4}\), so the worst block is \(U\asymp A/d\). Substitution gives
\[
\boxed{
T_d^{\ne0}
\ll
N^{1/4+\varepsilon}
(AY)^{5/6}
\,d^{-23/12}
(\log N)^C.
}
\tag{3.14}
\]

The exact rational exponent calculation is independently checked by `exponent_check.py`.

Since \(d\mid N\), the divisor/gcd aggregation costs at most \(N^{o(1)}\); in fact the displayed \(d^{-23/12}\) is summable even before the harmless divisor weights are inserted. Hence
\[
\boxed{
S^{\ne0}_{A,B,Y}(N)
\ll
N^{1/4+\varepsilon}(AY)^{5/6}N^{o(1)}.
}
\tag{3.15}
\]

Writing \(A=N^\alpha,Y=N^\gamma\), the power exponent is
\[
\boxed{
E_{124}^{\rm DRZ}
=\frac14+\frac56(\alpha+\gamma).
}
\tag{3.16}
\]
Thus if
\[
\alpha+\gamma\le\frac9{10}-\delta,
\tag{3.17}
\]
then
\[
E_{124}^{\rm DRZ}
\le1-\frac56\delta.
\tag{3.18}
\]

## 3.4 Zero mode and endpoints

Route124 already proves, for each gcd block,
\[
|S_{d}^{h=0}|\ll (Y/d)\log N.
\tag{3.19}
\]
In (3.17), \(\alpha\ge1/2\) implies
\[
\gamma<2/5,
\]
so after divisor aggregation
\[
S^{h=0}\ll N^{2/5+o(1)}\log N=o(N/\log N).
\tag{3.20}
\]

The quotient-isolating cutoff already enforces the exact equation (3.3), so no spurious congruence solutions are introduced. Smooth dyadic endpoint losses and the \(O(\log N)\) frequency blocks are absorbed in the fixed power saving.

This proves (G322.1)–(G322.3).

---

# 4. New Route125 log-lift attachment in full detail

## 4.1 Exact fixed-N log lift

Route125 starts from
\[
\mu(y)
=-\frac1{\log y}
\sum_{mf=y}(\mu*\mu)(m)\log f,
\qquad y>1,
\tag{4.1}
\]
with
\[
\kappa:=\mu*\mu.
\]
After finite smooth separation, a dyadic block is
\[
-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f).
\tag{4.2}
\]

Let
\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad N=gN_0.
\tag{4.3}
\]
A nonzero block requires \(g\mid N\), and
\[
(a_0,m_0)=1.
\]
The equation is
\[
a_0b+m_0f=N_0.
\tag{4.4}
\]
Poisson summation in the smooth \(f\)-variable gives the nonzero phase
\[
\boxed{
e\!\left(\frac Ng h\frac{\overline{m_0}}{a_0}\right).
}
\tag{4.5}
\]
If
\[
a\asymp A,\quad m\asymp M,\quad f\asymp F,
\]
with the macroscopic complement block
\[
MF\asymp N,
\]
then the frequency length and Poisson prefactor are
\[
H\asymp \frac{AM}{gN},
\qquad
\frac{gF}{A}.
\tag{4.6}
\]

## 4.2 Exact DRZ variable map

For each nonzero \(h\), apply DRZ Theorem 1.6 with
\[
M_1=M/g\quad(\text{first variable }=m_0),
\]
\[
N_1=A/g\quad(\text{second variable }=a_0),
\]
\[
a_{\rm DRZ}=(N/g)|h|,
\qquad b_{\rm DRZ}=1.
\tag{4.7}
\]
Then the reciprocal in DRZ is exactly
\[
\overline{m_0}\pmod{a_0},
\]
matching (4.5).

The coefficient hypotheses are especially favorable here: DRZ allows arbitrary complex sequences, so
\[
\kappa(gm_0),\qquad \mu(ga_0)
\]
need not be squarefree-supported or Siegel–Walfisz. Standard divisor moments give
\[
\|\kappa(gm_0)\|_2
\ll \tau(g)(M/g)^{1/2}(\log N)^{3/2},
\]
\[
\|\mu(ga_0)\|_2\le(A/g)^{1/2}.
\tag{4.8}
\]

## 4.3 The crucial h-family ledger

One must not forget the entire generated frequency family. For \(|h|\le H\),
\[
\frac Ng |h|
\le
\frac Ng\frac{AM}{gN}
=\frac{AM}{g^2}
=M_1N_1.
\tag{4.9}
\]
Therefore throughout the nonzero frequency range
\[
(a_{\rm DRZ}+M_1N_1)^{1/4}
\ll(AM/g^2)^{1/4}.
\tag{4.10}
\]

Apply DRZ at each \(h\), and only then sum the frequencies absolutely. The apparent \(H\)-loss is canceled by the Poisson prefactor up to the physical complement-share ratio:
\[
\boxed{
\frac{gF}{A}\,H
\asymp
\frac{gF}{A}\frac{AM}{gN}
=\frac{FM}{N}
\le1.
}
\tag{4.11}
\]
On macroscopic Route125 boxes `FM\asymp N`, this ratio is `\asymp1`; on shorter complement shares it only improves the bound. This normalization is part of the exact transform, not an omitted family count.

Let
\[
U=\min(A,M),\qquad V=\max(A,M).
\]
Combining the norms, (4.10), the \((M_1+N_1)^{1/6}\) factor, and the min/max factors gives
\[
\boxed{
\mathcal C_{A,M;g}^{\ne0}(N)
\ll
N^\varepsilon(\log N)^C
(AM)^{3/4}U^{1/3}V^{1/12}
\,g^{-23/12+o(1)}.
}
\tag{4.12}
\]
Thus \(g=1\) is the worst power scale and summing \(g\mid N\) is harmless.

If
\[
A=N^\alpha,\qquad M=N^\beta,
\]
and
\[
\nu=\min(\alpha,\beta),\qquad v=\max(\alpha,\beta),
\]
then (4.12) has exponent
\[
\frac34(\nu+v)+\frac13\nu+\frac1{12}v
=
\boxed{\frac{13}{12}\nu+\frac56v.}
\tag{4.13}
\]
Therefore
\[
13\nu+10v<12
\tag{4.14}
\]
is exactly the open power-saving region of this attachment.

At \(\nu=v=1/2\),
\[
E=\frac{13}{24}+\frac5{12}
=\boxed{\frac{23}{24}}.
\tag{4.15}
\]
At \(\alpha=1/2\), \(\beta\ge1/2\),
\[
E=\frac{13}{24}+\frac56\beta,
\]
so \(E<1\) iff
\[
\boxed{\beta<11/20.}
\tag{4.16}
\]

For \(\alpha+\beta<1\) by a fixed amount, Route125 already has rapid decay of all nonzero frequencies; the new theorem matters at and beyond the frequency-creation frontier.

## 4.4 What remains

The \(h=0\) term of Route125 has no reciprocal phase:
\[
Z=
\sum_{g\mid N}\sum_{a_0,m_0}
\mu(ga_0)\kappa(gm_0)
\frac1{a_0}\widehat\Phi_{a_0,m_0}(0)
\tag{4.17}
\]
(up to the separated logarithmic factors).

DRZ has nothing to say about (4.17). No cancellation estimate for this zero mode is claimed here. Thus (G322.4) is an **off-zero** theorem only.

---

# 5. Comparison with the pre-G322 H5 frontier

| interface | pre-G322 certified theorem | G322 + DRZ Theorem 1.6 |
|---|---|---|
| Route124 complete endpoint, \(\alpha=1/2\) | \(\gamma<1/4\) | **\(\gamma<2/5\)** |
| Route124 at \(\gamma=0\) | \(\alpha<6/11\) | **\(\alpha<9/10\)** |
| Route124 general | \(11\alpha+2\gamma<6\) | **\(\alpha+\gamma<9/10\)** |
| Route125 off-zero root \((1/2,1/2)\) | \(N^{39/40+o(1)}\) | **\(N^{23/24+o(1)}\)** |
| Route125, \(\alpha=1/2\), large M | \(\beta<10/19\) | **\(\beta<11/20\)** |
| Route125 zero mode | open | **still open** |

For the Route124 domain `alpha>=1/2`, the new DRZ polygon strictly contains the previously certified BC polygon wherever the latter is nonempty: the old boundary is `gamma<3-(11/2)alpha`, while the new boundary is `gamma<9/10-alpha`, and their difference is `(9/2)alpha-21/10>0` for `alpha>=1/2`. A parent integration may therefore replace the Route124 BC endpoint polygon by the larger DRZ polygon, while retaining BC/Wright for other transformed coordinates.

---

# 6. H1–H5 fresh source audit

## H1 — fixed-target affine two-Möbius master core

Target:
\[
\sum_{a\sim A,b\sim B}
\mu(a)\mu(N-ab)w(a,b),
\qquad AB\asymp N.
\tag{6.1}
\]

### Polynomial/Gowers sources

Matthiesen–Teräväinen–Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), prove arbitrary-log quantitative polynomial-progression estimates. The published quantitative architecture uses a common macroscopic additive variable and a polynomial parameter. Their discussion explicitly notes that extending the relevant generalized von Neumann input to multivariate polynomial parameters would be needed for the corresponding quantitative multivariate generalization.

The mapping failure for (6.1) is exact:

- taking the common variable to be \(a\) gives the second form \(N-ba\), whose coefficient of the common variable depends on the live parameter \(b\);
- taking the common variable to be \(N\) requires averaging the Goldbach target over a macroscopic family;
- freezing \(b\) recovers the forbidden fixed-target two-Möbius diagnostic, including \(b=2\).

Kravitz–Kuca–Leng, Adv. Math. 489 (2026), supply quantitative multidimensional PET/box-norm control with polynomial losses, but not a theorem bounding Möbius on the fixed fiber (6.1). The missing bridge is arithmetic Möbius uniformity for the anisotropic box with the translation \(N\) fixed.

**H1 verdict:** no direct source match. The new DRZ theorem helps only after the legal reciprocal transforms of H5.

---

## H2 — reflected prime-selector / prime–Möbius face

Target:
\[
(\Lambda\oplus\nu_R)(N),
\qquad
\text{or}\qquad
\sum_m\mu(m)\Lambda(N-qm).
\tag{6.2}
\]

### Short-interval / shifted-prime sources

Menon, arXiv:2607.15574 (July 2026), improves multiplicative-function cancellation in **almost all short intervals** and derives an improved averaged Chowla result. The location of the short interval is an essential averaging variable.

Matomäki–Radziwiłł–Shao–Tao–Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Invent. Math. 244 (2026), likewise explicitly averages over almost all interval positions.

A fresh shifted-prime search found no 2025–2026 theorem replacing the known shift-average interface by a theorem uniform for every prescribed affine shift at the strength required here.

The fixed even \(N\) in (6.2) cannot be discarded as one exceptional interval/shift. Hence these results do not imply an every-target bound.

**H2 verdict:** wrong averaging quantifier remains the first obstruction.

---

## H3 — one exact nonlocal signed selector aggregate

H3 deliberately asks for a theorem that is **not** stable under ordinary \(q\)-localization, because such localization isolates the \(q=1\) atom.

None of the fresh reciprocal, complete-Kloosterman, polynomial/Gowers, short-interval, or spectral large-sieve theorems is stated for the one exact coefficient system \(c_R(q)\) coupled to different additive shares before squaring. Their norms are either coefficient-blind positive norms or are stable under removing all but one cell.

The DRZ theorem is also not an H3 theorem: G322 uses it only after the parent has reached an exact fixed-\(N\) reciprocal-frequency sum. It does not exploit cross-\(q\) selector cancellation.

**H3 verdict:** still logically open; no theorem match found.

---

## H4 — one-toggle derivative boundary

Route123 gives
\[
D_R(y)
e0
\Longrightarrow
R<s_R(y)\le R^2,
\]
and the live correlation
\[
\mathcal B_1(N)
=
\sum_{dk<N}\mu(d)(\log k)D_R(N-dk).
\tag{6.3}
\]

This support condition is much narrower than a generic complement, but \(D_R(N-dk)\) is still a fixed-target arithmetic coefficient, not a separated smooth weight. Opening its divisor definition recreates a signed selector divisor family. Applying positive Cauchy or smooth \(q\)-localization again exposes the \(q=1\)/fixed-slope obstruction.

No fresh 2025–2026 theorem supplies a direct every-fixed-\(N\) estimate
\[
\mathcal B_1(N)=o(N).
\]

**H4 verdict:** remains open. G322 does not convert the boundary support into a theorem-facing factorable or spectral coefficient family.

---

## H5 — reciprocal-fraction continuation

**H5 is the one interface improved by G322.**

The new DRZ theorem is unusually well matched because it controls the *incomplete reciprocal fraction itself*, permits arbitrary complex coefficient sequences, imposes only the exact pairwise coprimality already obtained after gcd extraction, and is uniform in a growing integer numerator parameter.

This is precisely the feature missing from the complete-Kloosterman and target-averaged literature.

---

# 7. Fresh negative theorem map: complete Kloosterman and spectral results

## 7.1 Blomer–Pascadi 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.

The cached primary TeX was independently inspected. Its general bilinear theorem in §5 (`thm:bilinear-forms-general`, the third theorem of §5) has:

- one fixed modulus \(c\);
- intervals of lengths \(M,N\le c\);
- arbitrary complex coefficient sequences;
- fixed multiplier \(a\in(\mathbb Z/c\mathbb Z)^\times\);
- **complete** Kloosterman kernel \(S(am,n;c)\);
- the explicit factor \(H(M,N,c)\).

This does not directly match (3.4) or (4.5). Completing, for example,
\[
\sum_{m_0}\beta_{m_0}e(k\overline{m_0}/c)
\]
gives
\[
\frac1c\sum_{r\bmod c}
\widehat\beta_c(r)S(r,k;c),
\tag{7.1}
\]
where \(\widehat\beta_c\) depends on \(c\) and has full dual length at the central root. The completion followed by a positive \(L^2\) step is already N-sized after the outer modulus sum. In addition, Blomer–Pascadi's displayed general theorem requires its fixed multiplier to be a unit modulo \(c\), whereas \((N/g)h\) need not be coprime to \(a_0\).

**First obstruction:** the incomplete reciprocal average is destroyed before their complete-sum saving is available.

## 7.2 Milićević–Qin–Wu 2025

Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550, Theorem 1.1, gives a strong complete normalized Kloosterman bilinear bound modulo an arbitrary fixed \(q\), with arbitrary coefficients and explicit ranges
\[
1\le M\le Nq^{1/4},
\quad M^{7/5}N<q^{3/2},
\quad MN\le q^{5/4}.
\]
It is nontrivial at root-type lengths, but it is again a theorem for a **complete fixed-modulus Kloosterman kernel**. The same full-dual, modulus-dependent completion (7.1) occurs before the theorem can be invoked.

**First obstruction:** identical completion geometry; no H5 extension obtained.

## 7.3 Pascadi 2026 exceptional-spectrum large sieve

Alexandru Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of \(n^2+1\)*, Forum Math. Pi 14 (2026), e8, develops large-sieve bounds for exceptional Maass coefficients and multilinear Kloosterman forms. The gain relies on horizontal modulus averaging and on coefficient sequences satisfying the paper's Fourier-sparsity/control hypotheses.

After (7.1), the H5 coefficient is a **different** full Fourier array \(\widehat\beta_c(r)\) for each live modulus \(c\). No source hypothesis identifies this family for localized \(\mu\) or \(\mu*\mu\) with the sparse-transform classes required by the theorem.

**First obstruction:** no legal theorem-facing coefficient sequence after completion. One cannot invoke the spectral saving merely because an outer modulus is present.

---

# 8. Why DRZ succeeds where the complete-sum theorems fail

The distinction is structural:

- Complete-Kloosterman route:
  \[
  e(k\bar m/c)
  \longrightarrow
  \frac1c\sum_r \widehat\beta_c(r)S(r,k;c),
  \]
  introducing a full dual family whose coefficients depend on \(c\), followed by a fatal positive energy loss.

- DRZ route:
  \[
  \sum_{m,n}\alpha_m\beta_n e(a\bar m/n)
  \]
  is bounded **without completion** and with arbitrary input coefficients.

Therefore the two Möbius signs can remain inside the exact theorem input. The only post-theorem absolute summation is over the genuinely generated Poisson frequency \(h\), whose family loss is explicitly paid in (3.13) and exactly normalized in (4.11).

This is the main theorem-mining lesson of G322.

---

# 9. Reusable statements

## Lemma A — DRZ quotient-isolating fixed-target endpoint lemma

Let \(N\) be a fixed even integer. Let \(S_{A,B,Y}(N)\) be a compact smooth dyadic block of
\[
\sum_{ab+y=N}\mu(a)\mu(y)\log b
\]
with \(AB\asymp N\), \(A=N^\alpha\), \(Y=N^\gamma\), \(\alpha\ge1/2\). Assume the exact quotient-isolating Route124 transform and its standard smooth-variation bounds.

For every fixed \(\delta>0\), if
\[
\boxed{\alpha+\gamma\le9/10-\delta,}
\]
then Dong–Robles–Zeindler Theorem 1.6 gives
\[
\boxed{
S_{A,B,Y}(N)
\ll_{\delta,\varepsilon}
N^{1-5\delta/6+\varepsilon}(\log N)^C.
}
\]
The result is uniform in the fixed target \(N\); the theorem parameter is \((N/d)|h|\). The Poisson zero mode is \(o(N/\log N)\) throughout the same region.

## Lemma B — DRZ log-lift fixed-target off-zero lemma

Under the exact Route125 log lift, let \(A=N^\alpha\), \(M=N^\beta\), and let
\[
\nu=\min(\alpha,\beta),\quad v=\max(\alpha,\beta).
\]
For the nonzero Poisson frequencies,
\[
\boxed{
\mathcal C_{A,M}^{\ne0}(N)
\ll_\varepsilon
N^{\frac{13}{12}\nu+\frac56v+\varepsilon}
(\log N)^C.
}
\]
Consequently every compact region satisfying
\[
\boxed{13\nu+10v<12}
\]
is power-saving and hence \(o(N/\log N)\).

At \((\alpha,\beta)=(1/2,1/2)\) the exponent is \(23/24\); at \(\alpha=1/2\) on the large-M side the boundary is \(\beta=11/20\).

The lemma makes no assertion about the zero mode.

## Reusable no-go — completion before the reciprocal theorem

For the current H5 transforms, any method that first completes the incomplete reciprocal phase into complete Kloosterman sums and then applies a coefficient-blind spectral/complete-bilinear theorem must account for a modulus-dependent full dual coefficient array. At the root scale, positive Parseval/Cauchy at that stage already restores the N-scale loss. A newer complete-sum theorem does not by itself repair this.

A useful future theorem should therefore preserve the incomplete reciprocal averaging, or exploit a provable special transform structure of the modulus-dependent Möbius coefficient arrays before positive quadraticization.

---

# 10. Exact checker

`outputs/G322/exponent_check.py` uses Python `fractions.Fraction` only. It verifies exactly:

1. Route124 A exponent = \(5/6\);
2. Route124 Y exponent = \(5/6\);
3. Route124 gcd exponent = \(-23/12\);
4. boundary \(\alpha+\gamma=9/10\);
5. at \(\alpha=1/2\), new \(\gamma=2/5\);
6. Route125 shorter-scale exponent = \(13/12\);
7. Route125 longer-scale exponent = \(5/6\);
8. Route125 gcd exponent = \(-23/12\);
9. root exponent \(23/24<39/40\);
10. \(\alpha=1/2\) critical \(\beta=11/20>10/19\).

All assertions pass.

---

# 11. Primary-source ledger

### A. Positive theorem actually used

**Anji Dong, Nicolas Robles, Dirk Zeindler**, *Bilinear forms with Kloosterman fractions and applications*, arXiv:2601.00292v1 (2026).

- Exact result: **Theorem 1.6, p.4**.
- Object: dyadic bilinear incomplete reciprocal fraction \(e(a\bar m/(bn))\).
- Coefficients: arbitrary complex sequences; only their \(L^2\) norms enter.
- Coprimality: \((m,n)=1\).
- No requirement \((a,b)=1\).
- Phase/numerator: any positive integer \(a\), explicitly present in the bound.
- Fixed/averaged target: no target average exists in the theorem. G322 applies it pointwise with \(a=(N/d)|h|\) or \((N/g)|h|\).
- Range: all positive dyadic \(M,N\); usefulness depends quantitatively on the displayed bound, not on a hidden fixed-power balancing hypothesis.
- Outer families restored: all h frequencies, gcd divisors, dyadic blocks, smooth-separation logarithms, and zero modes are explicitly accounted for above.

### B. Screened primary theorem: Blomer–Pascadi

**Valentin Blomer, Alexandru Pascadi**, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026).

- Cached primary TeX inspected.
- General §5 theorem (`thm:bilinear-forms-general`): complete Kloosterman sums at one fixed modulus; arbitrary coefficient sequences; intervals \(M,N\le c\); fixed unit multiplier modulo \(c\); explicit factor \(H(M,N,c)\).
- G322 mapping failure: requires completion of the H5 reciprocal phase; completion creates a full, modulus-dependent dual coefficient array and loses the target saving before the theorem applies.

### C. Screened primary theorem: Milićević–Qin–Wu

**Djordje Milićević, Xinhua Qin, Xiaosheng Wu**, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550 (2025), **Theorem 1.1**.

- Complete normalized Kloosterman kernel modulo arbitrary fixed \(q\).
- Arbitrary coefficients.
- Explicit length conditions recorded in §7.2 above.
- Mapping failure: same completion/full-dual coefficient problem.

### D. Screened spectral theorem

**Alexandru Pascadi**, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of \(n^2+1\)*, Forum Math. Pi 14 (2026), e8, especially **Theorem 5.2** and §5.3 Kloosterman corollaries.

- Averaging source: horizontal modulus/spectral family.
- Coefficient input: special Fourier-control/sparsity assumptions.
- Mapping failure: H5 completion supplies a modulus-dependent full transform, with no verified source hypothesis placing the Möbius arrays in the admissible coefficient class.

### E. Screened polynomial/Gowers sources

**Lilian Matthiesen, Joni Teräväinen, Mengdi Wang**, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), especially Theorems 1.1–1.3 and Proposition 3.1.

- Quantitative arbitrary-log polynomial progression technology.
- Averaging source: common macroscopic additive variable plus polynomial parameter.
- Mapping failure: the every-fixed-\(N\) bivariate pair \((a,N-ab)\) is not a legal published common-shift system; setting the common variable to \(N\) would average the Goldbach target.

**Noah Kravitz, Borys Kuca, James Leng**, *Quantitative concatenation for polynomial box norms*, Adv. Math. 489 (2026), 110820.

- General multidimensional polynomial box-norm control with polynomial losses.
- Mapping failure: combinatorial box-norm control is not itself a Möbius-uniformity theorem for the fixed fiber \((a,N-ab)\).

### F. Screened short-interval / pretentious sources

**Siddarth Menon**, *Improved bounds for multiplicative functions in almost all short intervals*, arXiv:2607.15574 (2026).

**Kaisa Matomäki, Maksym Radziwiłł, Xuancheng Shao, Terence Tao, Joni Teräväinen**, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Invent. Math. 244 (2026).

- Averaging source: almost-all interval locations / averaged Chowla-type family.
- Mapping failure: no every-fixed-\(N\) specialization for the affine complement.

---

# 12. Final H1–H5 status

| Interface | G322 status |
|---|---|
| H1 fixed-target affine two-Möbius | **OPEN**; polynomial/Gowers common-shift quantifier still mismatched |
| H2 reflected prime-selector / prime–Möbius | **OPEN**; current short-interval/shift theorems average the wrong variable |
| H3 one exact signed nonlocal aggregate | **OPEN**; no source theorem found for the exact `c_R` aggregate before localization/squaring |
| H4 one-toggle derivative boundary | **OPEN**; support is narrower but no fixed-target `o(N)` correlation theorem found |
| H5 Route124 endpoint | **NEW LARGER COMPLETE REGION:** `alpha+gamma<9/10` |
| H5 Route125 nonzero frequencies | **NEW LARGER REGION:** `13 min(alpha,beta)+10 max(alpha,beta)<12` |
| H5 Route125 zero mode | **OPEN** |
| Goldbach | **OPEN** |

---

## Bottom line

The 2025–2026 literature scan was not uniformly negative. A January 2026 bilinear Kloosterman-fraction theorem of Dong–Robles–Zeindler fits the exact fixed-target reciprocal phases of Routes124/125 better than the trilinear Bettin–Chandee/Wright estimates used in the parent synthesis. Paying every generated frequency and gcd family gives two rigorous new power-saving interfaces:

\[
\boxed{
S_{A,B,Y}(N)\ll N^{1/4+o(1)}(AY)^{5/6},
\qquad \alpha+\gamma<9/10,
}
\]

and
\[
\boxed{
\mathcal C_{A,M}^{\ne0}(N)
\ll N^{\frac{13}{12}\min(\alpha,\beta)+\frac56\max(\alpha,\beta)+o(1)}.
}
\]

The improvement is genuinely fixed-target: \(N\) is never averaged, and appears only in the theorem's permitted integer phase numerator. It also does not rely on selector-localization or a hidden positive BDH/Cauchy step.

The result is still partial. The Route125 zero mode remains untouched, and no fresh theorem closes H1–H4 or the special H3 signed aggregate. In particular, the \(q=1\)/\(b=2\) fixed-target two-Möbius obstruction remains outside every screened theorem unless one first performs a legal reciprocal transform in a region where the new DRZ exponents save power.

**Goldbach remains OPEN.**
