# G248 RESULT — current theorem search for Route118's smooth large-radical `q` band

Date: 2026-08-30  
Durable child: `goldbach-g248-260830`  
Logical session: `s_b92d8688c27e5e1411c8de13`

## Verdict

Let
\[
L:=\log(3N),\qquad \ell:=\log\log(3N),\qquad R:=\exp(\ell^3),
\]
and let Route118/G243 write the reflected prime-selector face as
\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),
\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
with
\[
c_R(q)=1_{P^+(q)\le R}\sum_{\substack{s\mid q\\s\le R}}\mu(s).
\]
For each prescribed logarithmic accuracy one may truncate at
\[
Q_A=\exp(O_A(\ell^4))=N^{o(1)},
\]
and the only nontrivial selector coefficients are
\[
q=1
\quad\text{or}\quad
R<q\le Q_A,\qquad P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\]
After the exact identity \(\Lambda=\mu*\log\), G243 removes the complete Type-I part and leaves, on the `q>R` band,
\[
T_q^{\mathrm{II}}(N):=
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k,
\qquad X_q=N/q.
\]
G248 searched current primary literature through 2026-08-30 for a theorem that controls
\[
\sum_{\substack{R<q\le Q_A\\P^+(q)\le R\\\operatorname{rad}(q)>R}}
c_R(q)T_q^{\mathrm{II}}(N)
\tag{G248.1}
\]
**uniformly for every fixed even target `N`.**

### Main conclusion

**No current theorem was found that proves a nonempty asymptotic subrange of the post-BV hard band in (G248.1) with the required every-fixed-`N` uniformity.**  The strongest 2025–2026 smooth-modulus, factorable-modulus, Kloosterman, trace-function, and two-point multiplicative-correlation results all miss the target for a precise structural reason.

The decisive mismatch is:

> **the selector makes the outer coefficient `q` smooth, but the modulus that crosses the square-root barrier after `Lambda=mu*log` is**
> \[
> a=\frac d{(d,q)},
> \]
> **and `a` inherits no smoothness or factorability from `q`.**

Equivalently, before expanding `Lambda`, `q` really is the prime-progression modulus,
\[
S_q(N)=\sum_{\substack{p<N\\p\equiv N\pmod q}}
\Lambda(p)\mu\!\left(\frac{N-p}{q}\right),
\tag{G248.2}
\]
but the coefficient on the prime is then the `q`-dependent reflected quotient Möbius factor.  Existing distribution theorems for primes in progressions do not retain such a coefficient.

Thus **Goldbach remains OPEN**.  Even a future solution of the smooth `q>R` band would still leave Route118's isolated `q=1` two-Möbius slice unless that slice is handled separately or cancellation with it is retained before absolute values.

---

## 1. Why smooth-modulus technology attacks the wrong modulus

Write
\[
g=(d,q),\qquad d=ga,\qquad q=gb,\qquad (a,b)=1.
\]
If `g` does not divide `N`, the corresponding summand is absent.  Otherwise
\[
ak+bm=N/g,
\]
so for fixed `q,d`, the Möbius variable `m` lies in one residue class modulo
\[
\boxed{a=d/(d,q).}
\]
G243 already applied maximal all-residue Möbius Bombieri–Vinogradov up to
\[
a\le X_q^{1/2}/(\log X_q)^B.
\]
The remaining sector has the reverse inequality.

The Route118 selector only tells us
\[
P^+(q)\le R,\qquad q=N^{o(1)}.
\]
It tells us that `g=(d,q)` and `b=q/g` are `R`-smooth, but it imposes **no condition at all** on
\[
a=d/g.
\]
In particular, when `(d,q)=1` one has `a=d`; the summation contains no mechanism forcing the prime factors of `d` to be small.  Hence a theorem for smooth progression moduli cannot simply be applied to the post-BV modulus `a`.

There is also a useful scale observation.  Since
\[
q\le Q_A=\exp(O_A(\ell^4))=N^{o(1)},
\]
for every fixed `epsilon>0` we have `q<N^epsilon` for large `N`.  Thus `q` itself lies vastly *below* the classical square-root barrier.  The need for a beyond-`1/2` theorem does not come from distributing primes modulo `q`; it comes from the new modulus `a=d/(d,q)` created by the fixed-target two-sign expansion.

This is why replacing ordinary BV by ever stronger smooth-modulus prime BV/Elliott–Halberstam does not, by itself, advance (G248.1).

---

## 2. The special coefficient is not automatically a factorable-modulus weight

It is also illegal to infer that the selector weight `c_R(q)` is triply-well-factorable merely because its support consists of `R`-smooth integers.

A concrete obstruction already occurs in the lowest surviving dyadic band.  For large `R`, Bertrand's postulate supplies a prime
\[
R/2<p\le R.
\]
Take
\[
q=2p.
\]
Then
\[
R<q\le 2R,\qquad P^+(q)=p\le R,\qquad \operatorname{rad}(q)=q>R,
\]
so `q` is genuinely in the surviving Route118 family.  Moreover, because `2p>R`,
\[
c_R(2p)=\mu(1)+\mu(2)+\mu(p)=1-1-1=-1.
\tag{G248.3}
\]

Now restrict the coefficient to `R<q<=2R` and suppose it were triply-well-factorable of level `2R` in the standard sense.  Apply the required factorization at the balanced choice
\[
Q_1=Q_2=Q_3=(2R)^{1/3}.
\]
For large `R`, the prime `p>R/2` is larger than every `Q_i`.  No identity
\[
2p=q_1q_2q_3,\qquad q_i\le Q_i,
\]
is possible, because one of the `q_i` would have to be divisible by `p`.  Therefore any triple convolution with those support restrictions has coefficient zero at `2p`, contradicting (G248.3).

Hence:

\[
\boxed{c_R(q)1_{R<q\le 2R}\text{ is not triply-well-factorable of level }2R.}
\tag{G248.4}
\]

This blocks a direct substitution of `c_R` into the Maynard–Lichtman–Pascadi prime-distribution theorem.  More generally, `R`-smooth + large radical is much weaker than the precise coefficient-factorization hypotheses used by factorable-modulus technology.

The original representation
\[
c_R=b_R*h_R,
\qquad b_R(s)=\mu(s)1_{s\le R},\quad h_R(h)=1_{P^+(h)\le R},
\]
is one useful two-factor convolution, but it is not the requirement that a weight admit compatible bounded decompositions for **every** prescribed two- or three-way factorization of its level.

---

## 3. Audit of smooth/factorable-modulus prime distribution theorems

### 3.1 Zhang/Polymath and Stadlmann

The Zhang/Polymath framework and Julia Stadlmann's `arXiv:2309.00425` (published 2025) obtain distribution of primes beyond `1/2` after averaging **outer progression moduli** with smooth/densely-divisible structure.  Stadlmann reaches
\[
1/2+1/40
\]
for smooth moduli, improving the earlier Polymath exponent.

This does not control (G248.2): the factor
\[
\mu((N-p)/q)
\]
depends on the outer modulus `q`.  Erasing it changes the problem; taking it as part of a fixed prime coefficient sequence is impossible because the sequence changes with `q`.

Furthermore, the Route118 `q` range is already `N^{o(1)}`.  The size gain from pushing prime moduli past `N^{1/2}` is therefore irrelevant to the actual bottleneck.

**Status for G248:** theorem geometry mismatch; no hard subrange obtained.

### 3.2 Drappeau–Granville–Shao

Drappeau–Granville–Shao, `arXiv:1704.04831`, prove distribution beyond `x^{1/2}` for **smooth-supported multiplicative functions** in arithmetic progressions, on average over outer moduli (up to `x^{3/5-epsilon}` in their principal result).

Here “smooth-supported” describes the sequence being distributed, not a license to insert an arbitrary Möbius quotient merely because the modulus is smooth.  The sequence `mu` in the hard two-sign correlation is not supported on smooth integers.

**Status for G248:** wrong sequence and wrong averaging variable.

### 3.3 Lichtman and Pascadi up to `5/8`

Lichtman, `arXiv:2309.08522`, obtained prime distribution to level `66/107` with triply-well-factorable outer weights (and `5/8` conditionally on Selberg's eigenvalue conjecture).  Pascadi, `arXiv:2505.00653`, made the `5/8-epsilon` exponent unconditional for primes with triply-well-factorable weights and also obtained `5/8-o(1)` distribution for smooth numbers.

These are among the strongest currently relevant AP-distribution inputs, but their controlled object is schematically
\[
\sum_q\lambda_q
\left(\pi(x;q,a)-\frac{\pi(x)}{\phi(q)}\right),
\]
with a fixed residue and an admissible outer weight `lambda_q`.

Two independent mismatches occur:

1. `c_R` is not automatically triply-well-factorable; (G248.4) gives an explicit obstruction.
2. Even if an admissible outer weight were available, (G248.2) has the extra `q`-dependent quotient sign `mu((N-p)/q)`.

**Status for G248:** no direct application.

### 3.4 Runbo Li's smooth-modulus prime minorant

Runbo Li, `arXiv:2505.09629`, constructs a minorant `rho<=1_P` with level `65/123` in arithmetic progressions to smooth moduli.

A one-sided minorant does not give a signed approximation to `Lambda` that may safely be multiplied by `mu((N-p)/q)`.  The sign-changing partner destroys the order relation.  This is the same parity/sign issue already localized by G243.

**Status for G248:** one-sided sieve information is insufficient.

---

## 4. Fouvry–Radziwill, Wright, and convolution/AP dispersion

Fouvry–Radziwill's unbalanced-convolution theorem (`arXiv:1811.08672`) controls outer-modulus averages of discrepancies of the form
\[
\sum_{mn\equiv a\pmod q}\alpha_m\beta_n
-\text{expected main term},
\]
where the coefficient sequences are fixed independently of the outer congruence modulus.

Thomas Wright's current refinement, `arXiv:2604.25177` (revised 2026-08-07), improves the Kloosterman-fraction/dispersion technology for the same broad AP-discrepancy geometry, including partially fixed modulus factors and unbalanced convolutions.

In G248, after `Lambda=mu*log`, the two signs are tied by
\[
dk+qm=N.
\]
If one solves for `m`, the hard progression modulus is `a=d/(d,q)` and the coefficient `mu(d)` is coupled to that modulus through `d`.  If instead one regards `q` as the outer modulus, the second coefficient is the quotient
\[
\mu((N-dk)/q),
\]
which changes with `q` and with the fixed target `N`.

Thus no fixed pair `(alpha,beta)` in the Fouvry–Radziwill/Wright theorem reproduces the target.

**Status for G248:** relevant dispersion templates, but no theorem-level substitution.

---

## 5. 2025–2026 Kloosterman and trace-function frontier

G248 explicitly checked the newest Kloosterman/trace-function direction rather than stopping at older AP theorems.

### 5.1 Pascadi 2025/2026 non-abelian amplification

Pascadi, `arXiv:2511.08445v2`, *Non-abelian amplification and bilinear forms with Kloosterman sums*, gives nontrivial Type-II bounds for composite Kloosterman moduli and, together with earlier prime-modulus work, savings beyond the Polya–Vinogradov range for all moduli.

### 5.2 Milicevic–Qin–Wu

Milicevic–Qin–Wu, `arXiv:2511.07550`, obtain power-saving bounds for general bilinear forms with Kloosterman sums modulo arbitrary `q`, including both variables shorter than the Polya–Vinogradov range.

### 5.3 Fouvry–Kowalski–Michel–Sawin

Fouvry–Kowalski–Michel–Sawin, `arXiv:2511.09459`, obtain bilinear bounds for broad classes of trace functions below the Polya–Vinogradov range under geometric monodromy hypotheses.

### 5.4 Blomer–Pascadi, July 2026

The most recent cached primary source checked was Blomer–Pascadi, `arXiv:2607.24311`, *Bilinear forms with Kloosterman sums via quadratic characters*.  Their balanced theorem treats arbitrary coefficient sequences and arbitrary modulus `c`; at square-root length it saves
\[
c^{-1/32+o(1)}
\]
over the trivial scale.  The paper also gives a general unbalanced formula and new exceptional-spectrum large-sieve consequences.

This is a genuine improvement in exactly the Kloosterman technology likely to appear **after** a successful dispersion reduction.  It is not itself a bound for
\[
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]
One first has to transform the fixed-target additive two-Möbius sum into a bilinear Kloosterman form with admissible independent coefficient sequences while retaining sufficient cancellation and without introducing an illegal target/modulus average.  No current theorem performs that missing transformation.

**Status for G248:** promising future input, not a closure theorem.

---

## 6. Very recent convolution-type BV: Yang, August 2026

A particularly relevant paper posted only weeks before this task is Zhiyuan Yang, `arXiv:2608.13299` (2026-08-13), *Convolution-type Bombieri–Vinogradov theorem with well-factorable weights, and its applications*.

Yang extends BFI/Pascadi technology to outer-modulus averages of convolutional prime discrepancies schematically of the form
\[
\sum_q\lambda_q\left(
\sum_{\ell\sim L}\sum_{p<x/\ell\atop \ell p\equiv a\pmod q}1
-\text{expected main term}
\right),
\]
and to versions with an additional divisor-bounded outer factor.  The outer `lambda_q` must be well-factorable (or a specified linear-sieve weight), and the proof uses Pascadi's triply-well-factorable convolution and incomplete-Kloosterman estimates.

This is closer to `Lambda=mu*log` than a bare prime AP theorem because it explicitly controls a convolution variable.  Nevertheless, it still does **not** contain the reflected quotient sign
\[
\mu((N-\ell p)/q)
\]
or the equivalent fixed-target second Möbius factor in `dk+qm=N`.  The theorem averages a prime/convolution discrepancy over an outer modulus; it does not control a coefficient determined by the quotient of a fixed additive target by that modulus.

**Status for G248:** newest near miss; no hard subrange obtained.

---

## 7. Direct two-Möbius progress in 2025–2026

### 7.1 Banks–Shparlinski

Banks–Shparlinski, `arXiv:2506.08787`, *Multiple sums with the Möbius function*, prove nontrivial results for broad multiple-sum/ternary Möbius problems.  Their abstract explicitly states that the corresponding **binary versions remain out of reach**, analogously to binary Goldbach.

The G248 core becomes binary as soon as `q,k` are fixed: solutions of
\[
dk+qm=N
\]
form one affine one-parameter family, and the inner sign is a product of two Möbius values on two affine forms.  Thus the paper is strong evidence of proximity to the frontier, but not a theorem covering the G248 binary slice.

### 7.2 Tao–Teravainen

Tao–Teravainen, `arXiv:2512.01739` (revised 2026), prove quantitative two-point correlation estimates for general bounded multiplicative functions with power-logarithmic savings **outside a small exceptional set of scales**.  Their theorem permits shifts and progression parameters of size at most a fixed power of the logarithm; a stated Liouville special case gives natural-average affine two-point bounds with coefficients `<= (log N)^c`, again outside an exceptional set.

This does not meet G248 for two independent reasons:

1. Route118 requires a theorem for **every fixed `N`**, so an exceptional set of scales/targets cannot be discarded.
2. The surviving selector satisfies
   \[
   q>R=\exp(\ell^3),
   \]
   while for every fixed `c`,
   \[
   (\log N)^c=\exp(c\ell)=o(R).
   \]
   Hence the polylogarithmic coefficient regime is asymptotically disjoint from the `q>R` band if `q` appears as an affine coefficient.

### 7.3 Guo, August 2026

Jizhou Guo, `arXiv:2608.23500` (2026-08-24), proves an **all-scales logarithmically weighted** two-point Liouville estimate uniformly for shifts
\[
h\le (\log x)^\kappa,\qquad \kappa<1/700.
\]
The paper explicitly notes that it does not prove the ordinary Cesaro two-point Chowla conjecture.

Thus it fixes the exceptional-scale issue only by retaining logarithmic averaging, remains a Liouville theorem, and its shift range is far below `R`.  It cannot be inserted into the naturally weighted fixed-target G248 sum.

### 7.4 Matomaki–Teravainen Linnik-type result

Matomaki–Teravainen, `arXiv:2605.27833`, find sign changes of multiplicative functions in residue classes at essentially the square-root scale, modulo the natural pretentious obstruction.  This is existential sign information, not a cancellation estimate for the sum needed here.

**Status for G248:** no every-target binary correlation theorem found.

---

## 8. Covered region: only the already-removed complement

The literature search did **not** identify a nonempty asymptotic subrange inside
\[
\boxed{
R<q\le Q_A,\quad P^+(q)\le R,\quad \operatorname{rad}(q)>R,\quad
\frac d{(d,q)}>\frac{\sqrt{N/q}}{(\log(N/q))^B}
}
\tag{G248.5}
\]
that is covered uniformly for every fixed `N`.

The adjacent region
\[
\frac d{(d,q)}\le \frac{\sqrt{N/q}}{(\log(N/q))^B}
\]
is already covered by the maximal all-residue Möbius BV theorem used in G243.  That is the Type-I complement, not new progress inside (G248.5).

In particular:

- smooth-modulus prime theorems apply to the wrong modulus/sequence;
- factorable outer weights do not reproduce `c_R` plus the reflected quotient sign;
- current Kloosterman bounds require a prior dispersion/Kuznetsov reduction that is itself missing;
- current natural two-point multiplicative estimates either exclude exceptional scales or only reach fixed polylogarithmic affine parameters, asymptotically below the G248 band;
- all-scale 2026 Chowla progress remains logarithmically weighted.

---

## 9. Exact restored coefficient cost

Although no theorem closes the band, Route118's coefficient system makes clear how little a future pointwise estimate would actually need to save.

G243 proved
\[
\sum_q\frac{|c_R(q)|}{q}\ll (\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\tag{G248.6}
\]
Since
\[
\log R=\ell^3,
\]
these losses are only
\[
(\log R)^2=\ell^6,
\qquad
(\log R)^4=\ell^{12}.
\]

Consequently, a pointwise theorem of the very modest strength
\[
\boxed{
|T_q^{\mathrm{II}}(N)|
\ll
\frac{N}{qL(\log R)^{2+\eta}}
}
\tag{G248.7}
\]
for one fixed `eta>0`, uniformly for every `N` and every `q` in the G248 band, would imply
\[
\sum_q|c_R(q)T_q^{\mathrm{II}}(N)|
\ll \frac{N}{L(\log R)^\eta}
=o(N/L).
\]
If the analytic argument necessarily carries a `tau(q)` loss, it is enough to have
\[
\boxed{
|T_q^{\mathrm{II}}(N)|
\ll
\tau(q)\frac{N}{qL(\log R)^{4+\eta}}.
}
\tag{G248.8}
\]

Any estimate of the stronger but more familiar form
\[
T_q^{\mathrm{II}}(N)\ll_\delta \frac{N}{qL^{1+\delta}}
\]
for a fixed `delta>0` would have enormous spare room, because every fixed power of `log R` is `L^{o(1)}`.

Thus the missing analytic phenomenon is not a large quantitative saving.  It is **any legal every-target cancellation beyond the binary two-Möbius square-root barrier.**

---

## 10. Weakest missing theorem specialized to this band

Define
\[
\mathcal Q_R(N):=
\left\{q:
R<q\le Q_A,
\ P^+(q)\le R,
\ \operatorname{rad}(q)>R
\right\}.
\]
The literal weakest theorem needed to dispose of the smooth large-radical correction band is:

> **Smooth-selector fixed-target Type-II theorem.**  For the `B=B(A)` arising from G243, uniformly for every fixed even `N` tending to infinity,
> \[
> \boxed{
> \sum_{q\in\mathcal Q_R(N)}c_R(q)
> \sum_{\substack{dk+qm=N\\
> d/(d,q)>\sqrt{N/q}/(\log(N/q))^B}}
> \mu(d)\mu(m)\log k
> =o(N/L).
> }
> \tag{G248.9}
> \]

A stronger but literature-friendlier pointwise sufficient interface is (G248.7), with the exact restoration cost given by (G248.6).

The theorem must be **uniform for every target `N`**.  Replacing this by any of the following is not enough:

- an average over targets `N`;
- an exceptional-set-of-`N` theorem;
- an average over additive shifts unrelated to the divisor selector;
- an outer-modulus AP discrepancy after deleting the quotient Möbius factor;
- a logarithmically weighted binary correlation;
- a one-sided prime minorant.

This formulation is more specialized than a general Chowla/Elliott theorem: `q` is confined to an explicit `R`-smooth, large-radical, subpower family and carries the exact signed selector coefficient `c_R(q)`.  A future proof is free to exploit cancellation across that family rather than prove each `q` separately.

However, (G248.9) closes only the `q>R` correction band.  Route118 also contains `c_R(1)=1`; the `q=1` square-root two-Möbius slice remains a separate obstruction unless handled simultaneously.

---

## 11. Claim ledger

- Route118/G243 smooth band and Type-II formula: **imported proved reduction**.
- Smoothness is on `q`, whereas the post-BV progression modulus is `d/(d,q)`: **proved algebraic observation**.
- `q<=Q_A=N^{o(1)}` is far below the ordinary prime square-root modulus range: **proved asymptotic observation**.
- Explicit surviving semiprime `q=2p` with `c_R(q)=-1`: **proved lemma** (Bertrand + coefficient formula).
- Lowest-band selector weight is not automatically triply-well-factorable: **proved obstruction** under the standard definition.
- Stadlmann / Zhang–Polymath smooth-modulus prime distribution directly controls G248: **NO**.
- Drappeau–Granville–Shao smooth-supported multiplicative-function theorem directly controls G248: **NO**.
- Lichtman/Pascadi `66/107`–`5/8` factorable-modulus prime distribution directly controls G248: **NO**.
- Runbo Li prime minorant can be multiplied through the signed Möbius quotient: **NO**.
- Fouvry–Radziwill/Wright AP-dispersion theorem directly controls the fixed-target two-sign sum: **NO theorem identified**.
- Pascadi / Milicevic–Qin–Wu / Fouvry–Kowalski–Michel–Sawin / Blomer–Pascadi 2025–2026 Kloosterman/trace-function estimates directly control the original target: **NO; prospective post-dispersion inputs only**.
- Yang `arXiv:2608.13299` convolution-type BV closes the quotient-Möbius correlation: **NO**.
- Banks–Shparlinski 2025 closes the binary affine two-Möbius slice: **NO; their paper explicitly says binary versions remain out of reach**.
- Tao–Teravainen 2025/26 supplies an every-target theorem on the G248 coefficient range: **NO** (exceptional scales + polylog parameters).
- Guo 2026 supplies the needed natural-average theorem: **NO** (logarithmic weighting + Liouville + polylog shifts).
- Nonempty subrange of the hard band (G248.5) covered by an audited current theorem: **NONE IDENTIFIED**.
- Exact pointwise coefficient restoration cost: **proved**, `(log R)^2`, or `(log R)^4` with a `tau(q)` loss.
- Weakest specialized missing theorem: (G248.9), **OPEN**.
- Goldbach conjecture: **OPEN**.

## Bottom line

The current literature is substantially stronger than the older square-root-barrier picture: by August 2026 there are `5/8` prime/smooth-number distribution theorems, convolution-type BV theorems, and power-saving bilinear Kloosterman estimates for arbitrary moduli.  None of them legally transfers to Route118's fixed-target residual.

The selector's smoothness lives on a small outer `q`, while the difficult post-expansion modulus is the generally nonsmooth
\[
d/(d,q),
\]
and the alternative prime-AP formulation retains a `q`-dependent quotient Möbius sign.  This is the precise reason the impressive smooth/factorable-modulus advances do not close the band.

The encouraging quantitative point is that the selector coefficients cost only `(log R)^2` harmonically.  Therefore the missing theorem does not need a dramatic power saving: a tiny extra saving beyond `N/(q log N)`, uniform for every fixed target, would already suffice.  What is missing is the qualitative binary two-Möbius cancellation mechanism itself.
