# G580 RESULT — unified common-frequency M2 direct attack

Date: 2026-08-31
Durable child: `goldbach-g580-260831`
Logical session: `s_4b0020f32f71d0b362bd9124`

## Verdict

\[
\boxed{\textbf{NO NEW M2 DELETION; SHARPENED UNIFIED NO-GO / THEOREM TARGET}}
\]

G580 independently rechecked G566's common-frequency coordinate and attacked the entire small-gcd family before Cauchy. The main new structural conclusion is:

> **Summing all small gcd strata does not produce a free quotient average.** For each tuple `(q,j)`, the quotient is uniquely `g=(q,j)`. Hence the `g=1` primitive face and the `g>1` proper-quotient faces are disjoint tuple sets, not multiple coefficients of the same tuple. In particular, proper-quotient averaging cannot algebraically cancel the exact primitive `g=1` subfamily.

The combined family is instead one signed, dyadically truncated Möbius divisor covariance. Current Fouvry--Radziwill, Wright, Assing--Blomer--Li, Pascadi, and Blomer--Pascadi inputs do not literally prove the required estimate. The strongest near-match is that the 2026 squarefree Blomer--Pascadi bilinear Kloosterman bound has ample power **after** a hypothetical prime-preserving short completion; the missing theorem is the transformation from the actual prime-supported incomplete reciprocal sum to that Kloosterman geometry, not obviously the final bilinear Kloosterman estimate itself.

Goldbach remains **OPEN**.

---

## 1. Exact unified M2 geometry

Throughout

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P=N^{\beta/2},
\qquad \frac47<\beta<\frac7{12}.
\]

Set

\[
J=\frac QH=N^{1-\beta};
\qquad JP^2=N.
\tag{1.1}
\]

For a fixed small quotient `m`, the legal top-frequency Poisson coordinate is

\[
k\asymp Q/(mH),
\qquad d\asymp Q/m,
\qquad d\mid N-mkp_1p_2.
\]

With

\[
j=mk,
\]

all small quotients share

\[
\boxed{j\asymp J,\qquad d\mid N-jp_1p_2.}
\tag{1.2}
\]

On primitive-numerator squarefree support, if `q=dm`, then

\[
\boxed{m=(q,j),\qquad d=q/(q,j).}
\tag{1.3}
\]

Thus the primitive face `m=1` and all residual `2<=m<=log^B N` proper quotients form the single common incidence

\[
\boxed{
\frac{q}{(q,j)}\mid N-jp_1p_2,
\qquad (q,j)\le (\log N)^B.
}
\tag{1.4}
\]

The exact resonance is `N=jp_1p_2`, and divisor switching gives

\[
jp_1p_2+d\ell=N.
\tag{1.5}
\]

The same `j` survives the certified numerator-gcd descents.

---

## 2. What summing the gcd strata really gives

Let

\[
g=(q,j),\qquad q=gd.
\]

Since `q` is squarefree,

\[
\frac{\mu(g)}{\phi(g)}\mu(d)
=\frac{\mu(q)}{\phi(g)}.
\]

Up to the inherited smooth/unit/localizer/descent factors, the unified arithmetic core has the form

\[
\boxed{
\mathcal U_B
=
\sum_{q\asymp Q}^{\rm sf}\mu(q)
\sum_{\substack{j\asymp J\\g=(q,j)\le L^B}}
\frac{W(q,j)}{\phi(g)}
\sum_{p_1,p_2\asymp P}a_{j,p_1,p_2}
1_{\,q/g\mid N-jp_1p_2}.
}
\tag{2.1}
\]

For fixed `j`, writing `R=N-jp_1p_2`, the corresponding divisor kernel is

\[
\boxed{
\sum_{\substack{g\mid j\\g\le L^B\\g\ {\rm sf}}}
\frac{\mu(g)}{\phi(g)}
\sum_{\substack{d\mid R\\(d,j)=1\\gd\asymp Q}}
\mu(d)W(gd,j).
}
\tag{2.2}
\]

This is a genuine compression of the family, but **not** an exact Möbius annihilator. The inner divisor sum is restricted to the moving shell `d~Q/g` and to the exact localizers; it is not the complete divisor sum `sum_{d|R} mu(d)`. The `g`-sum is also truncated and carries `1/phi(g)`.

Most decisively, for every `(q,j)` the value `g=(q,j)` is unique. There are not several `g`-weights attached to the same tuple. Therefore no cancellation among proper `g>1` strata can erase the exact

\[
\boxed{g=1=(q,j)}
\]

primitive subfamily.

This yields the reusable no-go:

\[
\boxed{
\text{Any method whose saving exists only after averaging }g>1
\text{ cannot close unified M2.}
}
\tag{2.3}
\]

---

## 3. Current-theorem audit

### Fouvry--Radziwill

At square-root moduli `Q=X^{1/2}`, their unbalanced-convolution branch permits the short factor only up to

\[
X^{1/72-\varepsilon}.
\]

Every binary grouping of the G580 product `jp_1p_2~N` has short side at least

\[
P=N^{\beta/2}\ge N^{2/7+o(1)}.
\]

The exponent gap is

\[
\frac27-\frac1{72}=\frac{137}{504}.
\]

So the theorem misses by a huge fixed power. Its literal relevant branch also requires `|a|<=X/12`, while the fixed progression residue here is `a=N~X`.

**Verdict: no literal attachment.**

### Wright 2026

Wright improves the square-root-modulus short-factor ceiling to

\[
X^{1/56-\varepsilon}.
\]

The G580 minimum remains `X^{2/7+o(1)}`, leaving gap

\[
\frac27-\frac1{56}=\frac{15}{56}.
\]

The same fixed-residue condition `|a|<=X/12` occurs in the relevant corollary.

**Verdict: no literal attachment.**

### Assing--Blomer--Li

Their uniform Titchmarsh machinery is genuinely compatible with shifts as large as the main variable, so the adversarial size of the Goldbach target is not itself a universal obstruction.

However, their prime-in-AP input has modulus at most `x^{1/2+delta}` for a prime variable of length `x`. In G580, if `p_2` is that prime variable,

\[
x=P=N^{\beta/2},
\qquad d=N^{1/2}=P^{1/\beta},
\]

with

\[
1/\beta\in(12/7,7/4).
\]

This is far beyond the ABL prime-modulus range. Treating `p_1p_2` as one prime variable is not literal.

**Verdict: large-shift interface passes; modulus/prime-length interface fails.**

### Pascadi / Blomer--Pascadi

The modern bilinear Kloosterman theorems accept arbitrary coefficient sequences once the two Kloosterman variables live in intervals. Since the reduced modulus `d` is squarefree, the Blomer--Pascadi squarefree fourth-moment theorem is particularly relevant.

There is a useful formal diagnostic. If a legal prime-preserving transformation produced interval lengths

\[
M_1=P=d^\beta,
\qquad M_2=d/P=d^{1-\beta},
\qquad M_1M_2=d,
\]

then direct substitution into the squarefree theorem gives a saving factor

\[
\boxed{d^{-(1-\beta)/16+o(1)}}.
\tag{3.1}
\]

Across the full M2 strip this is at least

\[
\boxed{d^{-5/192+o(1)}}.
\tag{3.2}
\]

Thus raw 2026 Kloosterman strength would be more than logarithmic at the desired geometry.

But this is **not currently a legal transformation**. Fourier completion of an arbitrary prime-supported coefficient modulo `d` has a full length-`d` additive spectrum; it does not truncate to `d/P`. Likewise the inverses of primes are not supported in an interval of length `P`. The cited bilinear Kloosterman theorem starts after this missing interface and does not create it.

**Verdict: strongest near-miss; enough formal Kloosterman power, but no prime-preserving short-completion theorem.**

---

## 4. Sharp next theorem target

After the already certified principal/conductor-one packets are removed, a sufficient unified theorem is: for every fixed `A,B>0`, uniformly in the fixed adversarial even `N`, prove

\[
\boxed{
\begin{aligned}
\mathcal T_B(N)
:=&
\sum_{q\asymp Q}^{\rm sf}\mu(q)
\sum_{\substack{j\asymp J\\g=(q,j)\le L^B}}
\frac{\omega_{q,j}}{\phi(g)}
\sum_{p_1,p_2\asymp P}\alpha_{j,p_1,p_2}
\\
&\qquad\times
\Big(1_{q/g\mid N-jp_1p_2}-\operatorname{principal}_{q/g}\Big)
\ll_{A,B}Q^2L^{-A}.
\end{aligned}
}
\tag{4.1}
\]

The coefficient class must tolerate:

- the exact `g=1` primitive face;
- all `g<=L^B` unit twists;
- the Route237/243 localizers;
- numerator-gcd descents;
- the fixed adversarial target `N`;
- both prime-supported factors without separating them into saturated positive moments.

A more mechanism-specific sufficient input is a **prime-preserving incomplete reciprocal completion/dispersion theorem** which, at squarefree `d~Q`, turns one prime factor of length `P` into a genuinely short Kloosterman-dual variable of effective length `d/P`, uniformly in the other prime and in `j`, while retaining the signed modulus/gcd family. If such an interface were established, the Blomer--Pascadi calculation (3.1) shows that the existing squarefree bilinear theorem has fixed-power room; one would then need to verify that this room survives the complete `d,j,g` restoration.

This is a sharper target than simply asking for “a better Kloosterman bound.”

---

## 5. Status ledger

| Claim | G580 status |
|---|---|
| common `j=mk` frequency and `JP^2=N` | **proved/rechecked** |
| `m=(q,j)` on primitive support | **proved/rechecked** |
| unified truncated Möbius divisor kernel | **proved reduction** |
| summing gcd strata algebraically deletes `m=1` | **NO** |
| same-character positive moments close the family | **NO; conductor-square critical** |
| Fouvry--Radziwill attaches | **NO; fixed-power imbalance mismatch** |
| Wright 2026 attaches | **NO; fixed-power imbalance mismatch** |
| Assing--Blomer--Li attaches | **NO; prime-modulus scale mismatch** |
| current Pascadi/BP attaches directly | **NO; missing prime-preserving completion interface** |
| BP has enough formal strength after that missing interface | **YES, conditional diagnostic; >= d^{-5/192+o(1)}** |
| new unconditional M2 deletion | **NONE** |
| unified theorem (4.1) | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 6. Provenance

Project inputs:

- Route237 SHA-256: `AC150CD19145B040D05A7B84B2D8E4CC2771E58E88489815327DCC62D9FA4488`
- Route243 SHA-256: `810E612796E112C59D042662E88A7F4E759B0786876514D43923FC55213A659B`
- G566 RESULT SHA-256: `96A92668E57437ADA21224912E88EB0881F137922185A5B3412A485E15029129`

Primary copies inspected under `outputs/G580/sources/`:

- Wright arXiv:2604.25177 exact TeX SHA-256: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`
- Fouvry--Radziwill primary TeX SHA-256: `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`
- Assing--Blomer--Li arXiv:2005.13915 TeX SHA-256: `D2CB54B4C7013A52E715E34109A476B578A5FA22143BF10FD2DAD2E2805636BE`
- Pascadi arXiv:2511.08445 cached primary text SHA-256: `499AFFDDC118C99EBEA779A86EBF8EA09EC9996ED881D0898C183A48972BCF02`
- Blomer--Pascadi arXiv:2607.24311 `main.tex` SHA-256: `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`

No Lean/lake was run. No push was performed.
