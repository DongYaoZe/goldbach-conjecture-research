# G900 RESULT — branch-sensitive double-sieve refinement below 1.751

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Verdict: **NO NEW UNCONDITIONAL `a<1.751` THEOREM FROM THE CURRENT PUBLISHED DOUBLE-SIEVE INPUTS; A SHARP REVERSE-SEQUENCE DOUBLE-SIEVE SUCCESSOR THEOREM IS ISOLATED AND QUANTIFIED.**  
Goldbach status: **OPEN**.

## 1. Executive verdict

G900 attacked the repaired Bado bad-semiprime count with a genuine Chen/Wu double-sieve inequality, keeping the prime and semiprime branches physically separate.

There are two fundamentally different double-sieve placements.

1. **Legal direct Wu placement.**  For a bad representation

   \[
   N=p+rq,\qquad r\le q,
   \]

   expose the smaller semiprime factor `r` and apply Wu's Proposition 4.4 directly to the original Chen sequence

   \[
   \mathcal A=\{N-p:p\le N,\ p\text{ prime}\}.
   \]

   This is source-legal after the negligible `r\mid N` exceptional set is removed.  It yields an explicit double-sieve upper coefficient for every short `r`-slice.  However, in the relevant `rho=log r/log N` range it is **more than 4.5 times larger than even Bado's uncorrected classical upper-sieve coefficient** when one inserts Wu's strongest explicitly tabulated Proposition-4.4 saving.  Hence it cannot improve the already smaller repaired Bado coefficient.

2. **Potentially useful reverse-Bado placement.**  Bado first counts prime pairs `(r,q)` and then sieves the reverse sequence `N-rq` for primality.  If one could prove a Wu-type upper-double-sieve saving directly for this reverse prime-product sequence, the local coefficient would change from

   \[
   \frac4L-\Delta(L)
   \]

   to

   \[
   \frac{4(1-H_B(2L))}{L}-\Delta(L).
   \]

   This is exactly the placement that can improve the `a`-threshold.  But Wu's published functions `H,h` are sequence-specific to his original Chen sequence and convolutional weight class; they are **not** a black-box correction that may be transplanted to Bado's reverse sequence.

The missing theorem is surprisingly small quantitatively.  Frozen G856 gives the current repaired crossing

\[
1.7510558011<a_*<1.7510558012.
\]

A uniform reverse-sequence normalized saving

\[
\boxed{H_B(2L)\ge 10^{-3}}
\]

on the required interval would already imply, rigorously from the frozen G856 bracket and elementary inequalities,

\[
\boxed{\text{Proposition }(1+1.7509)}.
\]

More sharply, at `a=1.75099<1.751` it is enough to have

\[
H_B(2L)>0.000301831
\]

uniformly.  These are **conditional successor targets**, not theorems currently proved in the literature or in this project.

Therefore G900 does **not** produce a new unconditional exponent below `1.751`.  It does reduce the next step to a precise switched/reverse-sequence theorem whose required saving is only on the order of `10^{-4}`--`10^{-3}`.

Goldbach remains **OPEN**.

---

## 2. Frozen inputs and evidence boundary

The following frozen project results are used positively.

- G856, SHA-256  
  `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`  
  supplies the repaired bad-semiprime coefficient

  \[
  K(a)=\int_{\tau(a)}^{1/2}
  \frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho
  \]

  on the full repaired support `L=1-rho<29/50`, and the interval-certified root

  \[
  1.7510558011<a_*<1.7510558012,
  \qquad K(a_*)=1.9728.
  \]

- G851, SHA-256  
  `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`  
  supplies the source-legal repaired Bado Proposition 4.5^R on

  \[
  21/50<\rho<1/2,
  \qquad
  \max\{1/9,1-2\rho\}<s<19/96,
  \]

  with the stated anatomy level.

- G801, SHA-256  
  `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`  
  supplies the physical one-count/sign chronology and the harmless exceptional-set repairs.

- G802, SHA-256  
  `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`  
  supplies the normalization and the local classical coefficient `4/L`.

- G806, SHA-256  
  `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf`  
  audits Runbo Li's published fixed-target lower bound

  \[
  D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}
  \]

  as a legitimate literature input, with its separately recorded numerical-certification caveat.

- G763, SHA-256  
  `04f884b0b6be69facc063ed4d9cc1df3f13bcf1a866be2c9014bfd452282fa43`  
  is used only for comparison with weighted switching and for source provenance; no Li--Liu branch merger is imported into the Bado subtraction.

No unfinished sibling result is promoted here.

---

## 3. Primary double-sieve sources re-read

### 3.1 Jie Wu 2008

Primary preserved source:

- J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), 367--387, DOI `10.4064/aa131-4-5`, arXiv:0709.3764.
- `sources/wu_0709.3764.txt`, SHA-256  
  `2e6bd146e686a5f263e5a8a024dc949b33c116036843814004290a802cd218ec`.
- `sources/wu_0709.3764.pdf`, SHA-256  
  `6715a00765161e566df6cf12a8155474e9bcb07a3b2f198395a8334e35a42392`.

Wu fixes the Goldbach sequence

\[
\mathcal A=\{N-p:p\le N,\ p\text{ prime}\}
\]

and defines sequence-specific correction functions through uniform inequalities

\[
\Phi(N,\sigma,s)\le\{A(s)-H(s)\}\Theta(N,\sigma),
\qquad
\Phi(N,\sigma,s)\ge\{a(s)+h(s)\}\Theta(N,\sigma)
\]

for the convolutional weight class `U_k(N)`.  Thus `H,h` are not universal corrections for an arbitrary unrelated sieve sequence.

For exposed primes at least `N^(1/4)`, Proposition 4.4 supplies the simplified double sieve.  If

\[
2\le s\le3,\qquad
1/4\le1/2-s\kappa<\phi<1/2,
\]

then

\[
\sum_{N^{1/2-s\kappa}\le r<N^\phi}
S(\mathcal A_r;P(N),N^\kappa)
\le
8\left\{
\int_{(1/2-\phi)/\kappa}^{s}
\frac{A(t)-\Psi(s)}{t(1-2\kappa t)}\,dt+o(1)
\right\}\Theta(N),
\tag{3.1}
\]

where one may use `Psi_1` or `Psi_2` as specified there.  Since `s<=3`, Wu's normalized upper-sieve function satisfies `A(t)=1` throughout this integral.

Wu's Table 3 records, among the explicitly tabulated Proposition-4.4 values,

\[
\Psi_2(2.3)\ge0.015247971,
\]

followed by smaller displayed values at `2.4,...,2.9` and zero at `3.0` for the displayed `Psi_1` entry.

A targeted current-status check on 2026-09-01 found the Acta Arithmetica publisher record and arXiv record with the same DOI/title; no correction or withdrawal affecting Proposition 4.4 surfaced.  This negative status search is not a guarantee about unpublished private corrections.

### 3.2 Matomäki--Zuniga Alterman 2025

Primary preserved source:

- K. Matomäki and S. Zuniga Alterman, *Weighted sieves with switching*, Math. Proc. Cambridge Philos. Soc. 179 (2025), 351--372, DOI `10.1017/S0305004125000258`, arXiv:2405.19063.
- `sources/matomaki_zuniga_2405.19063.txt`, SHA-256  
  `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.
- `sources/matomaki_zuniga_2405.19063.pdf`, SHA-256  
  `d647614df18640e77156c0b2c89cce15024ee4db30aead5b205d565d05f47e12`.

Their Assumption 3.1 explicitly requires both:

- `(A1)` a level of distribution for the original sequence `a_n`; and
- `(A4)` a level of distribution for the **switched** sequence `b_{x^alpha,ell}`,

plus `(A5)`, a comparison of the switched and original main terms.  The bad switched term is made nonnegative through `W^+` and squarefree weights involving `|mu|` before the upper sieve is applied.

Therefore a distribution theorem for Bado's original prime-product progression family does not by itself establish the MZA switched-sequence hypotheses.  A new switched/reverse-sequence theorem is genuinely required.

A targeted current-status check on 2026-09-01 found the 2025 Cambridge publication, the arXiv record, and the author's current publication list; no correction or withdrawal surfaced in that check.

---

## 4. Physical branch ledger

Work with the repaired physical count from G801/G802.  Up to the already-audited `O(1)` endpoint and negligible divisor exceptions,

\[
D_{1,2}(N)=P(N)+G_a(N)+B_a(N),
\tag{4.1}
\]

where

- `P(N)` is the prime-complement branch;
- `G_a(N)` is the good semiprime branch;
- `B_a(N)` is the bad semiprime branch

\[
N=p+rq,\qquad r\le q,\qquad r>q^{a-1}.
\]

The factor ordering `r<=q` makes each physical semiprime representation occur once.  Bado's strategy is the safe scalar subtraction

\[
P(N)+G_a(N)
\ge D_{1,2}(N)-B_a(N)+o\!\left(\frac{N}{\log^2N}\right).
\tag{4.2}
\]

G900 modifies only the upper bound for `B_a`.  It does **not** combine a negative term from Li's internal switching proof with a negative Bado Buchstab term, and it does not relabel a semiprime as a prime.

The Bado sign chronology remains:

\[
\text{terminal count}
=
\text{initial sifted count}
-
\sum \text{positive Buchstab layers}.
\]

The initial term is upper-sieved; each globally subtracted layer is lower-sieved.  The repaired correction `Delta(L)>=0` is therefore subtracted from the local upper coefficient.  Heath--Brown/Mobius signs are used only before the absolute discrepancy norm; no erased sign is resurrected later.

No root-number or spectral sign crosses the external distribution-theorem boundary in this G900 refinement.

---

## 5. A legal direct-Wu bound for a bad-semiprime slice

Let

\[
\rho=\frac{\log r}{\log N},
\qquad
1/4\le u<v<1/2,
\]

and restrict to bad representations with

\[
N^u\le r<N^v.
\]

Delete the negligible `r\mid N` exceptional set already isolated in G801.  For every remaining physical bad semiprime

\[
N-p=rq,
\]

the prime `q` is an element of `\mathcal A_r`.  Choose any `2<=s<=3` and put

\[
\kappa=\frac{1/2-u}{s}.
\]

Then `N^kappa<r<=q`, so the prime `q` survives the `N^kappa` sieve.  Hence this physical bad-semiprime slice is bounded above by the left side of Wu Proposition 4.4 with `phi=v`.

Because `A(t)=1` for `t<=3`, (3.1) evaluates exactly to

\[
\boxed{
C_W(u,v;s,\Psi)
=8(1-\Psi(s))
\log\frac{v(1/2-u)}{u(1/2-v)}
}
\tag{5.1}
\]

multiplying `Theta(N)=C(N)N/(log N)^2`, up to `o(1)`.

This is a genuine branch-sensitive Chen double-sieve coefficient.  It is not a heuristic and it does not double-count `(r,q)`.

Differentiating (5.1) in the upper slice endpoint gives the local density

\[
\frac{dC_W}{d\rho}
=
\frac{4(1-\Psi)}{\rho(1/2-\rho)}.
\tag{5.2}
\]

By comparison, the **uncorrected** Bado local coefficient density is

\[
\frac{dK_0}{d\rho}
=
\frac{4}{\rho(1-\rho)^2}.
\tag{5.3}
\]

Therefore the direct-Wu / Bado-baseline ratio is

\[
R(\rho;\Psi)
=(1-\Psi)\frac{(1-\rho)^2}{1/2-\rho}.
\tag{5.4}
\]

The factor

\[
\frac{(1-\rho)^2}{1/2-\rho}
\]

is strictly increasing for `0<rho<1/2`, because its derivative is

\[
\frac{\rho(1-\rho)}{(1/2-\rho)^2}>0.
\]

Thus a necessary condition for the direct-Wu density to beat even the classical Bado density at the lower endpoint `rho=tau(a)` is

\[
\Psi>
1-\frac{1/2-\tau(a)}{(1-\tau(a))^2}.
\]

Since

\[
\tau(a)=\frac{a-1}{a},
\]

this simplifies exactly to

\[
\boxed{
\Psi>1-\frac{a(2-a)}2.
}
\tag{5.5}
\]

At `a=1.751`,

\[
\boxed{\Psi>0.7820005}
\tag{5.6}
\]

is necessary already to beat the **unrepaired** Bado baseline at the first relevant point.

Wu's strongest explicitly displayed Table-3 value used with Proposition 4.4 is

\[
\Psi_2(2.3)\ge0.015247971.
\]

The needed value in (5.6) is over `51.28` times as large.  Inserting the displayed value into (5.4) gives a direct-Wu coefficient more than `4.5` times the Bado classical coefficient at the lower endpoint, and the ratio increases as `rho` approaches `1/2`.

Since the repaired Bado coefficient is **smaller** than the classical coefficient by `Delta(L)`, the legal direct-Wu placement cannot improve the current repaired bad-semiprime upper bound in the relevant window using these published explicit Proposition-4.4 savings.

This no-go is deliberately scoped: it rules out this direct, source-ready large-`r` insertion.  It does not claim that every possible future refinement of Wu's iteration or every new weighted sieve must fail.

---

## 6. Why the tempting substitution `H_Wu -> Bado` is illegal

Bado's local upper sieve is applied after choosing the prime-product pair `(r,q)` and sifting

\[
N-rq
\]

for primality.  Its local density is `g(ell)=1/(ell-1)`, its baseline level is `D=N^{L-o(1)}`, and its normalized upper-sieve parameter is

\[
s=2L+o(1).
\]

Because `L` is approximately `0.5--0.571` near the present threshold, this gives

\[
1\lesssim s\lesssim1.142.
\]

It is algebraically tempting to write

\[
\frac4L\mapsto\frac4L\{1-H_{\rm Wu}(2L)\}.
\]

That step is **not source-legal**.  Wu's `H` was defined by uniform estimates for his fixed Chen sequence `A={N-p}` and his specific convolutional outer weights `U_k(N)`.  Bado's reverse prime-product sequence is not shown to satisfy that theorem interface.

For scale only, Wu's original-sequence Table 1 has

\[
H(2.2)\ge0.0223939,
\]

and `H` is decreasing, so on Wu's own sequence the correction at smaller `s` is not tiny.  But this number may not be transplanted to the reverse Bado sequence.  Doing so would be exactly the unjustified theorem transfer G900 is required to avoid.

---

## 7. The correct successor functional

Define a **new**, presently unproved reverse-sequence upper-double-sieve correction `H_B(s)>=0` by requiring that Bado's initial upper-sieve term admit the same main-term normalization but with

\[
A(s)=1
\quad\longrightarrow\quad
1-H_B(s)
\]

uniformly on the Bado prime-product boxes needed for the fixed target `N`.

If this theorem is proved without changing the already legal subtracted Buchstab correction `Delta(L)`, the local bad coefficient becomes

\[
\boxed{
c_{DS}(L)
=\frac{4(1-H_B(2L))}{L}-\Delta(L).
}
\tag{7.1}
\]

Consequently the global coefficient is

\[
\boxed{
K_{DS}(a)
=K(a)-E_H(a),
}
\tag{7.2}
\]

where

\[
\boxed{
E_H(a)
=4\int_{1/2}^{1/a}
\frac{H_B(2L)}{(1-L)L^2}\,dL.
}
\tag{7.3}
\]

This formula is exact algebra once the stated reverse-sequence theorem is supplied.  It preserves the branch labels because only the upper bound for the physical bad-semiprime subset is changed.

If

\[
H_B(2L)\ge h_0
\qquad
(1/2\le L\le1/a),
\tag{7.4}
\]

then

\[
E_H(a)\ge h_0J(a),
\]

with

\[
J(a)
=4\int_{1/2}^{1/a}\frac{dL}{L^2(1-L)}
=4\{2-a-\log(a-1)\}.
\tag{7.5}
\]

Notice that `J(a)` is exactly the classical Bado coefficient `K_0(a)`.

---

## 8. Rigorous quantified theorem target below 1.751

The following certification avoids recomputing the delicate `Delta` integral.  It uses only the frozen G856 root bracket and elementary monotonicity.

Let

\[
a_*<1.7510558012
\]

be the G856 crossing.  For `a<a_*`,

\[
K(a)-1.9728
=K(a)-K(a_*).
\]

Since

\[
K(a)=K_0(a)-\text{nonnegative correction}(a),
\]

and the correction decreases as `a` increases, one has

\[
-K'(x)\le-K_0'(x)
=4\left(1+\frac1{x-1}\right).
\]

The right side decreases with `x`.  Hence, using the conservative upper endpoint `1.7510558012`,

\[
K(a)-1.9728
\le
4\left(1+\frac1{a-1}\right)
(1.7510558012-a).
\tag{8.1}
\]

For `1/2<=L<=1/a<2/3`, the integrand in (7.5) is decreasing.  Evaluating it at the right endpoint gives the elementary lower bound

\[
J(a)
\ge
\boxed{
\frac{2a^2(2-a)}{a-1}
}.
\tag{8.2}
\]

All decimal arithmetic below is reproduced by `check_g900.py` using Python's standard-library `decimal` module at 70 digits.

### 8.1 `a=1.75099`

The checker proves

\[
K(1.75099)-1.9728
<0.000613681903556639,
\]

and

\[
J(1.75099)>2.03319934674150.
\]

Therefore it suffices that

\[
\boxed{
H_B(2L)>0.000301830662
}
\tag{8.3}
\]

uniformly on the required interval in order to obtain Proposition `(1+1.75099)`.

### 8.2 Clean target `a=1.7509`

The checker proves

\[
K(1.7509)-1.9728
<0.00145314860077241,
\]

and

\[
J(1.7509)>2.03396888206418.
\]

Thus the exact conservative sufficient uniform saving is below

\[
0.000714439938.
\]

In particular, the clean hypothesis

\[
\boxed{H_B(2L)\ge10^{-3}}
\tag{8.4}
\]

leaves the rigorously lower-bounded coefficient margin

\[
\boxed{>0.0005808202812917}.
\tag{8.5}
\]

Hence:

> **Conditional successor theorem G900.1.**  Suppose a source-legal fixed-`N` upper-double-sieve theorem for the Bado reverse prime-product sequence proves (7.1) with `H_B(2L)>=10^-3` uniformly on the `L`-range required for `a=1.7509`, with errors `o(C(N)N/log^2N)` and with the existing G851/G856 lower Buchstab correction left intact.  Then every sufficiently large even `N` has a representation
> \[
> N=p+rq,\qquad p,q\text{ prime},\qquad r=1\text{ or prime},\qquad r\le q^{0.7509},
> \]
> i.e. Proposition `(1+1.7509)` holds.

This conditional implication is **proved from frozen inputs**.  Its new hypothesis is currently **open**.

---

## 9. Exact theorem interface still required

A satisfactory new theorem must not merely assert that the original Bado progression family has a good level of distribution.  It must establish an **upper-double-sieve saving for the reverse sequence itself**.

One acceptable formulation is:

### Reverse-Bado double-sieve target RBDS

For every fixed compact Bado parameter box with

\[
21/50<\rho<1/2,
\qquad L=1-\rho,
\]

let the physical unsifted mass be the once-counted prime-pair set

\[
(r,q),\qquad r\asymp N^\rho,\ q\asymp N^{1-\rho},
\]

with the existing coprimality and endpoint repairs.  Prove, uniformly for one adversarial fixed sufficiently large even `N`, an initial-sieve upper bound whose main term is

\[
\frac{4(1-H_B(2L))}{L}
\frac{C(N)}{\log N}
\]

times the local prime-pair mass, with

\[
H_B(2L)\ge10^{-3}
\]

throughout the subrange needed for `a=1.7509`, and total remainder

\[
o\!\left(C(N)\frac{N}{\log^2N}\right).
\]

The theorem must preserve the exact physical Bado Buchstab chronology so that the already-proved lower-sieve improvement `Delta(L)` remains separately subtractive rather than being counted twice.

A switching proof in the style of Matomäki--Zuniga Alterman would, at minimum, need to verify for the Bado pair set the analogues of their switched-sequence `(A4)` level of distribution and `(A5)` main-term comparison.  Frozen G851 proves a strong distribution theorem for Bado's existing progression family, but does not supply these switched objects automatically.

This is the sharp new analytic bottleneck identified by G900.

---

## 10. Reproducibility certificate

`check_g900.py` is intentionally standard-library only.  It checks:

1. the frozen G856 root bracket constants;
2. the exact direct-Wu necessary saving at `a=1.751`;
3. the factor `>51` between the necessary saving and Wu's strongest explicitly displayed Table-3 Proposition-4.4 value;
4. conservative root-bracket-only deficit bounds at `a=1.75099` and `a=1.7509`;
5. the elementary lower bound for `J(a)`;
6. the sufficient reverse-sequence `H_B` thresholds;
7. the positive margin under the clean hypothesis `H_B>=10^-3` at `a=1.7509`;
8. presence of the relevant Wu primary-source markers.

Recorded run output begins

```text
G900 CHECK PASS
root_bracket 1.7510558011 1.7510558012
direct_Wu_Psi_required_at_tau_1.751 0.7820005
Wu_Table3_best_explicit_Psi 0.015247971
required/table_ratio 51.2855448111752...
a_1.75099_uniform_H_sufficient 0.000301830661386...
a_1.7509_uniform_H_sufficient 0.000714439937398...
a_1.7509_margin_if_H=0.001 0.000580820281291...
```

The numerical lines are certificates for the elementary inequalities in Section 8; they are not finite verification of Goldbach.

---

## 11. Final disposition

### Proved / source-legal in G900

- The direct physical bad-semiprime slice can be upper-bounded by Wu Proposition 4.4 after the standard negligible `r|N` deletion.
- Its explicit coefficient is (5.1).
- The direct-Wu local coefficient comparison is (5.4), and the necessary saving at `a=1.751` is exactly `Psi>0.7820005`.
- Wu's explicitly tabulated Proposition-4.4 saving `0.015247971` is far too small for this direct placement.
- If a reverse-sequence correction `H_B` exists, the successor functional is exactly (7.2)--(7.3).
- A uniform `H_B>=10^-3` would rigorously imply `(1+1.7509)` from the frozen G856 root bracket; `H_B>0.000301831` would suffice at `a=1.75099`.

### Open

- No theorem currently available in the audited source chain proves the needed reverse-Bado `H_B>0` uniformly.
- MZA weighted switching does not remove this gap without its switched-sequence distribution and main-term-comparison hypotheses.
- Therefore no unconditional fixed `a<1.751` theorem is established by G900.

**Goldbach remains OPEN.**
