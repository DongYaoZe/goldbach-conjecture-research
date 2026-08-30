# G208 — prime–prime additive convolution after recombination

Date: 2026-08-30

Status: **[proved reduction + negative theorem-interface certificate; no new Goldbach estimate]**.

## 0. Executive conclusion

Recombining the prime–prime complement as
\[
x=pb,\qquad y=qd,\qquad x+y=N,
\]
with
\[
p,q\asymp N^t,\qquad b,d\asymp N^{1-t},\qquad \frac{17}{33}<t<\frac9{17},
\]
does give a clean binary additive-convolution object
\[
\sum_x F_t(x)F_t(N-x),
\qquad
F_t(x)=\sum_{pb=x\atop p\asymp N^t,\ b\asymp N^{1-t}}\log b,
\]
but it does **not** bypass the reciprocal-phase obstruction isolated in G196.

For a smooth fixed-share box, Poisson summation in one dense variable gives an exact decomposition
\[
C_{pp}(N)=M_{pp}(N)+R_{pp}(N),
\]
where:

1. `M_pp` is the `h=0` local lattice main.  It is genuinely of order `N` in a macroscopic box and may **not** be deleted sectorwise.
2. The nonzero-frequency remainder has frequency length
   \[
   H\asymp N^{2t-1},
   \]
   and, after standard smooth separation, is precisely of the G196 form
   \[
   \frac{D}{P}
   \sum_{0<|h|\ll H}\nu_h
   \sum_{p\asymp P\atop p\ {m prime}}
   \sum_{q\asymp P\atop q\ {m prime}}
   e\!\left(Nh\frac{\bar q}{p}\right),
   \qquad P=N^t,\ D=N^{1-t}.
   \]

Applying Bettin–Chandee's published trilinear Kloosterman-fraction theorem to this exact geometry gives two terms.  The binding first term has normalized exponent
\[
\boxed{E_1(t)=\frac{33t+3}{20}},
\]
while the second has
\[
\boxed{E_2(t)=\frac{15t}{8}}.
\]
Hence the published BC bound gives a power saving over `N` only for
\[
E_1(t)<1\iff t<\frac{17}{33}.
\]
For every fixed
\[
\frac{17}{33}<t<\frac9{17},
\]
the first BC term instead carries the fixed power excess
\[
\boxed{\Delta_{pp}(t)=\frac{33t-17}{20}>0.}
\]
No finite logarithmic gain from prime sparsity can offset this polynomial loss.  For example,
\[
t=0.52=\frac{13}{25}:\quad \Delta_{pp}=\frac1{125},
\]
and at the top of the Maynard corridor,
\[
t=\frac9{17}:\quad \Delta_{pp}=\frac2{85}.
\]
The second BC term is not the obstruction: it saves throughout the corridor because `t<9/17<8/15`.

The older Duke–Friedlander–Iwaniec bilinear bound is weaker here, with threshold
\[
t<\frac{48}{95}<\frac{17}{33}.
\]
The other audited interfaces — ordinary circle-method `L^2`/large-sieve bounds, Iwaniec's prime-modulus large sieve, Fouvry–Radziwiłł unbalanced-convolution distribution, and the Assing–Blomer–Li Titchmarsh/large-shift machinery — do not supply a theorem for this exact two-prime reciprocal packet in the post-BC corridor.

Thus **G208 finds no published power or logarithmic minor-arc saving for any fixed `17/33<t<9/17` after prime–prime recombination**.  This is a theorem-interface negative certificate, not an impossibility theorem: a prime-sensitive improvement over BC by any power
\[
\eta>\Delta_{pp}(t)=\frac{33t-17}{20}
\]
would remove that fixed prime–prime box.

Finally, the exact Route093 matching is:

> `M_pp` is an arithmetic-sector zero mode inside the complete high–high Route086 shell.  It is **not** the global Hardy–Littlewood main and cannot be discarded on its own.  Only after every arithmetic anatomy in the complete smooth shell has its `h\ne0` part controlled may the total shell zero mode be deleted by Route093.  The global `\mathfrak S(N)N` main comes from cumulative completion / the low boundary, not from this isolated prime–prime sector.

Goldbach remains open.

---

## 1. Exact recombination into a prime-times-dense coefficient

It is useful to write the large parameter as `N` and to localize to one smooth additive-share box.  Let
\[
P,Q\asymp N^t,\qquad B,D\asymp N^{1-t},
\]
with fixed positive share constants implicit in `PB\asymp N`, `QD\asymp N`; the supports are chosen so that `pb+qd=N` is geometrically possible.  Introduce smooth compactly supported weights `W_P,W_Q,W_B,W_D` and define
\[
F_{P,B}(x)
=
\sum_{p\ {m prime}}
W_P(p/P)
\sum_{b\ge1}W_B(b/B)(\log b)\,1_{pb=x}.
\tag{1.1}
\]
For a symmetric box this is the requested `F_t`; retaining separate `P,B,Q,D` only keeps the additive shares visible.

Then the prime–prime physical cell is exactly
\[
\boxed{
C_{pp}(N)
=
\sum_x F_{P,B}(x)F_{Q,D}(N-x)
=
\sum_{pb+qd=N}
W_PW_QW_BW_D\,\log b\log d.
}
\tag{1.2}
\]
There is no quotient-prime condition left after this recombination.  This is a genuine simplification of notation and makes a circle-method attack natural.

The corresponding exponential sums are
\[
S_{P,B}(\alpha)
=
\sum_{p\ {m prime}}W_P(p/P)
\sum_b W_B(b/B)\log b\,e(\alpha pb),
\tag{1.3}
\]
and
\[
\boxed{
C_{pp}(N)
=
\int_0^1 S_{P,B}(\alpha)S_{Q,D}(\alpha)e(-N\alpha)\,d\alpha.
}
\tag{1.4}
\]
Thus the proposed circle-method reformulation is exact.

However, the binary Fourier coefficient (1.4) is not made small merely by the multiplicative factorization of each `S`.  The coefficient `F_t` is sparse but has logarithmic size on its support, and Parseval only gives an `L^2` scale comparable with `N log N` (up to fixed-share/log factors), far above the `o(N/log N)` target.  One must exploit cancellation in the fixed Fourier coefficient, not just a global mean square.

---

## 2. Exact Poisson decomposition and the sector major

Fix distinct primes `p\asymp P`, `q\asymp Q`.  Eliminate `b` from
\[
pb+qd=N.
\]
For fixed `p,q`, define
\[
G_{p,q}(u)
=
W_D(u/D)
W_B\!\left(\frac{N-qu}{pB}\right)
\log u\,
\log\!\left(\frac{N-qu}{p}\right),
\tag{2.1}
\]
with the convention that the smooth factors kill points outside the positive support.

The integrality of `b=(N-qd)/p` is
\[
qd\equiv N\pmod p.
\]
For `p\ne q`, this is the exact progression
\[
\boxed{d\equiv N\bar q\pmod p.}
\tag{2.2}
\]
Poisson summation modulo `p` gives
\[
\sum_{d\equiv N\bar q\,(p)}G_{p,q}(d)
=
\frac1p\sum_{h\in\mathbb Z}
\widehat G_{p,q}(h/p)
 e\!\left(hN\frac{\bar q}{p}\right).
\tag{2.3}
\]
Summing (2.3) over the two prime families therefore gives an **exact** zero/nonzero-frequency decomposition (apart from the separately harmless diagonal/nonprimitive slices discussed in Section 5).

### 2.1 The exact `h=0` term

The local Poisson main is
\[
\boxed{
M_{pp}(N)
=
\sum_{p,q\ {m prime}}
W_P(p/P)W_Q(q/Q)
\frac1p\int_{\mathbb R}G_{p,q}(u)\,du.
}
\tag{2.4}
\]
This has a useful convolution form.  Put
\[
m_{P,B}(x)
=
\sum_{p\ {m prime}}
\frac{W_P(p/P)}{p}
W_B\!\left(\frac{x}{pB}\right)
\log\!\left(\frac{x}{p}\right).
\tag{2.5}
\]
Changing variables `x=N-qu` in (2.4) yields exactly
\[
\boxed{
M_{pp}(N)
=
\int_{\mathbb R}
 m_{P,B}(x)m_{Q,D}(N-x)\,dx.
}
\tag{2.6}
\]
Since
\[
\sum_{p\asymp P\atop p\ {m prime}}\frac1p\asymp \frac1{\log P}
\]
and the dense logarithm contributes `\asymp log B`, the density `m_{P,B}` is of constant scale on a fixed macroscopic product share.  Consequently (2.6) is naturally an `N`-scale quantity.  There is no reason for the prime–prime sector main to be small, and it must not be discarded by absolute-value reasoning.

This is the exact major term requested in G208.

---

## 3. Exact matching to Route093

The Route093 shell-vs-cumulative rule is decisive here.

The prime–prime box is only one arithmetic anatomy of a complete smooth high–high Route086 shell.  Its zero mode (2.4)/(2.6) is therefore **not** an independently disposable error.  In particular:

- both long Möbius variables are prime in this sector, so `mu(p)mu(q)=+1`; the local zero mode is not sign-cancelled inside the prime–prime cell;
- a single arithmetic anatomy can carry a genuine `N`-scale principal term;
- Route093 permits zero-mode deletion only after all arithmetic anatomies in the **complete shell** have been recombined and every corresponding nonzero-frequency part has been controlled;
- the complete-shell zero mode then cancels to arbitrary logarithmic order by the reciprocal-zeta/Mellin mechanism recorded in Route093;
- the global Hardy–Littlewood term `\mathfrak S(N)N` belongs to the cumulative completion / low-boundary decomposition, not to (2.4) alone.

Therefore the correct centered object is
\[
\boxed{R_{pp}(N):=C_{pp}(N)-M_{pp}(N),}
\tag{3.1}
\]
with `M_pp` **retained in the global bookkeeping**.  A proof that bounds `R_pp` is useful; a proof that simply declares `M_pp` to be part of a “major arc already handled” before shell recombination would violate Route093.

---

## 4. The nonzero frequencies recover the G196 reciprocal packet

The `u`-weight in (2.1) varies on scale `D`.  Repeated integration by parts in (2.3) therefore restricts the relevant nonzero frequencies to
\[
|h|\ll N^\varepsilon\frac{P}{D}.
\]
Set
\[
\boxed{H:=\frac{P}{D}\asymp N^{2t-1}.}
\tag{4.1}
\]
Moreover
\[
\frac1p\widehat G_{p,q}(h/p)
\]
has natural size
\[
\asymp \frac{D}{P}(\log N)^2
\]
for `|h|\lesssim H`, followed by rapid decay.  Smooth dependence on `p,q,h` may be separated by ordinary partial summation/Mellin/Fourier localization at `N^{o(1)}` cost; for the theorem-interface audit below it is enough to grant this favorable standard separation.

Thus the centered remainder is reduced to finitely/polylogarithmically many forms of the shape
\[
\boxed{
R_{pp}(N)
\sim
\frac{D}{P}
\sum_{0<|h|\ll H}\nu_h
\sum_{p\asymp P\atop p\ {m prime}}\alpha_p
\sum_{q\asymp P\atop q\ {m prime}}\beta_q
 e\!\left(Nh\frac{\bar q}{p}\right),
}
\tag{4.2}
\]
where the coefficient sequences are smooth and bounded up to harmless powers of `log N`.

This is exactly the prime–prime reciprocal packet recorded by G196.  Hence the additive recombination has **not** produced a new theorem-facing minor-arc object after the correct sector main is removed; it has returned to the same trilinear Kloosterman-fraction geometry.

The conductor is perfectly normalized:
\[
\frac{N H}{P^2}
\asymp
\frac{N(P/D)}{P^2}
=
\frac{N}{PD}
\asymp 1
\tag{4.3}
\]
in a fixed macroscopic share box.  Thus a large numerator `N` is not the problem.  The obstruction is the strength of the available three-variable cancellation at the lengths `(H,P,P)`.

---

## 5. Exceptional diagonal and nonprimitive slices

The reciprocal phase in (4.2) assumes `p\ne q` so that `q` is invertible modulo `p`.  The omitted diagonal is harmless at this exponent scale.

If `p=q`, then
\[
p(b+d)=N,
\]
so `p|N`.  Because `P>N^{1/2}` in the whole G208 corridor, there is at most one such prime in the shell, and the remaining number of `(b,d)` solutions is `O(N^{1-t})`; even with logarithmic weights this is
\[
O(N^{1-t}\log^{O(1)}N),
\]
a fixed-power lower-order term.

Similarly, a prime `p\asymp N^t>N^{1/2}` dividing the fixed target `N` is unique if it exists.  Such nonprimitive slices are lower-dimensional and may be separated before invoking reciprocal estimates.  They do not alter the corridor exponents below.

---

## 6. Primary Bettin–Chandee audit

Primary source read independently:

S. Bettin and V. Chandee, **“Trilinear forms with Kloosterman fractions”**, arXiv:1502.00769.  Local primary TeX: `literature/bettin_chandee_1502.00769_source`.

Their theorem `thm:boundTri` bounds
\[
\mathcal B(M_1,M_2,A)
=
\sum_{a\asymp A}\nu_a
\sum_{m\asymp M_1}\alpha_m
\sum_{n\asymp M_2\atop(m,n)=1}\beta_n
 e\!\left(\vartheta a\frac{\bar m}{n}\right)
\]
by
\[
\begin{aligned}
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{M_1M_2}\right)^{1/2}
\Big[&
(AM_1M_2)^{7/20+\varepsilon}(M_1+M_2)^{1/4}
\\
&+(AM_1M_2)^{3/8+\varepsilon}(AM_1+AM_2)^{1/8}
\Big].
\end{aligned}
\tag{6.1}
\]
The same source explicitly allows controlled smooth perturbations of the reciprocal phase.

For (4.2), take
\[
A=H=N^{2t-1},\qquad M_1=M_2=P=N^t,\qquad \vartheta=N.
\tag{6.2}
\]
By (4.3), the conductor factor in (6.1) is `O(1)`.

Prime-supported bounded sequences satisfy, up to logarithms,
\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\ll
P H^{1/2}N^{o(1)}.
\tag{6.3}
\]
(The actual prime density only improves this by logarithms, irrelevant for a fixed power threshold.)  Restore the Poisson prefactor
\[
\frac{D}{P}=H^{-1}.
\tag{6.4}
\]

### 6.1 First BC term

The first bracket in (6.1) contributes
\[
(H P^2)^{7/20}P^{1/4}
=H^{7/20}P^{19/20}.
\]
Together with (6.3)–(6.4),
\[
R_{pp,1}
\ll
H^{-3/20}P^{39/20}N^{o(1)}.
\tag{6.5}
\]
Since `H=N^{2t-1}` and `P=N^t`, its `N`-exponent is
\[
-\frac3{20}(2t-1)+\frac{39}{20}t
=
\boxed{\frac{33t+3}{20}}.
\tag{6.6}
\]
Thus
\[
R_{pp,1}=o(N)
\quad\text{by a fixed power only if}\quad
\boxed{t<\frac{17}{33}}.
\tag{6.7}
\]
For `t>17/33`, the loss above the `N` scale is exactly
\[
\boxed{
\Delta_{pp}(t)
=
\frac{33t-17}{20}.
}
\tag{6.8}
\]

### 6.2 Second BC term

The second bracket gives
\[
(H P^2)^{3/8}(HP)^{1/8}
=H^{1/2}P^{7/8}.
\]
After (6.3)–(6.4), the `H` powers cancel and
\[
R_{pp,2}
\ll
P^{15/8}N^{o(1)}
=
N^{15t/8+o(1)}.
\tag{6.9}
\]
It saves whenever
\[
\boxed{t<\frac8{15}}.
\tag{6.10}
\]
Since
\[
\frac9{17}<\frac8{15},
\]
this term is harmless throughout the G208 corridor.  The first term alone determines the `17/33` frontier.

### 6.3 Exact corridor margins

At the BC endpoint,
\[
t=\frac{17}{33}:
\quad H=N^{1/33},\quad E_1=1,\quad E_2=\frac{85}{88}.
\]
At a representative interior point,
\[
t=\frac{13}{25}=0.52:
\quad H=N^{1/25},\quad E_1=\frac{126}{125},\quad E_2=\frac{39}{40}.
\]
At the top of the Maynard factorable corridor,
\[
t=\frac9{17}:
\quad H=N^{1/17},\quad E_1=\frac{87}{85}=1+\frac2{85},\quad E_2=\frac{135}{136}.
\]
Thus there is no hidden subinterval of `(17/33,9/17)` where the published BC theorem turns favorable.

---

## 7. DFI, circle method, large sieve, Vaughan, and additive-convolution interfaces

### 7.1 Duke–Friedlander–Iwaniec is strictly weaker here

The BC primary source recalls the DFI bilinear Kloosterman-fraction bound
\[
\mathcal B_a(M_1,M_2)
\ll
\|\alpha\|_2\|\beta\|_2
(a+M_1M_2)^{3/8}(M_1+M_2)^{11/48+\varepsilon}.
\tag{7.1}
\]
Freeze `h` in (4.2).  Since
\[
|Nh|\le NH\asymp P^2,
\]
(7.1), with `M_1=M_2=P`, gives per `h`, up to logarithms,
\[
\ll P^{95/48+o(1)}.
\]
Summing `H` frequencies and restoring `H^{-1}` leaves the same exponent.  Hence DFI saves only if
\[
\boxed{t<\frac{48}{95}\approx0.50526,}
\]
which is already below `17/33`.

### 7.2 Plain circle-method norms do not solve the binary coefficient

Equation (1.4) is exact, but using only `L^2`, Cauchy, or a pointwise Type-I/II bound for one `S_t(\alpha)` loses the fixed-target binary cancellation.  The natural `L^2` mass of `S_t` is too large for an `o(N/log N)` conclusion.  The sharp fixed-target treatment naturally performs exactly the progression/Poisson step above, and then the reciprocal packet (4.2) appears.

So “recombine first and run the circle method” is not an independent route unless one supplies a genuinely stronger minor-arc estimate for the double-prime product sum `S_t` than current reciprocal technology provides.

### 7.3 Prime-modulus large sieve: wrong interface

Primary source read:

H. Iwaniec, **“The large sieve with prime moduli”** (2022), local PDF `literature/iwaniec_2022_large_sieve_prime_moduli.pdf`.

The prime-modulus large sieve treats additive character sums with a coefficient sequence that is fixed independently of the prime modulus.  In (4.2), however, the inner residue is
\[
\bar q\pmod p,
\]
so the map from the prime variable `q` to the additive residue depends on the modulus `p`.  There is no single modulus-independent sequence indexed by those inverses to which the standard prime-modulus large sieve can be directly applied.  This is exactly why DFI/BC Kloosterman-fraction technology is the natural interface.

Prime support supplies at most logarithmic density by itself.  For fixed `t>17/33`, the missing factor is the polynomial `N^{\Delta_{pp}(t)}`, so prime sparsity alone cannot repair (6.8).

### 7.4 Vaughan decomposition does not automatically remove the reciprocal dimension

One may replace a prime indicator by `Lambda/log` and apply Vaughan's identity.  This decomposes one prime weight into Type-I/II pieces, but the reciprocal phase becomes forms such as
\[
e\!\left(Nh\frac{\overline{rs}}{p}\right)
\]
or its symmetric variants.  Unless a new pre-Cauchy estimate exploits the arithmetic of both prime weights, the modulus-dependent inverse remains.  Applying the usual large-sieve/Cauchy machinery returns to arbitrary-coefficient reciprocal bounds and their normalization loss.  No audited published Vaughan/Type-I-II theorem was found that yields the extra `N^{-\eta}` required by (6.8) on the complete prime–prime cell.

This is a negative interface statement, not a proof that a future prime-specific Vaughan argument cannot work.

### 7.5 Fouvry–Radziwiłł unbalanced convolutions do not match the fixed-power split

Primary source read independently:

É. Fouvry and M. Radziwiłł, **“Level of distribution of unbalanced convolutions”**, arXiv:1811.08672.  Local source: `literature/fouvry_radziwill_1811.08672_source`.

Their abstract and main setup require convolution with a **tiny** Siegel–Walfisz-type sequence supported on an interval containing
\[
\exp((\log x)^\varepsilon)
\]
integers, and prove distribution beyond `1/2` for that strongly unbalanced regime.  The G208 factor lengths are instead fixed powers
\[
N^t\quad\text{and}\quad N^{1-t},
\]
with `1-t` near `0.47–0.485` in the corridor.  Thus their packaged unbalanced-convolution theorem is not a direct estimate for `F_t*F_t`.  Their proof itself relies on BC/DFI reciprocal estimates, consistent with the reciprocal barrier recovered in Section 4.

### 7.6 Assing–Blomer–Li large-shift/Titchmarsh machinery: geometry matches, coefficient problem remains

Primary source read independently:

E. Assing, V. Blomer and X. Li, **“Uniform Titchmarsh divisor problems”**, arXiv:2005.13915; Adv. Math. 393 (2021), 108076.  Local primary TeX: `literature/assing_blomer_li_2005.13915.tex`.

Their results show that a Goldbach-sized shift is not by itself fatal and provide strong shifted-convolution/prime-in-progression technology.  But the stated interfaces do not directly estimate the self-convolution of the exact localized prime-times-dense coefficient with **both** outer long variables restricted to prime shells.  Relaxing one prime condition changes the arithmetic anatomy and its principal term, so it cannot certify the prime–prime cell required here.

---

## 8. Relation to Route097 and why Maynard does not save the prime–prime complement

Route097 gives a genuine post-BC corridor for a **factorable modulus** `a=q_1q_2` possessing a divisor in a selected Maynard window.  On the symmetric line the certified factorable subsector reaches
\[
t<\frac9{17}.
\]

The G208 prime–prime complement is precisely an anatomy where the long modulus variable itself is prime.  It has no nontrivial divisor at the required intermediate scale.  Therefore the Maynard factorable-modulus theorem does not attach to this sector.

This explains the significance of the interval
\[
\frac{17}{33}<t<\frac9{17}:
\]
BC has already exhausted its arbitrary-coefficient reciprocal saving at the left endpoint, while Maynard improves only the factorable arithmetic anatomy.  The prime modulus complement remains outside both mechanisms.

---

## 9. Weakest useful new theorem for this cell

For the prime–prime cell alone, a sufficient new input can be stated very narrowly.

Let
\[
P=N^t,\qquad H=N^{2t-1},
\]
and let `alpha_p,beta_q` be smooth bounded coefficients supported on primes `p,q\asymp P`, with `nu_h` a smooth bounded sequence on `0<|h|\ll H`.  A theorem improving the first BC contribution to
\[
\frac1H
\left|
\sum_{0<|h|\ll H}\nu_h
\sum_{p,q\asymp P\atop p,q\ {m prime}}
\alpha_p\beta_q
 e\!\left(Nh\frac{\bar q}{p}\right)
\right|
\ll
N^{(33t+3)/20-\eta+o(1)}
\tag{9.1}
\]
with
\[
\boxed{\eta>\frac{33t-17}{20}}
\tag{9.2}
\]
would make the off-zero prime–prime box `o(N)` by a fixed power.  With enough logarithmic bookkeeping this is more than sufficient for the Route093 complete-shell program once all other anatomies are also controlled.

The required improvement is numerically small near the BC frontier:

- at `t=0.52`, any `eta>1/125=0.008` suffices;
- at `t=9/17`, any `eta>2/85≈0.02353` suffices.

The new theorem need not be an arbitrary-coefficient BC improvement.  It could exploit the simultaneous primality of both reciprocal variables, a pre-Cauchy Vaughan decomposition preserving both prime structures, or a prime-modulus spectral/trace estimate that averages the full `(h,p,q)` family without paying a power-sized restoration factor.

What is **not** sufficient is a fixed-`p` theorem, an estimate that freezes one prime family and later sums it trivially, or a sectorwise principal-term deletion.

---

## 10. Classification

- exact identity `C_pp(N)=sum_x F_t(x)F_t(N-x)`: **proved**;
- exact circle-method identity (1.4): **proved**;
- exact smooth progression/Poisson decomposition (2.3): **proved**;
- exact local zero mode `M_pp` and convolution formula (2.6): **proved**;
- `M_pp` is naturally `N`-scale in a macroscopic fixed-share box: **proved at scale using the prime reciprocal sum / PNT-Mertens estimates**;
- frequency length `H\asymp N^{2t-1}` and Poisson prefactor `D/P=H^{-1}`: **proved by smooth Fourier scale**;
- centered off-zero packet equals the G196 prime–prime reciprocal geometry after smooth separation: **proved reduction**;
- BC first-term exponent `E_1=(33t+3)/20`, second-term exponent `E_2=15t/8`: **proved algebraically from the primary theorem**;
- published BC gives a fixed-power saving for some fixed `17/33<t<9/17`: **false**;
- DFI repairs the corridor: **false; its threshold is `48/95`**;
- Fouvry–Radziwiłł tiny-factor theorem directly covers `F_t`: **false theorem-interface match**;
- Iwaniec prime-modulus large sieve directly controls `e(Nh \bar q/p)` with the needed fixed-target normalization: **no direct interface**;
- ABL published Titchmarsh interfaces directly control the exact two-prime self-convolution: **no direct interface identified**;
- Maynard Route097 covers prime moduli: **false**;
- prime–prime sector zero mode may be deleted before other arithmetic anatomies: **false by Route093**;
- a prime-sensitive reciprocal improvement satisfying (9.2): **open**;
- Goldbach conjecture: **open**.

---

## 11. Sources and project dependencies actually read

### Project protocol / required predecessors

- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`.
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`.
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`.
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`.
- `tasks/G196.md`, `outputs/G196/TRACE.md`, `outputs/G196/RESULT.md`.

### Primary literature read independently

1. Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.  Primary local TeX source: `literature/bettin_chandee_1502.00769_source`.  Used theorem `thm:boundTri` and its quoted DFI comparison.
2. Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672.  Primary local source: `literature/fouvry_radziwill_1811.08672_source`.  Used the exact tiny-factor hypothesis and its BC/DFI method description.
3. Edgar Assing, Valentin Blomer and Xiaoqing Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915; Adv. Math. 393 (2021), 108076.  Primary local TeX: `literature/assing_blomer_li_2005.13915.tex`.
4. Henryk Iwaniec, *The large sieve with prime moduli* (2022).  Primary local PDF: `literature/iwaniec_2022_large_sieve_prime_moduli.pdf`.

No Lean/lake was used.  No push was performed.
