# G103 RESULT — Route059 least-prime split is a real localization, but not a parity break

Date: 2026-08-30
Task: adversarial non-circularity audit of Route059

## Decision

**Route059 contains one genuine structural gain and one genuine new sign observation, but it does not yet contain new parity-breaking analytic information.**

The granted rough-composite identity

\[
P^-(m)>\alpha=N^\eta,\quad m\text{ squarefree composite}
\Longrightarrow W_{\rm high,\alpha}(m)=0
\]

is a real support localization. After writing a surviving complement canonically as

\[
m=pr,\qquad p=P^-(m)\le \alpha,
\]

the least-prime split also exposes an exact pointwise sign on the upper range

\[
\boxed{\sqrt\alpha\le p\le\alpha\quad\Longrightarrow\quad
W_{\rm high,\alpha}(m)<0.}
\]

However this sign is **the wrong sign for a contradiction**, and the corresponding physical sector can be as large as \(\Omega_\eta(N)\) on infinitely many even targets. It cannot be deleted, treated as `o(N/log N)`, or paid for out of the Route008 \(N/\log N\) reserve.

Below \(\sqrt\alpha\), least prime alone does not determine the sign: the exact coefficient is a truncated Möbius divisor functional of the quotient. Continuing to split that functional is precisely Buchstab/linear-beta-sieve parity bookkeeping. If one finally recombines all least-prime cells through

\[
W_{\rm high}=-W_{\rm low}
\]

and invokes only the already-known total \(S_1\)/BV evaluation, one has reconstructed the original Goldbach convolution. That is the first classical tautological collapse.

A genuinely stronger continuation therefore needs **new distribution after the least-prime selector** (Chen switching) or **new bilinear/shifted Möbius cancellation** (Friedlander--Iwaniec / Huang--Li type). Ordinary \(S_1\)+BV alone supplies neither.

Goldbach remains open.

---

## 1. Exact coefficient after the least-prime split

Fix

\[
0<\eta<\frac12,\qquad \alpha=N^\eta.
\]

For squarefree \(m\), write

\[
W_{\rm low,\alpha}(m)
=-\sum_{\substack{d\mid m\\d\le\alpha}}\mu(d)\log d,
\qquad
W_{\rm high,\alpha}(m)
=-\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d.
\]

For every squarefree composite \(m\),

\[
W_{\rm high,\alpha}(m)=-W_{\rm low,\alpha}(m).
\tag{1}
\]

Now let \(m=pr\), where \(p=P^-(m)\le\alpha\). Every divisor of \(m\) is either \(e\mid r\) or \(pe\) with \(e\mid r\). Since \(\mu(pe)=-\mu(e)\), direct separation gives

\[
\boxed{
W_{\rm low,\alpha}(pr)
=
(\log p)
\sum_{\substack{e\mid r\\e\le\alpha/p}}\mu(e)
-
\sum_{\substack{e\mid r\\\alpha/p<e\le\alpha}}
\mu(e)\log e.
}
\tag{2}
\]

This is the exact coefficient geometry requested by Route059.

**Consequence.** The canonical factor \(p=P^-(m)\) does not by itself determine the sign. What remains is a truncated Möbius divisor functional of the quotient \(r\). Thus the least-prime factorization is not, by itself, a new estimate.

---

## 2. A genuine sign theorem: the top least-prime band is negative

There is nevertheless a nontrivial exact sign range.

### Proposition 2.1 — top-band sign

Let \(m\) be squarefree composite and \(p=P^-(m)\). If

\[
p\ge\sqrt\alpha,
\]

then

\[
\boxed{
W_{\rm low,\alpha}(m)
=
\sum_{\substack{\ell\mid m\\ \ell\text{ prime},\ \ell\le\alpha}}
\log\ell>0,
\qquad
W_{\rm high,\alpha}(m)<0.
}
\tag{3}
\]

### Proof

Any two nontrivial prime factors of \(m\) have product strictly larger than \(\alpha\): the second factor is \(>p\), and \(p\ge\sqrt\alpha\). Hence every divisor \(d\le\alpha\) is either \(1\) or a single prime factor \(\ell\le\alpha\). Since \(\mu(\ell)=-1\), (3) follows. For a composite \(m\), (1) then gives the high-side sign. ∎

Therefore the complete physical sector

\[
\mathcal B_{\rm top}(N)
=
\{m<N:\mu^2(m)=1,\ m\text{ composite},\
\sqrt\alpha\le P^-(m)\le\alpha\}
\]

satisfies

\[
S_{2,\rm top}(N)
:=\sum_{m\in\mathcal B_{\rm top}(N)}
\Lambda(N-m)W_{\rm high,\alpha}(m)
\le0
\tag{4}
\]

for every \(N\).

This answers part of G103's sign question positively: **some least-prime packets can be signed from algebra alone.** But the sign is negative, exactly the direction a hypothetical counterexample needs.

---

## 3. PNT stress theorem: that signed band can have order \(N\)

The top-band sign is not a cheap error term.

### Proposition 3.1 — varying-target lower bound

For every fixed \(0<\eta<1/2\), put

\[
u_0=\frac{5\eta}{8},\qquad
u_1=\frac{7\eta}{8},\qquad
I_\eta^{\rm top}
=\log\frac{1-5\eta/8}{1-7\eta/8}>0.
\]

Then

\[
\boxed{
\limsup_{\substack{N\to\infty\\N\ {
m even}}}
\frac{-S_{2,\rm top}(N)}{N}
\ge
\frac{I_\eta^{\rm top}}{120}>0.
}
\tag{5}
\]

In particular \(S_{2,\rm top}(N)\) is not uniformly \(o(N)\), hence certainly not uniformly \(o(N/\log N)\).

### Proof

For large \(X\), choose primes

\[
X^{\nu_0}<p<X^{\nu_1},
\qquad
\frac{0.18X}{p}<r<\frac{0.19X}{p},
\qquad
X<q<1.01X,
\]

and set

\[
N=pr+q.
\]

Then \(1.18X<N<1.20X\), and \(N\) is even. For sufficiently large \(X\),

\[
p>N^{\eta/2},\qquad p<N^\eta,
\]

while

\[
r>N^\eta
\]

because

\[
1-\nu_1-\eta=1-\frac{15\eta}{8}>0.
\]

Thus \(m=pr\) is a squarefree semiprime in the top band, and its exact high coefficient is

\[
W_{\rm high,\alpha}(pr)=-\log p.
\]

Also \(q>m\), so \((m,N)=1\) and every tuple is a genuine term of \(-S_{2,\rm top}(N)\) with weight \((\log p)(\log q)\).

Uniform PNT on the fixed-ratio \(r\)-intervals gives, with \(u_p=\log p/\log X\),

\[
\#\left\{r:\frac{0.18X}{p}<r<\frac{0.19X}{p}\right\}
=
(0.01+o(1))\frac{X}{p(1-u_p)\log X}.
\]

Hence PNT and partial summation give

\[
\sum_{X^{\nu_0}<p<X^{\nu_1}}
(\log p)\#\{r\}
=
(0.01 I_\eta^{\rm top}+o(1))X.
\]

Also

\[
\sum_{X<q<1.01X}\log q=(0.01+o(1))X.
\]

Therefore

\[
\sum_{\substack{1.18X<N<1.20X\\N\ {
m even}}}
(-S_{2,\rm top}(N))
\ge
(10^{-4}I_\eta^{\rm top}+o(1))X^2.
\]

The target interval contains at most \((0.01+o(1))X\) even integers, so one target has

\[
-S_{2,\rm top}(N)
\ge
(0.01I_\eta^{\rm top}+o(1))X
\ge
\left(\frac{I_\eta^{\rm top}}{120}+o(1)\right)N.
\]

Taking geometrically separated \(X\) makes the targets distinct. ∎

For Route059's suggested \(\eta=1/100\),

\[
\frac{I_{1/100}^{\rm top}}{120}
=2.0990\ldots\times10^{-5}.
\]

The constant is not the point. The order is: a completely signed least-prime sector can live on the **full \(N\)-scale**, while the Route008 counterexample reserve is only \(\asymp N/\log N\).

Because the matching low coefficient has the opposite sign and the same absolute value, excising this top band physically costs the same order on \(S_1\). Route056/G89/G91's price and centering warnings therefore remain fully active.

---

## 4. The first post-rough Buchstab layer is already large and negative

A useful special case of (2) is

\[
P^-(r)>\alpha.
\]

Then the only divisor \(e\mid r\) below \(\alpha\) is \(1\), so

\[
\boxed{
W_{\rm low,\alpha}(pr)=\log p,
\qquad
W_{\rm high,\alpha}(pr)=-\log p.
}
\tag{6}
\]

Thus the `zero alpha-small factor` composite layer is annihilated by Route059, but the very next layer — **exactly one alpha-small prime factor** — is a sign-definite negative physical packet.

A narrower PNT construction with \(p\asymp X^u\), \(0<u<\eta\), already gives infinitely many even \(N\) for which this one-small-factor layer has magnitude \(\gg N/\log N\). Allowing \(p\) to range over a fixed exponent interval below \(\eta\) restores the missing logarithm and gives \(\Omega_\eta(N)\), as in Proposition 3.1.

So the first surviving Buchstab layer is not a negligible remainder. It is a main-scale negative term.

---

## 5. Least prime alone does not determine the lower bands

The top-band sign does not extend to all \(p\le\alpha\).

At the finite normalization \(\alpha=10\):

\[
m=2\cdot11
\quad\Longrightarrow\quad
W_{\rm high}=-\log2,
\]

whereas

\[
m=2\cdot3\cdot5
\quad\Longrightarrow\quad
W_{\rm high}=+\log2.
\]

Both have least prime \(2\).

The second pattern is structural. If

\[
p<q<r\le\alpha,
\qquad
pq,pr\le\alpha<qr,
\]

and every further prime factor (if any) exceeds \(\alpha\), then the low divisors are

\[
1,p,q,r,pq,pr,
\]

so

\[
W_{\rm low}
=\log p+\log q+\log r-\log(pq)-\log(pr)
=-\log p,
\]

and therefore

\[
W_{\rm high}=+\log p.
\tag{7}
\]

Such fixed-power scale patterns exist for every \(\eta\). For instance exponents approximately

\[
\eta/10,\quad0.46\eta,\quad0.56\eta
\]

have the required product inequalities.

Hence a claim such as “the survivor has a sign determined by its least prime” is false. Below the top band, one must retain the full truncated Möbius/Buchstab cell geometry.

---

## 6. Exact point where the route becomes tautological

Let

\[
\mathcal C_\alpha(N)
=
\{m<N:m\text{ squarefree composite},\ P^-(m)\le\alpha\}.
\]

Route059 has already killed the squarefree composite sector with \(P^-(m)>\alpha\). For any partition

\[
\mathcal C_\alpha(N)=\bigsqcup_j\mathcal B_j
\]

based only on complement-side factor data, (1) gives the exact packet identity

\[
\boxed{
S_2[\mathcal B_j](N)=-S_1[\mathcal B_j](N).
}
\tag{8}
\]

The least-prime partition

\[
\mathcal B_p=\{m:P^-(m)=p\}
\]

is one such partition.

The **first classical tautological collapse** occurs when a proposed proof does the following:

1. use (8) on the complete surviving least-prime partition;
2. sum all \(p\)-packets back together;
3. invoke only the already-known total \(S_1\)/BV asymptotic.

At that moment the factor localization has been discarded and the proof has reconstructed the original low/high von Mangoldt identity. Equivalently, if every composite packet is canceled against its matching \(S_1\) packet, what remains is exactly the prime-complement Goldbach support. That is an identity, not a contradiction.

The centered version is no better. Route056/G91 already warns that a physical packet identity does not imply its centered discrepancy is zero. The restricted mean contains a shifted prime--Möbius correlation. Proving that restricted mean by silently replacing it with the whole Route006 mean is another form of the same circularity.

---

## 7. Why ordinary \(S_1\)/BV is insufficient

The low-divisor theorem controls sums after a divisor \(d\le\alpha\) has been turned into the ordinary prime progression

\[
n\equiv N\pmod d.
\]

After the least-prime selector, however, formula (2) carries additional quotient information:

- `p is the least prime`;
- roughness/order conditions on \(r\);
- truncated Möbius divisor sums of \(r\);
- in centered form, the reflected coefficient \(\mu(pr)=-\mu(r)\).

Ordinary BV is a theorem about prime distribution in residue classes. It does not give cancellation for that quotient-dependent parity weight.

This distinction is visible already in Huang--Li's primary source. Their low side \(S_1\) is treated with ordinary EH/BV-type prime progression information, whereas their high side \(S_2\) is treated under a **Möbius-twisted** distribution hypothesis

\[
EH_\mu:
\quad
\Lambda(n)\mu(N-n)
\text{ equidistributes in progressions}.
\]

They explicitly state that knowledge of the equidistribution of \(\Lambda(n)\mu(N-n)\) is what allows them to approach the difficult \(R_3\) term. Their theorem also records the strong warning that the full global relation

\[
\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)
\]

is equivalent to the Hardy--Littlewood Goldbach asymptotic. Thus simply promoting the missing packet correlation to a global `prime-Möbius is small` hypothesis would be almost exactly the desired theorem, not an explanation from BV.

---

## 8. Comparison with beta-sieve parity

For Route059's intended small fixed \(\eta\) (for example \(\eta=1/100\)), the obstruction is **not** that the ordinary lower beta sieve is numerically zero at the first roughness cutoff. After fixing a least prime \(p=N^{u+o(1)}\), a divisor \(d\mid r\) produces the prime progression modulus \(pd\). Classical BV therefore gives the quotient an effective level

\[
d\le N^{1/2-u-o(1)},
\]

so at the roughness cutoff \(z=\alpha=N^\eta\) the linear-sieve parameter is

\[
s_p=\frac{1/2-u}{\eta}+o(1).
\tag{11}
\]

For \(\eta=1/100\) and every \(u\le\eta\), one has \(s_p\ge49+o(1)\), far above the lower-sieve parity endpoint \(s=2\). Thus ordinary sieve technology has ample room to count many \(\alpha\)-rough quotients in the intended Route059 regime. (For larger \(\eta\), this numerical statement can fail; G103 does not use it there.)

But that does not solve G103. The counted one-small-factor quotient has a real nonzero main term and contributes negatively on the physical high side. Continuing the least-prime/Buchstab recursion creates alternating truncated Möbius cells, and the terminal distinction between prime and opposite-parity almost-prime content is the classical parity problem.

Wu's primary introduction makes the sharpness explicit: the ordinary linear-sieve upper and lower functions are attained by the two classes

\[
\Omega(n)\equiv1\pmod2,
\qquad
\Omega(n)\equiv0\pmod2.
\]

Friedlander--Iwaniec make the same point at the axiomatic level: a very strong classical remainder hypothesis `(R)` does not detect primes; they add a bilinear Möbius hypothesis `(B)`, whose cancellation comes from changes of sign of \(\mu(mn)\).

Thus the Route059 least-prime partition is recognizable beta-sieve/Buchstab structure. Its algebra is useful for localization and sign bookkeeping, but it is not itself a parity break.

---

## 9. Comparison with Chen switching

The modern switching literature gives an almost literal model for what Route059 still lacks.

Matomäki--Zuniga Alterman, *Weighted sieves with switching* (arXiv:2405.19063v3), write

\[
n=p_1m
\]

with \(p_1\) the smallest prime factor before switching coordinates. That is exactly the Route059 move \(m=pr\), \(p=P^-(m)\).

But the least-prime factorization is not counted as the analytic gain. Their setup separately assumes/proves:

- `(A1*)`: level of distribution for the original sequence;
- `(A4*)`: level of distribution for the **switched sequence** \(b_{P,\ell}\);
- `(A5*)`: compatibility/comparability of the two main terms.

Their formal Assumption 3.1 then uses `(A4)` and `(A5)` in addition to the original distribution `(A1)`.

Wu's account of Chen's theorem says the same in classical language: Chen's achievement uses his weights and the **switching principle**; the least/small-prime decomposition is the setup on which the double sieve acts.

Route059 currently has an analogue of original-coordinate BV. It does **not** yet contain an analogue of the switched-distribution theorem for its reflected least-prime-selected sequence.

---

## 10. Precise new-information requirement

The following is the cleanest non-circular analytic interface exposed by this audit.

### `SW59(P)` — least-prime switched distribution lemma (proposed target)

Fix a dyadic packet

\[
P<p\le2P\le\alpha
\]

and one exact Buchstab/order cell \(\mathcal R\) in the quotient \(r\). Let \(\omega_\alpha(p,r)\) be the **signed** coefficient supplied by (2) for that cell, without taking absolute values. Define the switched sequence in the reflected coordinate \(\ell\) by

\[
b^{(N)}_{P,\mathcal R}(\ell)
=
\sum_{\substack{N-\ell=pr\\P<p\le2P\\r\in\mathcal R}}
\omega_\alpha(p,r).
\tag{9}
\]

A genuinely new Route059 continuation should prove, for the packets carrying the counterexample budget, a positive switched level \(\vartheta_2(P)>0\), a multiplicative local density \(g_{P,\mathcal R}(d)\) with the usual sieve regularity, and a packet scale \(X_{P,\mathcal R}(N)\) such that, for logarithmically sufficient \(A\),

\[
\boxed{
\sum_{d\le N^{\vartheta_2(P)}}\mu^2(d)
\left|
\sum_{\substack{\ell<N\\d\mid\ell}}
b^{(N)}_{P,\mathcal R}(\ell)
-
\frac{g_{P,\mathcal R}(d)}{d}\,
X_{P,\mathcal R}(N)
\right|
\ll_{A,\eta}
\frac{X_{P,\mathcal R}(N)}{(\log N)^A}.
}
\tag{SW59}
\]

This is the standard sequence level-of-distribution shape used in the switching source. For a literal Chen/linear-sieve application, one would apply it to nonnegative cells (or positive/negative pieces) and keep their final signed Route006 combination coupled. In addition, one needs an explicit comparison of the original and switched main terms strong enough that the final one-sided loss is \(o(N/\log N)\) or has a constant strictly below the Route008 reserve.

Why this is the right threshold:

1. `(SW59)` depends on the least-prime/rough quotient selector, so it is not the original \(S_1\) BV theorem rewritten.
2. It is the direct Route059 analogue of switching assumptions `(A4)`/`(A5)` in the modern primary source.
3. It keeps the signed cell coefficient instead of destroying the Route006 cancellation by absolute values.
4. Proving only original-coordinate BV corresponds to `(A1)` and leaves the parity obstruction untouched.

A second, equivalent-in-spirit option is an FI/Huang--Li-type bilinear estimate for the rough quotient, schematically

\[
\sum_{p\sim P}\sum_{r\sim R}
\Lambda(N-pr)\mu(r)\Gamma_\alpha(p,r),
\tag{10}
\]

with enough cancellation and uniformity to control the exact Route006 packet. The essential new feature is the Möbius sign in the quotient; replacing it by absolute values is not parity-breaking.

`(SW59)` or a comparably strong bilinear substitute is **new information**. It is not supplied by the present Route059 algebra or by the already-proved \(S_1\)/BV input.

---

## 11. Classification table

| Claim | G103 classification |
|---|---|
| Exact rough squarefree-composite annihilation | **granted / exact** |
| Least-prime factorization `m=pr` localizes the survivor | **exact but coordinate-level** |
| Exact coefficient formula (2) | **proved here** |
| Least prime alone fixes sign for all survivor cells | **false** |
| Full band `sqrt(alpha)<=P^-(m)<=alpha` has `W_high<0` | **proved here** |
| That top band is uniformly `o(N/log N)` | **false** |
| That top band is uniformly `o(N)` | **false; Proposition 3.1** |
| Exactly-one-`alpha`-small-factor layer has high weight `-log p` | **proved here** |
| Recombine all least-prime packets via `S2=-S1` and use total `S1` | **Goldbach tautology / no new information** |
| Ordinary BV alone controls quotient Möbius/parity selector | **no** |
| Small `eta` immediately hits `f(s)=0` beta-sieve endpoint | **no; `s~1/(2eta)` is large** |
| Chen switching gains merely from extracting least prime | **no; switched distribution/main comparison is extra input** |
| FI parity break needs bilinear Möbius information beyond classical remainders | **yes, primary-source verified** |
| Route059 currently proves Goldbach | **no** |

---

## 12. Primary-source provenance checked directly

1. Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture* — primary TeX at `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`. Checked the `S1/S2` split, the ordinary EH hypothesis, the Möbius-twisted `EH_mu` hypothesis, and the high-side discussion.
2. J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, arXiv:0709.3764 — primary text at `outputs/G128/wu_0709.3764.txt`. Checked the parity sharpness statement for the linear sieve and the role of Chen's switching/double sieve.
3. Kaisa Matomäki and Sebastian Zuniga-Alterman, *Weighted sieves with switching*, arXiv:2405.19063v3 (2025) — primary text at `outputs/G128/matomaki_zuniga_2405.19063.txt`. Checked Definition 2.4, Lemma 2.5, the extraction of the smallest prime factor, and assumptions `(A1)`, `(A4)`, `(A5)`.
4. John Friedlander and Henryk Iwaniec, *Asymptotic sieve for primes*, Annals of Mathematics 148 (1998), 1041--1065, arXiv:math/9811186 — primary text at `outputs/G40/fi_asymptotic_sieve.txt`. Checked the parity discussion, classical remainder hypothesis `(R)`, new bilinear hypothesis `(B)`, and Selberg's Liouville parity example.

Required Routes004--008, 053, 056, 059 and audits G80, G82, G83, G89, G91, G92 were also read as specified by the task packet.

## Bottom line

Route059 is **stronger than a pure change of coordinates only at the level of support and local sign geometry**:

- rough squarefree composites disappear exactly;
- the upper least-prime band is exactly negative.

But that negative band can itself carry \(\Omega_\eta(N)\) physical mass, so it supplies no small error and no contradiction. Below it, the coefficient becomes a signed truncated Möbius/Buchstab functional. Completing that decomposition with only ordinary \(S_1\)/BV information is the classical parity sieve; summing it back through \(S_2=-S_1\) is the original Goldbach identity.

The first genuinely non-circular next step is therefore **not another algebraic least-prime partition**. It is a new switched-distribution theorem of type `(SW59)` or a comparably strong bilinear/shifted-Möbius estimate that acts on the quotient-side parity weight while preserving the Route006 signs and the Route008 one-sided margin.
