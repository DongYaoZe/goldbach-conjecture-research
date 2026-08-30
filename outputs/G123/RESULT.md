# G123 RESULT — exact fixed-power eta phase diagram and the minimal surviving nonrough sector

Date: 2026-08-29  
Durable child: `goldbach-g123-260829`  
Logical session: `s_a7316f559ae76519bf1568a8`

## Executive verdict

The fixed-power architecture has **two distinct exact phase transitions**, and they do not coincide:

\[
\boxed{\eta=\frac14}
\]

is the strict threshold for killing the Route062 **low-\(k\) transition-boundary physical packet by support alone**, whereas

\[
\boxed{\eta=\frac13}
\]

is the exact threshold at which the **negative \(\alpha\)-rough \(\Omega=3\) centered layer disappears**.

For an \(\alpha=N^\eta\)-rough squarefree composite \(m<N\),

\[
\boxed{\Omega(m)\le J(\eta):=\left\lceil\frac1\eta\right\rceil-1.}
\]

This bound is exact at the reciprocal endpoints because all rough factors are **strictly** larger than \(N^\eta\). The G119/G120-audited full-centered formula gives on the rough sector

\[
E_m(\alpha)=\mathfrak S(N)\mu(m)+o(1),
\]

so the negative rough layers are exactly the odd values

\[
3,5,7,\ldots\le J(\eta).
\]

In particular:

- \(\eta\in[1/3,1/2)\): all rough composites are semiprimes, hence positive centered mass;
- \(\eta\in[1/4,1/3)\): the only negative rough layer is \(\Omega=3\);
- \(\eta\in[1/5,1/4)\): again the only negative rough layer is \(\Omega=3\);
- \(\eta\in[1/6,1/5)\): the negative rough layers are \(\Omega=3,5\).

Meanwhile a Route062 boundary incidence has \(d=pe\le\alpha^2\). Below the Route011 threshold \(k<\sqrt N(\log N)^R\),

\[
\boxed{m=dk<\alpha^2\sqrt N(\log N)^R
=N^{1/2+2\eta}(\log N)^R.}
\]

Hence this entire low-\(k\) **physical transition strip** is arbitrary-logarithmically negligible by support precisely for

\[
\boxed{\eta<\frac14.}
\]

At \(\eta=1/4\) the bound reaches \(N\) times a polylogarithm and gives no saving. The endpoint is not included.

These two favorable conditions therefore cannot hold simultaneously: boundary support wants \(\eta<1/4\), while sign-definiteness of every rough composite wants \(\eta\ge1/3\).

More importantly, the gap is not merely an \(\Omega=3\) problem. **For every fixed \(0<\eta<1/2\), including the sign-optimal choice \(\eta=1/3\), there remains a nonrough \(\Omega=2\) semiprime low-complement sector not covered by Route062's support bound, Route011, Route035, Route057, or the reciprocal \(\Omega=3\) machinery.** At \(\eta=1/3\), one explicit macroscopic factor geometry is

\[
\boxed{
p\asymp N^{1/6},\qquad
q\asymp N^{5/6},\qquad
m=pq\asymp cN<N.
}
\]

Here \(p\le\alpha=N^{1/3}<q\), and the full-centered coefficient on primitive squarefree support is

\[
\boxed{E_{pq}(\alpha)=\mathfrak S(N)-\log p+o(1),}
\]

which is negative for large \(N\). This is the first genuine composite survivor: \(\Omega=1\) prime complements are reduced to the standard proper-prime-power bookkeeping on a Goldbach counterexample, whereas this \(\Omega=2\) sector is not.

Thus **no interval of fixed \(\eta\) is closed by the currently audited results**. There is no unique scalar optimizer, but there are two exact Pareto corners:

1. **boundary-friendly:** \(\eta=1/4^-\), where the Route062 transition strip is support-small but rough \(\Omega=3\) remains;
2. **sign-friendly:** \(\boxed{\eta=1/3}\), the smallest cutoff for which all rough composites are favorable; the minimal remaining obstruction is already the nonrough \(\Omega=2\) semiprime sector above.

If one needs one present default, \(\eta=1/3\) is the cleaner **sign-optimal cutoff**. It removes the entire negative rough sector at the smallest possible fixed power, but it does **not** prove Goldbach because the nonrough low-complement crossing survives at the global-margin scale.

Goldbach remains open.

---

## 1. Inputs and status of the fixed-power infrastructure

The conclusions below use the exact/certified pieces in Routes059/062/064/065/068 together with G97/G98/G108 and the now-completed G119/G120 hostile audits of the full-centered kernel.

For every fixed

\[
0<\eta<\frac12,
\qquad \alpha=N^\eta,
\]

G97/G98 certify the required fixed-power Route006 infrastructure:

\[
S_1(N^\eta)=\mathfrak S(N)N
+O_{A,\eta}\!\left(\frac N{\log^A N}\right),
\]

\[
M_\triangle(N;N^\eta)
=-\mathfrak S(N)C_\mu(N)
+O_{A,\eta}\!\left(\frac N{\log^A N}\right),
\]

and, for suitable \(R=R(A,\eta)\), every **whole unfiltered** dyadic complementary-modulus block with

\[
H\ge\sqrt N(\log N)^R
\]

satisfies

\[
\mathcal E_{\triangle,H}(N;N^\eta)
=O_{A,\eta}\!\left(\frac N{\log^A N}\right).
\]

Thus the phase transitions at \(1/4\) and \(1/3\) are not failures of the basic fixed-power analytic infrastructure. They arise from factor geometry and sign.

G119/G120 independently certify, modulo globally negligible nonprimitive bookkeeping, the complete squarefree bulk coefficient

\[
\boxed{
C_{N,\alpha}(m)
=W_{\rm high,\alpha}(m)
+\mathfrak S(N)\mu(m)
+O_A((\log N)^{-A}).
}
\tag{1.1}
\]

This plus sign is essential below.

---

## 2. Exact maximum \(\Omega\) of an \(\alpha\)-rough composite

Let \(m<N\) be squarefree composite and suppose

\[
P^-(m)>\alpha=N^\eta.
\]

If

\[
r=\Omega(m),
\]

then every one of its \(r\) prime factors is strictly larger than \(N^\eta\), so

\[
m>N^{r\eta}.
\]

Since \(m<N\), necessarily

\[
r\eta<1.
\]

Therefore the largest integer \(r\) allowed is

\[
\boxed{
J(\eta)=\left\lceil\frac1\eta\right\rceil-1.
}
\tag{2.1}
\]

Equivalently, for every integer \(j\ge2\),

\[
\boxed{
\eta\in\left[\frac1j,\frac1{j-1}\right)
\Longrightarrow J(\eta)=j-1.
}
\tag{2.2}
\]

The endpoint is important. At \(\eta=1/j\), an \(\Omega=j\) rough number would satisfy

\[
m>\alpha^j=N,
\]

so it is impossible. Thus the maximum drops **at** \(1/j\), not only above it.

For a rough composite, the exact physical high coefficient is

\[
W_{\rm high,\alpha}(m)=0.
\]

Using (1.1),

\[
C_{N,\alpha}(m)
=\mathfrak S(N)(-1)^{\Omega(m)}+o(1).
\tag{2.3}
\]

Hence the rough sector's negative layers are precisely the odd \(\Omega\ge3\) allowed by (2.1).

---

## 3. The exact phase diagram near \(1/4\) and \(1/3\)

| \(\eta\)-range | max rough \(\Omega\) | negative rough layers | low-\(k\) Route062 transition support | status |
|---|---:|---|---|---|
| \([1/3,1/2)\) | 2 | none | not support-small | rough sign favorable; nonrough crossings open |
| \([1/4,1/3)\) | 3 | \(\Omega=3\) | endpoint/onward not support-small | both rough \(\Omega=3\) and boundary issues |
| \([1/5,1/4)\) | 4 | \(\Omega=3\) only | support-small | best boundary-friendly phase |
| \([1/6,1/5)\) | 5 | \(\Omega=3,5\) | support-small | extra negative rough layer appears |
| generally \([1/j,1/(j-1))\) | \(j-1\) | odd \(3\le r\le j-1\) | support-small only if \(\eta<1/4\) | increasingly dense parity stack |

Two endpoint facts deserve separate emphasis.

### At \(\eta=1/4\)

\[
J(1/4)=3.
\]

So rough \(\Omega=4\) is already impossible, but rough \(\Omega=3\) is still allowed and has negative centered sign. Thus \(1/4\) is **not** a negative-parity sign transition.

At the same endpoint,

\[
\alpha^2\sqrt N=N,
\]

so the G108 support argument for the low-\(k\) transition strip loses all power saving. This is the real significance of \(1/4\).

### At \(\eta=1/3\)

\[
J(1/3)=2.
\]

The strict inequality in the roughness condition excludes rough \(\Omega=3\) already at the endpoint itself. Therefore every rough composite is a semiprime and

\[
\mu(m)=+1,
\qquad
C_{N,\alpha}(m)=+\mathfrak S(N)+o(1).
\]

This is the genuine sign transition.

---

## 4. Exact \(1/4\) boundary-support threshold

Route062/G108 chooses one prime divisor

\[
p\le\alpha
\]

and writes \(m=pr\). Its exact transition boundary is

\[
\frac\alpha p<e\le\alpha,
\qquad e\mid r,
\]

with high divisor

\[
d=pe.
\]

Therefore

\[
\alpha<d=pe\le p\alpha\le\alpha^2.
\tag{4.1}
\]

Put

\[
K_{\rm BV}=\sqrt N(\log N)^R.
\]

If the complementary modulus satisfies \(k<K_{\rm BV}\), then

\[
m=dk<\alpha^2K_{\rm BV}
=N^{1/2+2\eta}(\log N)^R.
\tag{4.2}
\]

All divisor/logarithmic multiplicities are only \(N^{o(1)}\), so (4.2) is enough to make the whole low-\(k\) **physical** transition packet

\[
O_A(N/\log^A N)
\]

for every fixed \(A\) whenever

\[
\frac12+2\eta<1.
\]

Thus

\[
\boxed{\eta<1/4}
\tag{4.3}
\]

is the exact support-small regime.

At \(\eta=1/4\), the exponent in (4.2) is exactly 1. The support estimate becomes weaker than the trivial ambient restriction \(m<N\), once the polylogarithm is included. Therefore the endpoint cannot be rescued by saying “\(\eta\le1/4\)”.

If instead \(k\ge K_{\rm BV}\), the term is contained in a **whole original** Route011 block. G108 explicitly forbids turning this into a factor-restricted centered Route011 theorem. The safe operation is to dispose of the whole high-\(k\) block first.

---

## 5. Derivative size and rough upper-sieve density

For fixed power \(\alpha=N^\eta\),

\[
\boxed{\log\alpha=\eta\log N.}
\tag{5.1}
\]

The exact least-prime/dilation pairing of Routes060/062/G99 replaces an individual derivative logarithm by

\[
\log p\le\eta\log N
\]

in the bulk. In the transition strip one has

\[
\log(pu)\le2\log\alpha=2\eta\log N.
\]

For fixed \(\eta\), these are only constant-factor reductions of \(\log N\); they are not powers of \(\log N\).

The standard upper-sieve density of an \(\alpha\)-rough quotient is

\[
\asymp\frac1{\log\alpha}
=\frac1{\eta\log N}.
\tag{5.2}
\]

On unit-weight least-prime packets, Route065 consequently gives the envelope

\[
N\frac{\log\log\alpha}{\log\alpha}
\asymp
N\frac{\log\log N}{\eta\log N}.
\tag{5.3}
\]

Relative to the parent global margin \(N/\log N\), this asks for a signed gain of order

\[
\frac{\log\log N}{\eta}.
\tag{5.4}
\]

However G114 gives a necessary correction before optimizing \(\eta\): if the true paired coefficient \(\log p\) is restored and the \(p\)-packets are finally summed by absolute values, then

\[
\sum_{p\le\alpha}\frac{\log p}{p}
\sim\log\alpha,
\]

which cancels the rough-density denominator. The coefficient-weighted absolute envelope is again of order \(N\), essentially independent of \(\eta\) to first order.

Thus there is no legitimate “derivative saving times rough-density saving” obtained for free. A cutoff only becomes genuinely superior if a theorem preserves the joint signed \((p,r)\) structure before triangle inequality. No currently audited theorem does so for this Goldbach packet.

---

## 6. Route011 is uniform across the two phase points

G97/G98 show that for every fixed \(0<\eta<1/2\), after choosing \(R=R(A,\eta)\), all whole dyadic blocks

\[
H\ge\sqrt N(\log N)^R
\]

are arbitrary-logarithmically small.

Therefore:

- \(1/4\) is not a Route011 threshold;
- \(1/3\) is not a Route011 threshold;
- lowering or raising \(\eta\) within the fixed-power range does not create a new high-\(k\) obstruction.

But Route011 controls **whole unfiltered blocks only**. It does not imply that a semiprime-restricted, least-prime-restricted, or boundary-restricted centered packet is small. Route058 likewise rules out the shortcut “small outer \(k\) implies classical BV”, because after the reflected squarefree expansion the actual prime-progression modulus contains the high divisor.

---

## 7. Why existing \(\Omega=3\) and \(\Omega=4\) results do not fill the gap

### Route035 — \(\Omega=4\)

Route035 proves an absolute \(o(N/\log^2N)\) estimate only for the **canonical ordered root-adjacent physical \(\Omega=4\) sector**, where all four primes lie in a polylogarithmic quarter shell.

It does not cover:

- arbitrary fixed-power \(\alpha\) crossings;
- arbitrary noncanonical \(\Omega=4\) geometries;
- a factor-restricted centered sector.

Moreover, on the alpha-rough full-centered side \(\Omega=4\) has \(\mu=+1\), so it is not one of the negative rough layers that must be neutralized in the first place.

### Route057 — \(\Omega=3\)

Route057 proves that the **polylog-balanced canonical quarter-quarter-half root core** can be excised at low-side price

\[
o(N/\log N).
\]

It explicitly does not cover the full fixed-exponent canonical strip. A general alpha-rough \(\Omega=3\) centered correlation is much broader and is not converted into Route057's root-core geometry merely by choosing \(\eta<1/4\).

### Route053 reciprocal \(\Omega=3\) pairing

The reciprocal involution is exact on the physical mutual-high pair and turns an odd-parity derivative into a logarithmic first difference. But for a complete \(\Omega=3\) complement the large derivative is transported into low-complement terms, not deleted. There is no pointwise reciprocal identity for the whole centered mean.

Therefore the attractive scenario

> take \(\eta<1/4\), dispose of all boundary terms by support, then invoke existing \(\Omega=3/4\) tools on the remaining rough layers

is not valid. The current \(\Omega=3\) results do not cover the whole rough centered layer.

---

## 8. No eta interval closes both rough negative layers and nonrough crossings

There are three main fixed-power regimes.

### 8.1 \(0<\eta<1/4\)

Advantage: the Route062 low-\(k\) transition strip is physically negligible by support, while high-\(k\) whole blocks are Route011-small.

Disadvantage: rough \(\Omega=3\) remains whenever \(\eta<1/3\). If \(\eta<1/5\), rough \(\Omega=5\) also appears, and further odd layers appear at lower reciprocal thresholds. Current Route057/Route053 tools do not cover the complete rough centered \(\Omega=3\) layer.

Even before resolving that rough layer, the nonrough \(\Omega=2\) low-complement survivor in Section 9 remains.

### 8.2 \(1/4\le\eta<1/3\)

The rough negative pattern is still \(\Omega=3\), but the support argument for the low-\(k\) Route062 transition strip is gone. Thus this open interval achieves neither of the two clean endpoint advantages.

### 8.3 \(1/3\le\eta<1/2\)

All rough composites are favorable and may be deleted in a lower bound. This is the strongest sign phase.

But the nonrough least-prime/smooth-core crossings remain, and their transition strip is no longer support-small. G99/G100's exact decomposition still leaves hard low-complement and even-parity packets, with no currently audited theorem matching all the required variables, rough/squarefree selectors, growing Goldbach residue, and original mean bookkeeping.

Hence

\[
\boxed{\text{there is no fixed-}\eta\text{ interval closed by current results.}}
\tag{8.1}
\]

---

## 9. Smallest explicit survivor: a nonrough \(\Omega=2\) semiprime

The most useful hostile conclusion is that one does not have to descend to \(\Omega=3\) to see the failure.

Fix any

\[
0<\eta<\frac12
\]

and put

\[
\rho=\frac\eta2.
\]

Choose dyadic/multiplicative boxes

\[
p\asymp P=N^\rho,
\qquad
q\asymp Q=N^{1-\rho},
\]

with fixed constants in the boxes chosen so that

\[
pq\asymp cN<N
\]

for some fixed \(0<c<1\). Then

\[
0<\rho<\eta,
\qquad
1-\rho>\eta,
\]

and therefore

\[
p\le\alpha<q.
\]

On the primitive squarefree cell \((pq,N)=1\),

\[
m=pq
\]

has exactly one prime factor below the cutoff. Its low divisors are \(1,p\). Consequently

\[
W_{\rm high,\alpha}(pq)=-\log p,
\qquad
\mu(pq)=+1.
\]

Because \(m\asymp N\), the switched mean cutoff is

\[
x_m\asymp\frac m\alpha\asymp N^{1-\eta},
\]

well inside the fixed-power coefficient range. From (1.1),

\[
\boxed{
C_{N,\alpha}(pq)
=\mathfrak S(N)-\log p+o(1).
}
\tag{9.1}
\]

The Goldbach singular series grows at most at an iterated-logarithmic rate in the worst target, whereas

\[
\log p\asymp\rho\log N.
\]

Thus (9.1) is negative for sufficiently large \(N\).

### Why no existing component removes it

1. **Not rough.** It contains the explicit small factor \(p\le\alpha\), so the favorable rough-semiprime sign argument does not apply.
2. **Not Route062 transition support.** For the selected small prime \(p\), the nontrivial divisor of the remainder is \(e=q>\alpha\), not \(\alpha/p<e\le\alpha\). Thus \(d\le\alpha^2\) is false here and the support bound (4.2) is irrelevant.
3. **G99 low-complement boundary.** In the two-face/reciprocal factorization of the remainder \(r=q\), the complementary factor \(1\le\alpha\). This is the extreme low-complement boundary that G99/G100 leave open.
4. **Not Route011.** The two physical high divisors are \(q\) and \(pq\), whose complementary divisors are \(p\) and \(1\), both far below \(\sqrt N(\log N)^R\). A semiprime-restricted mean cannot be declared small by the whole-block Route011 theorem.
5. **Not Route035/057.** This is \(\Omega=2\), so the canonical \(\Omega=3/4\) results do not apply.
6. **No reciprocal mutual-high cancellation.** One of the complementary factors is \(1\), so the mutual-high reciprocal mechanism is absent.

The macroscopic factor box is also not power-negligible by mere support. Its natural three-prime upper-sieve scale, after imposing primality of \(p,q,N-pq\) and restoring the two logarithmic weights \(\Lambda(N-pq)\) and \(\log p\), is of order \(N/\log N\), i.e. the same scale as the global parent margin. This is a **scale diagnosis, not a lower-bound theorem**; the point is that existing absolute estimates do not make the cell automatically negligible.

At the sign-optimal cutoff

\[
\boxed{\eta=1/3},
\]

one may take explicitly

\[
\boxed{
p\asymp N^{1/6},\qquad q\asymp N^{5/6},\qquad pq\asymp cN.}
\tag{9.2}
\]

Then

\[
C_{N,N^{1/3}}(pq)
=\mathfrak S(N)-\frac16\log N+O(1)+o(1)<0
\]

for large \(N\), up to the harmless fixed box constants in \(\log p\).

This is the **smallest explicit composite survivor** under current machinery.

---

## 10. What is the optimal current cutoff?

There is no single scalar optimum unless one specifies which unresolved input one expects next. The proved phase diagram has two Pareto-optimal corners.

### Boundary-friendly corner: \(\eta=1/4^-\)

Take any fixed

\[
\eta=\frac14-\varepsilon,
\qquad 0<\varepsilon<\frac1{20}
\]

so that \(\eta\in[1/5,1/4)\). Then:

- the low-\(k\) Route062 transition packet is power-negligible;
- high-\(k\) whole blocks are Route011-small;
- the only negative rough layer is \(\Omega=3\);
- no \(\Omega=5\) rough layer exists.

This is the best corner if a future theorem specifically controls the full rough \(\Omega=3\) centered correlation.

The endpoint \(\eta=1/4\) itself is worse for this purpose because the support power saving disappears exactly there.

### Sign-friendly corner: \(\eta=1/3\)

At the attained endpoint

\[
\eta=\frac13,
\]

all rough composites are already positive centered mass. Moreover \(1/3\) is the **smallest** cutoff in the sign-safe phase, so it minimizes \(\log\alpha\) among all \(\eta\ge1/3\).

The cost is that the Route062 low-\(k\) transition packet is not support-small. Nevertheless the first unresolved negative sector is already the explicit nonrough \(\Omega=2\) family (9.2).

Therefore, if one must nominate one fixed-power cutoff **with the current architecture and no hypothetical new theorem**, the cleanest default is

\[
\boxed{\eta_{\rm current}=\frac13.}
\tag{10.1}
\]

It maximally simplifies the sign structure at the least derivative cost within the sign-safe phase. This is not a closure: it merely makes the remaining obstruction as explicit and low-order as possible.

G114's separate theorem-facing near-hit near \(\eta=1/10\) is a different optimization criterion. It reflects size inequalities in modern distribution theorems that ultimately fail the exact Goldbach variable/residue/quotient interfaces; it does not supersede (10.1).

---

## 11. Classification

| statement | G123 verdict |
|---|---|
| max rough order is \(\lceil1/\eta\rceil-1\) | **proved exact** |
| endpoint \(\eta=1/j\) still allows rough \(\Omega=j\) | **false**; strict roughness excludes it |
| rough full-centered sign is \((-1)^{\Omega}\) | **proved from G119/G120 full kernel + exact rough physical zero** |
| \(\eta=1/3\) already eliminates rough \(\Omega=3\) | **proved exact** |
| \(\eta=1/4\) eliminates the negative rough layer | **false**; rough \(\Omega=3\) remains |
| Route062 low-\(k\) transition support is negligible | **proved for \(\eta<1/4\)** |
| same support argument works at \(\eta=1/4\) | **refuted; exponent reaches 1** |
| Route011 high-\(k\) whole blocks survive for all fixed \(0<\eta<1/2\) | **proved by G97/G98** |
| Route011 controls factor-restricted boundary means | **false / unsupported** |
| Route035 solves all relevant \(\Omega=4\) sectors | **false; canonical root-adjacent physical scope only** |
| Route057 solves all rough \(\Omega=3\) centered sectors | **false; polylog-balanced canonical root core only** |
| reciprocal pairing solves complete \(\Omega=3\) centered mass | **false; derivative is transported and mean is not pointwise reciprocal** |
| an \(\eta\) interval currently closes both rough and nonrough parity | **refuted** |
| smallest current composite survivor can be \(\Omega=2\) | **proved as explicit unresolved factor geometry** |
| sign-optimal present cutoff | **\(\eta=1/3\)** |
| boundary-friendly present corner | **\(\eta=1/4^-\)** |
| Goldbach conjecture | **open** |

## Bottom line

The two thresholds solve different problems:

\[
\boxed{\eta<1/4:\ \text{cheap Route062 transition support}}
\]

versus

\[
\boxed{\eta\ge1/3:\ \text{no negative rough-composite parity}}.
\]

There is no overlap. Existing canonical \(\Omega=3/4\) and reciprocal tools do not bridge the gap. Even more decisively, a macroscopic unique-small-prime semiprime \(m=pq\) survives for every fixed \(\eta\), and at the clean endpoint \(\eta=1/3\) it already appears in the explicit form

\[
p\asymp N^{1/6},\qquad q\asymp N^{5/6},
\qquad
E_{pq}=\mathfrak S(N)-\log p+o(1)<0.
\]

So the current architecture has reached a genuine **nonrough \(\Omega=2\) low-complement obstruction**, not merely a higher-parity rough layer. Any next theorem must control that least-prime/shifted-prime packet (or couple it to other sectors before absolute values) while preserving the original full mean bookkeeping.
