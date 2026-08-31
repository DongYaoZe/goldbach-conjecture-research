# G632 RESULT — direct M2 CRT-stable weighted reciprocal-prime theorem attack

Date: 2026-08-31
Durable child: `goldbach-g632-260831`
Logical session: `s_9c9110d5b7676bcef34f1d70`

## Verdict

**PARTIAL POSITIVE ATTACHMENT; FULL-H RECOVERY NOT PROVED.**

The exact hostile-certified M2 packet admits a clean **pre-absolute-value** Bettin–Chandee attachment that keeps the physical Möbius sign `mu(d)` inside the trilinear form.  This is a genuine improvement over the `H^(1/2)` reciprocal-prime energy baseline on the lower part of M2, but it still does **not** recover the full factor

\[
H=Q^{2\beta-1},\qquad \frac47<\beta<\frac7{12}.
\]

The best rigorously attached bound found here saves

\[
Q^{\frac{2\beta}{5}-\frac3{20}}
   =H^{\kappa(\beta)},\qquad
\kappa(\beta)=\frac{\frac{2\beta}{5}-\frac3{20}}{2\beta-1},
\]

so

\[
\boxed{\frac12\le \kappa(\beta)<\frac{11}{20}}
\]

(with `11/20` approached at the lower endpoint and `1/2` at the upper endpoint).  The remaining fixed-power deficit is

\[
\boxed{Q^{\frac{8\beta}{5}-\frac{17}{20}}},
\]

whose exponent runs from `9/140` at `beta=4/7` to `1/12` at `beta=7/12`.

No audited current theorem below removes this deficit.  In particular:

1. Wright I with an exact fixed CRT factor `d=rs` keeps the complementary reciprocal weight, but every displayed contribution worsens when a polynomial-size `s` is restored.
2. Irving's genuine modulus-average Type-II theorem reaches exactly the boundary `beta<4/7` and therefore does not enter M2.
3. Wright II's new subdyadic theorem does not literally fit the full squarefree/semiprime support, and naive short-box restoration loses its advertised gain.
4. The newest 2026 composite-modulus complete-Kloosterman bounds of Pascadi and Blomer–Pascadi do not directly estimate the reciprocal-product packet.  Even after optimistically completing the `d`-sum to complete Kloosterman sums, Parseval forces a full dual variable and the all-moduli theorem gives no fixed-power saving.
5. Möbius-times-trace results after additive reciprocity are either prime-modulus only and logarithmic at the square-root threshold, or have a power saving far smaller than the required `H` even under an optimistic prime-modulus transplant.

Thus G632 **does not close M2 and does not prove Goldbach**.  It does identify a stronger exact theorem attachment and a sharper quantitative remaining target.

---

## 1. Hostile-certified input packet and scale

Write

\[
P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad P^2=QH,
\]

with fixed adversarial even Goldbach target `N_0` on the physical scale `N_0 \asymp Q^2`.

Routes249/268 and the G566/G571/G600 hostile ledger reduce the primitive/small-quotient M2 packet, after legal smooth tensor separation, to forms of the schematic-but-exact phase shape

\[
\mathcal C_m
 =\frac{\mu(m)}{\phi(m)}
 \sum_{d\asymp Q/m}\mu(d)
 \sum_{h\asymp H}
 \sum_{p_1\asymp P}\sum_{p_2\asymp P}
   A_{m,d,h,p_1,p_2}
   e_d\!\left(N_0h\,\overline{m p_1p_2}\right),
\]

where:

- the inherited squarefree/unit/gcd restrictions are retained;
- `A` is a finite/polylogarithmic sum of separated smooth tensors with a fixed logarithmic variation budget;
- `mu(d)` is the physical Möbius sign and is **not** replaced by an arbitrary sign chosen after an absolute value;
- the small quotient `m` is subpower/polylogarithmic on the Route249 packet, so it does not change fixed-power exponents;
- the descendant sign/gcd bookkeeping of G571/G600 is not altered here.

The trivial size at fixed-power level is

\[
Q\,H\,P^2=Q^2H^2=Q^{4\beta}.
\]

The Route285/G614 target is a bound smaller by the full factor `H`, i.e.

\[
\boxed{Q^2H=Q^{2\beta+1}}
\]

up to logarithms/subpower factors.

---

## 2. New positive attachment: group the two primes and keep `mu(d)` before absolute values

Set

\[
x=m p_1p_2.
\]

For one separated tensor define a coefficient `alpha_x` by summing the physical prime weights over representations `x=m p_1p_2`, let

\[
\beta_d=\mu(d)\,b_d,
\qquad
\nu_h=c_h,
\]

with the inherited smooth masks in `b_d,c_h`.  The number of ordered prime factorizations of a given `x` is bounded by a fixed divisor-type factor, hence safely

\[
\|\alpha\|_2\ll P L^C,
\qquad
\|\beta\|_2\ll Q^{1/2}L^C,
\qquad
\|\nu\|_2\ll H^{1/2}L^C.
\]

Therefore

\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
 \ll Q^{2\beta+o(1)}.
\]

Now use the Bettin–Chandee notation

\[
A=H,\qquad M\asymp mP^2,\qquad N\asymp Q/m,
\qquad \vartheta=N_0.
\]

Then the phase is **literally**

\[
e\!\left(\vartheta\frac{h\bar x}{d}\right)
=e_d\!\left(N_0h\overline{mp_1p_2}\right),
\]

and

\[
MN\asymp P^2Q,\qquad
\frac{|\vartheta|A}{MN}\asymp 1.
\]

So there is no illicit prime-by-prime CRT split and no loss of `mu(d)` before the theorem is applied.

### 2.1 Bettin–Chandee proof-level bound

Bettin–Chandee's headline theorem is applicable, but their proof contains a stronger asymmetric estimate before the final simplification.  In the orientation `M\ge N`, the relevant displayed bound is

\[
\mathcal B
\ll (MN)^\varepsilon
\|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
\Bigl[
 A^{1/2}M^{1/2}N^{3/8}
 +A^{1/2}N^{7/8}
 +A^{1/5}M^{3/5}N^{7/20}
 +A^{7/20}M^{3/10}N^{13/20}
\Bigr].
\]

Substituting

\[
A=Q^{2\beta-1},\qquad M=Q^{2\beta+o(1)},\qquad N=Q^{1+o(1)}
\]

gives the four total exponents

\[
E_1=4\beta-\frac18,
\qquad
E_2=3\beta+\frac38,
\]

\[
E_3=\frac{18\beta}{5}+\frac3{20},
\qquad
E_4=\frac{33\beta}{10}+\frac3{10}.
\]

Across the whole strip `4/7<beta<7/12`, `E_3` is the largest.  Hence

\[
\boxed{\mathcal C_m
 \ll Q^{\frac{18\beta}{5}+\frac3{20}+o(1)}}.
\]

Relative to the trivial exponent `4 beta`, the fixed-power saving is

\[
g_{BC}=4\beta-\left(\frac{18\beta}{5}+\frac3{20}\right)
       =\frac{2\beta}{5}-\frac3{20}.
\]

The full-H demand is `2 beta-1`, so the deficit is

\[
D_{BC}
 =(2\beta-1)-g_{BC}
 =\boxed{\frac{8\beta}{5}-\frac{17}{20}}>0.
\]

Endpoint checks:

- `beta=4/7`: `g_BC=11/140`, `H=Q^(20/140)`, so the theorem recovers `H^(11/20)` and misses `Q^(9/140)`.
- `beta=7/12`: `g_BC=1/12`, `H=Q^(1/6)`, so the theorem recovers exactly `H^(1/2)` and misses `Q^(1/12)`.

**Classification:** literature-dependent trilinear estimate + proved exponent substitution.  This is a genuine positive attachment, but not a full-H theorem.

---

## 3. Exact CRT split `d=rs`: Wright I keeps the complementary weight but does not improve the exponent

A hostile test of the task's requested CRT-stable architecture is to write

\[
d=rs,\qquad s\asymp Q^\sigma,\qquad r\asymp Q^{1-\sigma},
\]

fix `s`, and use Wright I's trilinear form with a fixed denominator factor `R=s`.  This is materially better than the forbidden operation of dropping one CRT phase: Wright's denominator is exactly `nR=rs`.

With

\[
A=H,\quad M=P^2,\quad N=r,\quad R=s,\quad \vartheta\asymp Q^2,
\]

one has

\[
\frac{|\vartheta|A}{MN}\asymp Q^\sigma.
\]

Using the stronger proof-form term where available, and then restoring the `s`-family by triangle inequality (the source theorem has fixed `R`, not a signed average over `R`), the five resulting fixed-power exponents are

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

Every coefficient of `sigma` is **strictly positive**.  Therefore every polynomial-size fixed CRT factor worsens this theorem architecture after the factor family is restored.  The best point is `sigma=0`, which returns to the unsplit BC/Wright scale above.

This is **not** a universal impossibility theorem for all future CRT-weighted estimates: a new theorem averaging the `s`-family with the physical Möbius sign before absolute values could behave differently.  It is a no-go for the current fixed-`R` Wright interface plus honest restoration.

---

## 4. Genuine modulus averaging: Irving Type II hits the lower M2 wall exactly

Irving's primary Lemma `typeiimax` estimates, for arbitrary coefficients and `1<=L,M<=Q`,

\[
\sum_{q\asymp Q}\max_{(a,q)=1}|W_{a,q}|
\ll_{\varepsilon,k}
Q\left(
Q^{1/(2k)}L^{(2k-1)/(2k)}M^{1/2}
+L^{(2k-1)/(2k)}M
\right)Q^\varepsilon.
\]

Take the two prime variables at `L=M=P`, while the maximum absorbs the fixed-target numerator for each fixed `h`.  The second term alone, after restoring the `h`-sum, forces

\[
P^{(4k-1)/(2k)}<Q
\]

for a fixed-power saving against the full-H target.  Equivalently,

\[
\boxed{\beta<\frac{2k}{4k-1}}.
\]

The best choice is `k=2`, giving

\[
\beta<\frac47.
\]

For `k=3,4,5,...` the thresholds are `6/11,8/15,10/19,...`, all smaller.  Thus this real modulus-average Type-II theorem lands **exactly at the lower M2 boundary and does not enter M2**.

Irving's fixed-numerator and one-prime theorems were also substituted; their individual term thresholds stay below the M2 strip and do not repair this wall.

---

## 5. Additive reciprocity and Möbius as the physical variable

For `(d,x)=1`, additive reciprocity gives

\[
e_d(N_0h\bar x)
=e_x(-N_0h\bar d)\,e\!\left(\frac{N_0h}{dx}\right),
\qquad x=mp_1p_2.
\]

This is attractive because now the Möbius variable has length

\[
Q=x^{1/(2\beta)+o(1)},
\]

and

\[
\frac1{2\beta}\in\left[\frac67,\frac78\right].
\]

So the Möbius interval is much longer than the square-root scale of the new modulus `x`.

### 5.1 Prime-modulus Möbius/trace theorems still do not supply the required power

Korolev–Shparlinski prove, for a **prime** modulus `p`, a non-exceptional isotypic trace function `K`, and `X>=p^(1/2+epsilon)`,

\[
\sum_{n\le X}\mu(n)K(n)
\ll_\varepsilon X\frac{\log\log p}{\log p}.
\]

This is logarithmic, not the fixed-power saving `H` requires.

Fouvry–Kowalski–Michel give a power-saving prime-modulus theorem.  In the smoothed form,

\[
\sum_n\mu(n)K(n)V(n/X)
\ll Q_V X(1+p/X)^{1/6}p^{-\eta},
\qquad \eta<\frac1{24}.
\]

Write `X=p^theta` with

\[
\theta=\frac1{2\beta}.
\]

Even optimistically taking `eta` to `1/24`, the best relative `p`-saving is

\[
s_{FKM}<\frac1{24}-\frac{1-\theta}{6}.
\]

At the M2 endpoints this is

\[
s_{FKM}<\frac1{48}\quad (\beta=4/7),
\qquad
s_{FKM}<\frac1{56}\quad (\beta=7/12),
\]

whereas the required full-H saving is

\[
1-\theta=\frac18\quad\text{to}\quad\frac17.
\]

Thus even an **optimistic prime-modulus transplant** is short by factors 6 to 8 in the saving exponent.  The actual modulus `x=mp_1p_2` is composite, so FKM/Korolev–Shparlinski do not literally attach in any case.

---

## 6. Newest 2026 composite-modulus Kloosterman theorems: current interface audit

Because G632 is being run on 2026-08-31, I independently checked two very recent sources that are newer than much of the project ledger:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445; published in **GAFA on 2026-08-21**.
- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026-07-27 preprint).

They are important all-/composite-modulus results, but their literal object is

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c),
\]

with **complete Kloosterman sums** `S(am,n;c)`.  Our reciprocal packet is not this object.

Pascadi's semiprime-friendly example gives a saving about `c^(-1/12)` for two comparable prime factors in the balanced complete-Kloosterman problem.  Even if one unrealistically granted that saving directly to our fixed-`p_1,p_2` reciprocal packet, full H would require

\[
c^{-(1-1/(2\beta))},
\]

whose exponent is between `1/8` and `1/7`, already larger than `1/12`.

### 6.1 Exact completion test

There is nevertheless an exact way to reach complete Kloosterman sums.  For fixed

\[
c=p_1p_2\asymp P^2=QH
\]

and a coefficient `a_d` supported on `d\asymp Q`, finite Fourier inversion gives, up to harmless sign convention,

\[
\sum_d a_d e_c(A\bar d)
=\frac1c\sum_{k\bmod c}\widehat a(k)S(-k,A;c).
\]

Granting lossless tensor separation of the smooth reciprocity factor, summing in `h` and using Kloosterman symmetry puts this into the Blomer–Pascadi shape with lengths

\[
M=H,\qquad N=c.
\]

Parseval gives

\[
\left\|\frac1c\widehat a\right\|_2
\asymp\left(\frac Qc\right)^{1/2},
\qquad
\|\nu_h\|_2\asymp H^{1/2},
\]

so, because `QH=c`, the product of these two norms is `O(1)` at fixed-power scale.

But the 2026 all-moduli theorem has

\[
\sum\alpha_m\beta_nS(am,n;c)
\ll \|\alpha\|\|\beta\|c^{1+o(1)}\,\mathcal H(M,N,c),
\]

and at `M=H,N=c` its explicit `\mathcal H` contains the term

\[
\left(\frac{N^2}{c^2}+\cdots\right)^{1/16}\ge1.
\]

Their Pólya–Vinogradov companion likewise contains `N^(1/2)c^(-1/2)=1`.  Consequently this completion gives at best

\[
\boxed{c^{1+o(1)}},
\]

which is the trivial fixed-`p_1,p_2` scale `QH=c`; it recovers **none** of the required extra factor `H`.

So the newest composite-modulus technology is highly relevant context, but it does not currently provide the missing theorem after honest completion.

---

## 7. Wright II subdyadic theorem: no literal full-packet attachment

Wright II (arXiv:2608.27732) assumes the `M`- and `N`-sets are each either an interval or consecutive elements of one congruence class, and assumes both have subdyadic cardinality gains

\[
|\mathcal M|\ll MX^{-\eta},\qquad
|\mathcal N|\ll NX^{-\eta}.
\]

The full M2 squarefree `d`-support is positive density in its dyadic interval, while the semiprime support is not itself one interval or one consecutive arithmetic progression.  One can force short-interval partitions, but straightforward restoration requires many boxes and removes the advertised subdyadic gain; no source theorem here recombines those boxes with the physical Möbius sign.

Therefore Wright II is **not promoted as a positive attachment** to G632's exact packet.

---

## 8. Primary-source ledger

All downloaded primary arXiv sources were kept under `outputs/G632/sources/`.

- Bettin–Chandee, arXiv:1502.00769 archive SHA-256  
  `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`
- Irving, arXiv:1301.6372 archive SHA-256  
  `4D845EB908844A157488A02B610521381B1CE4B3638F2C26CFA861AA4B2775B5`
- Wright I, arXiv:2604.25177 archive SHA-256  
  `DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`
- Wright II, arXiv:2608.27732 archive SHA-256  
  `493E1E72FD66DCE080F5E24CEF7F358AE729E270BB65BEC53B568F117477EEE8`
- Fouvry–Kowalski–Michel, arXiv:1211.6043 archive SHA-256  
  `49CCB837101096CAF3DD0D435555BF4B0AF731AFE0BCF39529DBFB4DB17C7FDC`
- Korolev–Shparlinski, arXiv:1804.01337 archive SHA-256  
  `17989E7B517DDF110FDE93A32C289BA001C57257386CF42E46F08F7740CB1A77`
- Pascadi, arXiv:2511.08445 archive SHA-256  
  `22386753C9E4F43DDAA49B2E43CC97E33DBC4F5BF923A63600CA545BC54EC503`
- Blomer–Pascadi, arXiv:2607.24311 archive SHA-256  
  `8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`

Source-hygiene note: the cached file named `baker_munsch_shparlinski_2103.12659_source` is *Additive energy and a large sieve inequality for sparse sequences*; it is not a literal reciprocal-prime CRT theorem and was not used positively.

---

## 9. Sharpened next theorem target

G632 replaces the vague statement “recover the missing half of H” by the following exact residual target for the strongest current legal pre-absolute-value attachment:

> On the hostile-certified separated M2 packet, improve the grouped-semiprime trilinear saving by
> \[
> Q^{\frac{8\beta}{5}-\frac{17}{20}+\delta}
> \]
> for some fixed `delta>0` uniformly across the intended M2 strip, or supply an equivalent CRT/modulus-average theorem that beats this residual exponent while retaining `mu(d)` before absolute values.

At the endpoints the additional exponent needed is only

\[
\frac9{140}\quad\text{to}\quad\frac1{12},
\]

but it is a genuine fixed-power gap.

A particularly clean future source interface would be one of:

1. a Bettin–Chandee/Wright-type trilinear theorem exploiting the **specific Möbius coefficient** on the modulus variable rather than arbitrary `ell^2` coefficients;
2. a joint theorem averaging the fixed CRT factor `s` while retaining `mu(rs)` and the full denominator `rs`;
3. an incomplete reciprocal-product theorem for composite semiprime modulus `p_1p_2` that works directly with `mu(d)` and saves at least `c^(1/8+delta)` in the present length ratio;
4. a two-prime modulus-average theorem that beats Irving's exact `beta=4/7` wall.

---

## 10. Claim classification

- Exact M2 scale and physical packet: **hostile-certified project input** (Routes249/268; G566/G571/G600).
- Direct grouped-semiprime mapping to Bettin–Chandee with `mu(d)` pre-absolute-value: **proved lemma from stated project inputs**.
- Bettin–Chandee trilinear bound: **literature-dependent**.
- Exponents `E1`–`E4`, dominant `E3`, `H^kappa`, and residual gap: **proved algebraic consequences**.
- Wright fixed-`R` CRT-split monotonic worsening under triangle restoration: **proved for this theorem architecture**; not a universal no-go.
- Irving `beta<4/7` wall: **proved consequence of the primary Type-II lemma**.
- FKM/Korolev–Shparlinski incompatibility/saving comparison: **source-audited literature consequence**.
- Pascadi / Blomer–Pascadi complete-Kloosterman completion test: **proved reduction + source-audited no-gain for the tested completion architecture**.
- Wright II full-packet mismatch: **source-audited non-attachment**, not a theorem of impossibility for all decompositions.
- Full M2 closure: **OPEN**.
- Goldbach conjecture: **OPEN**.
