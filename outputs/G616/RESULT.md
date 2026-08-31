# G616 RESULT — direct shifted-level double-Kloosterman / two-Kuznetsov attack

Date: 2026-08-31  
Durable child: `goldbach-g616-260831`  
Logical session: `s_6f15146c22b70b92e1bfe075`

## Executive verdict

**PARTIAL POSITIVE COMPONENT REDUCTION + NEGATIVE CERTIFICATE FOR CURRENT TWO-KUZNETSOV / SPECTRAL-RECIPROCITY ATTACHMENTS. The primitive far I30 core remains OPEN. Goldbach remains OPEN.**

Start from the hostile-certified Route252 primitive far core and the parent-checked Route269 identity. Put

\[
a=l_1m_1,\qquad b=l_2m_2,\qquad d=a-b,
\]
with

\[
l_i,m_i\asymp P^{1/2},\qquad a,b\asymp P,\qquad (a,b)=1,
\]
and fixed far-product gap

\[
|d|>P^{3/4-\eta}.
\]
After the already-certified completion in the transformed modulus, the primitive contribution has the kernel

\[
\frac{P}{ab}\sum_{|k|\ll P^{1+o(1)}}
W_{a,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{0.1}
\]
where the original balanced factorization coefficient

\[
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}
\]
is retained. The starting Route252 object is already a positive second moment; **no physical Möbius/`kappa` sign is credited after this point**.

The natural normalized size of the complete primitive far family is

\[
P^{3+o(1)},
\]
while a sufficient bound is

\[
P^{11/4-\delta+o(1)}.
\]
Thus a family gain only slightly larger than `P^(1/4)` is still the right target.

G616 proves three further unconditional component reductions before testing spectral machinery.

1. **Short/sparse dual-frequency deletion.** For any selected dual-frequency set `K` of cardinality
   \[
   |\mathcal K|\le P^{3/4-\eta},
   \]
   its complete primitive contribution is
   \[
   \boxed{\ll P^{11/4-\eta+o(1)}}.
   \tag{0.2}
   \]
   Consequently the hard core may impose, after a smooth dyadic partition,
   \[
   \boxed{|k|>P^{3/4-\eta}}.
   \tag{0.3}
   \]
   This is the frequency-side analogue of Route252's close-product deletion.

2. **Numerator-gcd layers are summably harmless, and large layers are already deleted.** Put
   \[
   h_a=(A,a),\qquad h_b=(A,b),\qquad H_A=h_ah_b.
   \]
   Since `(a,b)=1`, also `(h_a,h_b)=1`. The exact dyadic gcd layer satisfies
   \[
   \boxed{\mathcal M(H_A)\ll P^{3+o(1)}H_A^{-1}.}
   \tag{0.4}
   \]
   Hence every fixed-margin layer
   \[
   \boxed{H_A\ge P^{1/4+\eta}}
   \tag{0.5}
   \]
   is already below `P^(11/4-eta+o(1))`. The remaining hard core may assume
   \[
   (A,a)(A,b)\le P^{1/4+o(1)}.
   \tag{0.6}
   \]

3. **Large material-frequency gcd is sparse.** Since the number of divisors of the fixed polynomial-size numerator `A` is `P^{o(1)}`, the set
   \[
   \{\,|k|\ll P:(A,k)\ge P^{1/4+\eta}\,\}
   \]
   has cardinality at most `P^(3/4-eta+o(1))`. By (0.2) it is already negligible. Thus a future hard theorem may also impose
   \[
   \boxed{(A,k)\le P^{1/4+o(1)}}.
   \tag{0.7}
   \]

These reductions do not close the far core, but they remove three nuisance sectors from any future two-level theorem.

After these trims, I tested literal two-level Kuznetsov, a delta-symbol separation of the level shift, Poisson in `b`, `d`, and `k`, current spectral reciprocity, and the strongest directly relevant fixed/common-modulus product-of-Kloosterman inputs. No audited current theorem gives the required `P^(1/4+delta)` gain while preserving the additive level relation `b+d`, the common reciprocal `A\bar d`, material `k`, and the original balanced factorization coefficient.

The clean surviving theorem target is therefore a **shifted-level Kuznetsov energy theorem** on the trimmed core. If

\[
\mathcal C_{d,k}
=
\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{0.8}
\]
then either

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|
\ll P^{15/4-\delta+o(1)}
}
\tag{0.9}
\]
(or, after multiplying by `P/(ab)=P^(-1+o(1))`, the target `P^(11/4-delta)`), or the stronger energy estimate

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}
}
\tag{0.10}
\]
would suffice. Route269/G601 already show that the literal `b_1=b_2` energy diagonal is only `P^(5+o(1))`, so (0.10) is **not blocked by a diagonal wall**. A genuinely new two-level trace formula remains plausible; it is simply not contained in the current audited black boxes.

---

## 1. Exact starting packet and normalization

Route252 gives the hostile-certified close-product deletion and the primitive double-Kloosterman transform. Route269 gives the parent-checked common-reciprocal identity.

On the primitive face

\[
(a,b)=1,
\qquad d=a-b,
\]
one has

\[
(d,b(b+d))=1
\tag{1.1}
\]
and

\[
\boxed{
S(-A,k\bar b;b+d)S(A,k\bar a;b)
=
S(A\bar d,k;b+d)S(A\bar d,k;b).
}
\tag{1.2}
\]
Equivalently,

\[
\boxed{
S(Ad,k;b(b+d))
=
S(A\bar d,k;b)S(A\bar d,k;b+d).
}
\tag{1.3}
\]

G616's finite checker independently reverified (1.2) on 4,711 coprime tuples, with maximum numerical discrepancy below `3e-14`.

The complete unnormalized hard family contains:

- `P^(2+o(1))` balanced product-pair representations `(a,b)`;
- `P^(1+o(1))` dual frequencies `k`;
- product Weil scale `P^(1+o(1))`;
- Poisson/completion factor
  \[
  P/(ab)=P^{-1+o(1)}.
  \]

Therefore the normalized natural size is

\[
P^2\cdot P\cdot P\cdot P^{-1}=P^{3+o(1)}.
\tag{1.4}
\]

The inherited target is

\[
P^{11/4-\delta+o(1)}.
\tag{1.5}
\]

No theorem below is permitted to regain a Möbius or selector sign that has already been squared away in the Route252 positive second moment.

---

## 2. New lemma: arbitrary sparse `k` sets are harmless

A pointwise use of Weil must retain numerator gcds. For one level `c` equal to `a` or `b`, since `d` is a unit modulo `c`,

\[
(A\bar d,k,c)=(A,k,c).
\]
Put

\[
D_k=(A,k).
\]
Then

\[
|S(A\bar d,k;a)|
\ll a^{1/2+o(1)}(D_k,a)^{1/2},
\tag{2.1}
\]
and similarly for `b`.

The gcd weights average cheaply over the already-present product values. Indeed

\[
(D,a)^{1/2}
\le
\sum_{e\mid(D,a)}e^{1/2},
\]
so, for `a\asymp P`,

\[
\begin{aligned}
\sum_{a\asymp P}(D,a)^{1/2}
&\le
\sum_{e\mid D}e^{1/2}
\left(\frac{P}{e}+1\right)\\
&\ll
P\sigma_{-1/2}(D)+
\sum_{\substack{e\mid D\\e\le 2P}}e^{1/2}\\
&\ll P^{1+o(1)},
\end{aligned}
\tag{2.2}
\]
uniformly for the fixed polynomial-size material numerator `A`. The balanced representation multiplicity of one product value is `P^{o(1)}`, so it is harmless in (2.2).

Enlarging the coprime/far pair set only for this absolute estimate and using (2.2) twice gives, for every fixed `k`,

\[
\sum_{a,b}^{\rm balanced}
|S(A\bar d,k;a)S(A\bar d,k;b)|
\ll P^{3+o(1)}.
\tag{2.3}
\]
After the factor `P/(ab)=P^{-1+o(1)}`, one frequency costs only

\[
P^{2+o(1)}.
\tag{2.4}
\]

### Proposition G616.A — sparse-frequency deletion

For any set `\mathcal K` of legal material dual frequencies,

\[
\boxed{
\mathcal M_{\mathcal K}
\ll P^{2+o(1)}|\mathcal K|.
}
\tag{2.5}
\]

Hence

\[
|\mathcal K|\le P^{3/4-\eta}
\quad\Longrightarrow\quad
\mathcal M_{\mathcal K}\ll P^{11/4-\eta+o(1)}.
\tag{2.6}
\]

This is a proved component lemma. In particular `|k|<=P^(3/4-eta)` is deleted, and more generally **any exceptional frequency set** of that cardinality may be removed before invoking a future two-level theorem.

This deletion is independent of the sign of the coefficients and does not spend a physical Möbius sign.

---

## 3. Exact zero frequency

At `k=0`,

\[
S(m,0;c)=c_c(m)
\]
is the Ramanujan sum. Since multiplication of the first argument by the unit `\bar d` does not change its gcd with `c`,

\[
\boxed{
S(A\bar d,0;c)=c_c(A).
}
\tag{3.1}
\]

G616's finite checker verified (3.1) in 6,622 cases.

The `k=0` slice is already contained in Proposition G616.A, so no separate zero-frequency theorem is required here. The point of (3.1) is bookkeeping: the completed dual zero mode is not a mysterious extra spectral component and cannot be used later as a source of oscillation.

---

## 4. New lemma: numerator gcd layers have an exact `H_A^{-1}` saving

Set

\[
h_a=(A,a),\qquad h_b=(A,b),\qquad H_A=h_ah_b.
\]
Since `(a,b)=1`,

\[
(h_a,h_b)=1.
\tag{4.1}
\]

For the product of the two Weil bounds,

\[
|S(A\bar d,k;a)S(A\bar d,k;b)|
\ll
P^{1+o(1)}
\sqrt{(k,h_a)(k,h_b)}.
\tag{4.2}
\]
By (4.1),

\[
(k,h_a)(k,h_b)=(k,H_A),
\]
so

\[
|S_1S_2|\ll P^{1+o(1)}\sqrt{(k,H_A)}.
\tag{4.3}
\]

For `K\asymp P`, the elementary divisor majorant gives

\[
\begin{aligned}
\sum_{1\le k\le K}\sqrt{(k,H_A)}
&\le
\sum_{e\mid H_A}\sqrt e\left(\frac Ke+1\right)\\
&\le
K\sigma_{-1/2}(H_A)+\sigma_{1/2}(H_A)\\
&\ll P^{1+o(1)},
\end{aligned}
\tag{4.4}
\]
because `H_A<=ab=P^(2+o(1))`. The finite checker separately verifies this divisor majorant over a diagnostic range.

On a fixed exact gcd layer `(h_a,h_b)`, there are at most

\[
P^{2+o(1)}(h_ah_b)^{-1}
=P^{2+o(1)}H_A^{-1}
\tag{4.5}
\]
balanced product pairs: `h_a|a`, `h_b|b`, and each product value has only divisor-subpower many balanced representations.

Combining (4.3)--(4.5) and the `P/(ab)=P^(-1+o(1))` completion factor gives

\[
\boxed{
\mathcal M(H_A)\ll P^{3+o(1)}H_A^{-1}.
}
\tag{4.6}
\]

The number of possible gcd layers is divisor-subpower because they divide the fixed polynomial-size numerator `A`. Therefore every fixed-margin union

\[
H_A\ge P^{1/4+\eta}
\]
obeys

\[
\boxed{
\mathcal M_{H_A\ge P^{1/4+\eta}}
\ll P^{11/4-\eta+o(1)}.
}
\tag{4.7}
\]

This is a second proved component reduction.

It also shows that retaining the nonprimitive material numerator costs no hidden polynomial factor at the natural `P^3` scale. A future theorem may focus on

\[
(A,a)(A,b)\le P^{1/4+o(1)}.
\tag{4.8}
\]

---

## 5. Large `(A,k)` frequencies form a sparse exceptional set

Let

\[
T=P^{1/4+\eta}.
\]
The set of legal `|k|\ll P` with `(A,k)>=T` satisfies

\[
\begin{aligned}
\#\{k:(A,k)\ge T\}
&\le
\sum_{\substack{t\mid A\\t\ge T}}
\#\{k:t\mid k\}\\
&\ll
\sum_{\substack{t\mid A\\t\ge T}}\frac Pt+P^{o(1)}\\
&\ll P^{3/4-\eta+o(1)}.
\end{aligned}
\tag{5.1}
\]

By Proposition G616.A this entire set is already negligible at the required scale. Hence the hard theorem may also assume

\[
\boxed{(A,k)\le P^{1/4+o(1)}}.
\tag{5.2}
\]

This is useful because current complete-Kloosterman theorems often deteriorate on nonprimitive argument layers; those large layers need not be carried into the core theorem.

---

## 6. A symmetric sparse-shift observation

Route252 deleted the **small-magnitude** difference sector

\[
0<|d|\le P^{3/4-\eta}
\]
by counting close product values.

The same counting has a slightly more flexible formulation. If `\mathcal D` is *any* selected set of differences of cardinality at most `P^(3/4-eta)`, then for fixed `d` there are only `P^(1+o(1))` product pairs `a=b+d`; summing the full `k` family with the gcd-averaged Weil bound gives normalized cost `P^(2+o(1))` per `d`. Thus

\[
\boxed{
\mathcal M_{d\in\mathcal D}\ll P^{2+o(1)}|\mathcal D|.
}
\tag{6.1}
\]

So a future two-level theorem is allowed to have an arbitrary exceptional shift set of size at most `P^(3/4-eta)` without threatening the I30 target.

This is not a new improvement in the magnitude threshold of Route252; it is a useful robustness statement for spectral exceptional sets.

---

## 7. Why complete `k`-energy gives no free saving

For fixed modulus `c` and first argument `u`, exact Fourier orthogonality gives

\[
\boxed{
\sum_{k\bmod c}|S(u,k;c)|^2=c\phi(c).
}
\tag{7.1}
\]
The G616 checker verified (7.1) numerically for all tested moduli up to 31.

Thus coefficient-blind Cauchy/Parseval in the material `k` variable is exactly at the natural complete-Kloosterman energy scale. Applying it separately to the two shifted factors does not create the missing quarter-power.

There is also an exact complete Fourier identity. For `(z,c)=1`,

\[
\boxed{
\sum_{k\bmod c}S(u,k;c)e_c(-kz)
=c\,e_c(u\bar z).
}
\tag{7.2}
\]
The checker verified (7.2) in 1,837 cases.

Consequently completing/Poissoning the `k` variable merely returns a reciprocal phase. At the full lcm `c=b(b+d)`, the dual length of the physical `k` interval is again of order `c/P\asymp P`. This is a self-duality/cycle, not an independent family gain.

Classification: **proved exact algebraic no-free-lunch for coefficient-blind `k` Parseval/completion.**

---

## 8. Literal one-Kuznetsov attachment remains one-sided

Assing--Blomer--Li's primary Theorem `thm-dr` is a Kuznetsov/spectral-large-sieve estimate for one Kloosterman-fraction family. Its source explicitly allows a cusp parameter and an arithmetic progression condition, but there is still one spectralized modulus family at a time.

Under Route269, for fixed `(d,k)` one of the factors can be put into the ABL reciprocal coordinate with `r=d` and modulus `b`. This is a genuine theorem-interface match for **one** factor.

The second factor

\[
S(A\bar d,k;b+d)
\tag{8.1}
\]
remains an oscillatory coefficient depending on the shifted modulus. It cannot be absorbed into the smooth ABL weight: its variation is arithmetic at unit scale, not controlled by the source derivative hypotheses.

Bounding (8.1) by Weil before the spectral step destroys the cross-level correlation that must supply the missing saving. G601's source-level calibration already shows that the resulting ABL `sqrt(d)` branch is too large in the far sector.

Therefore:

\[
\boxed{\text{one ordinary Kuznetsov sees one level, not the shifted pair }b,b+d.}
\]

This remains a no-go for the **existing one-factor theorem**, not for a future two-level trace formula.

---

## 9. Direct two-Kuznetsov attempt: the shift detector recreates an auxiliary level

To apply two independent Kuznetsov formulas one would first separate the two moduli. Introduce independent variables

\[
c_1=b,\qquad c_2=b+d
\]
and impose

\[
c_2-c_1=d.
\tag{9.1}
\]

A complete additive detector modulo `Q>4P` writes this exact condition as

\[
1_{c_2-c_1=d}
=
\frac1Q\sum_{r\bmod Q}
e_Q(r(c_2-c_1-d)).
\tag{9.2}
\]
But then the two would-be Kuznetsov modulus sums carry twists

\[
e_Q(-rc_1),\qquad e_Q(rc_2).
\tag{9.3}
\]
These are not ordinary dyadically smooth modulus weights. Resolving (9.3) into residue classes introduces level/progression modulus `Q`, rather than yielding two independent level-one formulas.

A circle/delta-symbol decomposition lowers the auxiliary modulus from `Q\asymp P` to a family roughly up to the square-root conductor, but does not remove this issue. Each separated modulus sum is then a Kuznetsov problem with an auxiliary arithmetic level depending on the delta modulus. The available ABL theorem has an explicit progression-level factor (its displayed bound begins with `q^(3/2)` outside the spectral quantity), and no printed theorem combines **two** such spectra while recovering cancellation in the common delta family.

The important point is structural:

\[
\boxed{
\text{delta-symbol separation exchanges the additive link }c_2-c_1=d
\text{ for a new common conductor; it does not make the two levels independent for free.}
}
\tag{9.4}
\]

No source-legal chain from the standard delta symbol plus two currently printed Kuznetsov large sieves to (0.9) or (0.10) was found.

Classification: **negative theorem-interface result for the literal standard two-Kuznetsov construction; not an impossibility theorem for a bespoke relative trace formula.**

---

## 10. Poisson in `b` or `d` does not expose a fixed periodic family

### 10.1 Poisson in `b`

For fixed `d`, both Kloosterman moduli

\[
b,\qquad b+d
\]
change with `b`. Their residue groups and inverse maps therefore change with the summation variable. There is no fixed modulus with respect to which ordinary discrete Poisson in `b` applies.

Compressing by CRT does not fix this. It gives

\[
S(Ad,k;b(b+d)),
\]
whose modulus is the quadratic polynomial

\[
b^2+db.
\tag{10.1}
\]
The support is a sparse quadratic set in a `P^2`-scale modulus interval.

### 10.2 Poisson in `d`

For fixed `b`, the first factor

\[
S(A\bar d,k;b)
\]
is periodic in `d` modulo `b`, but the second modulus itself is `b+d`. Treating the second factor as a coefficient again gives an arithmetic unit-scale weight outside ordinary smooth Poisson.

### 10.3 Completing to a common modulus

The least common modulus of the primitive shifted levels is exactly

\[
b(b+d),
\]
and completion to it recreates (1.3). Thus the most direct common-period construction cycles back to the sparse quadratic-level formulation rather than decoupling it.

These are algebraic interface observations. They leave open a genuinely new Poisson-plus-trace-formula mechanism tailored to a moving modulus.

---

## 11. Blomer--Risager--Shparlinski: full modulus interval, wrong selector

BRS define

\[
\mathcal K(M,N;X)
=
\sum_m\sum_n
\left|\sum_{c\le X}S(m,n;c)\right|
\]
and prove

\[
\mathcal K(M,N;X)
\ll
\left(MNX+(MN)^{2/3}X^{7/6}\right)(MNX)^{o(1)}.
\tag{11.1}
\]
Their second moment is likewise over the **full initial modulus interval**:

\[
\sum_{n\asymp N}
\left|\sum_{c\le X}S(n,1;c)\right|^2
\ll
\left(NX^2+N^{1/3}X^{7/3}\right)(NX)^{o(1)}.
\tag{11.2}
\]
The source notes that a smooth ordinary weight in `c` removes the sharp-cutoff secondary term.

G616 needs the sparse selector

\[
c=b(b+d),
\tag{11.3}
\]
or, equivalently, the linked pair `b,b+d`. The BRS theorem has no arbitrary oscillatory/sparse modulus coefficient in place of the full/smooth `c` interval. Enlarging (11.3) to all `c` is not a valid positivity step for an oscillatory sum.

**Verdict: no direct BRS attachment.**

---

## 12. Pascadi / Blomer--Pascadi: fixed modulus remains quantitatively wrong

The common-reciprocal reformulation does not change the fixed-lcm geometry already exposed by G582.

For

\[
c=ab\asymp P^2,
\]
freezing one balanced pair leaves one `k` interval of length `P` and only a divisor-subpower family of first arguments. Thus the correct fixed-`c` comparison is the extreme unequal geometry

\[
(M,N)=(P,1),
\]
not a fictitious `P x P` argument box.

Direct substitution in Pascadi's current factorable-modulus theorem, in its most favorable balanced factorization model `d=f=P`, gives

\[
P^{7/3+o(1)},
\]
whereas direct fixed-`c` Weil is only

\[
P^{2+o(1)}.
\]

Blomer--Pascadi's current all-moduli fixed-`c` theorem gives

\[
P^{39/16+o(1)},
\]
again worse than direct Weil.

Pascadi's modulus-average corollary is genuinely stronger when all moduli share a **fixed common divisor** `q`; G616's useful factors `b` and `b+d` move with the summand. Freezing one of them makes the theorem legal but removes the shifted-level family whose cancellation is required.

**Verdict: no quarter-power family gain from current fixed/factorable-modulus theorems.**

These are literature-dependent exact substitutions, not lower bounds on the actual G616 correlation.

---

## 13. Fixed-common-modulus product theorems do not match two coprime levels

### 13.1 Kerr--Shparlinski--Wu--Xi

Their Section 4.2 studies the normalized Fourier transform

\[
T(x,y,z;q)
=
\frac1q\sum_{t\bmod q}
K_q(x,t)K_q(y,t)e_q(-zt)
\tag{13.1}
\]
of a product of two Kloosterman sums at **one fixed common modulus `q`**, and proves a square-root-type bound with explicit gcd factors.

G616 has two coprime moduli `b` and `b+d`. CRT does combine them, but it combines the product into **one** Kloosterman sum modulo `b(b+d)` as in (1.3); it does not convert the two factors into a product at one common modulus of the form (13.1).

### 13.2 Milićević--Robinson--Shupe, August 2026

Their current theorem treats complete sums of products of additively shifted normalized Kloosterman sums at one fixed odd high prime-power modulus

\[
q=p^n.
\]
The main bound gains roughly a power controlled by the shift-alignment invariant `Delta*`.

On the G616 primitive core,

\[
(b,b+d)=1
\]
with both levels `>1`. They therefore cannot simultaneously be powers of the same prime. Again CRT produces a single composite-modulus Kloosterman sum, not a same-prime-power product.

Thus the very recent product theorem is a genuine thematic near-match but a literal modulus mismatch.

**Verdict: no direct modern product-of-Kloosterman input currently reaches (0.9).**

---

## 14. Spectral reciprocity: current formulas start from an automorphic moment, not a shifted-level kernel

G616 directly inspected Yang's 2026 *Symmetric Spectral Reciprocity for GL(2) and Uniform Subconvexity*. Its main theorem is an identity between weighted fourth moments of automorphic `L`-functions attached to a fixed automorphic datum, with explicit residual/geometric correction terms. Its amplified applications produce special **square-level conductors** on the dual automorphic side.

This is not a theorem for a raw geometric family

\[
S(A\bar d,k;b)S(A\bar d,k;b+d).
\]
To invoke the reciprocity formula positively, one would first have to construct an automorphic moment whose geometric side is exactly the G616 shifted-level packet, including:

- additive level relation `b+d`;
- common reciprocal `A\bar d`;
- material `k`;
- balanced product weights `b=l_2m_2`, `b+d=l_1m_1`;
- fixed adversarial target normalization.

No such identification is supplied by the source. Producing it is essentially a new relative-trace-formula construction, not a black-box application of spectral reciprocity.

The source's square-level phenomenon also differs algebraically from the G616 linked coprime levels: it creates multiplicative square conductors, not an additive pair `b,b+d`.

**Verdict: current symmetric spectral reciprocity is not a direct attachment.**

---

## 15. Why the original balanced factorization should not be compressed away

One may define a product coefficient

\[
\gamma_b=\sum_{l_2m_2=b}\alpha_{l_2}\beta_{m_2},
\]
and similarly for `b+d`. Pointwise this is only divisor-subpower. Such a compression is harmless for the elementary deletions above.

It is **not** harmless when formulating the missing theorem. The whole point of I30 is to gain beyond coefficient-blind second-moment scale; the two internal balanced factorizations are the only remaining structured averaging variables. A future theorem should therefore retain

\[
\Gamma_{b+d,b}
=
\sum_{\substack{l_1m_1=b+d\\l_2m_2=b}}
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}
\tag{15.1}
\]
with the inherited internal-gcd restrictions, rather than replace it by an arbitrary `|Gamma|<=P^o` sequence before the decisive analytic step.

This is especially important for a two-Kuznetsov attempt: after two spectral transforms, the factorized coefficient may become a pair of Hecke-type bilinear forms, whereas an arbitrary compressed `Gamma` has no such structure.

G616 does **not** prove that this structure yields a saving; it records it as a theorem-design requirement.

---

## 16. Refined hard core after G616

Combining hostile-certified Route252/Route269 with the new elementary deletions, a successor theorem may restrict to the following genuinely hard packet, up to fixed-margin `P^{o(1)}` collars:

\[
\boxed{
\begin{gathered}
l_i,m_i\asymp P^{1/2},\qquad
(l_i,m_i)\le P^{1/8+o(1)},\\
a=l_1m_1,\quad b=l_2m_2,\quad (a,b)=1,\\
d=a-b,\qquad |d|>P^{3/4-\eta},\\
|k|>P^{3/4-\eta},\\
(A,a)(A,b)\le P^{1/4+o(1)},\\
(A,k)\le P^{1/4+o(1)},\\
S(A\bar d,k;b+d)S(A\bar d,k;b).
\end{gathered}}
\tag{16.1}
\]

Moreover a future theorem may discard arbitrary exceptional `d`-sets or `k`-sets of cardinality at most `P^(3/4-eta)` by the elementary sparse-family bounds.

This is a materially narrower target than Route269's raw shifted-level formulation.

---

## 17. Weakest useful new theorem

Define `C_{d,k}` by (0.8), but restrict the inner sum to the trimmed packet (16.1), preserving the original two balanced factorizations and all physical one-count conditions inherited from Route252.

A sufficient new theorem is:

### Shifted-level two-Kuznetsov theorem target

For some fixed `delta>0`, uniformly in the legal fixed adversarial numerator and smooth localizers,

\[
\boxed{
\sum_{\substack{|d|>P^{3/4-\eta}\\
|k|>P^{3/4-\eta}}}
|\mathcal C_{d,k}|
\ll P^{15/4-\delta+o(1)}.
}
\tag{17.1}
\]

Only a `P^(1/4+delta)` gain over the natural unnormalized `P^4` family is required.

An analytically stronger but often more trace-formula-friendly sufficient statement is

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{17.2}
\]

The raw four-Kloosterman energy scale is `P^(6+o(1))`, so (17.2) asks for a `P^(1/2+2delta)` energy saving. Its exact same-`b` diagonal is only `P^(5+o(1))`, already smaller than the target. Therefore the desired estimate is genuinely an **off-diagonal two-level spectral correlation problem**, not a diagonal-renormalization problem.

A future bespoke two-Kuznetsov/relative-trace-formula construction has room to succeed here. G616's negative conclusion is only that none of the directly audited current theorems proves (17.1) or (17.2).

---

## 18. Classification ledger

| Claim | G616 status |
|---|---|
| Route252 close-product deletion / primitive transform | **hostile-certified project input** |
| Route269 common-reciprocal identity | **parent-checked input; independently finite-rechecked** |
| sparse `k`-set bound `P^(2+o(1)) |K|` | **PROVED LEMMA** |
| delete `|k|<=P^(3/4-eta)` | **PROVED COMPONENT REDUCTION** |
| exact `k=0` Ramanujan identity | **PROVED exact algebra** |
| numerator-gcd layer `P^(3+o(1))/H_A` | **PROVED LEMMA** |
| delete `(A,a)(A,b)>=P^(1/4+eta)` | **PROVED COMPONENT REDUCTION** |
| delete `(A,k)>=P^(1/4+eta)` by sparse-frequency count | **PROVED COMPONENT REDUCTION** |
| arbitrary sparse `d` exceptional set of size `<=P^(3/4-eta)` harmless | **PROVED counting refinement** |
| complete `k` Parseval gives a new gain | **NO; exact critical identity** |
| complete `k` Fourier decouples the family | **NO; returns reciprocal phase** |
| one ABL Kuznetsov controls both shifted levels | **NO** |
| standard delta + two current Kuznetsov theorems proves target | **NO SOURCE-LEGAL CHAIN FOUND** |
| Poisson in `b` or `d` creates fixed-period family | **NO in the literal formulation** |
| BRS full-modulus theorem accepts `c=b(b+d)` selector | **NO** |
| Pascadi / Blomer-Pascadi fixed-modulus theorems beat direct Weil in actual `(P,1)` geometry | **NO** |
| KSWX fixed-common-modulus product theorem attaches | **NO: two different levels** |
| Milićević--Robinson--Shupe 2026 attaches | **NO: one fixed prime-power modulus required** |
| Yang 2026 spectral reciprocity directly transforms G616 kernel | **NO: automorphic-moment interface missing** |
| energy diagonal blocks a future two-level theorem | **NO; diagonal lies below target** |
| unconditional full primitive-far deletion | **NOT PROVED / OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 19. Primary-source ledger

Primary/source files directly inspected and preserved under `outputs/G616/sources/`:

1. Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, source file `assing_blomer_li_2005.13915.tex`, especially `thm-dr` and its Kuznetsov/spectral-large-sieve proof discussion. SHA-256:
   `d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`.
2. Valentin Blomer, Morten S. Risager, Igor E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, source file `blomer_risager_shparlinski_2411.17823.tex`, Theorem `Triple Sum` and second moment. SHA-256:
   `5685a5fcd90f180e36f7270f23b3e79213e73a6b3812ab9c92d488b0193e59f1`.
3. Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, source file `pascadi_2511.08445_main.tex`, Theorem `MN-bilinear-forms-composite` and Corollary `MN-bilinear-forms-avg-c`. SHA-256:
   `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.
4. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, source file `blomer_pascadi_2607.24311_main.tex`, general bilinear theorem. SHA-256:
   `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.
5. Bryce Kerr, Igor Shparlinski, Xiaosheng Wu, Ping Xi, *Bilinear forms with Kloosterman sums*, source text `kerr_shparlinski_wu_xi2023.txt`, especially Section 4.2/Lemma 4.1 on a Fourier transform of a product at one fixed modulus. SHA-256:
   `6c44443429a14916b24bc535d9c46120ac08f86abd78f4311e00e26c9120d446`.
6. Djordje Milićević, Catherine Robinson, Chloe Shupe, *Sums of products of Kloosterman sums to prime power moduli*, August 2026 source `milicevic_robinson_shupe_2608.21346.tex`, main theorem. SHA-256:
   `a9e512b5b7964085bb3ee31008779c0963cd5d6f295a2b5cc357d20854dbdc63`.
7. Liyang Yang, *Symmetric Spectral Reciprocity for GL(2) and Uniform Subconvexity*, source `yang_2607.04476_ScP_for_GL_2.tex`, main symmetric spectral reciprocity and square-level discussion. SHA-256:
   `c56ea5cf50555d5eeb4a67dd7a2c1532fa92fc571bfdb6f4c5c513bf4a0be0c2`.

The complete project/source hash list is in `SOURCE_MANIFEST.txt`.

No withdrawn/corrected theorem was used positively. In fact no external theorem is used to claim the new positive G616 component reductions; they are elementary consequences of Weil, divisor counting, and the already-certified Route252 normalization.

---

## 20. Reproducibility

`outputs/G616/checker.py` verifies:

- 4,711 common-reciprocal double-Kloosterman identities, maximum error `<3e-14`;
- 6,622 `k=0` Ramanujan identities;
- 1,837 complete-`k` Fourier identities;
- exact complete-`k` Parseval identities;
- the divisor majorant for `sum sqrt((k,H))` on a finite diagnostic range;
- exact exponent thresholds `3/4`, `1/4`, the `P^(1/2)` energy deficit, and the Pascadi/BP fixed-modulus calibrations.

Final line:

`ALL G616 CHECKS PASSED`

These finite checks are diagnostic only. The infinite component lemmas are proved by the displayed divisor/counting arguments.

No target averaging is used. No Lean/lake command was run. No push was performed. All G616-owned writes are under `outputs/G616`.

---

## Final bottom line

G616 does **not** obtain the missing I30 quarter-power from existing two-Kuznetsov, spectral reciprocity, Poisson, or modern product-of-Kloosterman theorems.

It does make the remaining theorem materially cleaner. Besides Route252's far shift condition, one may now impose

\[
|k|>P^{3/4-\eta},
\qquad
(A,a)(A,b)\le P^{1/4+o(1)},
\qquad
(A,k)\le P^{1/4+o(1)},
\]
while discarding arbitrary sparse exceptional `d` or `k` families of size at most `P^(3/4-eta)`.

The surviving object is a genuinely two-level off-diagonal correlation

\[
S(A\bar d,k;b)S(A\bar d,k;b+d)
\]
with original balanced factorizations retained. Its energy diagonal is already subcritical, so a bespoke shifted-level Kuznetsov/relative-trace-formula theorem saving only a little more than one quarter of a `P`-power remains a credible sharply stated target.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
