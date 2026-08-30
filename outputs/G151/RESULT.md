# G151 RESULT — full subpower centered major recombination is arbitrary-log small; the surviving theorem is minor-only

Date: 2026-08-29  
Durable child: `goldbach-g151-260829`  
Logical session: `s_c4c98a75559667b172adb9ba`

## Executive verdict

Let
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad
\alpha_0=\exp(\ell^3),
\]
with `N` a fixed sufficiently large even target.  In the **equivalent fixed-target local-main formulation explicitly allowed by G151**, the entire Route064 centered packet has no surviving major main:

\[
\boxed{
\mathcal E_\triangle(N;\alpha_0)
=
 r_{\mathfrak m}(N)
 +\mathfrak S(N) C_{\mu,\mathfrak m}(N)
 +O_A\!\left(\frac{N}{L^A}\right)
}
\tag{G151.1}
\]
for every fixed `A>0`. Here `r_m(N)` is the ordinary binary-Goldbach minor-arc coefficient for a standard polylogarithmic circle decomposition, and
\[
C_{\mu,\mathfrak m}(N)
:=\int_{\mathfrak m}S_\Lambda(\theta)S_\mu(\theta)e(-N\theta)\,d\theta,
\qquad
S_\mu(\theta)=\sum_{m<N}\mu(m)e(m\theta).
\]
Consequently the **complete fixed-target local major main**, after rough, canonical least-prime, multiple-small-prime, moving-boundary, and full physical `W_high` sectors have been recombined, is
\[
\boxed{O_A(N/L^A)\quad\text{for every fixed }A.}
\tag{G151.2}
\]

This is stronger in scope than Route081/G150's peeled rough-Möbius major cancellation, because (G151.2) includes the physical `-log p` pieces and the multiple-small-prime boundary states.  It is also more tautological than it first appears: it follows from an exact low/high divisor partition, the independently audited evaluation `S1(alpha0)=S(N)N+O_A(N/L^A)`, and the classical binary-Goldbach major-arc formula.  It is therefore a **structural recombination theorem, not new analytic progress toward Goldbach**.

The remaining theorem is purely minor/pre-Cauchy and must keep the two minor pieces coupled.  A convenient strong target equivalent to Route006's `TSC-G+` at this cutoff is
\[
\boxed{
 r_{\mathfrak m}(N)+\mathfrak S(N)C_{\mu,\mathfrak m}(N)
=o(N/\log N)
}
\tag{G151.3}
\]
uniformly for every sufficiently large even `N`.  The genuinely weaker sufficient target is the corresponding Route006 one-sided lower bound; see Section 8 below.  Neither (G151.3) nor that one-sided bound is proved here.  **Goldbach remains open.**

A crucial scope warning: G151 does **not** prove that every arbitrarily chosen literal frequency-major integral of every separated Route064 sector is small.  The proved statement is the task-authorized **equivalent complete local-main recombination**.  Sectorwise centering remains invalid.

---

## 1. Exact full packet at the promoted cutoff

To remove a notational ambiguity, define the physical high coefficient with the squarefree selector included:
\[
W^{\rm phys}_{>{\alpha}}(m)
:=
\mu^2(m)
\left(-\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d\right),
\tag{1.1}
\]
and similarly
\[
W^{\rm phys}_{\le\alpha}(m)
:=
\mu^2(m)
\left(-\sum_{\substack{d\mid m\\d\le\alpha}}\mu(d)\log d\right).
\tag{1.2}
\]
These are the physical coefficients underlying Route064.  The complete high physical scalar is
\[
\mathcal P(\alpha)
:=\sum_{m<N}\Lambda(N-m)W^{\rm phys}_{>\alpha}(m).
\tag{1.3}
\]

Route064/G119/G120 give, at `alpha0`,
\[
\boxed{
\mathcal E_\triangle(N;\alpha_0)
=
\mathcal P(\alpha_0)
+\mathfrak S(N)C_\mu(N)
+O_A(N/L^A),
}
\tag{1.4}
\]
where
\[
C_\mu(N)=\sum_{m<N}\Lambda(N-m)\mu(m).
\tag{1.5}
\]

Nothing in (1.3) has been separated by least-prime sector.  Hence it automatically retains:

- squarefree `alpha0`-rough composites, for which the physical high divisor coefficient is zero while the centered coefficient is `S(N)mu(m)`;
- canonical least-prime cells `m=pr`, `p<=alpha0<P^-(r)`, whose clean centered coefficient is
  \[
  -\log p-\mathfrak S(N)\mu(r)+O_A(L^{-A});
  \]
- cells with two or more small prime divisors;
- all moving `d>alpha0` endpoints;
- the complete physical boundary package.

Thus no sectorwise centering or deletion is used.

---

## 2. The exact recombination identity that forces the physical sectors to cancel together

The elementary divisor identity
\[
\Lambda(m)=-\sum_{d\mid m}\mu(d)\log d
\tag{2.1}
\]
gives **exactly**
\[
W^{\rm phys}_{\le\alpha}(m)+W^{\rm phys}_{>\alpha}(m)
=\mu^2(m)\Lambda(m).
\tag{2.2}
\]
Define
\[
R_{\rm sf}(N)
:=\sum_{m<N}\Lambda(N-m)\mu^2(m)\Lambda(m).
\tag{2.3}
\]
Then for every cutoff `alpha`, with no asymptotic step,
\[
\boxed{R_{\rm sf}(N)=S_1(\alpha)+\mathcal P(\alpha).}
\tag{2.4}
\]

The ordinary von-Mangoldt Goldbach convolution is
\[
r_\Lambda(N)=\sum_{m<N}\Lambda(N-m)\Lambda(m).
\tag{2.5}
\]
Since `mu^2(m) Lambda(m)` differs from `Lambda(m)` only when `m=p^j`, `j>=2`,
\[
r_\Lambda(N)-R_{\rm sf}(N)
=O(N^{1/2}L^2)
=O_A(N/L^A).
\tag{2.6}
\]
(The project's older `O(N^{1/2}L^3)` envelope is also more than sufficient.)

G116's independently audited subpower infrastructure gives
\[
\boxed{
S_1(\alpha_0)=\mathfrak S(N)N+O_A(N/L^A).
}
\tag{2.7}
\]
This is where the Huang–Li/Goldston–Yildirim coefficient completion and the promoted subpower zero-free uniformity enter.

Equations (2.4)–(2.7) already show that the complete physical high packet is the part of the ordinary Goldbach convolution left after removing a low-side object which carries the full singular-series main.

A finite sanity check (not proof) verified (2.2) and (2.4) for 20 small `(N,alpha)` pairs; the maximum floating residual was `5.684e-14`.

---

## 3. Circle/local-main computation before Cauchy or absolute values

Use a conventional polylogarithmic major set
\[
\mathfrak M(R)
=\bigcup_{q\le R}\bigcup_{(a,q)=1}
\left\{\theta:\left|\theta-\frac aq\right|\le\frac{R}{qN}\right\},
\qquad R=L^K,
\tag{3.1}
\]
with fixed `K` chosen as large as required by the requested logarithmic accuracy.

For `theta=a/q+beta`, the standard principal prime model is
\[
S_\Lambda(a/q+\beta)
=
\frac{\mu(q)}{\varphi(q)}V_N(\beta)
+\text{Siegel--Walfisz error},
\tag{3.2}
\]
where `V_N(beta)=sum_{n<=N}e(beta n)` in the sharp model.  Therefore, **before Cauchy and before absolute values**, the leading contribution of the `(a,q)` arc to the prime-prime convolution is
\[
\frac{\mu(q)^2}{\varphi(q)^2}
 e(-aN/q)
\int V_N(\beta)^2e(-N\beta)\,d\beta.
\tag{3.3}
\]
Summing the reduced numerators `a` gives the rational local factor
\[
\boxed{
\frac{\mu(q)^2c_q(-N)}{\varphi(q)^2}.
}
\tag{3.4}
\]
The archimedean factor is the completed representation integral
\[
\boxed{N+o(N)}
\tag{3.5}
\]
in the conventional fixed-width setup.  In the audited G07 symmetric truncated normalization it is explicitly
\[
N J(B),\qquad
J(B)=\int_{-B}^{B}\left(\frac{\sin\pi t}{\pi t}\right)^2dt.
\tag{3.6}
\]
Completing the rational sum gives
\[
\sum_{q\ge1}
\frac{\mu(q)^2c_q(-N)}{\varphi(q)^2}
=\mathfrak S(N).
\tag{3.7}
\]

The current Bhowmik–Grimmelt circle-method exposition (arXiv:2607.27282v2, Section 4, read directly) records the pointwise major formula
\[
\boxed{
r_{\mathfrak M}(N)
=N\mathfrak S(N)
+O\!\left(Ne^{-c\sqrt L}\right)
}
\tag{3.8}
\]
for logarithmic major arcs, hence for every fixed `A`,
\[
r_\Lambda(N)
=N\mathfrak S(N)+r_{\mathfrak m}(N)+O_A(N/L^A).
\tag{3.9}
\]
No pointwise estimate for `r_m(N)` is supplied; that is exactly the binary Goldbach difficulty.

Combining (2.4), (2.6), (2.7), and (3.9) yields the central physical recombination:
\[
\boxed{
\mathcal P(\alpha_0)
=r_{\mathfrak m}(N)+O_A(N/L^A).
}
\tag{3.10}
\]
Equivalently, the complete physical **local major main** is
\[
\boxed{
r_{\mathfrak M}(N)-S_1(\alpha_0)
=O_A(N/L^A).}
\tag{3.11}
\]
The cancellation in (3.11) is only asserted after the complete rational/local main is assembled; G151 does not assert a term-by-term equality of every `q`-arc with an independently defined `S1` arc contribution.

Equation (3.10) is the exact place where the isolated negative semiprime mains from G138 must be canceled by the remaining physical sectors.  Their existence is not contradicted; it proves that the cancellation cannot be sectorwise.

---

## 4. The centered Möbius term has no major main

Write
\[
S_\mu(\theta)=\sum_{m<N}\mu(m)e(m\theta).
\]
Fourier orthogonality gives exactly
\[
C_\mu(N)
=\int_0^1S_\Lambda(\theta)S_\mu(\theta)e(-N\theta)\,d\theta
=:C_{\mu,\mathfrak M}(N)+C_{\mu,\mathfrak m}(N).
\tag{4.1}
\]

Davenport's classical uniform estimate is
\[
\sup_{\theta\in\mathbb R/\mathbb Z}
|S_\mu(\theta)|
\ll_B N L^{-B}
\tag{4.2}
\]
for every fixed `B>0` (with ineffective constants in this form).  The 1937 source is H. Davenport, *On some infinite series involving arithmetical functions (II)*, Quart. J. Math. os-8 (1937), 313--320.  OUP blocked direct PDF retrieval during G151 with HTTP 403; the bibliographic record and the uniform theorem were independently cross-checked, and this access limitation is recorded in TRACE rather than hidden.

For (3.1),
\[
|\mathfrak M(R)|\ll R^2/N,
\quad
\sup|S_\Lambda|\ll N,
\tag{4.3}
\]
so (4.2) gives
\[
|C_{\mu,\mathfrak M}(N)|
\ll
\frac{R^2}{N}\,N\,\frac{N}{L^B}
\ll_A\frac{N}{L^A}
\tag{4.4}
\]
after choosing `B` with sufficient spare powers.  Multiplication by the harmless bound `S(N)<<L` still leaves arbitrary-log saving after increasing `B` once more:
\[
\boxed{
\mathfrak S(N)C_{\mu,\mathfrak M}(N)
=O_A(N/L^A).
}
\tag{4.5}
\]

Combining (1.4), (3.10), and (4.1)–(4.5) proves (G151.1) and hence (G151.2).

This is a particularly clean manifestation of the `1/zeta` no-principal-pole mechanism.  Route081/G150 proves the analogous statement inside the peeled `alpha0`-rough harmonic coefficient by a direct Perron shift; Davenport supplies a whole Möbius Fourier version for the centered term.

---

## 5. Route081/G150: legal use and exact limitation

G150 became available while G151 was running and was read in full.  Its hostile verdict is:
\[
H_p(X)=\sum_{\substack{c\le X\\P^-(c)>p}}\frac{\mu(c)}c
=O_A(L^{-A})
\tag{5.1}
\]
uniformly for `p<=alpha0` **only at the fully recombined large hyperbolic endpoints with `log X~L`**.  It explicitly refutes the stronger false claim that (5.1) holds for every interior `X`; for example `H_p(X)=1` for `X<=p`, and G146's fixed-depth Dickman law gives a nonzero limit for `X=p^u` with fixed `u`.

Thus Route081/G150 is inserted only where legal:

- it kills the complete peeled rough-Möbius **major** after full `c,d` hyperbolic recombination;
- `c=1` must remain;
- the physical `-log p` term is not identified with that Möbius core;
- individual `c` bands and fixed-depth partial peels need not be small.

G151 does **not** extend G150 sectorwise.  Instead, (2.4) forces the physical `-log p`, multiple-small-prime cells, rough composites, and all boundaries to recombine with one another before the classical Goldbach local main is subtracted.  This is why the full result can coexist with G138's large wrong-sign semiprime shell.

---

## 6. Relation to the global mean and Route080 bridge

Route064/G116 gives
\[
M_\triangle(N;\alpha_0)
=-\mathfrak S(N)C_\mu(N)+O_A(N/L^A).
\tag{6.1}
\]
By (4.5), its circle-major portion is itself arbitrary-log small:
\[
M_{\triangle,\mathfrak M}=O_A(N/L^A).
\tag{6.2}
\]
So the full-major cancellation is **not** a large cancellation between a physical major and a comparably large mean major.  Rather:

1. the physical high local main cancels against the low-side `S1` main by (3.11);
2. the centered Möbius mean has no principal Fourier major by Davenport/`1/zeta` orthogonality.

When substituted back into Route006,
\[
R(N)=\mathfrak S(N)(N-C_\mu(N))+\mathcal E_\triangle+\text{small},
\]
formula (G151.1) simply returns the standard Goldbach major/minor decomposition.  Therefore the G151 theorem is best classified as a **genuine bookkeeping/localization theorem but logically an equivalent recombination**, not an independent estimate that lowers the difficulty of binary Goldbach.

Route080/G148 proves
\[
\mathcal P(N^{1/3})-\mathcal P(\alpha_0)
=O_A(N/L^A)
\tag{6.3}
\]
and the analogous whole-centered bridge.  This transports the same global scalar between cutoff coordinate systems.  It does not prove (G151.2), and it gives no sectorwise equality.  After G151, it instead says that the one-third picture must realize the same cross-sector major cancellation globally, explaining why G138's semiprime shell cannot be interpreted in isolation.

---

## 7. Bookkeeping audit

### Proper prime powers
Only `m=p^j`, `j>=2`, distinguish `R_sf` from the ordinary von-Mangoldt convolution.  Their total is
\[
O(N^{1/2}L^2)
\]
(and the older `O(N^{1/2}L^3)` project bound is safe), hence arbitrary-log negligible relative to `N`.

### Nonprimitive / `(k,N)>1`
G119/G120/G116 already audit these terms at `alpha0`.  Since `N/alpha0=N^{1-o(1)}` while `alpha0` beats every fixed logarithmic power, their aggregated envelopes remain `O_A(N/L^A)`.  G151 never promotes a nonprimitive term to a local main.

### Moving endpoints
They are not rectangularized.  The exact identity (2.4) uses the original divisor inequality directly.  Route064's `x_m=ceil(m/alpha)-1` endpoint and the tiny `m<=O(alpha0^2)` exceptional region remain inside the inherited arbitrary-log error.

### Multiple-small-prime boundaries
They are retained automatically in `P(alpha0)` and are not replaced by the clean unique-small-prime formula.  This is essential: those cells are among the sectors that can cancel G138's semiprime shell.

### Singular-series growth
Only a fixed logarithmic loss is ever needed; the safe bound `S(N)<<L` is sufficient.  Every arbitrary-log assertion above is made with spare powers before multiplication by `S(N)`.

### Subpower uniformity
At
\[
\log\alpha_0=\ell^3,
\]
classical zero-free errors such as `exp(-c sqrt(log alpha0))=exp(-c ell^{3/2})` dominate every `L^{-A}=exp(-A ell)`.  This is the audited G106/G116 mechanism behind (2.7).  G150 separately checks that the removed-prime Euler product is harmless because the contour displacement satisfies
\[
\delta\log p\le \ell^3/\sqrt L=o(1).
\]

---

## 8. The remaining theorem is minor-only and must remain coupled

Define the surviving centered minor coordinate
\[
\boxed{
\mathcal R_{\rm cent,\mathfrak m}(N)
:=
r_{\mathfrak m}(N)
+\mathfrak S(N)C_{\mu,\mathfrak m}(N).
}
\tag{8.1}
\]
Then G151 proves
\[
\mathcal E_\triangle(N;\alpha_0)
=\mathcal R_{\rm cent,\mathfrak m}(N)
+O_A(N/L^A).
\tag{8.2}
\]

A clean strong theorem target is therefore
\[
\boxed{
\mathcal R_{\rm cent,\mathfrak m}(N)=o(N/\log N)
}
\tag{8.3}
\]
uniformly for every sufficiently large even `N`.  By the independently audited Route008 margin used in Route006, this is sufficient for the `TSC-G+` closure implication.

But positivity needs less.  For any fixed `delta>0`, the actual Route006 one-sided sufficient form becomes
\[
\boxed{
\mathcal R_{\rm cent,\mathfrak m}(N)
\ge
-(1-\delta)\,
\mathfrak S(N)(1-\mathcal A(N))N
+o(N/\log N).
}
\tag{8.4}
\]

Neither (8.3) nor (8.4) should be split into separate absolute estimates for `r_m` and `C_{mu,m}`.  The cancellation between them is part of the remaining parity-sensitive object.  Nor should (8.4) be advertised as an easy near-proof: Route006 already notes that, after rearranging the exact identities, it is equivalent up to controlled errors to a strong quantitative lower bound for the Goldbach representation function.

This is the narrowest honest post-G151 obstruction:

> **fixed-even-`N`, coupled minor/pre-Cauchy control of `r_m(N)+S(N)C_{mu,m}(N)`, with no sectorwise absolute values and with all Route064 physical selectors encoded by the exact recombination.**

---

## 9. Claim classification

| Claim | G151 verdict |
|---|---|
| Exact full physical low/high identity `R_sf=S1+P` | **proved exact** |
| `S1(alpha0)=S(N)N+O_A(N/L^A)` | **inherited independently audited lemma (G116)** |
| Standard prime-prime rational factor | **`mu(q)^2 c_q(-N)/phi(q)^2`** |
| Standard archimedean factor | **`N` after completion; `N J(B)` in G07 truncated normalization** |
| Full physical high local major main | **`O_A(N/L^A)` after complete recombination** |
| Peeled rough Möbius major | **`O_A(N/L^A)` at full large endpoints; confirmed independently by G150** |
| Route081 bound at every interior rough cutoff | **false** |
| Centered `S(N)mu` circle-major | **`O_A(N/L^A)` by Davenport uniform Möbius Fourier decay** |
| Entire centered fixed-target local major main | **`O_A(N/L^A)`** |
| Every individual least-prime / semiprime / `c`-band major | **not small in general; sectorwise statement refuted by G138/G146** |
| Literal smallness for every arbitrary alternative frequency split of `P` | **not proved; outside G151's safe claim** |
| Route080 bridge proves smallness | **no; coordinate transport only** |
| Remaining obstruction | **coupled minor-only coefficient (8.1)** |
| Goldbach conjecture | **open** |

---

## 10. Provenance

Project-local sources read directly:

- `00_RESEARCH_PROTOCOL.md`.
- Routes 064, 066, 070, 079, 080, 081, and the Route006 exact signed criterion.
- G116, G119, G120, G131, G138, G146, G148, and (once it appeared during this run) G150 `RESULT.md`/`TRACE.md`.
- Huang–Li primary TeX: `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, title *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, Jing-Jing Huang and Huixi Li.  Lines 193--212 contain the Goldston–Yildirim coefficient lemma; lines 216--368 give the `zeta(s+1)^-1` Perron/zero-free proof; lines 371--484 give the `S1` coefficient completion used by the parent architecture.

External source read directly during G151:

- Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 (13 Aug 2026), especially Sections 3--4.  It explicitly records the circle identity, the prime major approximation, rational Ramanujan factor, singular-series main, and the fact that fixed-target minor arcs remain the obstruction.

Classical Möbius Fourier source:

- H. Davenport, *On some infinite series involving arithmetical functions (II)*, The Quarterly Journal of Mathematics, os-8 (1937), 313--320, DOI `10.1093/qmath/os-8.1.313`.  Direct PDF retrieval from OUP was attempted and rejected with HTTP 403.  The citation and the uniform arbitrary-log Möbius exponential-sum theorem were cross-checked independently; G151 does not claim to have read inaccessible pages of the original PDF.

No Lean/lake command was used.  No push was performed.  All G151-owned writes are under `outputs/G151/`.
