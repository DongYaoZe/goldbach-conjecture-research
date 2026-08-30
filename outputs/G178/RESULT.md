# G178 RESULT — direct Möbius reciprocal-sum theorems against post-BC Route089

**Task:** test published estimates for
\[
\sum_{n\le x,(n,q)=1}\mu(n)e_q(A\bar n+Bn)
\]
against the exact pre-Cauchy reciprocal phase in Route088, with both orientations and the full Poisson/outer-sum normalization restored.

**Verdict:** **NO new complete-shell fixed-power coverage in the strict high-high sector beyond the G165/G166 Bettin–Chandee (BC) region.** In particular, no audited published direct Möbius reciprocal-sum theorem covers the first symmetric post-BC collar \(t\ge 17/33\), and none covers a new complete Route088 shell with \(\alpha,\gamma>1/2\). Deng's 1999 arbitrary-modulus theorem does create a genuine *raw* asymmetric low-high wing outside BC, but that wing necessarily has \(\min(\alpha,\gamma)<1/2\) and is already on the Bombieri–Vinogradov side of Route089. Prime-modulus power-saving theorems do not promote to the squarefree-composite Möbius shell.

This is an adversarial theorem-interface audit, not a proof of Goldbach.

---

## 1. Exact Route088 normalization before Cauchy

Use the Route088 notation
\[
A=N^\alpha,\qquad C=N^\gamma,
\]
and for a fixed \(g=(a,c)\mid N\), write \(a=ga_0\), \(c=gc_0\). In a fixed-share interior box \(AB\asymp N\), \(CD\asymp N\), Poisson in the \(d\)-variable gives, for nonzero frequencies,
\[
\frac1{a_0}\sum_{h\ne0}\widehat F(h/a_0)
 e_{a_0}\!\left((N/g)h\,\overline{c_0}\right),
\]
with
\[
q=a_0\asymp A/g,\qquad x\asymp C/g,\qquad
H_g\asymp \frac{a_0}{D}\asymp \frac{AC}{gN},
\qquad \frac{D}{a_0}\asymp \frac{gD}{A}.
\]

If a pointwise theorem supplies a bound \(\mathcal S(x,q)\) for the \(c_0\)-sum at each fixed \((a_0,h)\), then the **full** long-\(H\) contribution is not merely \(\mathcal S\). Counting the \(a_0\)-values and frequencies gives
\[
E_g^{c\bmod a}
 \ll \frac{gD}{A}\cdot\frac Ag\cdot H_g\cdot
 \mathcal S(C/g,A/g)
 \asymp \frac Ag\,\mathcal S(C/g,A/g),
\tag{1}
\]
up to the already-certified smooth/polylogarithmic losses. Interchanging the two long variables gives the opposite orientation
\[
E_g^{a\bmod c}
 \ll \frac Cg\,\mathcal S(A/g,C/g).
\tag{2}
\]

These two formulas are the normalization test. A local relative saving that looks impressive before the outer modulus factor can disappear after multiplying by \(q\).

For the post-root high-high obstruction, \(g=1\) already suffices. When \(\alpha+\gamma>1\), \(H_1=N^{\alpha+\gamma-1}\) is genuinely long. The explicit bounds below also decay with \(g\) strongly enough that the divisor aggregation is not the source of a new obstruction. The short-\(H_g\) pieces remain governed by the G165/G166 repaired \(H_* = \max(1,H_g)\) treatment.

Set
\[
m=\max(\alpha,\gamma),\qquad n=\min(\alpha,\gamma),\qquad s=m+n.
\]
The certified BC region from G165/G166 is exactly
\[
19m+14n<17,\qquad 8m+7n<8.
\tag{BC}
\]
On the diagonal \(m=n=t\), its first boundary is
\[
t<\frac{17}{33}=0.515151\ldots.
\]

---

## 2. Deng 1999: arbitrary composite modulus, fixed-power, but only low-high after normalization

Deng proves, for arbitrary positive integer \(q\), \((A,q)=1\), and \(q\le x/\log^{3/4}x\),
\[
\sum_{n\le x,(n,q)=1}\mu(n)e_q(A\bar n)
\ll x\,d(q)\left(q^{-1/2}\log^{5/2}x
 +q^{1/5}x^{-1/5}\log^{13/5}x\right).
\tag{D}
\]
This is the relevant pure reciprocal phase; the smooth dyadic amplitude in Route088 is transferable by partial summation. Deng does not need prime modulus.

Because Deng needs the modulus polynomially smaller than the summation length in an exponent box, the optimal orientation is
\[
q=N^n,\qquad x=N^m,\qquad n<m.
\]
Using (1)/(2), i.e. multiplying the inner estimate by the outer modulus, gives the two global exponents
\[
E_{D,1}=m+\frac n2,
\qquad
E_{D,2}=\frac45m+\frac65n.
\]
Thus the direct fixed-power Deng region is
\[
\boxed{
 n<m,\qquad 2m+n<2,\qquad 4m+6n<5.
}
\tag{D-region}
\]

This region **cannot meet the strict high-high sector when \(s\ge1\)**. Indeed, if \(m+n\ge1\), then \(m\ge1-n\), so
\[
4m+6n\ge4(1-n)+6n=4+2n.
\]
For \(n\ge1/2\), the right side is at least \(5\), contradicting the strict Deng inequality.

Hence:

- no Deng coverage with \(\alpha,\gamma>1/2\);
- no symmetric fixed-power coverage at or above the root (the theorem's modulus-length condition already disfavors the exact diagonal);
- no coverage of \(t\ge17/33\).

There **is** a small asymmetric raw wing outside BC with \(n<1/2\). For example,
\[
(m,n)=\left(\frac{14}{25},\frac{91}{200}\right)=(0.56,0.455)
\]
has \(s=1.015\), satisfies the two Deng inequalities, while \(19m+14n=17.01>17\). This is a real enlargement of the *raw BC polygon*, so the stronger statement “Deng never enlarges BC anywhere” would be false. But Route089 already assigns exactly this low-factor geometry to the BV side. It does not enlarge the **post-BC high-high residual program**.

For fixed \(g\), Deng's two normalized terms carry respectively \(g^{-3/2}\) and \(g^{-2}\), so the \(g\mid N\) aggregation is harmless.

---

## 3. Gong–Jia 2014/2016: arbitrary modulus but only logarithmic strength at the decisive term

Gong–Jia prove for \(|f(n)|\le1\) multiplicative, in particular \(f=\mu\), a bound of the shape
\[
\sum_{n\le x,(n,q)=1}f(n)e_q(A\bar n)
\ll
\sqrt{\frac{\tau(q)}q}\,x\log\log(6x)
+q^{1/4+\varepsilon/2}x^{1/2}(\log(6x))^{1/2}
+\frac{x}{\sqrt{\log\log(6x)}}.
\tag{GJ}
\]
The last term is fatal for any fixed-power post-root claim. After the outer modulus factor,
\[
q\cdot\frac{x}{\sqrt{\log\log x}}
=\frac{N^s}{\sqrt{\log\log N}}
\]
(up to fixed exponent-box changes in the logarithm). Therefore:

- for \(s>1\), no logarithm can overcome \(N^{s-1}\);
- for \(s=1\), this is much larger than the Route088 target scale \(N/\log N\).

So Gong–Jia yields **no new fixed-power complete-shell cell at or beyond the root**.

---

## 4. Fouvry–Michel 1998: prime-modulus power saving, but entirely inside BC

For prime modulus and rational phase, Fouvry–Michel's machinery gives the Möbius estimate (in the explicit formulation recorded in the later Gong/Jia survey literature)
\[
\sum_{n\le x}\mu(n)e_q(\psi(n))
\ll q^{3/16+\varepsilon}x^{25/32},\qquad x\le q,
\tag{FM}
\]
for admissible fixed-complexity rational \(\psi\); \(\psi(X)=A/X+BX\) is of the relevant reciprocal-linear type when the reciprocal coefficient is nonzero modulo the prime.

The favorable orientation has prime modulus \(q=N^m\) and summation length \(x=N^n\), \(n\le m\). After the outer factor \(q\),
\[
E_{FM}=\frac{19}{16}m+\frac{25}{32}n,
\]
so its fixed-power polygon is
\[
38m+25n<32.
\tag{FM-region}
\]
On the diagonal this gives only
\[
t<\frac{32}{63}=0.507936\ldots <\frac{17}{33}.
\]
More strongly, the whole FM polygon for \(0\le n\le m\) lies inside BC. Put \(r=n/m\in[0,1]\). On the FM boundary \(m=32/(38+25r)\):
\[
19m+14n<17
\iff 23r<38,
\]
and
\[
8m+7n<8
\iff 24r<48.
\]
Both are automatic for \(r\in[0,1]\). Thus FM gives **no BC enlargement even on the prime slice** after the correct Route088 normalization.

---

## 5. Fouvry–Kowalski–Michel 2014: later prime trace-function power saving, still inside BC

A genuinely later power-saving theorem must also be checked. Fouvry–Kowalski–Michel, Theorem 1.7, gives for a nonexceptional bounded-conductor trace function \(K\) modulo a prime \(p\), with a smooth fixed-Sobolev test function,
\[
\sum_n \mu(n)K(n)V(n/x)
\ll Qx(1+p/x)^{1/6}p^{-\eta},\qquad \eta<1/24.
\tag{FKM}
\]
The exponential rational function \(e_p(A/n+Bn)\), with nonzero reciprocal coefficient, is a bounded-conductor nonexceptional rank-one trace function. In the relevant \(x\le p\) orientation, take \(\eta\uparrow1/24\):
\[
\mathcal S(x,p)\ll x^{5/6}p^{1/6-\eta},
\]
so after the outer modulus factor
\[
E_{FKM}=\left(\frac76-\eta\right)m+\frac56n.
\]
The limiting strict fixed-power polygon is
\[
\boxed{27m+20n<24.}
\tag{FKM-region}
\]
Its symmetric threshold is
\[
t<\frac{24}{47}=0.510638\ldots <\frac{17}{33}.
\]
Again the **entire** normalized FKM polygon lies inside BC. On the FKM boundary \(m=24/(27+20r)\), \(r=n/m\in[0,1]\):
\[
19m+14n<17
\iff 456+336r<459+340r,
\]
and
\[
8m+7n<8
\iff 192+168r<216+160r.
\]
Both are automatic. Thus this later prime power-saving theorem also supplies no post-BC cell.

The usual quoted nontriviality threshold \(x\ge p^{3/4+\varepsilon}\) is consistent with this geometry; in the post-root portion of (FKM-region) the relevant ratio is already near or above \(3/4\).

---

## 6. Korolev 2018: general-modulus logarithmic bounds versus a prime-only power theorem

Korolev studies exactly
\[
S_q(x;f)=\sum_{n\le x,(n,q)=1} f(n)e_q(A n^*+Bn).
\]
This is the closest literal theorem interface to the G178 target.

### Theorems 1–4: arbitrary/composite cases

The general-modulus estimates in the range roughly \(q^{1/2+\varepsilon}\le x\le q\) save only logarithms or iterated logarithms, e.g.
\[
|S_q(x;f)|\ll_\varepsilon x\frac{\log\log q}{\log q}
\]
in Theorem 1, with related divisor-conditioned variants in Theorems 2–3, and a prime iterated-log variant in Theorem 4. Multiplying by the outer modulus produces
\[
qS_q \asymp N^s\times(\text{logarithmic saving}).
\]
Thus these estimates do not beat a fixed positive \(s-1\), and at \(s=1\) the displayed \(\log\log q/\log q\) is still not \(o(1/\log N)\). They do not certify a new Route088 shell.

### Theorem 5: genuine fixed power, but prime modulus only

For prime \(q\), \(0<\varepsilon<0.1\), and
\[
q^{1/2+\varepsilon}\le x\le q,
\]
Korolev proves
\[
\sum_{n\le x}\mu(n)e_q(A n^*+Bn)
\ll_\varepsilon xq^{-c\varepsilon^4}
\tag{K5}
\]
for some absolute \(c>0\).

At \(g=1\), with prime modulus exponent \(m\), summation exponent \(n\), this formally gives
\[
E_{K5}=s-c\varepsilon^4m,
\quad
\frac nm\ge\frac12+\varepsilon.
\]
So on the **prime-modulus arithmetic slice only**, the published statement implies a nonempty power-saving collar parameterized by its unspecified absolute constant:
\[
s-1<c\varepsilon^4m,
\qquad
0<\varepsilon<\min\left(0.1,\frac nm-\frac12\right).
\tag{K5-slice}
\]
This should not be silently converted into a numerical phase boundary: the paper states only “some absolute \(c>0\)”. Indeed it explicitly notes that Bourgain's original input did not contain the precise decreasing factor and that Baker calculated the form later for the \(B=0\) case.

At the symmetric BC boundary \(t=17/33\), even taking the maximal allowed \(\varepsilon\to0.1\), the inequality would require
\[
c>\frac{10000}{17}=588.235\ldots.
\]
No such numerical lower bound for \(c\) is supplied. Therefore the published statement does **not** certify the numerical point \(t=17/33\).

More importantly, this issue is secondary for Route089: \(a_0\) on Möbius support is squarefree but generally **composite**. A theorem valid only for prime modulus can handle at most an arithmetic subsector of the shell. Route093 explicitly forbids deleting a complete shell's zero mode on the strength of a bound for only a partial arithmetic subsector. The residual composite squarefree moduli remain. Hence K5 does **not** enlarge the complete-shell Route088/089 phase diagram even if its hidden constant were favorable.

---

## 7. Korolev–Shparlinski 2020: exact rational phase allowed, but logarithmic saving and prime modulus

Korolev–Shparlinski treat Möbius twists of nonexceptional isotypic trace functions modulo a **prime** \(p\). Their class explicitly includes
\[
K(n)=e_p(\psi(n))
\]
for rational \(\psi\), excluding only the exceptional affine-additive type. Thus \(\psi(n)=A/n+Bn\) with nonzero reciprocal coefficient is admissible. For \(x\ge p^{1/2+\varepsilon}\), Theorem 2.1 gives
\[
\sum_{n\le x}\mu(n)K(n)
\ll \varepsilon^{-1}x\frac{\log\log p}{\log p}.
\tag{KS}
\]
This is exactly a **logarithmic**, not fixed-power, saving. After (1)/(2), it becomes
\[
\ll N^s\frac{\log\log N}{\log N}
\]
on a fixed exponent box. Hence it fails for every \(s>1\), and at \(s=1\) it remains larger than the required \(N/\log N\) by a factor \(\log\log N\). It is also prime-only.

The 2025/2026 Shao–Shparlinski–Wijaya paper provides a useful current cross-check: its introduction explicitly describes the Korolev–Shparlinski threshold reduction to \(p^{1/2+\varepsilon}\) as coming **with logarithmic saving instead of power saving**. Its new square-free/smooth-integer results concern Kloosterman sums parametrized by such integers with a prime modulus; they are not a direct arbitrary-squarefree-composite-modulus estimate for the Route088 Möbius reciprocal sum.

---

## 8. Primitivity and smooth-weight caveats

The reciprocal coefficient in Route088 is
\[
k=(N/g)h.
\]
The named reciprocal theorems impose a primitive reciprocal coefficient such as \((k,q)=1\). This condition cannot simply be erased. For the **negative high-high verdict**, I deliberately grant primitivity; failure even under this favorable restriction is enough to rule out theorem coverage of the full shell.

On Möbius support \(q=a_0\) is squarefree. If \(r=(k,q)\), the reciprocal phase descends to modulus \(q/r\), since
\[
e_q(k\bar c)=e_{q/r}((k/r)\bar c),
\]
while the leftover condition \((c,r)=1\) can be divisor-expanded at subpower cost. This is the standard route for treating nonprimitive pieces, but it does not manufacture a new high-high fixed-power polygon.

Likewise, the initial-segment estimates above transfer to fixed smooth dyadic weights by Abel/partial summation with no exponent loss. Thus the negative conclusion is not an artifact of sharp versus smooth cutoff.

---

## 9. Exact covered/no-covered phase diagram

Let \(m=\max(\alpha,\gamma)\), \(n=\min(\alpha,\gamma)\), \(s=m+n\).

| Region / theorem | Modulus class | Fully normalized fixed-power condition | Effect on Route089 |
|---|---|---|---|
| G165/G166 BC | general Route088 shell | \(19m+14n<17\), \(8m+7n<8\) | certified baseline |
| Deng 1999 | arbitrary/composite | \(n<m\), \(2m+n<2\), \(4m+6n<5\) | can exceed BC only with \(n<1/2\); BV-side, not post-BC high-high |
| Gong–Jia 2014/16 | arbitrary \(q\) | no fixed-power cell from the \(x/\sqrt{\log\log x}\) term at \(s\ge1\) | none |
| Fouvry–Michel 1998 | prime | \(38m+25n<32\) | entire region inside BC |
| Fouvry–Kowalski–Michel 2014 | prime | \(27m+20n<24\) (smooth form, limiting \(\eta\uparrow1/24\)) | entire region inside BC |
| Korolev 2018 Thm. 1–4 | general / divisor-conditioned; one prime variant | logarithmic or iterated-log saving only | none for complete post-root shell |
| Korolev 2018 Thm. 5 | prime only | formal slice \(s-1<c\varepsilon^4m\), \(n/m\ge1/2+\varepsilon\) | possible prime subsector only; hidden \(c\); composite shell untouched |
| Korolev–Shparlinski 2020 | prime trace functions | \(x(\log\log p)/(\log p)\) only | none |
| Shao–Shparlinski–Wijaya 2025/26 | prime-modulus Kloosterman/trace sums over square-free or smooth parameters | different object | no direct shell replacement |

Therefore the **complete-shell post-root phase diagram from the audited direct literature** is:

1. **\(s<1\):** not the post-BC obstruction; Route088 Fourier-tail/subpower mechanisms already dominate.
2. **\(s\ge1\), \(n<1/2\):** Deng supplies a real asymmetric direct fixed-power polygon, sometimes outside BC, but this lies in the low-factor side already covered by Route089's BV architecture.
3. **\(s\ge1\), \(n\ge1/2\):** among the audited published direct reciprocal-sum theorems, **the complete-shell fixed-power covered set is not enlarged beyond BC**.
4. **Symmetric line \(\alpha=\gamma=t\):** BC covers \(t<17/33\); no audited complete-shell direct theorem certifies any \(t\ge17/33\). The first symmetric survivor remains exactly the G168 collar at/just to the right of \(17/33\).

At \(t=17/33\), \(H_1=N^{1/33}\), so this is a genuine long-frequency problem, not a short-\(H\) endpoint artifact.

---

## 10. Hostile conclusion

The attractive thought “use Möbius reciprocal cancellation before Cauchy and bypass parity” is mathematically legitimate, but the currently published theorem interfaces do not close the post-BC high-high gap.

The decisive failures are different for different sources:

- **Deng:** right modulus class, wrong geometry; after the missing outer factor is restored, fixed power forces the smaller exponent below \(1/2\).
- **Gong–Jia / general Korolev / Korolev–Shparlinski:** right kind of coefficient/phase in substantial generality, but only logarithmic strength; \(N^{s-1}\) wins immediately for \(s>1\).
- **Fouvry–Michel / Fouvry–Kowalski–Michel:** genuine prime power savings, but their *fully normalized* polygons are strictly contained in BC.
- **Korolev Theorem 5:** potentially reaches a prime-only collar, but the constant is not numerically exposed and, regardless, prime modulus is not the complete squarefree-composite Möbius shell required by Route093.

So G178 does **not** repair Route089 past the BC boundary. The surviving high-high problem remains a composite-shell parity/cancellation problem of the kind isolated by G168/G169, not a missed application of the standard direct Möbius reciprocal-sum literature.

---

## Primary/current source provenance audited

- P. Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canadian Math. Bull. 42 (1999), 285–290, DOI `10.4153/CMB-1999-034-8`.
- K. Gong and C. Jia, *Kloosterman Sums with Multiplicative Coefficients*, arXiv:1401.4556; Sci. China Math. 59 (2016), 653–660, DOI `10.1007/s11425-015-5108-z`.
- É. Fouvry and P. Michel, *Sur certaines sommes d'exponentielles sur les nombres premiers*, Ann. Sci. ÉNS 31 (1998), 93–130, DOI `10.1016/S0012-9593(98)80019-0`.
- É. Fouvry, E. Kowalski, P. Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), 1683–1736, DOI `10.1215/00127094-2690587`.
- M. A. Korolev, *On Kloosterman sums with multiplicative coefficients*, Izvestiya Math. 82 (2018), 647–661, DOI `10.1070/IM8633`, arXiv:1610.09171.
- M. A. Korolev and I. E. Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, Pacific J. Math. 304 (2020), 505–522, DOI `10.2140/pjm.2020.304.505`, arXiv:1804.01337.
- X. Shao, I. E. Shparlinski, L. P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, Bull. Aust. Math. Soc. 113 (2026), 404–416, DOI `10.1017/S0004972725100609` (published online 2025; current cross-check).

Forward/current literature checks also examined later papers citing Korolev's multiplicative-coefficient work; ordinary Weyl-sum/additive-phase papers and unrelated sparse-modulus large-sieve papers were not counted as reciprocal-phase improvements.
