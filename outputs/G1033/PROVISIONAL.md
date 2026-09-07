# G1033 PROVISIONAL — strict-blind reconstruction of the U1 A0 principal resonance

Date: 2026-09-01
Strict-blind stage: frozen before reading G975–G977, G983, Route428/433 derivatives, or any broad repository search.

## Provisional verdict

\[
\boxed{\textbf{STRICT-BLIND RECONSTRUCTION PASS — THE MINIMAL LIVE PRINCIPAL RESONANCE IS NONZERO-SHIFT ONLY.}}
\]

Fix one sufficiently large adversarial even target \(N\) and one compact strict prime-residual U1 equality cell. Put

\[
L=\log N,\qquad Q_0=N^{1/2},\qquad P=N^\beta,\qquad
H=N^{\beta-1/2},
\]
\[
R=H^2,\qquad G=Q_0/R,\qquad \frac9{16}<\beta<\frac7{12}.
\]
On the physical prime-residual packet
\[
q_i=r_i p_i\asymp Q_0,\qquad r_i\asymp R\text{ prime},\qquad p_i\asymp G\text{ prime}.
\]
The exact quadratic/Gram incidence is
\[
\boxed{h_2q_1-h_1q_2=kn.}
\tag{P.1}
\]

The strict-blind reconstruction has two disjoint geometries.

### A. Zero shift \(k=0\): literal diagonal, not A0

Let
\[
e=(h_1,h_2),\qquad h_i=e a_i,\qquad (a_1,a_2)=1.
\]
Then \(k=0\) gives
\[
a_2q_1=a_1q_2.
\tag{P.2}
\]
Since \((a_1,a_2)=1\), there is an integer \(t\) such that
\[
q_1=a_1t,\qquad q_2=a_2t.
\tag{P.3}
\]
On a strict cell \(|a_i|\ll H L^B\), while
\[
R=H^2\gg H L^B,\qquad G\gg R.
\]
Every positive divisor of the semiprime \(q_i=r_ip_i\) smaller than \(R\) is \(1\). Hence \(|a_1|=|a_2|=1\). Equation (P.2) then forces the same sign and
\[
q_1=q_2.
\]
Because the residual and giant prime boxes are disjoint, unique factorization gives
\[
\boxed{r_1=r_2,\qquad p_1=p_2,\qquad h_1=h_2.}
\tag{P.4}
\]
Thus the complete proportional \(k=0\) family collapses to the literal Gram diagonal. This is the exact zero-shift geometry already required to be geometrically separated/compensated before any centered nonzero-shift theorem. It is not an opposite copy of A0 and cannot be reused to cancel a \(k\ne0\) main.

The principal character projector alone does not remove (P.4): the diagonal unit pair carries coefficient \(1-1/(n-1)\). Therefore zero-shift diagonal compensation and principal/uniform character centering are distinct chronological operations.

### B. Nonzero shift \(k\ne0\): bounded quotient determinant shell

For \(k\ne0\), exact gcd descent gives
\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad (a_1,a_2)=1,
\qquad c=k/e\ne0.
\tag{P.5}
\]
Since \(k=O(1)\) on the compact physical cell, both \(e\) and \(c\) range over only \(O(1)\) states. Equation (P.1) becomes
\[
\boxed{a_2q_1-a_1q_2=cn}
\tag{P.6}
\]
and, with \(q_i=r_ip_i\),
\[
\boxed{a_2r_1p_1-a_1r_2p_2=cn.}
\tag{P.7}
\]
The prime-residual nonzero geometry has \((q_1,q_2)=1\), and for fixed \((q_1,q_2,n,k)\) the legal material box contains at most one pair \((h_1,h_2)\). Thus there is no latent long one-dimensional \(h\)-sum after the outer semiprimes are frozen.

On the exact incidence, the inherited reciprocal phases collapse to
\[
\boxed{e\!\left(-\frac{Nk}{q_1q_2}\right),}
\tag{P.8}
\]
which has only \(O(1)\) dyadic variation and is independent of the hard prime \(n\) after incidence. The prime-residual Möbius pair is \(+1\), the original \(\kappa=\mu*\mu\) coordinate contributes \(\kappa(1)=1\), and the normalized root number has already reassembled linearly and then met its conjugate in the Gram. None is a reusable sign.

## Exact A0 after the closed pieces are removed

For the nonzero-shift packet the exact principal-centered decomposition is
\[
\boxed{\mathcal U=\mathcal A_0+\mathcal A_1+\mathcal B,}
\tag{P.9}
\]
where \(\mathcal B\) is singular-series-centered Stage B and \(\mathcal A_1\) is the centered/nonconstant Stage-A local-density covariance. Frozen G913 closes \(\mathcal B\) at arbitrary fixed logarithmic precision, while repaired G915 and strict-blind G916 close \(\mathcal A_1\) with fixed power on every compact strict cell. Consequently
\[
\boxed{
\mathcal U_{\rm pr,strict}^{k\ne0}
=\mathcal A_0
+O\!\left(Q_0P L^{-4-\delta}\right)
}
\tag{P.10}
\]
for some fixed cell-dependent \(\delta>0\).

The literal A0 scalar is
\[
\boxed{
\mathcal A_0(N)
=\sum_{(e,c)\in\mathcal K_N}
\varkappa_E(c)\,\mathcal X_{e,c}(N),
\qquad
\varkappa_E(c)=\mathfrak A_E(c)-1,
}
\tag{P.11}
\]
with
\[
\boxed{
\mathcal X_{e,c}(N)
=\sum_j\int
\mathcal C_{j,1}(ea_1;r_1p_1)
\overline{\mathcal C_{j,2}(ea_2;r_2p_2)}
\,e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
\,d\nu^{\rm phys}_{j,e,c,N}.
}
\tag{P.12}
\]
The measure retains the exact determinant shell (P.7), one-count, prime residuals, hard prime, primitive material gcd and all conditioned local data. The opposite orientation obeys
\[
\mathcal X_{e,-c}=\overline{\mathcal X_{e,c}},
\qquad
\varkappa_E(-c)=\varkappa_E(c)\in\mathbb R,
\tag{P.13}
\]
so the complete physical orbit is twice a real part, not an antisymmetric zero.

## Reconstruction of the principal-resonance mechanism

The actual material coefficient on a smooth Route125 cell is
\[
c_h=\widehat W(h/H_q),\qquad H_q\asymp H.
\tag{P.14}
\]
A genuine additive material frequency modulo \(D\le L^B\) is power-small unless an exact divisor restriction has made it principal. More precisely, for a one-side restriction \(d\mid a\), a unit frequency modulo \(D\) becomes principal exactly when
\[
\boxed{D\mid d.}
\tag{P.15}
\]
At the joint determinant-circle level, a major denominator \(s\) produces material additive modes on the two sides. If the active divisor/projector state forces both side modes to be principal, the Poisson/Ramanujan saving disappears and the slow material sums return their uniform divisor densities.

For the full primitive/local-divisor expansion, write the active divisibility moduli schematically as
\[
m_1=[d_0,d_1],\qquad m_2=[d_0,d_2],
\tag{P.16}
\]
where \(d_0\) is the common primitive-gcd projector and \(d_1,d_2\) are local Euler divisor states. The exact simultaneous principal condition for a circle/Ramanujan denominator \(s\) is
\[
\boxed{s\mid m_1\quad\text{and}\quad s\mid m_2.}
\tag{P.17}
\]
The sufficient subcase \(s\mid d_0\) is the common-gcd resonance emphasized in the circle picture, but it is not the only representation of the same constant Euler channel: local states \(d_1,d_2\) can also principalize both sides. All such resonant states must be summed coherently rather than declared separately negligible.

Weighted Abel sampling gives
\[
\sum_{m\mid a}f(a)=\frac1m\sum_af(a)+O(\|f\|_{BV}),
\tag{P.18}
\]
so each resonant state returns precisely its uniform CRT density. Summing the complete absolutely convergent primitive/local divisor family reconstructs the constant projection \(\mathfrak A_E(c)\). The centered A1 theorem removes the difference \(\mathfrak S_E-\mathfrak A_E(c)\); Stage B removes \(\mathcal I-\mathfrak S_E\mathcal V_E\). Therefore the only material major eigenchannel left is the constant one
\[
\boxed{\varkappa_E(c)=\mathfrak A_E(c)-1.}
\tag{P.19}
\]

This gives the minimal live principal resonance in two equivalent languages.

### Collapsed Stage-A language

\[
\boxed{
\text{minimal survivor}
=\sum_{(e,c)}(\mathfrak A_E(c)-1)\,\mathcal X_{e,c}(N),
\qquad c\ne0.
}
\tag{P.20}
\]
No nonconstant Euler mode, no Stage-B discrepancy, no zero-shift diagonal, no residual Möbius sign and no root-number phase remains in this representation.

### Pre-collapse resonant-major language

Keep the determinant (P.1) before Stage-A volume and keep the physical divisor/projector states uncollapsed. Delete all genuinely nonprincipal material major modes. The live family is exactly the union of states satisfying the simultaneous principal condition (P.17), with their actual Poisson coefficients and exact one-count. Its uniform CRT main is the constant projection; any theorem that first replaces those states by their uniform density has already returned to (P.20).

Thus the sharp remaining theorem must beat the uniform CRT prediction **inside the signed resonant family**, before positive separation, or directly bound the collapsed aggregate A0 scalar.

## Weakest sufficient successor theorem

The weakest literal fixed-target theorem at the collapsed interface is: for some fixed \(\delta>0\),
\[
\boxed{
\left|
2\sum_{c>0}\varkappa_E(c)
\operatorname{Re}\sum_{e:(e,c)\in\mathcal K_N}\mathcal X_{e,c}(N)
\right|
\ll Q_0P L^{-4-\delta}.
}
\tag{P.21}
\]
This is weaker than a separate theorem for each \(c\) or \((e,c)\).

Equivalently, before CRT collapse, prove the same fixed logarithmic saving for the complete signed resonant-divisor major family satisfying (P.17), retaining the exact determinant, actual material Poisson coefficients, one-count, residual/giant/hard prime state and fixed target. A standard theorem that merely rederives the uniform local density cannot close the problem because its major main is exactly A0.

## Blind claim ledger

| item | provisional status |
|---|---|
| \(k=0\) proportional family on prime-residual strict cell | **PROVED: literal diagonal only** |
| principal character centering itself removes that diagonal | **NO** |
| zero-shift diagonal is an opposite A0 copy | **NO; disjoint support and chronology** |
| \(k\ne0\) gcd descent \(e\mid k\), bounded \(c=k/e\ne0\) | **PROVED / frozen ancestry** |
| nonzero determinant shell | **PROVED exact** |
| reciprocal pair phase after incidence | **slow factor (P.8), exact** |
| residual Möbius / kappa / root number available again | **NO** |
| Stage B | **CLOSED by frozen G913** |
| centered Stage-A A1 | **CLOSED after G915 repair and G916 duplicate** |
| nonprincipal bounded/polylog material modes | **power-small** |
| simultaneous principal condition after divisor restrictions | **(P.17)** |
| all resonant divisor states together reconstruct \(\mathfrak A_E(c)\) | **exact consequence of Abel/CRT + frozen local algebra** |
| minimal live principal channel after closed pieces | **A0 constant Euler eigenchannel on \(k\ne0\) shell** |
| A0 fixed-log bound | **OPEN** |
| U1 / Goldbach | **OPEN** |

## Strict-blind provenance used before this freeze

Direct-open positive inputs only:

- `00_RESEARCH_PROTOCOL.md`;
- G917, G918, G919, G924;
- exact earlier ancestry directly named there: G706, G819, G820, G864, G628, G671, G605;
- closed-piece certificates G913, G915, G916.

No G975–G977, G983, Route428/433 derivative, sibling search, or broad repository search was read before this provisional freeze. No new external analytic theorem is used positively: the new work above is exact divisibility/semiprime geometry, Poisson/Ramanujan resonance algebra, and integration of frozen project theorems.

\[
\boxed{\textbf{PROVISIONAL: A0 is the unique live nonzero-shift principal resonance; zero shift is the separate literal diagonal. Goldbach remains OPEN.}}
\]
