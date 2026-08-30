# G371 RESULT — Route141 dual Siegel–Walfisz audit

## Verdict

**POSITIVE LEMMA / PARTIAL THEOREM REGION, with one proof repair.**

The central Route141 claim survives independent audit:

\[
\boxed{\kappa=\mu*\mu\text{ satisfies Maynard's exact Siegel–Walfisz condition},}
\]
including Maynard's auxiliary \((n,d)=1\) requirement and uniformity in every modulus \(q\). Moreover, for every fixed \(C\),
\[
\boxed{
\kappa(n)(n/X)^{it}\text{ satisfies the same condition uniformly for }|t|\le(\log N_G)^C,
}
\]
in the fixed-power scales occurring in Route141.

Therefore \(\kappa(m)\) can legally occupy the **Siegel–Walfisz \(n\)-side** of Maynard Proposition 5.3 (`prpstn:Zhang`) after the Route125/138 polylogarithmic Mellin separation. The resulting dual reduced-factorable discrepancy polygon is exactly
\[
\boxed{
22\alpha-5\beta<9-15\epsilon,
\qquad
12\alpha+5\beta<9-15\epsilon,
}
\]
for the fixed \(\epsilon>0\) in Maynard's source. The epsilon-free version is only the compact-interior/open-limit shorthand.

The repair is that the naive half-hyperbola proof cannot apply a merely dyadic SW statement directly to the central short interval \(\sqrt X<u<\sqrt{2X}\). One must first derive a maximal/interval Möbius SW estimate. That derivation is elementary from Maynard's exact dyadic SW definition and closes the gap.

This remains a **partial arithmetic-anatomy discrepancy theorem**, not a whole-box theorem and not a Goldbach proof.

---

## Primary-source ledger

### Maynard
James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1, 15 June 2020; later Memoirs of the AMS 306 (1544), 2025.

Local primary source used:
`literature/maynard_2006.08250_source.tar`

SHA-256:
`c7ad67993081a9901ae8c7a6c2d6641afab3b3e645bb1dbf2cdfcb73f0550af0`

Exact source locations:

- **Definition 1, equation (4.1), printed p. 8** of arXiv v1. A complex sequence \(\alpha_n\) is SW if for every \(d,q\ge1\), \((a,q)=1\), every \(A>1\),
  \[
  \left|
  \sum_{\substack{n\sim Y\\n\equiv a(q)\\(n,d)=1}}\alpha_n
  -\frac1{\phi(q)}\sum_{\substack{n\sim Y\\(n,dq)=1}}\alpha_n
  \right|
  \ll_A \frac{Y\tau(d)^{O(1)}}{(\log Y)^A}.
  \]
  Immediately afterwards Maynard explicitly states that \(\alpha_n=\mu(n)\) satisfies this condition.
- **Proposition 5.3, printed p. 9**, source label `prpstn:Zhang`, “Type II estimate near \(x^{1/2}\).” It assumes divisor-bounded complex coefficients, requires the coefficient \(\alpha_n\) on the \(n\)-variable to satisfy (4.1), and for
  \[
  Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
  \]
  requires
  \[
  Q_1^7Q_2^{12}<x^{4-10\epsilon},
  \qquad
  x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1}.
  \]
  It then gives an \(x(\log x)^{-A}\) L1 discrepancy bound over the full \(q_1,q_2\) family, with nested residue suprema.

No DRZ result was used; arXiv:2601.00292 v1 remains excluded by the task guardrail.

---

## Reusable coefficient lemma

### Lemma
Let \(\kappa=\mu*\mu\). Fix \(C>0\). For every \(A>1\), uniformly in \(d,q\ge1\), \((a,q)=1\), and uniformly in \(|t|\le(\log X)^C\),
\[
\begin{aligned}
&\sum_{\substack{n\sim X\\n\equiv a(q)\\(n,d)=1}}
\kappa(n)(n/X)^{it}
-\frac1{\phi(q)}
\sum_{\substack{n\sim X\\(n,dq)=1}}
\kappa(n)(n/X)^{it} \\
&\hspace{8em}\ll_{A,C}
\frac{X\tau(d)^{O(1)}}{(\log X)^A}.
\end{aligned}
\]
Also \(|\kappa(n)|\le\tau(n)\).

### Proof
Maynard Definition 1 plus his explicit assertion for \(\mu\) first gives dyadic Möbius SW for every spare logarithmic exponent. From dyadic shells down to \(T^{1/2}\), with the remaining initial segment bounded trivially, one obtains the maximal cumulative form
\[
D_\mu(T;q,a,d)
\ll_B T\tau(d)^{O(1)}(\log T)^{-B}
\]
uniformly in all \(q,d,a\). Subtracting endpoints gives the same quality for intervals with comparable endpoints.

Abel summation with \(w_t(u)=(u/Y_0)^{it}\), \(|w_t'(u)|=|t|/u\), therefore gives for every interval \(I\) at scale \(Y\)
\[
\Delta_{\mu,t}(I;q,a,d)
\ll_B (1+|t|)Y\tau(d)^{O(1)}(\log Y)^{-B}.
\]

Now expand \(\kappa\) symmetrically into unordered factor pairs. For \(X<uv\le2X\), write the off-diagonal contribution with \(u<v\), so \(u<\sqrt{2X}\). Since \((a,q)=1\), the progression condition \(uv\equiv a\pmod q\) forces \((u,q)=(v,q)=1\); together with \((uv,d)=1\), the outer variable is restricted to \((u,dq)=1\). For fixed such \(u\), the inner residue is the reduced class \(a\bar u\pmod q\), and its principal comparison is exactly \((v,dq)=1\).

The inner interval is
\[
I_u=(X/u,2X/u]\quad(u\le\sqrt X),
\]
and
\[
I_u=(u,2X/u]\quad(\sqrt X<u<\sqrt{2X}).
\]
Thus its scale is at least \(\asymp\sqrt X\). Applying the twisted interval Möbius SW bound and summing the outer variable gives
\[
\ll_B
\frac{(1+|t|)\tau(d)^{O(1)}}{(\log X)^B}
\left(
\sum_{u\le\sqrt X}\frac Xu
+\sum_{\sqrt X<u<\sqrt{2X}}\sqrt X
\right)
\]
\[
\ll_B \frac{(1+|t|)X\tau(d)^{O(1)}\log X}{(\log X)^B}.
\]
The diagonal \(u=v\) has only \(O(\sqrt X)\) terms. Choosing \(B=A+C+3\) proves the stated bound.

### Why the auxiliary \((n,d)=1\) condition is exact
For a target pair \(uv\equiv a(q)\) with \((a,q)=1\),
\[
(uv,d)=1\iff (u,d)=(v,d)=1,
\]
and \((uv,q)=1\) is automatic. The principal term requires \((uv,dq)=1\). Hence after fixing \((u,dq)=1\), the inner discrepancy is precisely Maynard's Definition 1 with the **same** auxiliary \(d\). No enlarged modulus, residue loss, or extra \(\tau(q)\) factor occurs.

---

## Mellin-twist audit

The Route125/138 separation uses a polylogarithmic Mellin-frequency cutoff. A separated mode places a factor of the form
\[
(m/M)^{it},\qquad |t|\le (\log N_G)^C,
\]
on \(\kappa(m)\). In the fixed-power Maynard region \(M=N_G^{\beta+o(1)}\) with \(\beta>0\), \(\log M\asymp\log N_G\), so the coefficient lemma above is uniform over every retained mode after requesting \(C+O(1)\) spare logarithmic powers.

The twist has modulus one, so it does not change \(|\kappa(m)|\le\tau(m)\). The smooth \(f\)-side, `log f`, `log b`, and normalization factors can be scaled to bounded/smooth coefficients with only global polylogarithmic losses; those are absorbed by increasing the logarithmic saving requested from Proposition 5.3.

Thus the dual orientation is not invalidated by the Mellin separation.

---

## Exact dual Maynard polygon

Let the Goldbach-scale dyadic parameters be
\[
A=N_G^\alpha,\qquad M=N_G^\beta,\qquad F=N_G^{1-\beta},
\]
and select a reduced squarefree modulus factorization
\[
a=q_1q_2,
\qquad
q_1\asymp x^\rho,
\qquad
q_2\asymp x^{\alpha-\rho},
\]
with the product-progression scale \(x\asymp N_G\) up to fixed/polylog factors. Since \(Q_1Q_2=x^{1/2+\delta}\),
\[
\delta=\alpha-\frac12.
\]

If the SW-side length is \(x^\gamma\), Maynard Proposition 5.3 gives
\[
12\alpha-5\rho<4-10\epsilon,
\]
\[
2\alpha-1+\rho+\epsilon<\gamma,
\]
\[
\gamma<1-\rho-\epsilon.
\]
So the selected factor exponent must lie in
\[
\boxed{
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min\{\gamma-2\alpha+1-\epsilon,\ 1-\gamma-\epsilon\}.
}
\]
This interval is nonempty exactly when
\[
\boxed{
22\alpha-5\gamma<9-15\epsilon,
\qquad
12\alpha+5\gamma<9-15\epsilon.
}
\]

For the **dual Route141 orientation**, take the \(m\)-variable with \(\kappa(m)\) as Maynard's SW variable, so \(\gamma=\beta\). Hence
\[
\boxed{
22\alpha-5\beta<9-15\epsilon,
\qquad
12\alpha+5\beta<9-15\epsilon.
}
\]

### Square-root slice
At \(\alpha=1/2\),
\[
\frac25+2\epsilon<\rho<\min\{\beta-\epsilon,1-\beta-\epsilon\},
\]
so a factor exists exactly when
\[
\boxed{
\frac25+3\epsilon<\beta<\frac35-3\epsilon.
}
\]
Thus the dual orientation does **not** move the first epsilon-free Route138 wall \(2/5<\beta<3/5\).

### Endpoint and genuine dual wing
The dual polygon is nonempty only for
\[
\alpha<\frac9{17},
\]
and its limiting endpoint is \((\alpha,\beta)=(9/17,9/17)\). The original smooth-\(f\) orientation has limiting \(\beta=8/17\). Their union is strictly larger away from \(\alpha=1/2\); for example
\[
(\alpha,\beta)=\left(\frac{51}{100},\frac{14}{25}\right)
\]
satisfies the dual inequalities strictly but fails the original smooth-\(f\) first inequality.

---

## Fixed-\(N_G\) audit

Maynard Proposition 5.3 has the residue structure
\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(r,q_1q_2)=1\\r\equiv b(q_1)}}|\Delta(r;q_1q_2)|.
\]

For the fixed even Goldbach target \(N_G\), on the reduced modulus sector \((q_1q_2,N_G)=1\), choose
\[
b=N_G\pmod{q_1},
\qquad
r=N_G\pmod{q_1q_2}.
\]
The required \(b\) is independent of \(q_2\), and \(r\equiv b\pmod{q_1}\) automatically. Hence Maynard's nested suprema cover the fixed target **pointwise**. There is no averaging over \(N_G\), no shift averaging, and no substitution of an averaged-target theorem.

The map does not directly include the nonreduced sector \((a,N_G)>1\); that requires a separate gcd-layer argument and is outside this G371 lemma.

---

## Factorability / sign / family audit

Proposition 5.3 already sums the full ordered \((q_1,q_2)\) family in L1. Route141 therefore incurs no polynomial restoration of a factor family after theorem use.

The original modulus coefficient \(\mu(a)\) may be preserved until the theorem interface. There, \(|\mu(a)|\le1\), and the theorem's L1 discrepancy legitimately controls the selected squarefree factorable subsector. If one modulus has multiple admissible divisor pairs, summing all such pairs merely overcounts a nonnegative L1 majorant by an amount already present in the theorem's pair-sum; a deterministic factor selection is also possible.

The proposition does **not** say that every squarefree modulus has such a divisor. The precise factorability requirement is the nonempty \(\rho\)-window above. Prime, rough-composite, or otherwise nonfactorable modulus anatomies remain outside this theorem.

---

## Quantitative ledger

- Goldbach target: fixed \(N_G\); no averaging.
- Product progression: \(mf\asymp x\asymp N_G\) up to fixed/polylog share factors.
- Modulus: \(a\asymp N_G^\alpha\), reduced sector \((a,N_G)=1\).
- Selected factors: \(q_1\asymp x^\rho\), \(q_2\asymp x^{\alpha-\rho}\).
- Dual SW side: \(m\asymp M=N_G^\beta\), coefficient \(\kappa(m)(m/M)^{it}\).
- Other bilinear side: \(f\asymp F=N_G^{1-\beta}\), smooth/divisor-bounded after normalization.
- Coefficient norm: \(|\kappa(m)|\le\tau(m)\); Mellin twist modulus one.
- Mellin frequencies: \(|t|\le(\log N_G)^C\); absorbed by spare SW log powers.
- Theorem output: \(x(\log x)^{-A}\) L1 discrepancy for arbitrary fixed \(A\).
- Route target: after restoring only polylogarithmic tensor/log factors, choose theorem saving with sufficient spare powers to obtain \(o(N_G/\log N_G)\) on the selected fixed-margin factorable discrepancy.
- Exact fixed-margin polygon: \(22\alpha-5\beta<9-15\epsilon\), \(12\alpha+5\beta<9-15\epsilon\).
- Whole-box completion: **not obtained**; nonfactorable discrepancy and sectorwise principal bookkeeping remain.

---

## Reusable statement

**Dual-SW Maynard interface.** On every fixed-power, reduced factorable Route125/138 product-progression cell for which there exists \(\rho\) satisfying
\[
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min\{\beta-2\alpha+1-\epsilon,1-\beta-\epsilon\},
\]
the coefficient \(\kappa(m)=\mu*\mu(m)\), including every polylogarithmic Mellin twist produced by the standard tensor separation, is an admissible Siegel–Walfisz coefficient in Maynard Proposition 5.3. Therefore the complete selected \((q_1,q_2)\)-family **centered discrepancy** is \(O_A(N_G(\log N_G)^{-A})\) up to the already-audited polylogarithmic weight losses.

This statement is pointwise in the fixed target \(N_G\), but only for the reduced factorable arithmetic anatomy. It does not delete a partial principal term or cover the nonfactorable complement.

## Goldbach

**OPEN.** No full closure is claimed.
