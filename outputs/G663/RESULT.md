# G663 RESULT — hostile source audit of G632 grouped-semiprime Bettin–Chandee M2 attachment

Date: 2026-08-31
Durable child: `goldbach-g663-260831`
Logical session: `s_448d009470e32d65d3a7bc8e`

## Verdict

\[
\boxed{\textbf{REPAIR / PASS ON THE CENTRAL BETTIN--CHANDEE ATTACHMENT.}}
\]

G632's main quantitative conclusion survives hostile source audit, but its theorem-facing packet needs one exact arithmetic repair before the Bettin--Chandee theorem is literally applicable.

The repaired conclusion is:

- grouping the two physical prime variables into `x=m p_1p_2` is exact and preserves the one-count coefficient after summing all physical representations into `alpha_x`;
- Bettin--Chandee's primary source really contains the asymmetric four-term estimate used by G632, at proof equation (7.2), and the required orientation is legal because the grouped variable has length `M\asymp mP^2` while the modulus variable has length `N\asymp Q/(mc)`, so `M>N` throughout M2;
- the inherited joint primitive mask `(h,d)=1` is **not** an independent coefficient and cannot be silently hidden in a three-sequence tensor. It must first be expanded exactly;
- after
  \[
  1_{(h,d)=1}=\sum_{c\mid(h,d)}\mu(c),\qquad d=cd',\quad h=ct,
  \]
  squarefreeness gives
  \[
  \mu(d)\mu(c)=\mu(d'),
  \]
  and the phase descends exactly to
  \[
  e_{d'}\!\left(N_0t\overline{mp_1p_2}\right).
  \]
  Thus the physical Möbius sign remains **inside** the Bettin--Chandee coefficient before any positivity/Cauchy loss;
- every resulting `c`-power is absolutely summable and every `m`-power is favorable, so this repair changes **none** of G632's four `Q`-exponents;
- the dominant exponent is still
  \[
  \boxed{E_3=\frac{18\beta}{5}+\frac3{20}},
  \]
  giving saving
  \[
  \boxed{g_{BC}=\frac{2\beta}{5}-\frac3{20}},
  \]
  and residual full-`H` gap
  \[
  \boxed{D_{BC}=\frac{8\beta}{5}-\frac{17}{20}}.
  \]

On the strict M2 strip

\[
\frac47<\beta<\frac7{12},
\]

\[
\boxed{\frac12<\kappa(\beta)<\frac{11}{20}},
\qquad
\kappa(\beta)=\frac{2\beta/5-3/20}{2\beta-1},
\]
with endpoint limits `1/2` at `beta=7/12` and `11/20` at `beta=4/7`.

Therefore Route299 may be promoted only in **repaired form**: the grouped-semiprime Bettin--Chandee gain is genuine, but it does not close M2 and does not prove Goldbach.

Two secondary source guardrails are also required:

1. Wright I's fixed-`R` theorem is stated only under `M\ll N^2`; in the G632 split `R=Q^sigma` this restricts the source-legal no-go to `sigma\le 1-beta+o(1)`. The positive slopes found by G632 are correct in that legal range, but the phrase "every polynomial-size fixed CRT factor" is too broad if attributed solely to this theorem.
2. Wright I's current arXiv source has an internal typo/inconsistency: the theorem statement writes the third normalized term with `A^{-1/20}`, while the proof derives `A^{-3/10}`. The proof-derived `A^{-3/10}` term is the one that reduces to Bettin--Chandee (7.2) when `R=1`, and it is the version G632 actually used when it said "proof-form term where available." This source fact must be stated explicitly.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Exact inherited M2 scale

Use G632's `Q`-normalization

\[
P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad P^2=QH,
\qquad \frac47<\beta<\frac7{12},
\]
with fixed adversarial even Goldbach target

\[
N_0\asymp Q^2.
\]

For one fixed squarefree small quotient `m`, the hostile-certified Route249/G566/G571 pre-Poisson packet has the reciprocal phase

\[
e_d\!\left(N_0h\overline{mp_1p_2}\right),
\qquad d\asymp Q/m,\quad h\asymp H,\quad p_1,p_2\asymp P,
\]
with the physical coefficient

\[
\frac{\mu(m)}{\phi(m)}\mu(d)
\]
and inherited squarefree/unit/primitive/smooth localizers.

The fixed-power trivial scale is

\[
Q\,H\,P^2=Q^{4\beta}.
\]

The full M2 target requires one complete factor

\[
H=Q^{2\beta-1}
\]
of additional saving, i.e. fixed-power target exponent

\[
2\beta+1.
\]

No target averaging is introduced anywhere in G663.

---

## 2. Grouping `x=m p_1p_2` is exact

Fix `m` and one legal separated smooth tensor. Define

\[
x=m p_1p_2
\]
and let

\[
\alpha_x
:=
\sum_{\substack{p_1,p_2\asymp P\\mp_1p_2=x}}
 a_{m,p_1,p_2},
\]
where the sum retains the exact physical prime-box, distinctness/order, localizer and one-count weights assigned to that tensor.

This is an identity, not a majorization. If the two prime boxes overlap, both physical orders are included exactly when they were present originally; for fixed `m`, an integer `x` has at most two ordered two-prime representations in these labelled boxes. Thus

\[
\|\alpha\|_2\ll P L^C
\]
for the inherited bounded/logarithmic prime coefficients. Sparse support is permitted: Bettin--Chandee allows arbitrary coefficients on a dyadic interval, so setting `alpha_x=0` off the semiprime support is theorem-legal.

The original unit condition

\[
(d,mp_1p_2)=1
\]
becomes exactly

\[
(d,x)=1.
\]

After the repair below, the residual Bettin--Chandee coprimality is `(d',x)=1`; the fixed factor `(c,x)=1` is an `x`-only mask for fixed `c` and stays inside `alpha_x`.

**Classification:** `proved_lemma` from the exact physical packet.

---

## 3. The required arithmetic repair: `(h,d)=1` is not a tensor

G632's direct schematic map to three coefficient sequences omitted one inherited joint condition. On the retained primitive-numerator layer, G559 records

\[
(N_0h,dm)=1,
\qquad
(mp_1p_2,d)=1.
\]

In particular the packet contains

\[
1_{(h,d)=1}.
\]

This mask depends jointly on the future Bettin--Chandee `a`-variable and `n`-variable. It cannot be absorbed into an `h`-only coefficient and a `d`-only coefficient, and it is arithmetic rather than a smooth Mellin/Fourier tensor.

Use exact Möbius inversion first:

\[
\boxed{
1_{(h,d)=1}=\sum_{c\mid(h,d)}\mu(c).
}
\tag{3.1}
\]

Because physical `d` is squarefree, write

\[
d=cd',\qquad h=ct,\qquad (c,d')=1.
\]
Then

\[
\boxed{
\mu(d)\mu(c)=\mu(cd')\mu(c)=\mu(d').
}
\tag{3.2}
\]

The phase descends exactly:

\[
\boxed{
 e_{cd'}\!\left(N_0ct\overline{x}\right)
 =e_{d'}\!\left(N_0t\overline{x}\right).
}
\tag{3.3}
\]

Thus, after fixing `(m,c)`, one obtains a literal Bettin--Chandee form with

\[
A\asymp H/c,
\qquad
M\asymp mP^2,
\qquad
N\asymp Q/(mc),
\qquad
\vartheta=N_0,
\]
coefficient sequences

\[
\alpha_x,\qquad
\beta_{d'}=\mu(d')b_{m,c}(d'),\qquad
\nu_t=v_{m,c}(t).
\]

All remaining exact masks are one-variable after fixing `m,c`, or are Bettin--Chandee's own `(x,d')=1` support condition.

The central sign point is therefore stronger and more precise than G632's schematic wording:

> the original `mu(d)` does not survive literally unchanged, because the exact coprimality expansion contributes `mu(c)`; however their exact product collapses to the descended **physical Möbius coefficient `mu(d')`**, and that sign remains inside the Bettin--Chandee trilinear form before any positivity.

No Möbius sign is reused after an absolute value.

**Classification:** `proved_lemma`; this is the material repair required for G632/Route299.

---

## 4. Primary Bettin--Chandee source audit

Primary source: S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

The source defines

\[
\mathcal B(M,N,A)
=
\sum_{\substack{a\sim A,\,m\sim M,\,n\sim N\\(m,n)=1}}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]
for arbitrary complex coefficient sequences and fixed nonzero integer `vartheta`.

The headline Theorem `thm:boundTri` gives the familiar symmetric two-term estimate. More importantly for G632, the proof itself derives, at equation labelled `unconditional`,

\[
\boxed{
\begin{aligned}
\mathcal B(M,N,A)
\ll{}&(MN)^\varepsilon
\|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}\\
&\times\Big(
A^{1/2}M^{1/2}N^{3/8}
+A^{1/2}N^{7/8}
+A^{1/5}M^{3/5}N^{7/20}
+A^{7/20}M^{3/10}N^{13/20}
\Big).
\end{aligned}}
\tag{4.1}
\]

The next source lines explicitly say that for `M>=N`, (4.1) implies the theorem. This is precisely G632's quoted proof-level asymmetric estimate.

In the repaired M2 map,

\[
\frac{M}{N}
\asymp m^2cH\gg1,
\]
so the required orientation is uniform and source-legal.

Also

\[
\frac{|\vartheta|A}{MN}
\asymp
\frac{N_0(H/c)}{(mP^2)(Q/(mc))}
=rac{N_0H}{P^2Q}
\asymp1,
\tag{4.2}
\]
independently of `m,c`. Thus no hidden target-size factor appears.

The theorem requires no target average and no primality/density hypothesis on the arbitrary coefficients. The fixed adversarial target `N_0` is simply the fixed integer `vartheta`.

**Classification:** (4.1) is `literature`; the M2 substitution and orientation check are `proved_lemma`.

---

## 5. Exact norms after the repair

For one fixed `(m,c)` tensor,

\[
\|\alpha\|_2\ll P L^C,
\]
\[
\|\beta\|_2\ll \left(\frac{Q}{mc}\right)^{1/2}L^C,
\]
\[
\|\nu\|_2\ll \left(\frac{H}{c}\right)^{1/2}L^C.
\]

Hence

\[
\boxed{
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\ll
Q^{2\beta+o(1)}m^{-1/2}c^{-1}.
}
\tag{5.1}
\]

The outer physical quotient coefficient remains

\[
\frac{\mu(m)}{\phi(m)}.
\]

All fixed smooth/tensor transform masses are charged as the inherited Route125 fixed logarithmic budget; G663 does **not** treat an arithmetic joint selector as a smooth tensor.

---

## 6. Recomputed four `Q`-exponents and auxiliary powers

Substitute

\[
A=Q^{2\beta-1}/c,
\qquad
M=mQ^{2\beta},
\qquad
N=Q/(mc)
\]
into (4.1), together with (5.1).

### Term 1

\[
A^{1/2}M^{1/2}N^{3/8}
\]
gives

\[
\boxed{
Q^{E_1}m^{-3/8}c^{-15/8},
\qquad
E_1=4\beta-\frac18.
}
\tag{6.1}
\]

### Term 2

\[
A^{1/2}N^{7/8}
\]
gives

\[
\boxed{
Q^{E_2}m^{-11/8}c^{-19/8},
\qquad
E_2=3\beta+\frac38.
}
\tag{6.2}
\]

### Term 3

\[
A^{1/5}M^{3/5}N^{7/20}
\]
gives

\[
\boxed{
Q^{E_3}m^{-1/4}c^{-31/20},
\qquad
E_3=\frac{18\beta}{5}+\frac3{20}.
}
\tag{6.3}
\]

### Term 4

\[
A^{7/20}M^{3/10}N^{13/20}
\]
gives

\[
\boxed{
Q^{E_4}m^{-17/20}c^{-2},
\qquad
E_4=\frac{33\beta}{10}+\frac3{10}.
}
\tag{6.4}
\]

Every `c` exponent is `<-1`. Thus

\[
\sum_c c^{-15/8},\quad
\sum_c c^{-19/8},\quad
\sum_c c^{-31/20},\quad
\sum_c c^{-2}
\]
are absolutely convergent upper bounds for the exact gcd-layer restoration.

Every displayed `m` exponent is negative. Including the physical `1/phi(m)` gives convergent comparison sums such as

\[
\sum_{m\ge1}\frac{m^{-1/4}}{\phi(m)}<\infty.
\]
Therefore G632's small-`m` restoration is not merely fixed-power harmless: after the exact `c` repair, this Bettin--Chandee bound has an absolutely summable auxiliary ledger at the level needed here.

No `Q` exponent changes.

---

## 7. Dominant term, saving, `H^kappa`, residual gap

On the strict strip `4/7<beta<7/12`,

\[
E_3-E_1=\frac{11}{40}-\frac{2\beta}{5}>0,
\]
\[
E_3-E_2=\frac{3\beta}{5}-\frac9{40}>0,
\]
\[
E_3-E_4=\frac{3(2\beta-1)}{20}>0.
\]

Hence

\[
\boxed{E_3\text{ is strictly dominant throughout M2}.}
\]

The repaired Bettin--Chandee estimate is therefore

\[
\boxed{
\mathcal C_{\rm grouped}
\ll
Q^{\frac{18\beta}{5}+\frac3{20}+o(1)}.
}
\tag{7.1}
\]

Relative to the trivial exponent `4 beta`, the saving is

\[
\boxed{
g_{BC}=\frac{2\beta}{5}-\frac3{20}.}
\tag{7.2}
\]

Since

\[
H=Q^{2\beta-1},
\]
write

\[
Q^{g_{BC}}=H^{\kappa(\beta)},
\qquad
\boxed{
\kappa(\beta)=
\frac{2\beta/5-3/20}{2\beta-1}.
}
\tag{7.3}
\]

A direct derivative check gives `kappa'(beta)<0`. Thus on the **open** M2 strip

\[
\boxed{
\frac12<\kappa(\beta)<\frac{11}{20}.
}
\tag{7.4}
\]

The endpoint values are limits:

\[
\kappa(4/7)=\frac{11}{20},
\qquad
\kappa(7/12)=\frac12.
\]

The remaining exponent needed to recover the full factor `H` is

\[
\boxed{
D_{BC}
=(2\beta-1)-g_{BC}
=\frac{8\beta}{5}-\frac{17}{20}.
}
\tag{7.5}
\]

At the endpoint limits,

\[
D_{BC}(4/7)=\frac9{140},
\qquad
D_{BC}(7/12)=\frac1{12}.
\]

Therefore the attachment is genuinely stronger than the `H^{1/2}` baseline in the lower interior of M2, but it never supplies the full `H`.

**Classification:** `proved_lemma` algebra from the primary theorem.

---

## 8. Smooth tensor separation: what is and is not certified

G632's positive attachment is valid for the inherited **legal separated Route125 localizer class**, with the following guardrail.

Smooth compact product-dependent amplitudes may be separated by the already-certified Route125 Mellin/Fourier/partial-summation machinery, paying only the fixed logarithmic transform-mass budget. After that separation:

- `p_1,p_2`-only factors are grouped exactly into `alpha_x`;
- `d'`-only factors are absorbed into `beta_{d'}`;
- `t`-only factors are absorbed into `nu_t`;
- fixed `m,c` factors are harmless scalars;
- fixed-factor unit masks such as `(x,c)=1` are `x`-only and legal.

But an exact arithmetic joint mask such as `(h,d)=1` is **not** a smooth tensor and cannot be declared separated at zero cost. Section 3 supplies the required exact expansion.

Thus the phrase "after legal smooth tensor separation" is source-legal only after this arithmetic/smooth distinction is made explicit.

**Classification:** inherited project theorem infrastructure + G663 repair; no new whole-route separation theorem is claimed.

---

## 9. Wright I source audit

Primary source: T. Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177.

### 9.1 Legal range

Wright's Theorem `BCimprovement` explicitly assumes

\[
\boxed{M\ll N^2}
\tag{9.1}
\]
and `R\ll M^A` for some large fixed `A`.

In G632's test split

\[
d=rs,
\qquad
R=s\asymp Q^\sigma,
\qquad
N=r\asymp Q^{1-\sigma},
\qquad
M=P^2\asymp Q^{2\beta},
\]
condition (9.1) becomes

\[
\boxed{\sigma\le 1-\beta+o(1).}
\tag{9.2}
\]

Within this source-legal range, the proof-form five terms, after restoring the `s`-family by triangle inequality, have exactly the G632 exponents

\[
4\beta-\frac18+\frac58\sigma,
\]
\[
\frac{7\beta}{2}+\frac18+\frac12\sigma,
\]
\[
\frac{18\beta}{5}+\frac3{20}+\frac12\sigma,
\]
\[
\frac{33\beta}{10}+\frac3{10}+\frac7{20}\sigma,
\]
\[
3\beta+\frac38+\frac18\sigma.
\]

All slopes are positive. Therefore the legal fixed-`R` Wright architecture is best at `sigma=0` and does not improve the unsplit Bettin--Chandee exponent.

What is **not** certified is the stronger wording that Wright I alone rules out every polynomial-size fixed CRT factor: for `sigma>1-beta+o(1)`, the quoted theorem is outside its stated hypothesis.

### 9.2 Statement/proof inconsistency

The current primary source has an internal inconsistency in the third normalized summand.

The theorem statement writes

\[
\frac{M^{1/10}}{R^{3/20}A^{1/20}N^{3/20}},
\]
while the proof, after deriving the corresponding second-moment term and taking Cauchy, gives

\[
\boxed{
\frac{M^{1/10}}{R^{3/20}A^{3/10}N^{3/20}}.
}
\tag{9.3}
\]

The proof-derived exponent `A^{-3/10}` is also the one for which `R=1` reproduces Bettin--Chandee's proof equation (7.2), as Wright explicitly says should happen.

G632's numerical fixed-`R` ledger used the proof-form term, not the literal theorem-statement typo, and explicitly signalled this by saying "using the stronger proof-form term where available." G663 therefore does not reject that auxiliary calculation, but it requires the source inconsistency to be documented.

**Classification:** source-audited `literature` + a wording/range `REPAIR`; no stronger Wright theorem is inferred.

---

## 10. Fixed target and positivity ledger

The theorem application keeps the Goldbach target fixed throughout. Bettin--Chandee accepts any fixed nonzero integer `vartheta`; no mean over `N_0` is taken.

The sign chronology after the required repair is:

1. start with the physical factor `mu(d)`;
2. expand the exact coprimality indicator with `mu(c)`;
3. use squarefreeness to combine them algebraically into `mu(d')`;
4. put `mu(d')` inside the Bettin--Chandee coefficient `beta_{d'}`;
5. apply the signed trilinear theorem;
6. only **after** the theorem bound, restore `c` and `m` by absolute summation.

Thus the central G632 insight — "do not erase `mu(d)` before the trilinear theorem" — is correct after replacing it by the exact descended sign statement above.

The outer `mu(m)` may be lost when the already-bounded fixed-`m` pieces are restored. It is not subsequently reused as a source of cancellation.

---

## 11. Finite diagnostics

Task-local checker:

`outputs/G663/checker.py`

It verifies only algebraic diagnostics, not infinite analytic cancellation:

- all four `Q` exponents and endpoint values;
- strict dominance of `E_3` on the hostile endpoint ledger;
- `kappa(4/7)=11/20`, `kappa(7/12)=1/2`;
- residual endpoint gaps `9/140` and `1/12`;
- all repaired `m,c` auxiliary exponents;
- Wright's legal `sigma<=1-beta` condition;
- exact finite grouping of labelled prime pairs into `x=m p_1p_2`;
- 1,290 exact finite instances of the `(h,d)=1` Möbius expansion and reciprocal-phase descent.

Finite checks are diagnostic only.

---

## 12. Primary-source ledger

Task-local fresh arXiv source snapshots:

1. Bettin--Chandee, arXiv:1502.00769
   - archive SHA-256:
     `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`
   - extracted primary TeX: `outputs/G663/sources/bc/bc.tex`
2. Wright I, arXiv:2604.25177
   - archive SHA-256:
     `dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`
   - primary TeX: `outputs/G663/sources/wright1/b-c_with_fixed_R_4.tex`

The fresh hashes agree with G632's cached archives, providing an independent source-integrity check.

The primary Bettin--Chandee source is used positively. Wright I is used only for the limited fixed-`R` comparison described in Section 9. No withdrawn/corrected theorem is used positively.

---

## 13. Claim classification

| Claim | G663 classification |
|---|---|
| exact grouping `x=m p_1p_2` preserves physical coefficient / one-count | **proved_lemma** |
| exact physical unit support maps to BC coprimality after fixed-factor masks | **proved_lemma** |
| inherited `(h,d)=1` is already a legal separated coefficient | **refuted as written** |
| exact `c` inclusion-exclusion repairs that joint mask | **proved_lemma** |
| physical modulus Möbius sign survives inside BC after repair | **proved_lemma** (`mu(d')`) |
| BC proof-level asymmetric four-term estimate exists | **literature** |
| BC variable orientation `M>=N` is legal | **proved_lemma** |
| BC fixed target numerator is legal without target averaging | **literature + proved mapping** |
| `E_1`--`E_4` quoted by G632 | **proved_lemma / PASS** |
| `E_3` dominant throughout M2 | **proved_lemma / PASS** |
| `H^kappa` recovery | **proved_lemma / PASS with strict-open-strip wording** |
| residual gap `8 beta/5-17/20` | **proved_lemma / PASS** |
| `m` restoration changes no fixed-power exponent | **proved_lemma; stronger absolutely summable ledger after repair** |
| `c` restoration changes no fixed-power exponent | **proved_lemma** |
| smooth Route125 tensor separation | **inherited legal only for smooth/localizer class; arithmetic masks require explicit repair** |
| Wright proof-form positive `sigma` slopes | **PASS in theorem's legal range** |
| Wright rules out every polynomial `sigma` by the quoted theorem | **REPAIR / unsupported outside `sigma<=1-beta+o(1)`** |
| Wright theorem statement and proof literally agree | **NO; source inconsistency documented** |
| grouped BC attachment closes full M2 | **OPEN / false as a claimed consequence** |
| Goldbach | **OPEN** |

---

## Final conclusion

G632 found a real positive theorem attachment. The central grouped-semiprime Bettin--Chandee gain is **not** a coefficient-orientation mirage: the primary proof contains exactly the asymmetric estimate used, the sparse semiprime coefficient is admissible, the fixed target is legal, and the quoted four `Q`-exponents are correct.

But Route299 must not preserve G632's direct three-sequence wording verbatim. The exact primitive packet contains the joint arithmetic mask `(h,d)=1`; before Bettin--Chandee one must expand it, descend `d=cd'`, `h=ct`, and carry the exact identity `mu(d)mu(c)=mu(d')`. After doing so, all auxiliary `c,m` powers are summable and **the same dominant exponent survives**.

The corrected promoted statement is therefore:

\[
\boxed{
\mathcal C_{M2}^{\rm grouped}
\ll
Q^{18\beta/5+3/20+o(1)},
\qquad
\frac47<\beta<\frac7{12},
}
\]
for each hostile-certified legal Route125 separated packet after the exact primitive coprimality descent and honest auxiliary restoration.

It recovers only

\[
H^{\kappa(\beta)},
\qquad
\frac12<\kappa(\beta)<\frac{11}{20},
\]
not the full factor `H`. The remaining fixed-power gap is

\[
Q^{8\beta/5-17/20}.
\]

So the hostile audit verdict is **REPAIR / PASS**, not closure.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
