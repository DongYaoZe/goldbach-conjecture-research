# G580 TRACE — direct attack on the unified common-frequency M2 gcd-strata theorem

Date: 2026-08-31
Durable child: `goldbach-g580-260831`
Logical session: `s_4b0020f32f71d0b362bd9124`

## 0. Scope and protocol

G580 is not a blind duplicate. I read `00_RESEARCH_PROTOCOL.md`, `tasks/G580.md`, Route237, Route243, and G566 RESULT, then independently rechecked the common-frequency/gcd-stratum algebra before attempting analytic attachments. All project writes are confined to `outputs/G580/`. No Lean/lake command was run. No push was performed.

The fixed even Goldbach target `N` remains adversarial throughout. The letters below follow the M2 convention

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P=N^{\beta/2},
\qquad \frac47<\beta<\frac7{12}.
\]

Thus

\[
U=P^2=QH=N^\beta,
\qquad J:=\frac QH=N^{1-\beta},
\qquad JP^2=N.
\tag{0.1}
\]

The only proper quotients left by hostile-certified Route237 are `2<=m<=log^B N`; the primitive physical face is `m=1`.

---

## 1. Recheck of the G566 common coordinate

For a fixed small quotient `m`, Route243's legal material-frequency Poisson transform gives top dual frequency

\[
k\asymp \frac{Q}{mH}
\]

and incidence

\[
d\mid N-mkp_1p_2,
\qquad d\asymp Q/m.
\tag{1.1}
\]

Put

\[
j=mk.
\]

Then every small quotient has the same top frequency scale

\[
\boxed{j\asymp J=Q/H}
\tag{1.2}
\]

and the same product incidence

\[
\boxed{d\mid N-jp_1p_2.}
\tag{1.3}
\]

On the primitive-numerator squarefree support, write `q=dm`. Since `k` is coprime to `d` on the primitive layer, one has exactly

\[
\boxed{m=(q,j),\qquad d=\frac{q}{(q,j)}.}
\tag{1.4}
\]

Hence the entire primitive plus residual proper-small-quotient family is one gcd-stratified incidence

\[
\boxed{
\frac{q}{(q,j)}\mid N-jp_1p_2,
\qquad (q,j)\le (\log N)^B.
}
\tag{1.5}
\]

The exact resonance is quotient-independent:

\[
N=jp_1p_2.
\tag{1.6}
\]

The product-difference form is

\[
jp_1p_2+d\ell=N.
\tag{1.7}
\]

G566's numerator-gcd descent also preserves this coordinate: after the descent one writes `j=amk`, and the descended modulus has gcd `(q/t,j)=am` on the corresponding layer. Therefore a theorem formulated in the common `j` coordinate can carry all certified descent strata.

---

## 2. New point: summing gcd strata does **not** create a free m-average

This is the first place G580 tried to improve on G566.

For one tuple `(q,j)`, the quotient label is not free: it is uniquely

\[
g:=(q,j).
\tag{2.1}
\]

Thus two different `m` strata never contribute to the same `(q,j)` tuple. There is consequently no literal sum

\[
\sum_m c_m F(q,j)
\]

at fixed `(q,j)` in which projector coefficients could annihilate the `m=1` term.

For squarefree `q=gd`, `(g,d)=1`, the projector coefficient has the schematic signed factor

\[
\frac{\mu(g)}{\phi(g)}\mu(d)
=\frac{\mu(q)}{\phi(g)}.
\tag{2.2}
\]

After all small strata are combined, the common kernel is therefore of the form

\[
\boxed{
\mathcal U_B
=
\sum_{q\asymp Q}^{\rm sf}\mu(q)
\sum_{\substack{j\asymp J\\g=(q,j)\le L^B}}
\frac{W(q,j)}{\phi(g)}
\sum_{p_1,p_2\asymp P}a_{j,p_1,p_2}
\,1_{\,q/g\mid N-jp_1p_2},
}
\tag{2.3}
\]

where `L=log N`; `W` denotes the exact smooth/localizer/unit/descent factors already present in the Route237/243 ledger. Formula (2.3) is schematic only in those inherited weights; the gcd and Möbius structure displayed is exact on the primitive-numerator layer.

For fixed `j`, putting

\[
R=N-jp_1p_2,
\]

the arithmetic divisor kernel can equivalently be written

\[
\boxed{
\sum_{\substack{g\mid j\\g\le L^B\\g\ {\rm sf}}}
\frac{\mu(g)}{\phi(g)}
\sum_{\substack{d\mid R\\(d,j)=1\\gd\asymp Q}}
\mu(d)\,W(gd,j).
}
\tag{2.4}
\]

This is a useful compression: the small-m family is a **single signed truncated Möbius divisor covariance**.

But it is not an annihilating Möbius projector. The formal identity

\[
\sum_{d\mid R}\mu(d)=0\quad(R>1)
\]

requires every divisor of `R`. In (2.4), `d` is confined to the moving dyadic shell `d\asymp Q/g`, to squarefree/unit localizers, and to the exact descent masks. Likewise the `g`-sum is truncated and weighted by `1/phi(g)`. No complete divisor lattice is present.

Most importantly, the primitive face is exactly

\[
g=1=(q,j)
\]

and has coefficient one at the projector level. Because each tuple belongs to a unique gcd stratum, averaging `g>1` cannot algebraically cancel the `g=1` tuples.

**New no-go lemma.** Any proposed gain that exists only after averaging proper quotients `g>1` cannot close the unified M2 family. It must also act on the exact gcd-one subfamily.

---

## 3. Same-character covariance and divisor switching

### 3.1 Character form

For a fixed reduced modulus `d=q/g`, away from the already separated principal/conductor-one piece, multiplicative orthogonality turns the incidence into character correlations involving

\[
\chi(N)\overline{\chi}(j)
\left(\sum_{p_1\asymp P}\alpha_{p_1}\overline{\chi}(p_1)\right)
\left(\sum_{p_2\asymp P}\beta_{p_2}\overline{\chi}(p_2)\right).
\tag{3.1}
\]

This preserves the useful same-character product of the two prime polynomials. However, changing `g` changes `d=q/g`; there is no single character group common to every stratum. Lifting to modulus `q` simply reintroduces the induced-conductor ledger. The exact `g=1` sector contains the full-conductor characters and remains present.

Consequently, applying separate positive moments again reaches the conductor-square barrier documented in G566/G518. The unit twists supplied by small `g` are harmless for a future theorem, but they do not themselves create cancellation.

### 3.2 Divisor switching

Writing (1.3) as

\[
jp_1p_2+d\ell=N
\]

is exact and aesthetically close to Titchmarsh-type shifted divisor problems. Yet the first summand is a constrained three-factor product with two prime-supported factors and a material `j`-coefficient, while the second carries the signed Möbius `mu(d)` and moving gcd/localizer restrictions. Replacing the structured first summand by a single prime would be a different problem; replacing the `d`-sum by an unrestricted divisor function discards the needed sign/projector structure. No current Titchmarsh theorem found below attaches literally to (1.7).

---

## 4. Fouvry--Radziwill and Wright: decisive imbalance mismatch

I read the exact Fouvry--Radziwill source and Wright's 2026 TeX, not only secondary summaries.

Let `X` denote the binary convolution product scale in those papers. At the square-root modulus `Q=X^{1/2}`:

- Fouvry--Radziwill Corollary 1.1(i) permits the short convolution factor only up to
  \[
  Q^{-11/12}X^{17/36-\varepsilon}=X^{1/72-\varepsilon}.
  \tag{4.1}
  \]
- Wright's improved Corollary 2.2(i) permits
  \[
  Q^{-33/28}X^{17/28-\varepsilon}=X^{1/56-\varepsilon}.
  \tag{4.2}
  \]

For G580 the complete three-factor product is

\[
jp_1p_2\asymp N.
\]

Every binary grouping has short side at least one prime factor,

\[
P=N^{\beta/2}\ge N^{2/7+o(1)}.
\tag{4.3}
\]

Thus the smallest physical binary factor exceeds the FR ceiling by exponent

\[
\frac27-\frac1{72}=\frac{137}{504},
\]

and the Wright ceiling by

\[
\frac27-\frac1{56}=\frac{15}{56}.
\]

This is a huge fixed-power mismatch, not an endpoint issue. Grouping `j` against `p_1p_2` is even more balanced, with the short side `j=N^{1-\beta}`.

There is also a literal residue mismatch: both stated corollaries require `|a|<=X/12` in the relevant branch, whereas the G580 progression is

\[
jp_1p_2\equiv N\pmod d
\]

with the fixed adversarial residue integer `a=N\asymp X`. One cannot replace `N` by a modulus-dependent small representative and still apply a theorem whose residue parameter is fixed across the modulus average.

Therefore neither Fouvry--Radziwill nor Wright attaches to the unified M2 incidence. The failure occurs before the polylogarithmic `g`-rescaling, unit twists, or localizer restoration become relevant.

---

## 5. Assing--Blomer--Li: large shifts are legal, but the modulus is far too large for the prime variable

The primary source is E. Assing, V. Blomer, J. Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915 / Adv. Math. 393 (2021).

Their headline Titchmarsh theorem is genuinely uniform in a shift of the same order as the main variable, and their `PrimeAp` theorem allows the numerator `a_1` to be as large as `x^{1+delta}`. This shows that a fixed target of size `N` is not intrinsically fatal to every dispersion method.

But `PrimeAp` is a theorem for one prime variable `n<=x` with moduli

\[
Q\le x^{1/2+\delta}.
\tag{5.1}
\]

If one fixes `j,p_1` in G580 and lets `p_2` be the prime variable, then

\[
x=P=N^{\beta/2},
\qquad d\asymp N^{1/2}=P^{1/\beta},
\]

where

\[
\frac1\beta\in\left(\frac{12}{7},\frac74\right).
\tag{5.2}
\]

This lies drastically beyond `P^{1/2+delta}`. Treating `p_1p_2` as the ABL prime variable is not literal: it is a semiprime product, and the theorem's von Mangoldt input is essential. The Titchmarsh divisor/convolution corollaries likewise do not isolate the restricted `j p_1p_2` coefficient together with `mu(d)` and the gcd-stratum localizers.

So ABL repairs the *large-shift* aspect but not the *short prime versus square-root modulus* aspect.

---

## 6. Pascadi / Blomer--Pascadi: enough raw Kloosterman strength after a missing prime-preserving interface

I inspected both Pascadi's non-abelian bilinear Kloosterman work and the July 2026 Blomer--Pascadi source. The latter gives, for arbitrary modulus `c`, arbitrary coefficient sequences in intervals, and unit `a`, a strong bilinear estimate

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\ll \|\alpha\|\|\beta\|c^{1+o(1)}H(M_1,M_2,c),
\]

and for nearly squarefree moduli an even stronger fourth-moment theorem. Our reduced `d` is squarefree, so the squarefree theorem is the natural comparison.

There is a striking formal near-match. Suppose one had a legal transformation of one prime-supported incomplete reciprocal sum which kept effective primal length

\[
M_1=P=c^\beta
\]

and produced a complementary dual interval of length

\[
M_2=c/P=c^{1-\beta},
\qquad M_1M_2=c.
\tag{6.1}
\]

Substituting (6.1) into the squarefree Blomer--Pascadi fourth-moment bound, the dominant factor is

\[
F(M_1,M_2,c,1)^{1/4}
=c^{-(1-\beta)/16+o(1)}.
\tag{6.2}
\]

Hence the formal fixed-modulus saving is at least

\[
\boxed{c^{-5/192+o(1)}}
\tag{6.3}
\]

through the entire strip, since at `beta=7/12`, `(1-beta)/16=5/192`; at `beta=4/7` it is `3/112`.

This is substantially more than a logarithmic gain. Thus the modern bilinear Kloosterman estimate itself is not obviously too weak.

The missing step is the interface to the actual prime coefficient. Fourier-completing an arbitrary prime-supported sequence modulo `c` does **not** create a dual interval of length `c/P`; its additive Fourier transform occupies the full modulus in general. Likewise the inverses of primes modulo `c` are not contained in an interval of length `P`. The Blomer--Pascadi theorem accepts arbitrary coefficients *once the two variables already live in intervals*, but it does not provide a prime-preserving incomplete-reciprocal completion theorem that manufactures (6.1).

Therefore (6.2)--(6.3) are a theorem-strength diagnostic, **not a valid bound for G580**. Claiming the formal dual length `c/P` for prime-supported coefficients would be an illegal smooth-completion step.

This appears to be the sharpest current near-miss uncovered by G580: the missing theorem is upstream of the modern Kloosterman bilinear bound.

---

## 7. What theorem would actually move the frontier?

A sufficient theorem must cover the exact gcd-one face, not only average proper quotients. One natural common-coordinate statement is the following.

Let

\[
Q=N^{1/2},\quad J=N^{1-\beta},\quad P=N^{\beta/2},
\quad 4/7<\beta<7/12,
\]

and let the coefficients be those arising from the Route237/243 localizers and numerator descents. Prove, uniformly for fixed adversarial even `N`, for every `A,B>0`,

\[
\boxed{
\mathcal T_B(N)
:=
\sum_{q\asymp Q}^{\rm sf}\mu(q)
\sum_{\substack{j\asymp J\\g=(q,j)\le L^B}}
\frac{\omega_{q,j}}{\phi(g)}
\sum_{p_1,p_2\asymp P}
\alpha_{j,p_1,p_2}
\Big(1_{q/g\mid N-jp_1p_2}-\text{principal}_{q/g}\Big)
\ll_{A,B} Q^2L^{-A}.
}
\tag{7.1}
\]

Here the already hostile-certified principal/conductor-one packets may equivalently be split off before (7.1). The theorem must be uniform under the finite/polylog unit twists and localizer factors and must survive the exact numerator-gcd descents.

A more mechanism-specific sufficient input would be a **prime-preserving incomplete reciprocal completion/dispersion theorem** that transforms one prime factor at modulus `d` into a genuinely short complementary Kloosterman variable of effective length `d/P`, uniformly in the other prime and in `j`, without replacing the prime Fourier spectrum by a full length-`d` arbitrary sequence. Once that interface exists, the 2026 squarefree Blomer--Pascadi bound has ample fixed-power room by (6.3); the remaining task would be to retain that gain under the signed `d,j,g` family restoration.

This is weaker and more precise than asking for an entirely new Kloosterman estimate.

---

## 8. Attack ledger

| attack | verdict | exact reason |
|---|---|---|
| sum all small `m=(q,j)` strata before Cauchy | **NO algebraic deletion** | `m` is uniquely determined by `(q,j)`; strata are disjoint tuple sets; `m=1` remains exact |
| Möbius divisor projector in `d` | **near identity but truncated** | `d~Q/g`, squarefree/unit/localizer masks prevent the complete `sum_{d|R} mu(d)` identity |
| same-character covariance across `m` | **no common character space** | conductor/modulus changes with `g`; full-conductor `g=1` sector survives |
| divisor switching `jp1p2+d ell=N` | **structural only** | ABL/Titchmarsh inputs do not isolate the three-factor prime product with signed `mu(d)` |
| Fouvry--Radziwill | **literal failure** | short factor ceiling `X^(1/72)` versus physical `>=X^(2/7)`; fixed-residue size also fails |
| Wright 2026 | **literal failure** | improved ceiling only `X^(1/56)` versus `>=X^(2/7)`; fixed-residue size also fails |
| Assing--Blomer--Li | **large shift passes, scale fails** | prime length `P`, modulus `d=P^(1/beta)` with exponent `12/7..7/4`, far above prime-AP range |
| Pascadi / Blomer--Pascadi | **strong theorem, missing interface** | interval bilinear Kloosterman theorem is strong enough after a formal `P x d/P` transform, but prime-supported Fourier completion is full-modulus, not short-dual |
| unconditional new M2 deletion | **none** | exact gcd-one sector remains and no current literal theorem closes it |

---

## 9. Provenance

Project input SHA-256 values:

- `tasks/G580.md`: `1D1D03C0F98AA1BBC1F4A1B7251805F647A808E3ECEF0403C963F7AD09746103`
- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- Route237: `AC150CD19145B040D05A7B84B2D8E4CC2771E58E88489815327DCC62D9FA4488`
- Route243: `810E612796E112C59D042662E88A7F4E759B0786876514D43923FC55213A659B`
- G566 RESULT: `96A92668E57437ADA21224912E88EB0881F137922185A5B3412A485E15029129`

Task-owned primary-source copies:

- Thomas Wright, arXiv:2604.25177 exact TeX: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`
- Fouvry--Radziwill primary TeX: `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`
- Assing--Blomer--Li arXiv:2005.13915 TeX: `D2CB54B4C7013A52E715E34109A476B578A5FA22143BF10FD2DAD2E2805636BE`
- Pascadi arXiv:2511.08445 cached primary text: `499AFFDDC118C99EBEA779A86EBF8EA09EC9996ED881D0898C183A48972BCF02`
- Blomer--Pascadi arXiv:2607.24311 primary `main.tex`: `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`

Exact rational checks performed locally:

- FR square-root-modulus short ceiling = `1/72`;
- Wright ceiling = `1/56`;
- physical minimum binary short factor = `2/7`;
- formal squarefree Blomer--Pascadi `P x d/P` saving = `3/112` at `beta=4/7` and `5/192` at `beta=7/12`;
- `d=P^(1/beta)` ranges from exponent `7/4` to `12/7` relative to the prime length.

These arithmetic checks are exact finite algebra; they do not prove the open analytic estimate (7.1).

---

## 10. Classification

- common-frequency change `j=mk`: **proved_lemma / rechecked**;
- gcd-stratum identity `m=(q,j)`: **proved_lemma / rechecked**;
- unified signed truncated-divisor kernel (2.3)--(2.4): **proved reduction** on the primitive-numerator layer;
- no free `m` cancellation at fixed `(q,j)`: **proved_lemma**;
- current FR/Wright literal theorem attachment: **refuted by parameter mismatch**;
- current ABL literal attachment: **refuted by modulus/prime-length mismatch**;
- formal Blomer--Pascadi power room after hypothetical prime-preserving completion: **conditional interface calculation, not a theorem attachment**;
- unified estimate (7.1): **open**;
- primitive M2 deleted: **NO**;
- small-proper-quotient M2 family deleted: **NO**;
- Goldbach conjecture: **OPEN**.
