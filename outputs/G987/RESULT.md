# G987 RESULT — High-omega factor-entropy decomposition for M2

Date: 2026-09-01 (+08:00)
Task: `G987 - High-Omega factor-entropy decomposition for M2`
Logical session: `s_83c1df0b13db60accb9b1939`

## Verdict

\[
\boxed{\textbf{DIRECT ONE-COUNT BOURGAIN--GARAEV FACTOR-BLOCK ROUTE FAILS BY A SHARP ENTROPY-VOLUME IDENTITY}}
\]

G987 attacks the high-`omega(r)` survivor isolated by G926 on the literal M2 top slice `v=1`, with one fixed adversarial sufficiently large even target `N`.  The physical conductor sign `mu(r)`, the material variable `h`, both physical primes, the inducing lift, and all inherited unit/coprimality/localizer/kappa/root-number labels are kept in their one-count chronology until an estimate is invoked.

The main outcome is negative but substantially sharper than G926's previous factor-entropy warning.

1. **A necessary theorem-side entropy inequality is forced by Bourgain's own arbitrary-modulus multilinear lemma.**  If Lemma B2 is valid for a fixed `gamma` with `k=k(gamma)` sets, then necessarily
   \[
   \boxed{k(\gamma)\gamma\ge 1.}
   \tag{0.1}
   \]
   This follows by testing the lemma at a prime modulus on `k` initial intervals of cardinality just above `q^gamma`.  If `k gamma<1`, every product is `o(q)`, so the phase is almost constant and the claimed power saving is impossible.

2. **This makes the direct physical factor-block implementation essentially volume-saturated.**  After G926 additive reciprocity, fix `s,p_1,p_2`, so
   \[
   u=s p_1p_2,
   \qquad
   r\asymp Q/s,
   \qquad
   H=Q^{2\beta-1},
   \qquad
   P=Q^\beta,
   \qquad \frac47<\beta<\frac7{12}.
   \]
   Since `s` is only polylogarithmic,
   \[
   a:=\frac{\log r}{\log u}=\frac1{2\beta}+o(1),
   \qquad
   b:=\frac{\log H}{\log u}=1-\frac1{2\beta}+o(1),
   \qquad a+b=1+o(1),
   \tag{0.2}
   \]
   with
   \[
   \frac67<a<\frac78,
   \qquad
   \frac18<b<\frac17.
   \tag{0.3}
   \]

   - If all `k(gamma)` Bourgain sets are to come from disjoint one-count factor blocks of `r`, then cardinality alone forces
     \[
     k\gamma\le a+o(1)<1,
     \]
     contradicting (0.1).
   - If the physical interval `h\asymp H` is used as one Bourgain set, then `gamma<=b+o(1)` and the remaining `k-1` conductor blocks force
     \[
     (k-1)\gamma\le a+o(1).
     \]
     Combining with (0.1) gives
     \[
     1-\gamma\le a+o(1),
     \qquad
     \gamma\le b+o(1),
     \]
     hence asymptotically `gamma=b` and `k b=1`.  In the M2 interval this equality occurs only at the two formal endpoint pairs
     \[
     (\beta,k)=\left(\frac47,8\right),
     \qquad
     (\beta,k)=\left(\frac7{12},7\right).
     \tag{0.4}
     \]
     On every fixed compact interior beta-cell there is therefore a strict positive volume contradiction for all sufficiently large `N`; at an endpoint collar the route is at best exactly saturated and has no entropy slack for leftover factors, masks, or tensor restoration.

3. **The earlier G926 inequality `2 beta gamma k<1` was not the full story.**  It correctly records the raw volume needed if all theorem sets are literal conductor blocks, but the primary Bourgain--Garaev paper has a different mechanism: it takes the largest prime factors only at a subpower scale and then uses Holder amplification plus reciprocal-energy bounds to create large additive reciprocal sets.  G987 therefore corrects the interpretation:
   - the printed Bourgain--Garaev short-Kloosterman proof does **not** require the original prime factors themselves to have fixed positive-power size;
   - but this amplification is no longer the requested direct one-count factor-block embedding, and the final saving is diluted by the Holder roots;
   - the paper itself has a separate Case 2 when the smallest selected large prime is below the amplification threshold.

4. **Low multiplicative entropy is not a logarithmically sparse support defect.**  For every fixed `K`, fixed `0<eps<eta<1/4`, and every polynomial-size forbidden integer `B<=X^C`, there are
   \[
   \boxed{
   \gg_{K,\epsilon,\eta,C}\frac{X}{\log\log X}
   }
   \tag{0.5}
   \]
   squarefree conductors `r\in[X,2X]`, coprime to `B`, with `omega(r)>K`, having the unique shape
   \[
   r=p m,
   \qquad
   p=P^+(r),
   \qquad
   X^\epsilon\le m<X^\eta.
   \tag{0.6}
   \]
   For these conductors every factor block not containing `p` is `<X^eta`.  Thus for any fixed theorem threshold `u^gamma`, choosing fixed `eta<2 beta gamma` makes this an explicit high-`omega` family with at most one conductor-derived `u^gamma` block.  Since
   \[
   \frac{X}{\log\log X}\not\ll_\delta \frac{X}{(\log X)^\delta}
   \qquad(\delta>0\text{ fixed}),
   \tag{0.7}
   \]
   it cannot be discarded by the fixed negative logarithm requested by the M2 restoration ledger.

   This is a **support-size obstruction**, not a lower bound for the signed weighted M2 sum: the physical coefficient may still cancel.  What (0.5) rules out is calling the low-entropy conductor shapes negligible by counting alone.

5. **The sharp successor is no longer “prove more factor entropy from high omega.”**  A successful route must use a mechanism which is not a direct Cartesian product of one-count physical factor blocks.  The minimal successors are:
   - G988's direct semiprime/composite-modulus Möbius reciprocal theorem for the exact signed packet; or
   - a genuinely amplified/vector-valued Bourgain--Garaev theorem that keeps the physical `h,p_1,p_2`, `mu(r)`, and masks coherent through the Holder/amplification stages and still produces enough saving after the M2 `H`/polylog restoration; or
   - a Case-2/bilinear theorem for the large-prime/small-residual conductor family (0.6), again with the exact physical coefficient interface.

G987 therefore **does not close M2** and does not prove binary Goldbach.

---

## 1. Frozen M2 input and exact theorem-facing coordinate

G926 gives the top-shell packet, on one fixed legal pre-Poisson tensor/mask cell,

\[
\mathfrak T_{top}
=H^{-1}\sum_s\frac1{\phi(s)}
\sum_{r\asymp Q/s}^{sf}\mu(r)\Xi_{r,s}
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W_{r,s}(h,p_1,p_2)
 e_r\!\left(C_{r,s,N}h\overline{p_1p_2}\right),
\tag{1.1}
\]

with

\[
Q=N^{1/2},\qquad
P=Q^\beta,\qquad
H=Q^{2\beta-1},\qquad
P^2=QH,\qquad
\frac47<\beta<\frac7{12}.
\tag{1.2}
\]

For

\[
u=s p_1p_2,\qquad (r,u)=1,
\]

G926's exact additive reciprocity identity is

\[
e_r(A\bar u)
=e\!\left(\frac{A}{ru}\right)e_u(-A\bar r).
\tag{1.3}
\]

The Archimedean factor is smooth on one localized cell.  The arithmetic conductor phase is therefore

\[
 e_u(-A h\bar r).
\tag{1.4}
\]

At fixed `s,p_1,p_2`, the modulus `u` is fixed.  The physical prime variables cannot simultaneously be treated as Bourgain sets in this literal application, because changing either prime changes the modulus itself.  The direct multiplicative variables available at fixed modulus are the material interval `h` and one-count factor blocks extracted from `r`.

No target average is introduced.

**Classification:** frozen G926/G868 exact input.

---

## 2. Primary Bourgain--Garaev interface

The cached primary source is

`outputs/G451/sources/bourgain_garaev_residue_rings.tex`,

J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arithmetica 164 (2014), 43--64, DOI `10.4064/aa164-1-4`, arXiv:1309.1124.

The publisher record and Garaev's publication list were checked again on 2026-09-01; both list the same 2014 Acta Arithmetica article.  No correction, retraction, or withdrawal was located.

Its Lemma B2 states: for every `gamma>0` there exist `epsilon(gamma), tau(gamma)>0` and an integer `k=k(gamma)` such that, for arbitrary modulus `q`, if sets `A_1,...,A_k subset Z_q` have

\[
|A_i|>q^\gamma
\tag{2.1}
\]

and satisfy the stated anti-concentration in every divisor quotient `q_1|q`, `q_1>q^epsilon`, then

\[
\max_{\xi\in Z_q^*}
\left|
\sum_{x_1\in A_1}\cdots\sum_{x_k\in A_k}
 e_q(\xi x_1\cdots x_k)
\right|
\ll q^{-\tau}|A_1|\cdots|A_k|.
\tag{2.2}
\]

The exact printed lines in the cached source are 340--353.

This is the theorem G987 tests literally.

---

## 3. New theorem-side lemma: `k(gamma) gamma >= 1`

### Lemma 3.1

For every `0<gamma<1`, any integer `k=k(gamma)` for which the Bourgain Lemma B2 conclusion (2.2) is valid must satisfy

\[
\boxed{k\gamma\ge1.}
\tag{3.1}
\]

### Proof

Assume `k gamma<1`.  Take `q` prime and sufficiently large.  Let

\[
M=\lceil 2q^\gamma\rceil,
\qquad
A_1=\cdots=A_k=\{1,2,\ldots,M\}\subset Z_q.
\tag{3.2}
\]

Then `|A_i|=M>q^gamma`.  Since `q` is prime, the only divisor `q_1|q` with `q_1>q^epsilon` is `q_1=q`.  Every residue fiber contains at most one element, while

\[
q^{-\gamma}|A_i|>1,
\]

so the anti-concentration hypothesis is satisfied.

Take `xi=1`.  For every tuple,

\[
1\le x_1\cdots x_k\le M^k=q^{k\gamma+o(1)}=o(q).
\tag{3.3}
\]

Hence uniformly over all tuples

\[
\Re e_q(x_1\cdots x_k)=1-o(1).
\tag{3.4}
\]

Therefore

\[
\left|
\sum_{x_1\in A_1}\cdots\sum_{x_k\in A_k}
 e_q(x_1\cdots x_k)
\right|
\ge (1-o(1))M^k,
\tag{3.5}
\]

contradicting (2.2), whose right side is `O(q^{-tau}M^k)`.

Thus `k gamma>=1`.

\[
\boxed{\text{Lemma 3.1 proved.}}
\]

**Classification:** new proved lemma, derived directly from the primary theorem statement.

### Interpretation

This is the quantitative relation missing from the G926 discussion.  It goes in the hostile direction: any universal product-phase theorem of the exact B2 type needs total input cardinality exponent at least one.  The condition is forced before any M2 arithmetic is inserted.

---

## 4. Direct M2 one-count volume theorem

Fix one compact interior beta-cell and one legal fixed `s,p_1,p_2` state.  Since `s<=L^B` in the frozen lift interface,

\[
\log s=o(\log Q).
\]

Thus, with `u=s p_1p_2` and `r\asymp Q/s`,

\[
\frac{\log u}{\log Q}=2\beta+o(1),
\qquad
\frac{\log r}{\log u}=\frac1{2\beta}+o(1)=:a+o(1),
\tag{4.1}
\]

and

\[
\frac{\log H}{\log u}
=\frac{2\beta-1}{2\beta}+o(1)
=:b+o(1).
\tag{4.2}
\]

So `a+b=1` at the limiting exponent level.

### Theorem 4.1 — all sets from conductor blocks is impossible

Suppose a direct B2 application uses `k=k(gamma)` independent sets, each obtained from a disjoint one-count factor block of the physical conductor

\[
r=r_1\cdots r_k.
\tag{4.3}
\]

After ordinary multiplicative localization, a set of integer block values of cardinality `>u^gamma` must occupy a numerical scale `R_i>u^gamma`.  One-count product support gives

\[
\prod_i R_i\ll r L^{O(1)}=u^{a+o(1)}.
\tag{4.4}
\]

Therefore

\[
k\gamma\le a+o(1)<1.
\tag{4.5}
\]

This contradicts Lemma 3.1.

Hence

\[
\boxed{\text{no literal B2 embedding can obtain all theorem sets solely from one-count }r\text{-blocks}.}
\tag{4.6}
\]

### Theorem 4.2 — using `h` gives only endpoint saturation

Now use the whole physical interval `h\asymp H` as one of the `k` B2 sets.  Since its cardinality is `H L^{O(1)}` at most,

\[
\gamma\le b+o(1).
\tag{4.7}
\]

The remaining `k-1` sets come from disjoint one-count conductor blocks, so

\[
(k-1)\gamma\le a+o(1).
\tag{4.8}
\]

Lemma 3.1 gives

\[
(k-1)\gamma=k\gamma-\gamma\ge1-\gamma.
\tag{4.9}
\]

Together with (4.7)--(4.8),

\[
1-\gamma\le a+o(1)=1-b+o(1),
\]

hence

\[
\gamma\ge b-o(1).
\tag{4.10}
\]

Thus asymptotically

\[
\boxed{\gamma=b,\qquad k\gamma=1.}
\tag{4.11}
\]

Because `k` is an integer, `b=1/k`.  Solving

\[
1-\frac1{2\beta}=\frac1k
\]

gives

\[
\beta=\frac{k}{2(k-1)}.
\tag{4.12}
\]

The only values meeting the closed M2 endpoints are

\[
k=8\Rightarrow\beta=\frac47,
\qquad
k=7\Rightarrow\beta=\frac7{12}.
\tag{4.13}
\]

For every fixed beta strictly between the endpoints, no integer `k` gives (4.11).  Hence there is a fixed exponent gap and the direct B2 factor-block embedding is impossible for all sufficiently large `N` on that cell.

Near an endpoint whose distance may shrink with `N`, the argument yields saturation rather than a uniform fixed gap.  Saturation is still not a positive result: every available exponent is spent merely meeting the theorem's necessary input volume, leaving no factor-entropy margin for a residual conductor factor or for enlarging the theorem sets.

**Classification:** new proved entropy-volume obstruction.

### Why `p_1,p_2` do not add two theorem sets

The modulus after reciprocity is

\[
u=s p_1p_2.
\]

Lemma B2 is a theorem at one fixed modulus.  Varying `p_1` or `p_2` changes the modulus itself, so the literal theorem cannot count those physical primes as two additional independent input sets without first proving a new varying-modulus/CRT theorem.  Doing so would be a different successor theorem, not an application of B2.

---

## 5. Correction to the earlier reading of the Bourgain--Garaev proof

The entropy-volume obstruction above applies to a **direct one-count factor-block** implementation.  It does not say the full Bourgain--Garaev paper is restricted to fixed-positive-power original prime factors.

The primary proof of its short linear Kloosterman theorem proceeds differently.

It fixes

\[
R=k(1/10)
\]

from Lemma B2 and writes typical integers using their `R` largest prime factors.  In its Case 1, the localized prime scales satisfy

\[
M_R>N^{\alpha^3},
\qquad
\alpha=\frac1{\log\log m},
\tag{5.1}
\]

so the original prime factors are only at the subpower threshold

\[
N^{1/(\log\log m)^3}.
\]

The proof then chooses integers `k_i` through

\[
M_i^{2k_i-1}<m_1\le M_i^{2k_i+1},
\tag{5.2}
\]

applies repeated Holder, and forms additive reciprocal sets

\[
A_i=
\{p_{i1}^{-1}+\cdots+p_{ik_i}^{-1}-\mu_i\pmod {m_1}\}.
\tag{5.3}
\]

Using its prime reciprocal-energy theorem, the paper proves

\[
|A_i|=m_1^{1/3+o(1)}
\tag{5.4}
\]

and verifies the divisor anti-concentration required by Lemma B2.  These are the actual large B2 sets.

So the G926 slogan “the physical prime factors themselves must provide `k` fixed-power blocks” was too restrictive as a description of the **full published proof architecture**.

However this does not solve G987:

- the `A_i` are Holder-amplified reciprocal sumsets, not one-count physical factor blocks;
- the fixed `m^{-tau}` B2 saving is taken through large Holder roots; the printed Case-1 conclusion is only
  \[
  \frac{|S|}{M_1\cdots M_R}
  <m^{-c_1(\log\log\log m)^{-3R}},
  \tag{5.5}
  \]
  a strong subpower saving but not the direct fixed-power gain of the raw B2 stage;
- the paper has a separate **Case 2** when `M_R<N^{alpha^3}`, handled by double Kloosterman estimates rather than by simply declaring that family negligible.

This last point anticipates the low-entropy count below.

**Classification:** primary-source correction/architecture audit; no new M2 estimate is imported from the paper.

---

## 6. Low-entropy high-omega conductors are not fixed-log sparse

The direct volume theorem already blocks G987's requested literal implementation.  It is nevertheless important to quantify the exceptional factor shapes, because one might try to declare them negligible and apply an amplified/direct theorem only on the complement.

### Lemma 6.1 — uniform low-entropy support lower bound

Fix

\[
K\ge1,
\qquad
0<\epsilon<\eta<\frac14,
\qquad
C>0.
\]

Then for all sufficiently large `X`, uniformly for every integer `B<=X^C`, there are

\[
\boxed{
\gg_{K,\epsilon,\eta,C}\frac{X}{\log\log X}
}
\tag{6.1}
\]

distinct squarefree integers `r\in[X,2X]` such that

\[
(r,B)=1,
\qquad
\omega(r)>K,
\tag{6.2}
\]

and

\[
r=p m,
\qquad p=P^+(r),
\qquad
X^\epsilon\le m<X^\eta.
\tag{6.3}
\]

Consequently every factor block of `r` not containing `p` is `<X^eta`.

### Proof

Put

\[
Z=(\log X)^2.
\tag{6.4}
\]

Take dyadic scales

\[
X^\epsilon\le M\le X^\eta/4.
\tag{6.5}
\]

#### Step 1: many rough legal residual factors

Apply the standard lower linear sieve/Fundamental Lemma to the interval `[M,2M]`, sifting out all primes `q<=Z` and also primes `q|B` with `q>Z`.

The small-prime Euler factor is, by Mertens,

\[
\prod_{q\le Z}\left(1-\frac1q\right)\asymp\frac1{\log Z}.
\tag{6.6}
\]

The additional large forbidden primes have negligible reciprocal mass.  Indeed

\[
\#\{q|B:q>Z\}
\le\frac{\log B}{\log Z}
\ll_C\frac{\log X}{\log\log X},
\]

so

\[
\sum_{q|B,\ q>Z}\frac1q
\le
\frac1Z\frac{\log B}{\log Z}
=o(1).
\tag{6.7}
\]

Thus their Euler factor is bounded below by an absolute positive constant.  Since `M>=X^epsilon` while `Z` is only polylogarithmic, the sieve depth tends to infinity and the Fundamental Lemma gives

\[
\#\{m\in[M,2M]:P^-(m)>Z,(m,B)=1\}
\gg \frac{M}{\log Z}.
\tag{6.8}
\]

The nonsquarefree members contribute at most

\[
\ll M\sum_{q>Z}\frac1{q^2}
=o\!\left(\frac{M}{\log Z}\right).
\tag{6.9}
\]

G926 Lemma 3.1 gives, for fixed `K`,

\[
\#\{m\asymp M:\omega(m)\le K\}
\ll_K
\frac{M}{\log M}(\log\log M)^{K-1}
=o\!\left(\frac{M}{\log Z}\right),
\tag{6.10}
\]

uniformly over (6.5).  Therefore

\[
\#\mathcal M(M)
\gg_{K,\epsilon,C}
\frac{M}{\log Z},
\tag{6.11}
\]

where every `m in M(M)` is squarefree, coprime to `B`, `Z`-rough, and has `omega(m)>K`.

#### Step 2: attach one unique giant prime

For each such `m`, put `y=X/m`.  Since `m<=X^eta/2`,

\[
y\gg X^{1-\eta}.
\]

Dusart's explicit lower and upper bounds for `pi(x)` imply, for all sufficiently large `y`,

\[
\pi(2y)-\pi(y)\gg\frac{y}{\log y}.
\tag{6.12}
\]

Hence there are

\[
\gg\frac{X}{m\log X}
\gg\frac{X}{M\log X}
\tag{6.13}
\]

primes

\[
p\in[X/m,2X/m].
\]

At most `O_C(1)` of these primes divide `B`, because every such prime is `>X^{1-eta}/2` while `B<=X^C`.  Removing them does not affect (6.13).

For every remaining prime, `r=mp` lies in `[X,2X]`, is squarefree and coprime to `B`.  Since `eta<1/2`,

\[
p\gg X^{1-\eta}>X^\eta>m
\]

for large `X`, so `p=P^+(r)` and the representation is unique.  Also `omega(r)=omega(m)+1>K`.

One dyadic `M` therefore contributes

\[
\gg
\frac{M}{\log Z}
\frac{X}{M\log X}
=
\frac{X}{\log X\log Z}
\tag{6.14}
\]

distinct conductors.

There are

\[
\asymp_{\epsilon,\eta}\log X
\]

disjoint dyadic scales in (6.5).  Summing (6.14) proves

\[
\#\mathcal E_{K,\epsilon,\eta}(X;B)
\gg
\frac{X}{\log Z}
\asymp
\frac{X}{\log\log X}.
\tag{6.15}
\]

This proves Lemma 6.1.

\[
\boxed{\text{Lemma 6.1 proved.}}
\]

### Relevance to the exact M2 masks

On the frozen M2 scale `Q=N^{1/2}`, `X=Q/s`, and `s` is polylogarithmic.  After fixing a legal `h,p_1,p_2,s` state, the unit exclusions may be placed into a forbidden integer such as

\[
B\mid N h s p_1p_2
\]

whose size is at most a fixed power of `X` on every compact M2 cell.  Thus the counting lemma is compatible with the basic physical coprimality masks.

It does **not** assert that every localizer coefficient on these conductors is bounded below.  Its role is exactly to rule out a pure-support deletion argument.

### Corollary 6.2 — no fixed-log deletion

For every fixed `delta>0`,

\[
\frac{X/\log\log X}{X/(\log X)^\delta}
=\frac{(\log X)^\delta}{\log\log X}\to\infty.
\tag{6.16}
\]

Therefore a low-entropy sector of the form (6.3) is much too large to be charged as an `L^{-delta}` exceptional set by cardinality.

**Classification:** proved support-count theorem; external ingredients are the standard Fundamental Lemma/Mertens density and an explicit prime-counting estimate.

---

## 7. External-source audit for Lemma 6.1

### 7.1 Prime intervals

Cached primary TeX:

`outputs/G766/sources/Dusart_Estimates2.tex`

Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*, arXiv:1002.0442.

The source states, among other inequalities,

\[
\frac{x}{\log x-1}\le\pi(x)\quad(x\ge5393),
\]

and

\[
\pi(x)\le\frac{x}{\log x-1.1}\quad(x\ge60184),
\]

at cached lines 603--604 (also summarized at lines 180--185).  Applying the lower estimate at `2y` and the upper estimate at `y` gives (6.12) for all sufficiently large `y`.

The arXiv record was checked again on 2026-09-01 and remains available; no withdrawal was indicated.  G987 uses only the coarse consequence `pi(2y)-pi(y) >> y/log y`, far weaker than the explicit inequalities.

### 7.2 Fundamental Lemma / lower sieve

Cached primary implementation:

`outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`

Jared Duker Lichtman, *Averages of the Möbius Function on Shifted Primes*, Quarterly Journal of Mathematics 73 (2022), 729--757, DOI `10.1093/qmath/haab054`, arXiv:2009.08969v2.

At cached lines 737--790 the paper explicitly invokes standard lower/upper linear-sieve weights and the Fundamental Lemma, with

\[
\sum_{d|\mathcal D,d<D}\frac{\lambda_d^\pm}{d}
=(1+O(s^{-s}))\prod_{p|\mathcal D}\left(1-\frac1p\right).
\]

The Oxford journal and arXiv records were checked on 2026-09-01.  The journal article remains published; no correction to this article was located.

For G987 the sifted sequence is only a consecutive integer interval, so its residue-class remainders are elementary `O(1)` and the Fundamental-Lemma application is strictly simpler than Lichtman's progression application.

### 7.3 Bourgain--Garaev status

Publisher and current records checked on 2026-09-01:

- Acta Arithmetica 164 (2014), 43--64, DOI `10.4064/aa164-1-4`;
- arXiv:1309.1124;
- M. Z. Garaev's current publication list, which lists the same article.

No correction/retraction/withdrawal was located.

---

## 8. Sign, mask, and one-count ledger

1. `N` stays fixed and adversarial; no target averaging is introduced.
2. `mu(r)` is never credited with cancellation in the support-count Lemma 6.1.
3. The entropy-volume theorem is combinatorial/theorem-interface reasoning before any positive level norm; no sign is spent there.
4. Additive reciprocity is used only as the exact identity (1.3).
5. `p_1,p_2` are fixed when the B2 modulus `u=s p_1p_2` is fixed.  They are not double-counted as B2 input sets.
6. The material interval `h` is counted at most once as a direct theorem set.
7. A conductor factorization is required to be disjoint one-count.  Cartesian enlargements may cost only declared polylogarithmic localization; they cannot create positive-power multiplicative volume.
8. Unit/coprimality masks are retained in the forbidden integer `B` for the support count.  Additional coefficient vanishing is not inverted into a false lower bound.
9. No post-Poisson descendant family is multiplied on top of the pre-Poisson conductor packet.
10. The Bourgain--Garaev Holder-amplified sumsets are explicitly distinguished from physical one-count factor blocks; their reuse as if they were new physical factors would be double counting.

---

## 9. What G987 proves and what it does not

### Proved

- Bourgain Lemma B2 necessarily has `k(gamma) gamma>=1`.
- A direct B2 application using only one-count conductor factor blocks is impossible on M2.
- Adding the material `h` interval leaves only exact endpoint saturation; every fixed interior beta-cell has a strict entropy-volume contradiction.
- G926's raw fixed-positive-power-block reading is not an accurate description of Bourgain--Garaev's full published short-Kloosterman proof; that proof uses Holder amplification of subpower prime factors.
- Low-entropy, high-omega giant-prime/small-residual conductors form at least `>>X/loglog X` legal squarefree support states even after polynomial-size coprimality exclusions.
- Therefore those low-entropy shapes cannot be deleted using any fixed negative logarithm by counting alone.

### Not proved

- no cancellation estimate for the weighted signed high-omega M2 packet;
- no vector-valued Bourgain--Garaev theorem preserving the exact M2 coefficient through amplification;
- no Case-2 bilinear theorem for (6.3) with the full physical coefficient;
- no direct semiprime-modulus Möbius reciprocal theorem;
- no M2 deletion;
- no proof of binary Goldbach.

---

## 10. Claim ledger

| Claim | G987 status |
|---|---|
| G926 top reciprocal coordinate | frozen exact input |
| BG Lemma B2 arbitrary-modulus product theorem | primary-source literature |
| B2 forces `k(gamma) gamma>=1` | **NEW PROVED LEMMA** |
| all B2 sets can come from one-count `r` blocks on M2 | **NO — PROVED IMPOSSIBLE** |
| one `h` set plus `r` blocks has positive entropy slack in interior M2 | **NO — PROVED IMPOSSIBLE** |
| endpoint beta=4/7 or 7/12 gives a solved attachment | **NO — only volume saturation** |
| BG full proof requires original factors each `>u^gamma` | **NO — corrected from primary proof** |
| BG Case 1 amplifies subpower prime factors into large reciprocal sumsets | **YES — primary-source architecture** |
| BG Case 2 exists for small selected prime factor | **YES — primary-source architecture** |
| low-entropy high-omega support is `L^{-delta}` sparse | **NO — refuted by Lemma 6.1** |
| low-entropy legal support size | **`>>X/loglog X` proved** |
| low-entropy signed weighted contribution itself is large | **NOT CLAIMED / OPEN** |
| direct one-count factor-entropy target of G987 succeeds | **NO** |
| minimal successor | **direct composite-modulus theorem or coherent amplified/Case-2 theorem** |
| M2 closed | **NO** |
| binary Goldbach | **OPEN** |

---

## 11. Finite diagnostics

`outputs/G987/checker.py` checks only finite algebra/exponent bookkeeping:

- numerical verification of `a+b=1` across sampled M2 beta values;
- the endpoint identities `b=1/8` at beta `4/7` and `b=1/7` at beta `7/12`;
- for integer `k`, the saturation equation `b=1/k` has only the endpoint pairs `k=8,7` in the closed M2 interval;
- sampled interval sets at prime moduli illustrate the obstruction when `k gamma<1` by showing the normalized real part of the product exponential sum remains close to `1` as `q` grows.

These are diagnostics only; the infinite statements are proved in Sections 3, 4, and 6.

---

## Parent-facing reusable statement

> **G987 verdict.**  The high-omega top conductor family does not admit the requested direct one-count Bourgain--Garaev factor-block closure.  There is a new theorem-side obstruction: Bourgain's arbitrary-modulus multilinear lemma itself forces `k(gamma) gamma>=1`, by testing it on short initial intervals at prime modulus.  On M2, after reciprocity and fixing the physical semiprime modulus `u=s p1 p2`, the conductor has exponent `a=1/(2 beta)` and the whole material interval has exponent `b=1-a`.  If all B2 sets come from conductor blocks, their required total exponent is at least one while the conductor volume is `<u`; contradiction.  If `h` supplies one set, the remaining volume inequalities force `gamma=b` and `k b=1`, which occurs only at the formal endpoint pairs `(beta,k)=(4/7,8),(7/12,7)`; every fixed interior beta-cell has a strict gap, and the endpoints are merely saturated with no entropy slack.  The primary Bourgain--Garaev paper does bypass raw factor size by Holder-amplifying subpower prime factors into large reciprocal sumsets, so G926's earlier raw-block reading is corrected; however that is no longer a direct one-count factor-block embedding and the paper itself needs a separate Case 2 for low factor entropy.  Those low-entropy shapes are not sparse: uniformly under polynomial-size coprimality exclusions, there are `>>X/loglog X` squarefree high-omega conductors `r=p m` in `[X,2X]` with one giant prime and `m<X^eta`, so no fixed `L^{-delta}` deletion by counting is possible.  The next theorem must therefore be a direct semiprime/composite-modulus Möbius reciprocal estimate (G988), or a genuinely coherent amplified/Case-2 theorem carrying the exact M2 physical coefficient.  M2 and binary Goldbach remain open.
