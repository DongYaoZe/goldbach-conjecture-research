# G513 RESULT — M1 low-conductor characters: polylog spectrum dies, mesoscopic spectrum remains

## Verdict

**NEGATIVE closure certificate with positive exact reductions. Goldbach remains OPEN.**

For the repaired Route207 M1 product variance
\[
V_A\ll QX N^{o(1)}+\mathcal E_{<K},
\qquad
\mathcal E_{<K}
=
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2,
\]
G513 does **not** prove the desired full estimate
\[
\boxed{\mathcal E_{<K}\ll QX N^{o(1)}}.
\]
What can be proved sharply is the following.

1. The **principal conductor is absent** from \(\mathcal E_{<K}\): reduced-residue centering has already removed it. The separate principal/Ramanujan packet remains the fixed-power-small Route207 term.
2. On each tensorized Route125 cell the actual product coefficient separates, so for primitive \(\chi\bmod d\)
   \[
   \sum_{p,t_1}a_{p,t_1}\chi(pt_1)=P_\chi T_{1,\chi}
   \]
   up to the inherited \(N^{o(1)}\)-\(L^1\) tensor mass. Hence one character has the exact normalized energy
   \[
   \boxed{
   \frac{\mathcal E_\chi}{QX}
   =
   \frac Kd
   \left|\frac{P_\chi}{P}\right|^2
   \left|\frac{T_{1,\chi}}{T_1}\right|^2
   N^{o(1)}.
   }
   \tag{1}
   \]
   A character can be dangerous only if
   \[
   \boxed{
   \left|\frac{P_\chi}{P}\right|
   \left|\frac{T_{1,\chi}}{T_1}\right|
   \gtrsim \sqrt{d/K}.
   }
   \tag{2}
   \]
3. Every **fixed or polylogarithmic conductor** \(d\le(\log N)^B\) is arbitrary-logarithmically negligible by the Siegel–Walfisz character theorem, uniformly for the actual prime scales \(P,T_1=N^{c+o(1)}\) on a strict M1 cell. This includes real/quadratic characters and any possible exceptional real character whose conductor happens to be polylogarithmic.
4. For a mesoscopic dyadic block \(d\asymp D<K\), Vaughan's Basic Mean Value Theorem gives the source-legal aggregate
   \[
   \boxed{
   \mathcal E_D
   \ll
   X^2N^{o(1)}
   \min_{L\in\{P,T_1\}}
   \left(D^{-1}+L^{-1/6}+DL^{-1/2}\right).
   }
   \tag{3}
   \]
   Vaughan explicitly notes that the middle \(L^{-1/6}\) term can be improved to \(L^{-1/5}\). Even with that improvement, (3) is **not** uniformly \(O(QX N^{o(1)})\) across hostile M1.
5. Landau–Page isolates at most **one very-near-one exceptional primitive character**, necessarily real quadratic. But it does **not** imply that every character violating (2) is that exceptional character. Current source-level bounds still leave a mesoscopic family of complex and ordinary real primitive characters at the theorem interface.
6. A possible exceptional primitive quadratic character of conductor \(d_0<K\) is not separately certified negligible. At the positive-energy level its worst normalized contribution is \(K/d_0\); after the repaired Route207 Cauchy inequality the corresponding possible excess over the critical covariance scale is
   \[
   \boxed{\sqrt{K/d_0}.}
   \tag{4}
   \]
   G497's exact cancellation of the imprimitive Gauss-sum Möbius lift factor does not remove this: the remaining nonresonant character packet is still \(q\)-dependent, so no standalone Pólya–Vinogradov/character-sum cancellation over the lift is source-legal.

Therefore the answer to the task's central question is:

\[
\boxed{
\text{No: current inputs do not reduce }\mathcal E_{<K}
\text{ to a finite/polylog exceptional conductor set.}
}
\]

The unresolved spectrum is the **mesoscopic primitive-conductor band**
\[
(\log N)^B\ll d<K,
\]
with real/quadratic, complex, and possibly one Page/Siegel exceptional character all requiring treatment. The true next theorem should control this aggregate at the \(QX\) scale, or project out the unique exceptional character and prove a stronger nonexceptional mean-value estimate for the actual two-prime product coefficients.

---

## 1. Exact M1 scales and physical coefficient

On the hostile three-prime fiber
\[
u=p\,t_1t_2,
\]
use
\[
Q=N^{1/2},\qquad M=PT_1T_2=N^\beta,
\qquad H=M/Q,
\]
\[
X:=PT_1=QK,
\qquad K=X/Q=H/T_2.
\]
The strict M1 range is
\[
\frac47<\beta<\frac7{12}.
\]
Writing
\[
a=3\beta-\frac32,
\quad m_-=2-3\beta,
\quad m_+=4\beta-2,
\quad b=\frac32-2\beta,
\]
the hostile fiber has
\[
\tau:=\log_NP\in(m_-,m_+),
\qquad
\sigma_1:=\log_NT_1=a-\varepsilon,
\]
and therefore
\[
\kappa:=\log_NK=\tau+\sigma_1-\frac12<\frac1{12}.
\]
On every fixed strict cell, both \(P\) and \(T_1\) are fixed positive powers of \(N\).

The Route125 smooth amplitude has already been certified tensor-separable with \(N^{o(1)}\)-\(L^1\) mass. Thus for a fixed tensor component
\[
a_{p,t_1}=\alpha_p\beta_{t_1},
\]
so multiplicativity gives exactly
\[
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)
=
\left(\sum_p\alpha_p\chi(p)\right)
\left(\sum_{t_1}\beta_{t_1}\chi(t_1)\right).
\]
This is the key physical structure absent from the arbitrary-sequence hostile stress test in G496.

---

## 2. Principal character

The corrected Route207 variance is obtained after centering
\[
\Delta_q(a)=A_q(a)-\overline A_q.
\]
Character orthogonality therefore contains only \(\chi\ne\chi_0\) modulo \(q\). In primitive-conductor language, the principal conductor \(d=1\) is not part of \(\mathcal E_{<K}\).

The principal/Ramanujan packet is a separate already-certified component of size
\[
\ll QH^2N^{o(1)},
\]
which is fixed-power small after the inherited \(H^{-1}\) Poisson factor. It must not be reintroduced into the low-conductor obstruction.

---

## 3. Single-character anatomy

For one primitive \(\chi\bmod d\), put
\[
U_\chi:=\frac{|P_\chi|}{P},
\qquad
V_\chi:=\frac{|T_{1,\chi}|}{T_1}.
\]
The tensor weights have only divisor/polylogarithmic size, so after harmless normalization \(U_\chi,V_\chi\le N^{o(1)}\).

The conductor weight is \(1/d\), hence
\[
\mathcal E_\chi
\ll
\frac{X^2}{d}U_\chi^2V_\chi^2N^{o(1)}.
\]
Since \(X=QK\),
\[
QX=Q^2K=\frac{X^2}{K}.
\]
Dividing gives (1). This formula is exact at power level and separates three independent questions:

- conductor multiplicity penalty \(K/d\);
- bias of primes \(p\sim P\) in \(\chi\);
- bias of tiny primes \(t_1\sim T_1\) in \(\chi\).

In particular a low conductor is not dangerous merely because it is low; it is dangerous only if both prime-supported factors retain enough common character bias to beat the threshold (2).

---

## 4. Polylogarithmic conductors are deleted

Vaughan's author lecture notes state the character Siegel–Walfisz theorem: for fixed \(A\), uniformly for
\[
q\le(\log x)^A,
\]
\[
\psi(x,\chi)-\delta(\chi)x
\ll_A x\exp(-c\sqrt{\log x}).
\]
For primitive nonprincipal \(\chi\), \(\delta(\chi)=0\).

Apply this at \(x\asymp P\) and \(x\asymp T_1\), then use partial summation for the actual smooth prime weights. Because both lengths are fixed powers of \(N\) on a strict M1 cell, for every fixed \(A_0\)
\[
U_\chi,V_\chi\ll_{A_0}(\log N)^{-A_0}
\]
uniformly for \(d\le(\log N)^B\), after choosing enough spare logarithms.

Summing the polylogarithmically many primitive characters/conductors still leaves arbitrary logarithmic saving. Therefore
\[
\boxed{
\mathcal E_{d\le(\log N)^B}
\ll_A QX(\log N)^{-A}
}
\]
for every fixed \(A\).

This statement is asymptotic and inherits the classical ineffectivity of Siegel–Walfisz. G513 does not claim an effective numerical starting point.

---

## 5. Mesoscopic aggregate from Vaughan's Basic Mean Value Theorem

Vaughan's Basic Mean Value Theorem states
\[
T(x,D):=
\sum_{d\le D}\frac d{\phi(d)}
\sum_{\chi\bmod d}^{*}
\sup_{y\le x}|\psi(y,\chi)|
\ll
\left(x+x^{5/6}D+x^{1/2}D^2\right)(\log xD)^3.
\tag{5}
\]
The source remarks that the middle term may be sharpened to \(x^{4/5}D\).

On a dyadic conductor block \(d\asymp D\), partial summation and \(d/\phi(d)\ge1\) yield, for a prime scale \(L\),
\[
\sum_{d\asymp D}\frac1d
\sum_{\chi\bmod d}^{*}
\frac{|L_\chi|}{L}
\ll
N^{o(1)}
\left(D^{-1}+L^{-1/6}+DL^{-1/2}\right).
\tag{6}
\]
Because \(U_\chi,V_\chi\le N^{o(1)}\), after normalization
\[
U_\chi^2V_\chi^2
\le N^{o(1)}\min(U_\chi,V_\chi).
\]
Multiplying (6) by \(X^2\) proves (3).

Relative to the target \(QX=X^2/K\), using the longer \(P\)-factor gives
\[
\boxed{
\frac{\mathcal E_D}{QX}
\ll
N^{o(1)}
\left(
\frac KD+K P^{-1/6}+KDP^{-1/2}
\right).
}
\tag{7}
\]
With Vaughan's noted stronger middle term, \(KP^{-1/6}\) becomes \(KP^{-1/5}\).

This is a real gain over the generic \(X^2\) estimate, but it does not close the full range.

---

## 6. Strict interior counter-witness to closure by the current mean value

Take the strict M1 cell
\[
\beta=\frac{349}{600},
\qquad
\tau=\frac{13}{40},
\qquad
\varepsilon=\frac1{1000}.
\]
Then
\[
a=\frac{49}{200},
\quad m_-=\frac{51}{200},
\quad m_+=\frac{49}{150},
\quad b=\frac{101}{300},
\]
and
\[
\sigma_1=\frac{61}{250},
\qquad
\sigma_2=\frac{19}{1500},
\qquad
\kappa=\frac{69}{1000}.
\]
All inequalities are strict, and
\[
\tau+\sigma_1+\sigma_2=\beta.
\]

The printed Vaughan middle term in (7) has exponent
\[
\kappa-\frac\tau6
=\frac{89}{6000}>0.
\]
Even replacing it by the stronger source-noted \(P^{-1/5}\) term leaves
\[
\boxed{
\kappa-\frac\tau5=\frac1{250}>0.
}
\]
Thus this current mean-value attachment is supercritical by a fixed power even on a genuine strict interior M1 cell.

At the formal hostile top \((\kappa,\tau)\to(1/12,1/3)\), the corresponding gaps tend to
\[
\frac1{36}
\quad\text{and}\quad
\frac1{60}
\]
respectively.

Therefore the failure is not an endpoint bookkeeping artifact.

---

## 7. Real/quadratic and exceptional characters

Landau–Page says that among primitive characters up to a scale \(K\), every zero sufficiently close to 1 satisfies the standard zero-free alternative except for at most one exceptional character; if it exists, that character is real quadratic and unique at that scale.

This is useful, but it is weaker than what G513 would need. The criterion (2) concerns **prime character sums**, not merely the existence of a zero inside the Landau–Page exceptional region. The available zero-free separation for all nonexceptional characters does not automatically force a fixed-power saving in both prime sums over the entire mesoscopic band \((\log N)^B<d<K\).

Accordingly the real spectrum decomposes into:

- principal: already removed;
- polylog real/quadratic: arbitrary-log small by Siegel–Walfisz;
- ordinary mesoscopic real/quadratic: still part of the mean-value remainder;
- at most one very-near-one Page/Siegel exceptional primitive quadratic character.

For the exceptional character \(\chi_{d_0}\), the trivial physical upper bound in (1) is
\[
\frac{\mathcal E_{\rm exc}}{QX}
\ll \frac K{d_0}N^{o(1)}.
\]
Therefore the repaired covariance estimate can still carry a factor as large as
\[
\sqrt{K/d_0}
\]
over the critical raw scale. Nothing in current Route207/G513 input makes this separately negligible when \(d_0\) is mesoscopic and substantially smaller than \(K\).

The usual explicit-formula picture gives the same warning: if a real zero \(\beta_0\) is extremely close to 1, a prime character sum may have size on the order of \(L^{\beta_0}\). To beat (2) one needs roughly a distance from 1 comparable to
\[
\frac{\log(K/d_0)}{2\log X}
\]
when both prime factors carry comparable exceptional bias. Classical Siegel ineffectivity does not give a uniform fixed-power separation strong enough to certify this for every fixed-power \(d_0<K\).

---

## 8. Complex characters

Complex primitive characters have no real Siegel zero, but this fact alone does not close (7). The Basic Mean Value Theorem controls them only in aggregate together with ordinary real characters, and the strict witness in Section 6 shows the available aggregate can remain supercritical.

Thus G513 cannot honestly replace the mesoscopic complex spectrum by a finite exceptional list. A new theorem would have to exploit the product structure more strongly than the one-factor first moment used in (3), for example a genuinely bilinear character mean value for
\[
P_\chi T_{1,\chi}
\]
with the \(1/d\) induced-character multiplicity built in.

---

## 9. Why G497's imprimitive Gauss cancellation does not finish the exceptional layer

G497 proves for squarefree \(q=fd\), with \(\chi\pmod q\) induced from primitive \(\psi\pmod f\),
\[
\tau_q(\chi)=\mu(d)\psi(d)\tau_f(\psi),
\]
so
\[
\mu(q)\tau_q(\chi)=\mu(f)\psi(d)\tau_f(\psi).
\]
Hence the outer Möbius factor attached to the imprimitive lift cancels exactly.

However, after this identity the exact nonresonant \((h,t_2)\) character packet still depends on the physical modulus \(q\). It is not a fixed coefficient times the standalone character \(\psi(d)\). Taking it outside and applying Pólya–Vinogradov would silently discard the \(q\)-dependent inverse-frequency geometry that Route207 is preserving.

Therefore G497 supplies a useful algebraic simplification, but not a theorem that makes an exceptional low primitive conductor physically negligible.

---

## 10. What is actually eliminated

| primitive character class | G513 status |
|---|---|
| principal | **removed exactly by centering** |
| fixed/polylog complex | **arbitrary-log negligible** by Siegel–Walfisz |
| fixed/polylog real/quadratic | **arbitrary-log negligible** by Siegel–Walfisz |
| mesoscopic complex \((\log N)^B\ll d<K\) | **OPEN at QX scale**; Vaughan mean value can be supercritical |
| mesoscopic nonexceptional real/quadratic | **OPEN at QX scale** for same reason |
| Page/Siegel exceptional primitive quadratic | **at most one**, but **not separately certified negligible** |
| all \(d\ge K\) | already controlled by G496 primitive large-sieve block |

If \(K\) itself is bounded by a fixed power of \(\log N\), then the entire low-conductor range \(d<K\) falls inside the Siegel–Walfisz regime and is arbitrary-logarithmically negligible. The obstruction discussed here is the genuinely mesoscopic/fixed-power \(K\) regime.

---

## 11. Sharp successor theorem targets

Two source-compatible targets emerge.

### Target A: product-character low-conductor theorem

Uniformly on strict M1 cells, prove
\[
\boxed{
\sum_{d<K}\frac1d
\sum_{\chi\bmod d}^{*}
|P_\chi T_{1,\chi}|^2
\ll QX N^{o(1)},
}
\]
with arbitrary logarithmic saving when needed for the Route125 lift. The theorem must use the simultaneous prime support of both factors; treating one factor trivially is quantitatively insufficient near the hostile top.

### Target B: exceptional projection + nonexceptional bilinear mean value

Project out the unique possible Landau–Page quadratic character, prove the same \(QX\) bound for all remaining primitive characters, and then treat the exceptional projected component inside the **full q-dependent nonresonant covariance**, not as a detached positive character energy.

The second step is essential: merely knowing there is at most one exceptional conductor does not show its physical Route207 contribution is small.

---

## 12. Source/status ledger

Project inputs:

- `synthesis/PARENT_ROUTE_197_hostile_certified_M1_short_frequency_resonance.md`;
- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md`;
- `outputs/G454/RESULT.md` for strict M1 geometry;
- `outputs/G496/RESULT.md` for the hostile conductor repair;
- `outputs/G497/RESULT.md` only for the exact induced Gauss/Möbius identity and its q-dependent guardrail.

Primary/author sources independently checked:

1. Robert C. Vaughan, *Math 571 Chapter 6: The Bombieri–Vinogradov Theorem* (author lecture notes, 13 Jan 2025), especially Theorem 2 (Siegel–Walfisz character variant) and Theorem 4 (Basic Mean Value Theorem), plus the explicit remark replacing \(x^{5/6}Q\) by \(x^{4/5}Q\).
2. Kevin Ford, James Maynard, Terence Tao, *Chains of large gaps between primes*, arXiv:1511.04468, Lemma 2.1 (Landau–Page theorem): the exceptional near-one zero, if present, belongs to a unique quadratic character at the chosen conductor scale.
3. Montgomery–Vaughan primitive large sieve is inherited through the already-hostile-certified G496 repair; G513 does not re-promote the false all-character version rejected there.

Claim classification:

- factorization and danger criterion (1)–(2): **proved lemma** from certified tensor structure;
- polylog conductor deletion: **literature-dependent proved consequence** of Siegel–Walfisz;
- dyadic estimate (3)/(7): **literature-dependent proved consequence** of Vaughan Basic Mean Value;
- strict interior supercritical witness: **proved exact arithmetic**;
- uniqueness/type of a Page/Siegel exceptional character: **literature** (Landau–Page);
- full \(\mathcal E_{<K}\ll QX\): **OPEN**;
- physical negligibility of the exceptional component: **OPEN**;
- Goldbach conjecture: **OPEN**.
