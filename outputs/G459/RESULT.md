# G459 RESULT — hostile source audit of G455 composite-modulus Irving attachment

## Verdict

**PASS, with two scope clarifications.** The G455/Route196 use of A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes* (arXiv:1301.6372v2, 29 Jan 2013), Theorem 1.1 is source-compatible on the claimed fixed-positive-power first-high packet. I find no missing fixed-power factor, modulus multiplicity, numerator-uniformity loss, or nonprimitive layer that changes the exponent region
\[
15\alpha+10\nu<8,\qquad
19\alpha+10\nu<10,\qquad
34\alpha+21\nu<18.
\tag{459.1}
\]
For \(\alpha>1/2\), the first inequality is redundant and the boundary envelope is
\[
0<\nu<
\begin{cases}
(18-34\alpha)/21,&1/2<\alpha\le 30/59,\\[4pt]
(10-19\alpha)/10,&30/59\le\alpha<10/19.
\end{cases}
\tag{459.2}
\]
The two active boundary lines meet at
\[
\boxed{(\alpha,\nu)=(30/59,\,2/59)},
\]
and the positive-power envelope has limiting zero-height right endpoint
\[
\boxed{\alpha=10/19}.
\]

The clarifications are:

1. Irving Theorem 1.1 is printed for the unweighted dyadic prime sum. The G455 smooth, modulus-dependent prime weight is nevertheless legal, but the justification must use the **proof-level interval/Fourier uniformity plus bounded-variation Abel summation**, not merely cite the printed theorem and say “partial summation” without explanation.
2. The theorem is a strict fixed-positive-power statement. Thus \(\nu=0\), \(\alpha=10/19\), and the geometric corner \((30/59,2/59)\) are **boundary points, not covered theorem points**. “Zero-height endpoint moves to \(10/19\)” is correct as a statement about the closure/projection of the positive-power polygon.

Goldbach remains open.

---

## 1. Primary Irving source: exact interface

The checked primary extraction is

`outputs/G423/sources/irving2013.txt`

with SHA-256

`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

Irving defines
\[
S_q(a;x)=\sum_{p\asymp x\atop (p,q)=1} e_q(a\bar p),
\]
where \(p\asymp x\) is the dyadic interval \(x\le p<2x\). Theorem 1.1 states, for every \(\varepsilon>0\),
\[
\boxed{
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{5/4}x^{5/8}+Qx^{9/10}+Q^{7/6}x^{13/18}\right)Q^\varepsilon
}
\tag{459.3}
\]
uniformly for
\[
\boxed{Q^{2/3}\le x\le Q^{3/2}.}
\tag{459.4}
\]
There is no squarefree or prime-modulus condition on \(q\). Composite moduli are part of the theorem as stated.

The theorem has the exact feature G455 needs: the maximum over all primitive residues \(a\bmod q\). Therefore a residue that depends on the physical modulus is harmless after primitivity has been checked or descended.

---

## 2. Exact Route166/I28B phase and the Irving orientation

After the first-high collapse, the fixed-positive-power packet has
\[
P=N^{\alpha+o(1)},\qquad S=N^{\nu+o(1)},\qquad
L\asymp N/S,
\]
and subpower \(m_1=N^{o(1)}\). The physical equation is
\[
m_1pb+\ell_1s=N'.
\]
After Cauchy in \(\ell_1\), paired short primes satisfy
\[
s_1\equiv s_2\pmod{m_1}.
\]
For \(p_1\ne p_2\), \(s_1\ne s_2\), the inherited exact CRT formula is
\[
\frac{\rho}{m_1p_1p_2}
\equiv
\frac{N'}{m_1p_1p_2s_1}
+
N'\frac{s_1-s_2}{m_1}
\frac{\overline{p_1s_2}}{s_1p_2}
\pmod1,
\tag{459.5}
\]
up to the already-certified integer/trivial exponential.

Fix \((m_1,s_2,h)\), put
\[
q=s_1p_2,
\qquad
C=N'\frac{s_1-s_2}{m_1}\in\mathbb Z.
\]
Then the nonflat phase is exactly
\[
e_q\!\left(a_{q}\bar p_1\right),
\qquad
 a_q\equiv hC\bar s_2\pmod q.
\tag{459.6}
\]
This is Irving’s prime-reciprocal object with \(x=P\) and \(Q=SP\).

An independent exact checker in G459 verified (459.5)–(459.6) on 4160 nontrivial CRT instances with nontrivial common modulus \(m_1\).

---

## 3. Arbitrary physical subset and representation multiplicity

The physical modulus family is
\[
q=s_1p_2,\qquad s_1\asymp S,\quad p_2\asymp P,
\]
with both factors prime.

Inside (459.1), \(S<P\) by a fixed power. Hence for large \(N\), the two prime scales are disjoint. Unique factorization then gives **at most one physical pair** \((s_1,p_2)\) for each integer \(q\). There is no representation multiplicity factor.

The product range is \([SP,4SP]\), so two standard dyadic \(q\)-blocks suffice. After taking absolute values, the desired family is a subset of the nonnegative sum
\[
\sum_{q\asymp SP}\max_{(a,q)=1}|S_q(a;P)|.
\]
Therefore Irving’s complete modulus average immediately dominates the arbitrary physical subset. Logarithmic and first-high weights on \(s_1,p_2\) are divisor/polylogarithmically bounded and cost only \(N^{o(1)}\).

---

## 4. Smooth prime weights: source-compatible repair of the terse G455 sentence

The printed Theorem 1.1 does not itself state an arbitrary smooth weight in \(p\), so this point required reopening the proof.

Irving Section 3 works with bilinear sums
\[
W_{a,q}=\sum_{l\asymp L,m\asymp M\atop (lm,q)=1}
\alpha_l\beta_m e_q(alm),
\]
with arbitrary 1-bounded complex coefficients. In the proof of Theorem 1.1, after Vaughan decomposition, Irving explicitly notes that the physical restriction \(lm\asymp x\) may be introduced/removed by Fourier analysis in Type II, and similarly inserted in the Type-I proof. The estimates depend only on the ambient dyadic lengths, not on a special endpoint.

Consequently the same proof yields a uniform bound for prime sums over any subinterval of a fixed dyadic \(P\)-block, with the same right-hand side as (459.3) up to \(P^{o(1)}\). This is enough for Abel summation.

For the first CRT phase, the additional prime weight is
\[
w_q(p)=e\!\left(\frac{hN'}{m_1q p}\right)
\]
times inherited fixed-share smooth/logarithmic amplitudes. Since
\[
H\asymp \frac{m_1P^2S}{N},\qquad q\asymp SP,
\]
we have uniformly for \(|h|\le H\)
\[
\left|\frac{d}{dp}\frac{hN'}{m_1qp}\right|
\ll \frac1P
\qquad(p\asymp P),
\]
so the total variation of \(w_q\) on the block is \(O(1)\), uniformly in \(q\). Abel summation against the proof-level uniform interval version of Irving therefore gives
\[
\sum_{q\asymp Q}\max_{(a,q)=1}
\left|\sum_{p\asymp P}w_q(p)e_q(a\bar p)\right|
\ll N^{o(1)}B_I(Q,P),
\tag{459.7}
\]
where
\[
B_I(Q,P)=Q^{5/4}P^{5/8}+QP^{9/10}+Q^{7/6}P^{13/18}.
\]
Thus the smooth prime weight is legal; it simply needs this explicit source-proof bridge.

---

## 5. Irving source range

With \(Q=SP\) and \(x=P\), the lower theorem condition is
\[
P\ge (SP)^{2/3}
\iff
\boxed{\alpha\ge 2\nu}.
\]
The upper condition \(P\le (SP)^{3/2}\) is automatic for \(S>1\).

Throughout the strict G455 polygon, \(\alpha>1/2\) while the maximal \(\nu\) is below \(1/21\), so \(\alpha>2\nu\) with a large fixed margin. Irving’s source range causes no additional boundary.

The descended uses with modulus scale \(Q=P\) and prime scale \(x=P\) are also inside (459.4).

---

## 6. Cauchy target and complete S/H normalization

Cauchy in the long \(\ell_1\)-variable gives
\[
|D_{m_1}|^2\ll L(\log N)^{O(1)}T_{m_1},
\qquad L\asymp N/S.
\]
To gain a fixed power from the natural \(N\) scale it is enough to prove
\[
T_{m_1}\ll NS\,N^{-c}.
\tag{459.8}
\]
Thus \(NS=N^2/L\) is the correct second-moment target.

For the off-diagonal primitive sector Poisson has modulus \(m_1p_1p_2\), prefactor
\[
\frac{L}{m_1P^2},
\]
and material nonzero-frequency length
\[
H\asymp \frac{m_1P^2}{L}
=rac{m_1P^2S}{N}.
\]
For fixed \((m_1,s_2,h)\), Irving already sums the complete \((s_1,p_2)\) family. Restoring the outer \(s_2\)-family and all material frequencies gives
\[
T_{m_1,\mathrm{off}}^{\mathrm{prim}}
\ll
N^{o(1)}
\frac{L}{m_1P^2}\,S\,H\,B_I(SP,P).
\]
The prefactor and frequency count cancel **exactly**:
\[
\frac{L}{m_1P^2}H=1.
\]
Hence
\[
\boxed{T_{m_1,\mathrm{off}}^{\mathrm{prim}}\ll N^{o(1)}S\,B_I(SP,P).}
\tag{459.9}
\]
There is no missing later \(S\), \(P\), \(H\), or modulus-family restoration.

Comparing (459.9) with (459.8), it suffices that
\[
B_I(SP,P)<N^{1-c}.
\]
The three \(N\)-exponents are
\[
E_1=\frac{15}{8}\alpha+\frac54\nu,
\qquad
E_2=\frac{19}{10}\alpha+\nu,
\qquad
E_3=\frac{17}{9}\alpha+\frac76\nu,
\]
which are exactly equivalent to (459.1).

---

## 7. Nonprimitive numerator: exhaustive factor audit

For
\[
a_q\equiv hN'\frac{s_1-s_2}{m_1}\bar s_2\pmod{s_1p_2},
\]
\(s_2\) is automatically coprime to \(q=s_1p_2\). Therefore primitivity can fail only through
\[
hN'\frac{s_1-s_2}{m_1}.
\]

### 7.1 The giant factor p2

Because \(\alpha+\nu<1\) by a large margin in (459.1),
\[
H<P.
\]
Also \(|s_1-s_2|<S<P\). Thus \(p_2\) cannot divide \(h\) or \((s_1-s_2)/m_1\).

The only giant bad case is \(p_2\mid N'\). Since \(p_2>N^{1/2}\) and \(N'\le N\), there is at most one such prime. Bounding the \(p_1\)-sum trivially gives
\[
T_{p_2\mid N'}\ll N^{o(1)}S^2P.
\]
Relative to \(NS\), this is
\[
N^{\alpha+\nu-1+o(1)},
\]
a fixed power saving.

### 7.2 The short factor s1

Because \(s_1,s_2\in[S,2S)\), \(s_1\ne s_2\), and \(m_1\mid s_1-s_2\) with \(m_1=N^{o(1)}<s_1\),
\[
0<\left|\frac{s_1-s_2}{m_1}\right|<s_1.
\]
Hence \(s_1\nmid(s_1-s_2)/m_1\). The only short bad cases are \(s_1\mid h\) or \(s_1\mid N'\).

If \(s_1\mid h\), write \(h=s_1k\). The phase descends exactly from modulus \(s_1p_2\) to modulus \(p_2\). There are \(O(H/S)\) such frequencies for each \(s_1\), so summing \(s_1\) and these frequencies costs \(O(H)\), not \(SH\). Irving at \(Q=P,x=P\) gives
\[
T_{s_1\mid h}\ll N^{o(1)}S\,B_I(P,P).
\]

If \(s_1\mid N'\), fixed \(N'\) has at most
\[
\frac{\log N}{\log S}=\nu^{-1}+o(1)
\]
prime divisors in the \(S\)-block. On a compact positive-power cell this is \(O(1)\), and the same descended Irving bound gives
\[
T_{s_1\mid N'}\ll N^{o(1)}S\,B_I(P,P).
\]

Now
\[
B_I(P,P)\ll P^{19/10+o(1)},
\]
so both descended layers are power-small exactly when
\[
\alpha<10/19,
\]
which is already forced by the main inequality \(19\alpha+10\nu<10\).

Thus the max-over-primitive-residue interface is complete; no fixed-N target averaging is hidden.

---

## 8. Other inherited sectors do not restore the old wall

The remaining Route166/I29B sectors stay easier throughout (459.1):

- \(s_1=s_2\):
  \[
  D_{\mathrm{diag}}\ll NS^{-1/2+o(1)},
  \]
  fixed-power small for fixed \(\nu>0\).
- \(p_1=p_2\), \(s_1\ne s_2\): hard-hard vanishes in the primitive sector because it would force \(p\mid\ell_1(s_1-s_2)\) with \(|s_1-s_2|<p\); mean terms retain a \(1/p\) gain.
- zero frequency: the centered prime kernels have identical zero densities and cancel pointwise.
- completion/floor errors have relative size at most \(N^{\alpha+\nu-1+o(1)}\).
- the fixed-positive-power \(s\mid\ell\) correction has an explicit \(S^{-1}\)-type gain.
- \(b=0\) is excluded before Cauchy and \(b=1\) is killed by the inherited logarithmic weight.

No sector above imposes \(\alpha<17/33\) once the off-zero Bettin–Chandee estimate is replaced by Irving.

---

## 9. Exact envelope, corner, witness, and endpoint semantics

The three upper bounds for \(\nu\) are
\[
\frac{8-15\alpha}{10},
\qquad
\frac{10-19\alpha}{10},
\qquad
\frac{18-34\alpha}{21}.
\]
For \(\alpha>1/2\), the first exceeds the second by
\[
\frac{2\alpha-1}{5}>0,
\]
so it never binds.

The second and third meet when
\[
21(10-19\alpha)=10(18-34\alpha),
\]
which gives
\[
\boxed{\alpha=30/59,\qquad \nu=2/59.}
\]
The active upper line after the corner reaches height zero at
\[
10-19\alpha=0
\iff
\boxed{\alpha=10/19}.
\]
Thus the geometric claims in G455 are exact.

At the old wall \(\alpha=17/33\), the new binding upper bound is
\[
\boxed{\nu<7/330}.
\]
The extension in the horizontal projection is
\[
\frac{10}{19}-\frac{17}{33}=\boxed{\frac7{627}}.
\]

For the witness
\[
(\alpha,\nu)=\left(\frac{13}{25},\frac1{100}\right),
\]
Route166 fails while the Irving exponents are exactly
\[
E_1=79/80,
\qquad
E_2=499/500,
\qquad
E_3=1789/1800.
\]
The limiting second-moment margin is \(1/500\), hence \(1/1000\) after the outer Cauchy step before \(N^{o(1)}\) losses.

**Endpoint guardrail.** Since every theorem use requires fixed strict margin and G455 assumes \(\nu>0\), neither the point \((10/19,0)\) nor the boundary corner itself is proved. They describe the boundary of the certified-open region.

---

## 10. Hostile checklist

| Audit item | Verdict |
|---|---|
| Irving Theorem 1.1 source range | **PASS**: \(Q^{2/3}\le x\le Q^{3/2}\), automatic here |
| Composite modulus \(q=s_1p_2\) | **PASS**: theorem allows arbitrary integer moduli |
| Arbitrary subset of physical moduli | **PASS** after absolute values, by domination by the full positive \(q\)-sum |
| \(q=s_1p_2\) representation multiplicity | **PASS**: unique because prime scales are disjoint |
| Modulus-dependent numerator | **PASS** on primitive layer due to \(\max_{(a,q)=1}\) |
| Smooth / q-dependent prime weight | **PASS with clarification**: use proof-level interval uniformity + bounded-variation Abel |
| \(s_1\mid h\) descent | **PASS**: exact descent to \(p_2\), no extra \(S\) factor |
| \(s_1\mid N'\) descent | **PASS**: only \(O(1/\nu)\) short divisors; exact descent to \(p_2\) |
| giant \(p_2\mid N'\) | **PASS**: at most one giant prime, ratio \(SP/N\) |
| Cauchy target \(NS\) | **PASS** |
| Poisson prefactor / material H | **PASS**: exact cancellation \((L/(m_1P^2))H=1\) |
| Missing S or P family after Irving | **NO** |
| Boundary corner \((30/59,2/59)\) | **EXACT as boundary intersection** |
| right zero-height endpoint \(10/19\) | **EXACT as limiting positive-power endpoint** |
| theorem includes equality / \(\nu=0\) | **NO** |

## Final classification

**G455/Route196 survives hostile source audit.** It may be promoted as a hostile-certified **local fixed-positive-power first-high extension**, with the explicit smooth-weight proof bridge and endpoint wording above. This does not extend Route179’s subpower theorem to all powers, does not cover the equality boundary, and does not prove Goldbach.
