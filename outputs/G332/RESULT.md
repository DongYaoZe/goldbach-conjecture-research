# G332 RESULT — hostile hardness audit of Route131 matched-moving-shift theorem

## Verdict

**CERTIFIED AS GENUINELY WEAKER THAN FIXED-SHIFT CHOWLA / HARDY--LITTLEWOOD / GOLDBACH, BUT NOT AS AN INDEPENDENT NEW AVERAGING MECHANISM.**

Assume exactly the Route131 statement: for some fixed \(\delta>0\), one designated polylogarithmic length
\[
H=(\log N)^K,\qquad K\ge 4+2\delta,
\]
and every sufficiently large fixed even \(N\),
\[
\boxed{
\sum_{1\le h<H}|C_h(N)|\ll \frac{NH}{(\log N)^{2+2\delta}},
}
\tag{S131}
\]
where
\[
C_h(N)=\sum_y\nu_R(y)\nu_R(y+h)\Lambda(N-y)\Lambda(N-y-h),
\qquad
R=\exp((\log\log(3N))^3).
\]

This theorem is **very strong as an almost-all theorem for one diagonally coupled four-function correlation over a polylogarithmic shift family**, and it is sufficient to make the reflected selector face \(\mathcal P_R(N)\) smaller than \(N/\log N\). But the exact statement does **not** contain a useful singleton-\(h\) estimate, does **not** permit ordinary \(q\)- or \(k\)-localization, and does **not** directly imply fixed-shift Chowla, fixed-shift Hardy--Littlewood prime pairs, or binary Goldbach. The current Route131/134 guardrail is also correct: \(C_h\) is the ordinary autocorrelation of the original fixed-\(N\) hard sequence \(f_N(n)=\Lambda(n)\nu_R(N-n)\), so generic Fejer differencing is exactly a short-interval \(L^2\)-energy reformulation, not arithmetic decoupling by itself.

The crucial caveat is theorem-interface precision:

> Route131 remains genuinely weaker only if (S131) is asserted at the designated growing length \(H\asymp (\log N)^K\), with the one full \(\ell^1_h\) budget above. A strengthening uniform down to every \(1\le H'\le H\), or uniform for arbitrary localizers with a right-hand side proportional to the localizer mass, would expose fixed-\(h\) mixed correlations and would be substantially stronger.

No Goldbach proof is claimed. Goldbach remains **OPEN**.

---

## 1. Exact form and selector-support audit

Write \(L=\log N\). Route116/121 define
\[
\nu_R(y)=\mu(y)1_{s_R(y)\le R},
\qquad
\nu_R=c_R*\mu.
\]
Hence
\[
C_h(N)
=
\sum_{\substack{y\\s_R(y),s_R(y+h)\le R}}
\mu(y)\mu(y+h)\Lambda(N-y)\Lambda(N-y-h).
\tag{1.1}
\]

This immediately gives an important hostile clarification. If a term in (1.1) is nonzero, then **both physical shares are selector-retained**. Route121's exact support-gap lemma says that on any retained share no nonzero \(q>1\) correction from \(c_R\) can divide that share. Thus, if one expands both selectors as \(c_R*\mu\), the same-share coefficient on every actually retained pair is literally the \(q=r=1\) coefficient.

This does **not** mean that one may replace \(\nu_R\) by unrestricted \(\mu\). On selector-excluded shares the \(q>R\) correction band cancels the unrestricted \(q=1\) coefficient exactly. A pre-pushforward \(q=1\) localizer would therefore reintroduce excluded shares and change the object. Consequently:

- (S131) contains no independent cross-\(q\) cancellation resource on its nonzero physical support;
- but it also does not contain the unrestricted \(q=1\) affine two-Mobius sum as a localizable subtheorem;
- Route121's ordinary \(q\)-localizer no-free-lunch obstruction is avoided precisely because (S131) is stated only for the recombined physical selector correlation.

This is the correct H3 interpretation: the genuinely new averaging variable is \(h\), not \(q\).

---

## 2. The \(h\)-localizer ledger: why a hard atom can survive

Let
\[
B(N,H):=\frac{NH}{L^{2+2\delta}}.
\]
Then (S131) simply says
\[
\|C_\bullet(N)\|_{\ell^1(1\le h<H)}\ll B(N,H).
\]
For any subset \(E\subset[1,H)\), or any localizer \(|w_h|\le1\), one gets only
\[
\sum_{h\in E}|C_h(N)|\le B(N,H),
\qquad
\left|\sum_h w_hC_h(N)\right|\le B(N,H).
\tag{2.1}
\]
The right-hand side does **not** shrink with \(|E|\) or \(\sum|w_h|\). Therefore ordinary localization does not recover a singleton estimate at the averaged scale.

An elementary pointwise bound is
\[
|C_h(N)|
\le L\sum_{n<N}\Lambda(n)
\ll NL,
\tag{2.2}
\]
using \(|\nu_R|\le1\), \(\Lambda(n+h)\le L\), and Chebyshev's \(\psi(N)\ll N\).

Thus (S131) permits as many as
\[
\boxed{
\frac{B(N,H)}{NL}\asymp \frac{H}{L^{3+2\delta}}
}
\tag{2.3}
\]
shifts to remain at the near-trivial \(NL\) scale. At Route131's minimal exponent \(K=4+2\delta\), this is \(\asymp L\) near-trivial atoms.

In particular the norm model
\[
C_{h_0}=NL,\qquad C_h=0\ (h\ne h_0)
\tag{2.4}
\]
is completely compatible with the size budget (S131) for every allowed \(K\). More robustly, positive-definiteness of an autocorrelation does not rescue singleton control: one may partition a long \(\{\pm1\}\)-sequence into blocks of length \(2h_0\), copy the first half onto the second half, and choose independent random signs between blocks. Then with positive probability
\[
C_{h_0}\asymp N,
\qquad
C_h=O(\sqrt{N\log H})\quad(1\le h<H,\ h\ne h_0),
\]
so \(\sum_{h<H}|C_h|=O(N+H\sqrt{N\log H})\), far below the Route131 budget for polylogarithmic \(H\), while the prescribed fixed-shift atom remains of order \(N\). `checker.py` includes a deterministic seeded finite instance of this construction.

These are not assertions that the actual arithmetic \(C_{h_0}\) is large. They prove the narrower and relevant statement that neither the \(\ell^1_h\) norm structure nor the fact that \(C_h\) is an autocorrelation makes (S131) a hidden fixed-shift theorem.

More generally, for a localizer supported on \(M\) shifts, (2.1) gives the normalized average
\[
\frac1M\sum_{h\in E}|C_h(N)|
\ll \frac{NH}{M L^{2+2\delta}}.
\tag{2.5}
\]
So fixed-density subfamilies such as even shifts or a fixed residue class modulo a fixed integer inherit essentially the same averaged saving, whereas very short windows do not.

### Interface caveat

If one instead postulated a uniform theorem
\[
\sum_{h\in E}|C_h(N)|\ll \frac{N|E|}{L^{2+2\delta}}
\]
for arbitrary localizers, then taking \(E=\{h_0\}\) would give the strong fixed-shift mixed estimate
\[
|C_{h_0}(N)|\ll N/L^{2+2\delta}.
\]
Likewise, if (S131) were promised uniformly for every smaller cutoff \(H'\) down to \(H'=h_0+1=O(1)\) with the same normalized saving, fixed shifts would be exposed. **That is not the exact Route131 theorem.**

---

## 3. Parity and special-\(N\) audit

Use the equivalent form
\[
C_h(N)=\sum_n
\Lambda(n)\Lambda(n+h)
\nu_R(N-n-h)\nu_R(N-n).
\tag{3.1}
\]
If \(h\) is odd, then \(n\) and \(n+h\) have opposite parity. Whenever both von Mangoldt factors are nonzero, the even member must be a power of \(2\). There are only \(O(L)\) powers of \(2\) below \(N\), and each term has size \(O(L^2)\). Hence uniformly
\[
\boxed{h\text{ odd}\implies C_h(N)=O(L^3).}
\tag{3.2}
\]
Therefore the entire odd-\(h\) half contributes \(O(HL^3)\), negligible compared with the Route131 budget for large \(N\). The real theorem is effectively an average over the even shifts \(h=2t\). This costs only a constant factor and does not create a singleton estimate.

For even \(N\) and even \(h\), the dominant prime-pair terms have \(n,n+h\) odd, hence both reflected selector arguments in (3.1) are odd. No congruence class of \(N\bmod4\), \(N\bmod6\), etc. makes the Mobius selector signs constant on a macroscopic range. The hostile audit found no parity choice that turns (S131) into a positive prime-pair or Goldbach count.

---

## 4. Exact \(k=2\) wedge and why it is not secretly localized

Expand both von Mangoldt factors by
\[
\Lambda(m)=\sum_{dk=m}\mu(d)\log k.
\]
Then
\[
C_h(N)=
\sum_{dk+y=N\atop e\ell+y+h=N}
\mu(d)\mu(e)(\log k)(\log\ell)\nu_R(y)\nu_R(y+h).
\tag{4.1}
\]

Restrict both divisors to the pure high-divisor wedge
\[
N/3<d<N/2,
\qquad
N/3<e<N/2.
\]
Then necessarily \(k=\ell=2\). For odd \(h\) the double wedge is empty. For \(h=2t\), the equations force \(e=d-t\), giving the exact slice
\[
\boxed{
W_{2,2;h}(N)
=(\log2)^2
\sum_{\substack{N/3<d<N/2\\N/3<d-t<N/2}}
\mu(d)\mu(d-t)
\nu_R(N-2d)\nu_R(N-2d+h).
}
\tag{4.2}
\]

This is a genuine shifted two-Mobius correlation in the divisor variable, with the same shift \(t=h/2\) also moving the reflected selector pair. It is therefore an excellent hardness diagnostic.

But (S131) bounds the **full** \(C_h\), not \(W_{2,2;h}\). There is no positivity and no theorem promise stable under the \((k,\ell)=(2,2)\) localizer. Other divisor slices in (4.1) may cancel this wedge. Hence (S131) does not imply an estimate for (4.2), and Route126's warning against ordinary \(k\)/slope localization is not violated.

A strengthened theorem uniform under \(k,\ell\) localization would expose (4.2). If one then also had useful singleton-\(h\) localization, one would reach a fixed-target, parity-restricted two-Mobius correlation of exactly the type the parent architecture treats as hard. The exact Route131 target deliberately promises neither strengthening.

### Positive Cauchy energy remains blocked

Independently rechecking G308's diagnostic, define
\[
T_d:=\sum_{k\ge2,\ dk<N}(\log k)\nu_R(N-dk).
\]
On \(N/3<d<N/2\),
\[
T_d=(\log2)\nu_R(N-2d).
\tag{4.3}
\]
For every prime \(R<p<N/6\), take \(d=N/2-p\). Then \(N-2d=2p\), \(s_R(2p)=2\le R\), and \(\nu_R(2p)=1\). Hence
\[
\sum_{N/3<d<N/2}|T_d|^2\gg N/L.
\tag{4.4}
\]
Also \(\sum_{N/3<d<N/2}\mu(d)^2\gg N\). Therefore ordinary Cauchy in \(d\) has right-hand side at least
\[
\gg N/\sqrt L,
\]
which is too large for an \(o(N/L)\) target. Route131 does not evade this by a hidden positive-energy argument; it keeps the signed physical sequence and differences in \(h\) first.

---

## 5. What (S131) actually implies for almost all shifts

The average size supplied by (S131) is
\[
\frac1H\sum_{h<H}|C_h(N)|\ll \frac{N}{L^{2+2\delta}}.
\tag{5.1}
\]
By Markov, for example,
\[
\#\left\{h<H:|C_h(N)|>\frac{N}{L^{2+\delta}}\right\}
\ll \frac{H}{L^\delta}.
\tag{5.2}
\]
Thus (S131) is a strong **almost-all polylogarithmic matched-shift theorem**. It allows a sparse exceptional set, including any preassigned fixed shift, to remain large.

That is the right hardness classification: much stronger than a qualitative average over long polynomial shift intervals, but still structurally weaker than a fixed-shift theorem because its entire saving can coexist with a polylogarithmic exceptional set.

---

## 5A. Current Route134 guardrail: exact short-interval energy reformulation

The parent updated Route131 during this audit with Route134's exact identity. It is correct and materially clarifies what the \(h\)-average is doing.

Put
\[
f_N(n):=\Lambda(n)\nu_R(N-n)
\]
with zero extension. Then exactly
\[
C_h(N)=\sum_n f_N(n)f_N(n+h).
\tag{5A.1}
\]
For every integer \(H\ge1\), expanding short interval squares gives the Fejer identity
\[
\boxed{
\sum_{|h|<H}\left(1-\frac{|h|}{H}\right)C_h(N)
=\frac1H\sum_{x\in\mathbb Z}
\left|\sum_{x<n\le x+H}f_N(n)\right|^2.
}
\tag{5A.2}
\]
Indeed, a pair \((n,m)\) with \(m-n=h\) occurs in exactly \(H-|h|\) length-\(H\) windows.

Thus generic signed Fejer differencing has **not** manufactured an independent arithmetic averaging family. It has rewritten the same fixed-target sequence as a positive local-energy problem.

The absolute theorem (S131) is stronger than a signed Fejer estimate. Combining it with the diagonal bound \(C_0=D_N\ll NL\) from Section 10 gives
\[
\sum_x\left|\sum_{x<n\le x+H}\Lambda(n)\nu_R(N-n)\right|^2
\ll NH L+\frac{NH^2}{L^{2+2\delta}}.
\tag{5A.3}
\]
For \(H\ge L^{3+2\delta}\), this becomes
\[
\boxed{
\sum_x\left|\sum_{x<n\le x+H}\Lambda(n)\nu_R(N-n)\right|^2
\ll \frac{NH^2}{L^{2+2\delta}}.
}
\tag{5A.4}
\]

This is a strong short-interval cancellation theorem for the **original hard coefficient sequence**. It explains why Route131 should be called a valid theorem interface / reformulation, not a free averaging breakthrough. Conversely, (5A.4) alone controls only the signed Fejer combination and does not recover the absolute \(\ell^1_h\) statement (S131), so the Route131 premise is strictly stronger than the bare energy target.

This guardrail does not make (S131) hidden Goldbach-strength. Section 2's fixed-shift atom survives even within the class of genuine autocorrelations, while (5A.2) shows only that a proof of (S131) must ultimately deliver strong local cancellation of \(f_N\) rather than rely on formal differencing alone.

---

## 6. Fixed-shift Chowla audit

The classical two-point Chowla target is schematically
\[
\sum_{m\le X}\mu(m)\mu(m+t)=o(X)
\qquad(t\ne0\text{ fixed}).
\tag{6.1}
\]

(S131) does not contain (6.1):

1. the shift \(h\) is averaged at one designated growing scale and a fixed \(h_0\) can be exceptional by Section 2;
2. the Mobius factors are the selector-truncated reflected pair \(\nu_R(N-n)\nu_R(N-n-h)\), not unrestricted \(\mu(m)\mu(m+h)\);
3. the correlation is sampled through the simultaneous prime-pair weight \(\Lambda(n)\Lambda(n+h)\);
4. the only clean two-Mobius-looking slice, (4.2), requires an illegal \(k=2\) localizer to extract.

Therefore there is no theorem-interface reduction from (S131) to fixed-shift Chowla.

This conclusion is consistent with the primary literature. Lichtman, *Averages of the Mobius Function on Shifted Primes*, arXiv:2009.08969v2 / Q. J. Math. 73 (2022):

- Theorem 1.1, PDF p.1, averages \(|\sum_{p\le X}\mu(p+h)|\) over \(h\le H\), requiring \(\log H/\log_2X\to\infty\) qualitatively; its quantitative power-log bound is for \(H=X^\theta\).
- Theorem 1.3, PDF p.2, assumes \((\log X)^{300}<H<X\) and averages Mobius shifts \(h_j\), while the prime offsets \(a_i\) form a **fixed tuple independent of the averaged shifts**.
- Theorem 6.2, PDF p.21, permits a fixed function \(G(n)\) satisfying the stated \(L^2\) growth while the Mobius shifts are averaged. Taking \(G(n)=\Lambda(n)\Lambda(n+h)\) would make \(G\) depend on the same shift being averaged, outside the theorem's interface.

At Route131's natural \(H=L^K\) with fixed modest \(K\), even Lichtman's condition \(\log H/\log_2X\to\infty\) fails: the ratio equals the fixed constant \(K\). Thus (S131) genuinely asks for a different, shorter and diagonally coupled average.

---

## 7. Hardy--Littlewood prime-pair audit

For fixed \(h_0\), the Hardy--Littlewood prime-pair correlation is
\[
P_{h_0}(X)=\sum_{n\le X}\Lambda(n)\Lambda(n+h_0),
\tag{7.1}
\]
a nonnegative quantity expected to have a singular-series main term for admissible even \(h_0\).

Route131 instead inserts the signed weight
\[
\nu_R(N-n-h_0)\nu_R(N-n)\in\{-1,0,1\}.
\]
There is no positive comparison between \(|C_{h_0}(N)|\) and \(P_{h_0}(X)\); substantial prime-pair mass may cancel after the selector signs. In addition, Section 2 shows that (S131) permits any fixed \(h_0\) to be exceptional.

So (S131) neither supplies the Hardy--Littlewood main term nor even forces cancellation/error control for an unweighted fixed prime-pair correlation.

For comparison, Matomaki--Radziwill--Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315, Theorem 1.3(i), PDF p.8, proves the expected prime-pair asymptotic for all but \(O(H\log^{-A}X)\) shifts in windows of length
\[
H\ge X^{8/33+\varepsilon}.
\]
That theorem averages the prime-pair shift alone over a polynomial-length interval and has no simultaneously moving reflected selector pair. It does not supply (S131), and (S131) does not imply its fixed-shift conclusion.

---

## 8. Binary Goldbach audit

The binary Goldbach correlation is
\[
G(N)=\sum_n\Lambda(n)\Lambda(N-n).
\tag{8.1}
\]
A term of \(C_h(N)\) instead contains \(\Lambda(n)\Lambda(n+h)\). To identify the second factor with \(\Lambda(N-n)\) one would need
\[
h=N-2n,
\tag{8.2}
\]
which varies with \(n\) over a range of order \(N\). Route131 keeps \(h\) fixed inside each inner correlation and averages only \(1\le h<L^K\). Thus it can at most touch almost-balanced Goldbach pairs with difference \(O(L^K)\), and even those are multiplied by signed selector factors. There is no direct embedding of the full reflected Goldbach count (8.1).

Matomaki--Radziwill--Tao Theorem 1.3(iv), PDF p.8, obtains the Goldbach asymptotic for all but \(O(H\log^{-A}X)\) targets \(N\) in a **target interval** \([X,X+H]\) with \(H\ge X^{8/33+\varepsilon}\). This is the wrong averaging quantifier for binary Goldbach at every adversarial fixed \(N\), and it is structurally different from Route131's internal \(h\)-average.

Therefore (S131) is not a disguised statement of binary Goldbach. It is, however, **route-closing strength for the reflected selector error**: by van der Corput it makes \(\mathcal P_R(N)=o(N/L)\). If the parent eventually has a fully verified global argument in which that is the only missing error term, (S131) could be decisive. That makes it important, not logically equivalent to Goldbach.

---

## 9. Independent audit of current dispersion near-misses

Fouvry--Radziwill, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672, Corollary 1.1, PDF p.3, averages absolute arithmetic-progression errors over genuine moduli \(q\sim Q\). The coefficients are divisor-bounded, one sequence must satisfy their stated Siegel--Walfisz condition, the sum is over \((q,a)=1\), and the three displayed alternatives constrain \(N,Q,a\). Its averaging variable is a progression modulus, not the matched physical shift \(h\) in (S131). It therefore does not turn the exact Route131 theorem into an already-known dispersion result.

This independent source check agrees with the structural conclusion above: current theorems average either prime shifts, Mobius shifts, progression moduli, or the target \(N\), but not the same short \(h\) moving both the prime pair and the reflected selector pair at every fixed adversarial \(N\).

---

## 10. Van der Corput diagonal: Route131 is conservative by one logarithm

Set
\[
a_N(y)=\nu_R(y)\Lambda(N-y)1_{1\le y<N}.
\]
The Fejer/van der Corput inequality gives
\[
\left|\sum_y a_N(y)\right|^2
\le \frac{N+H}{H}
\left(
D_N+2\sum_{1\le h<H}\left(1-\frac hH\right)|C_h(N)|
\right),
\tag{10.1}
\]
where
\[
D_N=\sum_y|a_N(y)|^2.
\]

Route131/G308 used the crude pointwise estimate \(D_N\le NL^2\). One can save a full logarithm without any new number theory:
\[
D_N
\le \sum_{n<N}\Lambda(n)^2
\le L\sum_{n<N}\Lambda(n)
\ll NL.
\tag{10.2}
\]
The final inequality is the elementary Chebyshev bound \(\psi(N)\ll N\).

Substituting (S131) into (10.1) therefore gives
\[
|\mathcal P_R(N)|^2
\ll
\frac{N^2L}{H}
+rac{N^2}{L^{2+2\delta}}.
\tag{10.3}
\]
Consequently it is already sufficient to take
\[
\boxed{H=L^K,\qquad K\ge 3+2\delta,}
\tag{10.4}
\]
to obtain
\[
\mathcal P_R(N)\ll N/L^{1+\delta}=o(N/L).
\tag{10.5}
\]

Thus Route131's advertised \(K\ge4+2\delta\) is safe but **one logarithm more than is needed** for the unconditional diagonal upper bound. This correction weakens the requested averaging length; it does not strengthen the theorem toward a fixed-shift statement.

The \(h=0\) diagonal is the one genuine positive atom that differencing cannot average away. The large \(k=2\) positive \(d\)-energy in Section 4 confirms that one must keep a diagonal term somewhere. There is no contradiction: van der Corput handles it explicitly through \(D_N\), whose safe scale is \(O(NL)\).

---

## 11. Finite checker

`outputs/G332/checker.py` independently verifies on several finite ranges:

1. the \(y\)- and \(n\)-forms of \(C_h(N)\);
2. the double identity \(\Lambda=\mu*\log\) inside \(C_h\);
3. the odd-\(h\) prime-power support count;
4. the exact double-\(k=2\) wedge formula (4.2);
5. the Fejer/van der Corput inequality numerically;
6. the pointwise diagonal inequality \(D_N\le L\psi(N)\);
7. the exact exponent ledger showing that at minimal Route131 \(K=4+2\delta\), the global theorem budget can accommodate \(\asymp L\) shifts of size \(NL\).

The run is recorded in `outputs/G332/checker.txt`; all checks pass.

---

## 12. Reusable theorem-interface lemmas

### Lemma A — h-localizer budget

If (S131) holds only at one designated \(H=L^K\), then arbitrary subfamilies inherit the same **global** budget \(B(N,H)\), not a budget proportional to their cardinality. In particular, fixed shifts are not controlled at a useful scale. A proportional-localizer or all-smaller-\(H\) strengthening would be genuinely stronger.

### Lemma B — parity reduction

For odd \(h\), \(C_h(N)=O(L^3)\). Hence the substantive Route131 theorem is an average over even \(h\), up to a negligible error.

### Lemma C — double k=2 wedge

For \(h=2t\), the \(N/3<d,e<N/2\) slice is exactly (4.2), a shifted two-Mobius correlation with the selector pair moving by the same shift. It is not bounded separately by (S131) because \(k,\ell\)-localization is not part of the theorem.

### Lemma D — improved vdC diagonal

For the physical sequence \(a_N(y)=\nu_R(y)\Lambda(N-y)\),
\[
\sum_y|a_N(y)|^2\ll NL,
\]
so \(K\ge3+2\delta\) is enough in Route131's sufficient theorem.

---

## Final classification

- **Hidden fixed-shift Chowla theorem?** No.
- **Hidden fixed-shift Hardy--Littlewood prime-pair theorem?** No.
- **Hidden binary Goldbach theorem?** No direct reduction; it is only route-closing for the signed reflected-selector face.
- **Does ordinary q/k/slope localization recover the hard atom?** Not from the exact theorem; adding such uniformity would materially strengthen it.
- **Can a fixed h atom survive the h-average?** Yes, quantitatively. At minimal Route131 \(K\), even \(\asymp\log N\) near-trivial \(NL\)-scale atoms fit inside the theorem budget.
- **Does parity secretly make the theorem vacuous?** No. Odd shifts are negligible, but the even half remains the genuine problem.
- **Does positive Cauchy/BDH become legal?** No; the k=2 positive-energy obstruction remains.
- **vdC diagonal scale?** \(O(N\log N)\), not merely \(O(N\log^2N)\); Route131's required \(K\) can be reduced by one.
- **Research-target verdict:** **LEGITIMATE WEAKER H3 TARGET / SHORT-INTERVAL-ENERGY REFORMULATION**, provided its statement is kept non-localization-stable and tied to one growing polylogarithmic \(h\)-range. It should not be counted as an independent averaging breakthrough until a theorem directly controls the fixed-\(N\) short prime-selector sums.
- **Goldbach conjecture:** **OPEN**.
