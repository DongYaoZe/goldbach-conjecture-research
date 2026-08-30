# G371 TRACE — blind audit of Route141 dual Siegel–Walfisz orientation

Date: 2026-08-30
Task: independently audit whether \(\kappa=\mu*\mu\), including the polylogarithmic Mellin twists produced by the Route125/138 separation, satisfies Maynard's exact Siegel–Walfisz condition and may occupy the SW side of Proposition 5.3 (`prpstn:Zhang`).

## Execution / independence

- Started NEW durable Local Shell logical session `s_90dee45bb514825dceafbedc` in Goal mode.
- Initial `child-bind-session goldbach-g371-260830` failed because the LWS registry had an orphan `tasks` row for G371 but no `worker_protocol_tasks`, `child_dispatches`, `child_spawn_attempts`, worker, or session state.
- Verified those absences, removed only the orphan QUEUED registry row, recreated the official child dispatch under parent `goldbach-main-260828` using `tasks/G371_PROMPT.txt`, then bound the session successfully. No browser replay occurred.
- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G371.md`, parent Routes 097, 135, 138, 140, 141, and Maynard's primary source independently.
- Did **not** read any sibling `RESULT.md` / `TRACE.md`.
- DRZ arXiv:2601.00292 v1 was not used.
- No Lean/lake and no push.

## Primary source provenance

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1 (15 Jun 2020), later Memoirs AMS 306 (1544), 2025.

Local primary-source archive:
`literature/maynard_2006.08250_source.tar`
SHA-256:
`c7ad67993081a9901ae8c7a6c2d6641afab3b3e645bb1dbf2cdfcb73f0550af0`

Exact source locations checked both in `Uniform.tex` and the arXiv v1 PDF:

1. **Definition 1 (Siegel–Walfisz condition), equation (4.1), printed p. 8.** For every \(d,q\ge1\), \((a,q)=1\), and every \(A>1\),
   \[
   \left|\sum_{\substack{n\sim Y\\ n\equiv a\pmod q\\(n,d)=1}}\alpha_n
   -\frac1{\phi(q)}\sum_{\substack{n\sim Y\\(n,dq)=1}}\alpha_n\right|
   \ll_A \frac{Y\tau(d)^{O(1)}}{(\log Y)^A}.
   \]
   Immediately after the definition Maynard explicitly states that \(\alpha_n=\mu(n)\) satisfies it.
2. **Proposition 5.3 (Type II estimate near \(x^{1/2}\)), printed p. 9, source label `prpstn:Zhang`.** It assumes \(|\alpha_n|,|\beta_m|\) divisor-bounded, requires **\(\alpha_n\)** (the \(n\)-side) to satisfy (4.1), and if \(Q_1Q_2=x^{1/2+\delta}\), \(NM\asymp x\),
   \[
   Q_1^7Q_2^{12}<x^{4-10\epsilon},\qquad
   x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1},
   \]
   then gives an \(x(\log x)^{-A}\) L1 discrepancy bound over the complete \(q_1,q_2\) family with the nested residue suprema.

The source's `N` in Proposition 5.3 is the **SW-side bilinear length**, not the fixed Goldbach target. I use \(X\) below for the arithmetic-function scale and \(N_G\) when a Goldbach target needs to be named.

---

## 1. Maximal/interval Möbius SW from Maynard's dyadic SW

A direct hyperbola split for \(\kappa\) has a central cap \(\sqrt X<u<\sqrt{2X}\), where the inner \(v\)-interval is \((u,2X/u]\), not exactly a full dyadic shell. Therefore Route141's one-line phrase “apply SW to the inner interval” needs a repair.

Fix \(q,d,a\), \((a,q)=1\), and define the cumulative Möbius discrepancy
\[
D_\mu(T):=
\sum_{\substack{n\le T\\n\equiv a(q)\\(n,d)=1}}\mu(n)
-\frac1{\phi(q)}\sum_{\substack{n\le T\\(n,dq)=1}}\mu(n).
\]
Maynard's dyadic SW statement for \(\mu\) gives, for every spare exponent \(B\),
\[
D_\mu(2Y)-D_\mu(Y)
\ll_B Y\tau(d)^{O(1)}(\log Y)^{-B}
\]
uniformly in **all** \(q,d,a\) allowed by Definition 1.

Decompose \((0,T]\) into shells \((T/2^{j+1},T/2^j]\) only down to scale \(T^{1/2}\). Their total SW error is
\[
\ll_B T\tau(d)^{O(1)}(\log T)^{-B},
\]
while the remaining initial segment has trivial size \(O(T^{1/2})\), including its principal comparison. Hence, after choosing \(B\) with spare powers,
\[
\boxed{D_\mu(T)\ll_A T\tau(d)^{O(1)}(\log T)^{-A}}
\]
for every fixed \(A\), uniformly in \(q,d,a\). Subtracting two endpoints gives the same-quality estimate for any interval whose endpoints are comparable.

This maximalization is what makes the central hyperbola cap legal.

---

## 2. Polylog Mellin twists of Möbius

For a fixed scale \(Y_0\), set \(w_t(y)=(y/Y_0)^{it}\). On an interval \(I=(L,R]\) with \(L\asymp R\asymp Y\), Abel summation against the cumulative discrepancy above gives
\[
\Delta_{\mu,t}(I)
= w_t(R)D_\mu(R)-w_t(L)D_\mu(L)
 -\int_L^R D_\mu(u)w_t'(u)\,du,
\]
and \(|w_t'(u)|=|t|/u\). Therefore
\[
\boxed{
\Delta_{\mu,t}(I)
\ll_B (1+|t|)Y\tau(d)^{O(1)}(\log Y)^{-B}.
}
\]
If \(|t|\le (\log N_G)^C\) and \(Y=N_G^{\eta+o(1)}\) with fixed \(\eta>0\), then \((\log N_G)^C\asymp (\log Y)^C\). Requesting \(B=A+C+O(1)\) gives arbitrary prescribed SW power \(A\), uniformly over every such Mellin mode.

Thus \(\mu(n)n^{it}\) has the exact auxiliary-\(d\), all-\(q\) SW discrepancy needed below for polylogarithmic \(t\).

---

## 3. Exact hyperbola proof for \(\kappa=\mu*\mu\)

Let
\[
\kappa(n)=\sum_{uv=n}\mu(u)\mu(v).
\]
We prove Maynard's SW discrepancy for the twisted sequence
\[
\kappa_t(n):=\kappa(n)(n/X)^{it},\qquad n\sim X,
\]
uniformly for \(|t|\le (\log N_G)^C\) in the fixed-power ranges used by Route141. The untwisted case is \(t=0\).

Because the convolution is symmetric,
\[
\sum_{uv=n}\mu(u)\mu(v)(uv/X)^{it}
=2\sum_{u<v,\,uv=n}\mu(u)\mu(v)(uv/X)^{it}
+\mathbf 1_{n=\square}\mu(\sqrt n)^2(n/X)^{it}.
\]
For \(X<n\le2X\), every off-diagonal pair with \(u<v\) has \(u<\sqrt{2X}\).

### Coprimality audit

In the progression side, \(uv\equiv a\pmod q\) with \((a,q)=1\) forces \((uv,q)=1\). Together with \((uv,d)=1\), this is exactly \((u,dq)=(v,dq)=1\). The principal side already requires \((uv,dq)=1\). Hence, after fixing an outer \(u\) with \((u,dq)=1\), the inner discrepancy is exactly
\[
\sum_{\substack{v\in I_u\\v\equiv a\bar u(q)\\(v,d)=1}}\mu(v)(v/\sqrt X)^{it}
-\frac1{\phi(q)}
\sum_{\substack{v\in I_u\\(v,dq)=1}}\mu(v)(v/\sqrt X)^{it}.
\]
The class \(a\bar u\pmod q\) is reduced. No new modulus and no target averaging is introduced.

### Length audit

- If \(u\le\sqrt X\), then \(v>u\) is automatic and
  \[
  I_u=(X/u,2X/u],
  \]
  a dyadic-scale interval of size \(\asymp X/u\ge\sqrt X\).
- If \(\sqrt X<u<\sqrt{2X}\), then \(uv>X\) is automatic once \(v>u\), and
  \[
  I_u=(u,2X/u]\subset [\sqrt X,2\sqrt X],
  \]
  possibly short but located at scale \(\asymp\sqrt X\). The maximal/interval Möbius SW lemma from Section 1 applies.

Using the twisted Möbius interval estimate and \(|\mu(u)(u/\sqrt X)^{it}|\le1\), the off-diagonal discrepancy is
\[
\ll_B \frac{(1+|t|)\tau(d)^{O(1)}}{(\log X)^B}
\left(\sum_{u\le\sqrt X}\frac Xu
+\sum_{\sqrt X<u<\sqrt{2X}}\sqrt X\right)
\]
\[
\ll_B \frac{(1+|t|)X\tau(d)^{O(1)}\log X}{(\log X)^B}.
\]
The diagonal \(u=v\) contains only \(O(\sqrt X)\) terms on either progression/principal side, hence is \(O(\sqrt X)\).

Choosing \(B=A+C+3\) gives
\[
\boxed{
\kappa(n)(n/X)^{it}\ \text{satisfies Maynard Definition 1 uniformly for }|t|\le(\log N_G)^C.
}
\]
In particular \(\kappa\) itself satisfies it.

Also, multiplicatively, \(|\kappa(n)|\le\tau(n)\), so the divisor-bound hypothesis in Proposition 5.3 is satisfied. Mellin twisting has modulus one and does not change this.

---

## 4. Exact Proposition 5.3 mapping and dual polygon

Write the pre-Poisson Route138/141 central product progression as
\[
\sum_{ab+mf=N_G}\mu(a)\kappa(m)\frac{\log b\log f}{\log(mf)}W,
\]
with \(mf\asymp x\asymp N_G\) up to fixed/polylog share factors. Let
\[
A=N_G^\alpha,\qquad M=N_G^\beta,\qquad F=N_G^{1-\beta}.
\]
On a reduced squarefree modulus subsector \((a,N_G)=1\), choose a factorization
\[
a=q_1q_2,\qquad q_1\asymp x^\rho,\quad q_2\asymp x^{\alpha-\rho}.
\]
Since \(Q_1Q_2=x^{1/2+\delta}\), we have \(\delta=\alpha-1/2\).

For a SW-side length exponent \(\gamma\), Maynard Proposition 5.3 gives the three exponent conditions
\[
12\alpha-5\rho<4-10\epsilon,
\]
\[
2\alpha-1+\rho+\epsilon<\gamma,
\]
\[
\gamma<1-\rho-\epsilon.
\]
Equivalently there must exist
\[
\boxed{
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min\{\gamma-2\alpha+1-\epsilon,\ 1-\gamma-\epsilon\}.
}
\]
Eliminating \(\rho\) gives exactly
\[
\boxed{22\alpha-5\gamma<9-15\epsilon,\qquad
12\alpha+5\gamma<9-15\epsilon.}
\]

For the **dual Route141 orientation**, place \(\kappa(m)\) on Maynard's SW \(n\)-side, hence \(\gamma=\beta\). The resulting fixed-source-margin polygon is
\[
\boxed{
22\alpha-5\beta<9-15\epsilon,
\qquad
12\alpha+5\beta<9-15\epsilon.
}
\]
The epsilon-free inequalities are only compact-interior/open-limit shorthand.

At \(\alpha=1/2\), the exact factorization window is
\[
\frac25+2\epsilon<\rho<\min\{\beta-\epsilon,1-\beta-\epsilon\},
\]
which is nonempty exactly when
\[
\boxed{\frac25+3\epsilon<\beta<\frac35-3\epsilon.}
\]
Thus duality does **not** extend the first square-root \(2/5<\beta<3/5\) Maynard wall.

The dual polygon becomes empty at \(\alpha=9/17\), where its limiting \(\beta\) is \(9/17\). The original smooth-\(f\) orientation has limiting \(\beta=8/17\). Away from \(\alpha=1/2\), the union is genuinely larger; for example \((\alpha,\beta)=(51/100,14/25)\) lies strictly in the dual polygon but not in the original smooth-\(f\) polygon.

---

## 5. Fixed-target and residue audit

Maynard Proposition 5.3 contains
\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}\sup_{\substack{(r,q_1q_2)=1\\r\equiv b(q_1)}} |\Delta(r;q_1q_2)|.
\]
For the fixed Goldbach target \(N_G\) and reduced modulus \((q_1q_2,N_G)=1\), choose
\[
b\equiv N_G\pmod{q_1},\qquad r\equiv N_G\pmod{q_1q_2}.
\]
The outer residue \(b\) depends only on \(q_1\), not on \(q_2\), and the inner residue automatically satisfies \(r\equiv b\pmod{q_1}\). Therefore the fixed target is covered **pointwise by the theorem's suprema**. There is no averaging over \(N_G\) or over shifts.

Nonreduced moduli \((a,N_G)>1\) are not directly covered by this map; Route141 remains a reduced-factorable discrepancy statement unless one imports a separate gcd-layer reduction.

---

## 6. Mellin/tensor and sign/family audit

The Route125/138 separation has a polylogarithmic Mellin cutoff. Each mode puts a twist of the form \((m/M)^{it}\) on \(\kappa(m)\), now certified SW uniformly above. The complementary \(f\)-coefficient is a smooth bounded sequence after pulling out global powers of \(\log N_G\); `log f`, `log b`, and the Mellin/tensor normalization cost only polylog factors, which can be absorbed by requesting spare powers in Proposition 5.3.

The modulus sign \(\mu(a)\) need not be discarded early. At the Maynard theorem interface, \(|\mu(a)|\le1\), and Proposition 5.3 already sums the complete ordered \((q_1,q_2)\) family in L1. Restricting to the selected squarefree factorable subsector is legal. If a modulus has more than one admissible factorization, summing over all admissible pairs only overcounts the nonnegative L1 majorant; alternatively one may make a deterministic selection. There is no polynomial family-restoration loss.

What the theorem controls is the centered **discrepancy** on this anatomy. The principal/zero component may not be deleted sectorwise, and nonfactorable modulus anatomy remains outside. Route135's complete-box zero-mode theorem is not a license to delete a partial Route141 principal term.

---

## Final audit verdict

**Positive coefficient lemma + positive reduced-factorable theorem mapping.**

Route141's central claim is correct after explicitly repairing the interval/maximal step in the hyperbola proof:

1. \(\kappa=\mu*\mu\) satisfies Maynard's exact SW Definition 1, including the auxiliary \((n,d)=1\) condition and uniformity in all \(q\).
2. For every fixed \(C\), the twists \(\kappa(n)(n/X)^{it}\) do so uniformly for \(|t|\le(\log N_G)^C\).
3. Therefore \(\kappa(m)\) may legally occupy the SW \(n\)-side of Maynard Proposition 5.3 after the audited polylog Mellin separation.
4. The exact dual fixed-margin polygon is
   \[
   22\alpha-5\beta<9-15\epsilon,\qquad 12\alpha+5\beta<9-15\epsilon,
   \]
   with the exact selected-divisor window displayed above.
5. At \(\alpha=1/2\) this gives no extension beyond \(2/5<\beta<3/5\) (open-limit form).
6. Scope remains a reduced, factorable modulus discrepancy; no complete exterior/Goldbach closure follows.

Goldbach remains **OPEN**.

## Freeze / validation record

- Frozen `RESULT.md` SHA-256: `24b0d69dbe215107bb19f7465fa4d1ee64fe95570316def92ce919f15a0542b4`
- Output tree validated to contain exactly `RESULT.md` and `TRACE.md`.
- Scoped Git status checked only under `outputs/G371`.
