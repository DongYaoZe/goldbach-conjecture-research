# G305 RESULT — incomplete spectral/Kuznetsov attack without full completion

Date: 2026-08-30  
Durable child: `goldbach-g305-260830`  
Logical session: `s_6f93c8970cc1d666096ab43a`

## Verdict

**Negative theorem-interface certificate, with an exact obstruction.** Route125's incomplete reciprocal-fraction family is already closer to the available cancellation than any standard completion-to-Kuznetsov route found here. A genuinely incomplete spectral reformulation does not emerge from current Kuznetsov, delta-method, reciprocity, or spectral-reciprocity theorems without recreating one of two defects:

1. a **full dual variable of length equal to the modulus**, or
2. a **Fourier coefficient array depending on that same modulus**.

Keeping the modulus-dependent array coherently and summing it exactly simply reconstructs the original incomplete reciprocal fraction. Replacing it by a positive norm/envelope exposes the full dual length and loses the required `o(N/log N)` saving after the outer modulus family is restored.

This no-go survives tests against the strongest current complete-Kloosterman bilinear results of Milićević--Qin--Wu (2025) and Pascadi (2026), including Pascadi's modulus-average corollary. It also survives reciprocity-before-completion, a delta-symbol reparametrization, and current structured GL(2) spectral reciprocity.

The Route125 zero mode remains completely separate and open. Goldbach remains **OPEN**.

---

## 1. Exact Route125 theorem-facing incomplete sum

Route125/G273 uses

\[
\mu(y)=-\frac1{\log y}\sum_{mf=y}(\mu*\mu)(m)\log f,
\qquad \kappa:=\mu*\mu,
\]

and, after smooth dyadic localization and extraction of

\[
g=(a,m),\qquad a=gc,\quad m=gu,\quad N=g\theta,
\qquad (c,u)=1,
\]

reduces a nonzero Poisson-frequency block to

\[
\boxed{
\mathcal T_g
\asymp \frac{F}{C}
\sum_{c\asymp C}\alpha_c
\sum_{\substack{u\asymp U\\(u,c)=1}}\beta_u
\sum_{0<|h|\asymp H}\nu_h
 e\!\left(\theta h\frac{\bar u}{c}\right),
}
\tag{1}
\]

up to separated smooth factors and powers of `log N`, where

\[
C=A/g,\qquad U=M/g,\qquad \theta=N/g,
\]

\[
H\asymp C/F\asymp CU/\theta\asymp AM/(gN),
\tag{2}
\]

and

\[
\alpha_c=\mu(gc)\times(\text{smooth factor}),
\qquad
\beta_u=\kappa(gu)\times(\text{smooth factor}).
\]

The coefficient norms satisfy

\[
\|\alpha\|_2\ll C^{1/2},\qquad
\|\beta\|_2\ll U^{1/2}(\log N)^{O(1)},\qquad
\|\nu\|_2\ll H^{1/2}(\log N)^{O(1)}.
\tag{3}
\]

The target `N` is fixed throughout and enters only through the fixed phase parameter `theta=N/g`. The outer `g|N` family, dyadic decomposition, signs of `h`, and all logarithmic smooth separations cost only `N^{o(1)}`.

Bettin--Chandee Theorem 1 applies directly to (1), and Route125 already gets a genuine power saving for the nonzero modes in a nonempty region. In particular, at `A~N^{1/2}` it reaches

\[
M<N^{10/19-\varepsilon},
\]

but leaves the large-`M` / short-`F` region and the zero mode.

---

## 2. Exact completion creates the obstruction

For each modulus `c`, define the finite Fourier transform

\[
B_c(r):=
\sum_{\substack{u\asymp U\\(u,c)=1}}
\beta_u e(-ru/c),
\qquad r\pmod c.
\tag{4}
\]

With

\[
S(r,k;c)=\sum_{x\bmod c}^{*}e((rx+k\bar x)/c),
\]

finite Fourier orthogonality gives the exact identity

\[
\boxed{
\sum_{\substack{u\asymp U\\(u,c)=1}}
\beta_u e(k\bar u/c)
=\frac1c\sum_{r\bmod c}B_c(r)S(r,k;c).
}
\tag{5}
\]

Thus the completed Route125 block is

\[
\boxed{
\mathcal T_g
=F\sum_{c\asymp C}\frac{\alpha_c}{c^2}
\sum_{r\bmod c}B_c(r)
\sum_{h\asymp H}\nu_h S(r,\theta h;c),
}
\tag{6}
\]

again up to the already-accounted smooth/logarithmic factors.

Equation (6) displays the precise obstruction:

- `r` occupies a **complete interval modulo `c`**, so its dual length is `asymp c`;
- `B_c(r)` is a **different coefficient sequence for every modulus `c`**.

Moreover (5) is reversible. If one retains the exact `c`-dependence and performs the complete `r` sum, one gets back the original incomplete reciprocal phase. Hence completion does not create a new coherent spectral family for free.

### Reusable no-go lemma

**Completion--uncompletion lemma.** For arbitrary coefficients `beta_u` and every `c,k`, the only complete-Kloosterman representation obtained by finite Fourier completion of

\[
\sum_{(u,c)=1}\beta_u e(k\bar u/c)
\]

has coefficient vector `B_c(r)` given by (4), supported on the full residue system `r mod c`. This vector depends on `c`; preserving it exactly and summing `r` recovers the original incomplete reciprocal sum. Therefore any standard Kuznetsov or complete-Kloosterman argument that first removes the `c`-dependence by a positive norm necessarily pays for the full dual length unless it invokes a theorem expressly designed for such coherent modulus-dependent Fourier families.

This is an exact algebraic obstruction, not merely a statement that a method “looks weak.”

---

## 3. The full-dual energy ledger

Let

\[
b_c(x):=\sum_{\substack{u\asymp U\\u\equiv x\pmod c}}\beta_u.
\]

Parseval gives

\[
\sum_{r\bmod c}|B_c(r)|^2
=c\sum_{x\bmod c}|b_c(x)|^2.
\]

Using Cauchy only inside each residue class,

\[
\sum_r|B_c(r)|^2
\ll c(1+U/c)\|\beta\|_2^2.
\tag{7}
\]

Thus, up to powers of `log N`,

\[
\boxed{
\|B_c\|_2\ll
\begin{cases}
(cU)^{1/2},&U\le c,\\
U,&U\ge c.
\end{cases}}
\tag{8}
\]

At the central root `U~c`, the completed coefficient already has norm `asymp c` at the power scale. In the unbalanced large-`U` sector that Route125 leaves open, completion is no better and can be worse.

---

## 4. Why ordinary Kuznetsov does not preserve the needed averaging

A current explicit Kuznetsov interface was independently checked in Blomer--Risager--Shparlinski, arXiv:2411.17823, Lemma 4.3 (`lem2a`). It has the standard form

\[
\sum_{c\ge1}\frac1c S(m,\pm n;c)V(4\pi\sqrt{mn}/c)
=\int \rho_\varpi(m)\rho_\varpi(n)\widecheck V^\pm(\varpi)d\mu(\varpi),
\tag{9}
\]

with a spectral large sieve for one coefficient sequence in a Fourier index.

The Kloosterman indices in (9), and hence the sequence to which the spectral large sieve is applied, are not allowed to mutate with the Kloosterman modulus. Formula (6) instead contains `B_c(r)`. Expanding `B_c` and using its exact Fourier coherence simply undoes completion by (5). Applying a positive norm first is precisely the full-dual loss in (8).

Therefore merely inserting a smooth cutoff and saying “apply incomplete Kuznetsov” does not produce a new theorem-facing object: a new theorem would have to accept a modulus-dependent Fourier family of the special form (4).

---

## 5. Current complete-Kloosterman theorems still lose after the modulus count

Write at power scale

\[
C=N^\alpha,\qquad U=N^\beta,\qquad
H=N^{\alpha+\beta-1},
\]

and recall that the Route111 post-BV range has

\[
\alpha\ge\frac12-o(1).
\tag{10}
\]

Also `FH~C`. The calculations below grant the favorable primitive/unit strata; gcd splitting cannot repair a fixed power deficit already present in this best case.

### 5.1 Pascadi 2026, Theorem 7.8

Pascadi's Theorem 7.8 (`thm:MN-bilinear-forms-general`) gives an arbitrary-modulus fixed-`c` bilinear bound for complete Kloosterman sums and arbitrary complex coefficients. Map its two lengths to

\[
M_P=C\quad(\text{full completed }r\text{-range}),
\qquad N_P=H.
\]

The third term of the published four-term bound alone is fatal after multiplying the completion factor and restoring the `C` moduli.

If `U<=C`, it yields exponent

\[
\boxed{
E_{P,3}=rac76\alpha-rac{\delta}{12}\alpha+\frac12,
\qquad 0\le\delta\le1/24.
}
\tag{11}
\]

If `U>=C`, the corresponding exponent is

\[
\boxed{
E_{P,3}=rac23\alpha+rac12\beta+rac12
-rac{\delta}{12}\alpha.
}
\tag{12}
\]

At the most favorable post-BV corner

\[
\alpha=\beta=1/2,\qquad \delta=1/24,
\]

both equal

\[
\boxed{623/576=1.081597\ldots>1.}
\tag{13}
\]

so the theorem cannot produce `o(N/log N)` for the restored Route125 family.

Pascadi's Corollary 7.9 averages over moduli and permits modulus-dependent arrays only under fixed pointwise envelope sequences. In the Route125 family there is no nontrivial common divisor shared by all moduli, so the uniform choice is `q=1`. With full dual length `M=C`, `N=H`, its first branch already contains

\[
(H+1+1)^{1/6}\ge1,
\]

hence no saving. Its pointwise-envelope hypothesis is additionally poorly matched to `B_c`: the natural information is the per-modulus energy (7), whereas the uniform bound `|B_c(r)|<=||beta||_1` creates a larger fixed envelope.

### 5.2 Milićević--Qin--Wu 2025, Theorem 1.1

MQW Theorem 1.1 (`thmmain`) treats complete normalized Kloosterman bilinear forms for one arbitrary fixed modulus. In the portion of our parameter range satisfying its stated length conditions, map

\[
M=H,\qquad N=C,\qquad q=C.
\]

Its first saving term `H^{-1/2}C^{1/6}` gives, after restoring the outer modulus family,

\[
\boxed{E_{MQW,1}=rac76\alpha+rac12}
\tag{14}
\]

when `U<=C`, and

\[
\boxed{E_{MQW,1}=rac23\alpha+rac12\beta+rac12}
\tag{15}
\]

when `U>=C`. At `alpha=beta=1/2`, both are

\[
\boxed{13/12>1.}
\tag{16}
\]

Thus this fixed-modulus improvement also cannot compensate for completion plus the restored family count. Its applicability conditions further exclude part of the longer-frequency region, so they do not improve the conclusion.

The exact rational arithmetic behind (11)--(16) is preserved in `outputs/G305/exponent_ledger.py`.

### 5.3 Dong--Robles--Zeindler correction

The current arXiv record for arXiv:2601.00292 states that a missing factor changes `L^5` to `L^7` and that the argument no longer yields the claimed improved bound. Hence the claimed improvement over Bettin--Chandee is not used as a theorem in this audit.

---

## 6. Reciprocity before completion reproduces the same defect

For `(u,c)=1`,

\[
\frac{\bar u}{c}+\frac{\bar c}{u}\equiv\frac1{cu}\pmod1,
\]

so

\[
 e\!\left(\theta h\frac{\bar u}{c}\right)
=e\!\left(-\theta h\frac{\bar c}{u}
+rac{\theta h}{cu}\right).
\tag{17}
\]

The last factor is a smooth reciprocal perturbation. The nontrivial inverse has merely moved from `u mod c` to `c mod u`.

Completing the rough `c` coefficient modulo `u` produces

\[
A_u(r)=\sum_{c\asymp C}\alpha_c e(-rc/u),
\qquad r\pmod u,
\]

again a full dual residue system whose coefficient array depends on the modulus `u`. In the large-`U` sector this is if anything less favorable. Bettin--Chandee's proof already uses precisely this elementary reciprocity to switch unequal variables, so there is no unused free reciprocity transformation here.

---

## 7. Delta method relocates, rather than removes, the incomplete inverse

Insert a delta symbol into

\[
cb+uf=\theta.
\]

For an artificial modulus `q` and reduced residue `d mod q`, Poisson in the already-smooth variables `b,f` gives dual congruences, on primitive strata,

\[
r\equiv dc\pmod q,\qquad s\equiv du\pmod q.
\]

If `(c,q)=1`, then

\[
d\equiv r\bar c\pmod q,
\]

so the fixed-target phase becomes

\[
e(-\theta r\bar c/q),
\]

while the remaining dual variables satisfy

\[
sc\equiv ru\pmod q.
\]

The rough Möbius coefficient is still attached to the inverted variable `c`. To use Kuznetsov in `q`, one must complete that rough `c`-sum modulo `q`, which generates a full `q`-length dual array depending on `q`. If one does not complete it, one is again facing an incomplete reciprocal sum. The delta modulus also adds an outer family count rather than supplying target averaging.

Hence the first obstruction is invariant under this delta-method reparametrization.

---

## 8. Current spectral reciprocity is structurally mismatched

Yang's 2026 Theorem A (`thmA`) gives a symmetric spectral reciprocity identity for structured GL(2) twisted fourth moments attached to automorphic data consisting of compatible Hecke characters and Schwartz--Bruhat test functions.

The Route125 coefficients do not fit that interface:

- `mu(gc)` and `kappa(gu)` are not the Hecke-eigenvalue sequences of one fixed automorphic representation supplied by the theorem;
- the completed vector `B_c(r)` changes with the Kloosterman modulus;
- the theorem transforms structured automorphic fourth moments, not arbitrary coefficient arrays of the form (6).

Therefore current spectral reciprocity does not legally preserve the two arithmetic signs and the `c,u` averaging in this problem.

---

## 9. The zero mode remains an independent obstruction

G305 concerns the nonzero Poisson family only. Route125's zero mode is

\[
Z=\sum_{g\mid N}\sum_{c,u}
\mu(gc)\kappa(gu)\frac1c\widehat\Phi_{c,u}(0),
\]

up to separated logarithmic factors. It carries no reciprocal/Kloosterman oscillation, so neither an incomplete spectral theorem nor any of the completion tests above estimates it. Even a future theorem solving the large-`M` offzero sector would still require a separate zero-mode argument.

---

## 10. Exact missing theorem after this audit

The weakest natural extension is not another fixed-modulus complete-Kloosterman estimate. It is a theorem preserving the **incomplete three-variable reciprocal family** itself:

\[
\boxed{
\frac FC
\sum_{c\asymp C}\alpha_c
\sum_{\substack{u\asymp U\\(u,c)=1}}\beta_u
\sum_{h\asymp H}\nu_h
 e(\theta h\bar u/c)
\ll N^{1-\delta},
}
\tag{18}
\]

uniformly for every fixed `theta=N/g`, with the actual signed coefficients

\[
\alpha_c=\mu(gc),\qquad \beta_u=(\mu*\mu)(gu)
\]

and with parameters covering a nonempty part of the large-`U`/short-`F` sector beyond Bettin--Chandee.

A stronger genuinely spectral theorem could instead accept the Fourier-coherent completed family

\[
\boxed{
F\sum_{c\asymp C}\frac{\alpha_c}{c^2}
\sum_{r\bmod c}B_c(r)
\sum_{h\asymp H}\nu_h S(r,\theta h;c)
\ll N^{1-\delta},
}
\tag{19}
\]

while exploiting the special relation

\[
B_c=\mathcal F_c(\beta|_{(\cdot,c)=1})
\]

and its energy law (7), **without** replacing the family by a modulus-independent pointwise envelope and without discarding the signed outer `alpha_c` sum.

No audited current theorem supplies (18) or (19).

---

## 11. Primary-source ledger

- **Bettin--Chandee**, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769. Theorem 1 (`thm:boundTri`) independently checked from primary TeX; arbitrary dyadic coefficients, `(m,n)=1`, fixed nonzero phase parameter. This remains the positive Route125 offzero theorem.
- **Blomer--Risager--Shparlinski**, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, arXiv:2411.17823, Lemma 4.3 (`lem2a`). Standard Kuznetsov + spectral large sieve interface; used only to certify the coefficient-geometry mismatch.
- **Milićević--Qin--Wu**, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550, Theorem 1.1 (`thmmain`). Fixed arbitrary modulus, arbitrary coefficient sequences, unit multiplier; exact restored exponent test above.
- **Pascadi**, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445 / GAFA 2026, Theorem 7.8 (`thm:MN-bilinear-forms-general`) and Corollary 7.9 (`cor:MN-bilinear-forms-avg-c`). Exact fixed-modulus and modulus-average tests above.
- **Yang**, *Symmetric Spectral Reciprocity for GL(2) and Uniform Subconvexity*, arXiv:2607.04476, Theorem A (`thmA`). Structured automorphic fourth-moment reciprocity; not an arbitrary-sequence theorem.
- **Dong--Robles--Zeindler**, arXiv:2601.00292. Current author correction says the claimed improved bilinear bound is not obtained; not used as a positive input.

Full source hashes, theorem hypotheses, exact transformations, and exponent derivations are preserved in `TRACE.md`.

---

## 12. Final classification

- exact incomplete Route125 reciprocal family: **PROVED / inherited and independently checked**;
- exact completion identity and full dual length: **PROVED**;
- modulus-dependent Fourier coefficient array: **PROVED**;
- preserving that array exactly and summing it returns the original incomplete reciprocal sum: **PROVED**;
- standard Kuznetsov directly accepts this modulus-dependent array: **NO**;
- completing then using Pascadi 2026 yields a post-BV saving after all modulus counts: **NO**, fatal exponent at least `623/576` in the most favorable root corner;
- completing then using MQW 2025 yields a post-BV saving: **NO**, fatal exponent at least `13/12` at the root corner;
- Pascadi's modulus-average corollary repairs the problem: **NO**, the `q=1`, full-dual geometry has no saving and its pointwise-envelope interface loses additional information;
- reciprocity-before-completion escapes the defect: **NO**, it swaps the same defect to the other modulus;
- delta method escapes the defect: **NO direct closure**, it relocates the incomplete inverse to the artificial modulus and completion recreates the full dual array;
- current GL(2) spectral reciprocity accepts the Möbius/`mu*mu` coefficient family: **NO**;
- Route125 zero mode: **OPEN**;
- large-`M` / short-`F` offzero continuation beyond Bettin--Chandee: **OPEN**;
- Goldbach conjecture: **OPEN**.
