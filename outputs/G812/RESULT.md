# G812 RESULT — hostile duplicate confirms physical prime-residual Stage-B closure

Date: 2026-09-01
Durable child: `goldbach-g812-260901`
Logical session: `s_2674dd9ad657b617bd3f8726`

## Protocol status and hostile-duplicate verdict

The mathematical conclusion below was frozen before formal comparison with `outputs/G776/RESULT.md` or Route382. The frozen provisional SHA-256 is

`7a3beb7d36e04c8d812691967d2eb0430dbdea3e5fe05ad783473fd594a59876`.

One procedural blemish prevents the run from being labeled perfect zero-contact strict blind: before the exclusion filter was installed, one broad text search accidentally displayed three short G776 lines stating only that the physical main is an on-shell affine object / reassembled on-shell form and that Route342 conditions the hard prime. No G776 formula, theorem, proof, exponent ledger, final verdict, or Route382 text was displayed. This was disclosed before the derivation was frozen.

After freezing the provisional read-only and obtaining `G812 diagnostic checks: PASS`, G776 and Route382 were read formally. The comparison found **no mathematical contradiction**. The independently derived shell-replacement lemma, hard-`n` phase collapse, one-count slope rigidity, hard-prime `Lambda(n)` reassembly, smooth polylog-projective decomposition, projective `L^2` ledger, and G724 major/minor attachment agree with G776. G812 adds an explicit G752 guardrail: the cross-slope condition `(A,B)=1` is retained off shell using the globally valid Mobius projector, not the finite `d|c` identity that is valid only after exact incidence.

Accordingly the final duplicate verdict is:

\[
\boxed{\textbf{HOSTILE DUPLICATE PASS WITH DISCLOSED BLINDNESS BLEMISH.}}
\]

The prime-residual Stage-B closure is independently reproduced at child level. Stage A, whole U1 equality, and Goldbach remain open.

## Verdict

\[
\boxed{\textbf{YES: the physical prime-residual Stage-B attachment can be closed.}}
\]

The missing observation is that G752 was asking too much of the **original off-shell coefficient**. Stage B is an exact affine-incidence problem. The physical coefficient only has canonical meaning on the affine shell

\[
F:=Ap_1-Bp_2-cn=0.
\]

For the circle method one may choose a new off-shell extension \(\widetilde W\) which agrees with the physical coefficient on that shell (and with the corresponding smooth weighted volume on the real affine shell), while being tensor-friendly away from it. The full circle integral is unchanged by this replacement. Once this freedom is used before the major/minor split, the apparent hard-prime moving Gram disappears:

1. the prime-residual one-count representation becomes a **one-variable slope selector** on each side;
2. the hard-prime Vaughan packet reassembles to the genuine \(\Lambda(n)\) prime family, with the remaining \(n\)-dependence only in source-legal smooth endpoint/localizer weights;
3. every exact gcd condition involving the hard prime is automatic because \(A,B,h,r,p<n\), apart from fixed-power sparse target divisors;
4. \((A,B)=1\) is kept **off shell** using G752's exact Möbius projector, whose projective restoration norm is only \(O(\log D)\); the tempting finite \(d\mid c\) on-shell shortcut is not used in the separated arc pieces;
5. the physical residual Möbius pair is \(+1\), and the root-number phase is already spent according to the G671 chronology, so neither contributes a moving coordinate or a reused sign;
6. on the exact shell the reciprocal pair phase becomes
   \[
   e\!\left(-\frac{Nk}{q_1q_2}\right),
   \]
   independent of \(n\), and this slow two-side factor has bounded normalized variation;
7. after the discrete selectors are extracted, the remaining joint coefficient belongs to the inherited fixed-dimensional \(C^{12}\)/Abel class, hence has a polylogarithmic separated tensor approximation with arbitrarily high fixed logarithmic accuracy.

The resulting extension satisfies the corrected G752 attachment criterion: polylogarithmic projective \(L^2\) budget, prime-Fourier-admissible scalar \(n\)-coordinates, and an error small in the circle/incidence norm. Therefore G724's major/minor argument yields the required fixed logarithmic saving for Stage B.

This closes **physical prime-residual Stage B**, not Stage A and not Goldbach. Route342's arithmetic-main restoration remains a separate obligation. **Goldbach remains OPEN.**

---

## 1. Exact inherited geometry

On one fixed compact strict U1 equality cell,

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=N^{\beta-1/2},
\]
\[
R=H^2=N^{2\beta-1},\qquad G=N^{3/2-2\beta},
\qquad RG=Q_0,\qquad HRG=P,
\]
with
\[
\frac9{16}<\beta<\frac7{12}.
\]

On the prime-residual component
\[
q_i=r_ip_i,
\qquad r_i\asymp R\ \text{prime},
\qquad p_i\asymp G\ \text{prime}.
\]
For a bounded nonzero shift,
\[
e=(h_1,h_2)\mid k,\qquad h_i=e a_i,\qquad(a_1,a_2)=1,\qquad c=k/e\ne0,
\]
and
\[
\boxed{A=a_2r_1,\qquad B=a_1r_2,\qquad Ap_1-Bp_2=cn.}
\tag{1.1}
\]
Here
\[
A,B\asymp D:=HR=H^3=P/G,
\qquad P^{1/3}<D<P^{3/7},
\qquad D<G<P.
\tag{1.2}
\]

The exact physical pair coefficient before any illegal factorization is of the inherited form
\[
W_{12}=c_{h_1}\overline{c_{h_2}}\,
\mu(r_1)\mu(r_2)\,
 w_n(h_1,r_1,p_1)\overline{w_n(h_2,r_2,p_2)},
\tag{1.3}
\]
with deterministic one-count, smooth/localizer, gcd/conditioning and fixed-target data kept inside \(w_n\).

The Stage-B object is the singular-series-centered affine-prime fluctuation in Route342; its natural Lambda-weighted aggregate scale is \(P^2\), because \(DG=P\) on each of the two slope-prime sides.

---

## 2. Shell-replacement lemma

Let \(\mathcal X\) denote the complete finite set of variables in one normalized cell and let
\[
F(x)=Ap_1-Bp_2-cn\in\mathbb Z.
\]
For any two coefficients \(W,\widetilde W\) satisfying
\[
\widetilde W(x)=W(x)\qquad\text{whenever }F(x)=0,
\tag{2.1}
\]
one has the exact identity
\[
\sum_{F(x)=0}W(x)
=\int_0^1\sum_{x\in\mathcal X}\widetilde W(x)e(\alpha F(x))\,d\alpha.
\tag{2.2}
\]
This is just Fourier orthogonality. It is an algebraic identity, not an estimate.

For Stage B one also needs the major-arc weighted model to be the physical one. Accordingly, \(\widetilde W\) is chosen by extending the **same normalized smooth formula from the real affine shell** rather than by assigning arbitrary values. Discrete outer selectors which affect the physical main, especially \((A,B)=1\), are kept exactly off shell. Only identities which are true on the real affine shell (for example the reciprocal-phase collapse) are used to define the smooth extension. Lower-dimensional exceptional prime diagonals have zero archimedean volume and are separately power-small in the discrete sum.

This is the central repair to the G752 guardrail. G752 correctly warned that the finite on-incidence identity
\[
1_{(A,B)=1}=\sum_{d\mid c}\mu(d)1_{d\mid A}1_{d\mid B}
\]
cannot simply be substituted into already-separated arc integrals. G812 does **not** do that. It uses the globally valid projector
\[
\boxed{
1_{(A,B)=1}=\sum_{d\ge1}\mu(d)1_{d\mid A}1_{d\mid B},
}
\tag{2.3}
\]
whose projective \(L^2\) cost is only logarithmic by G752.

**Classification:** exact shell identity + source-safe choice of extension.

---

## 3. Exact one-count becomes sidewise and has no hard-prime movement

The prime-residual slope map is one-count for a stronger elementary reason. Since
\[
R=H^2,\qquad D=H^3,
\]
we have
\[
R^2=H^4>D.
\tag{3.1}
\]
Hence a slope \(A\asymp D\) cannot contain two distinct residual primes \(r,r'\asymp R\): otherwise \(rr'\mid A\) but \(rr'>A\). Therefore a populated \(A\) determines at most one residual prime
\[
r_A\asymp R,
\]
and then determines
\[
a_2=A/r_A,\qquad h_2=e a_2.
\tag{3.2}
\]
Likewise a populated \(B\) determines uniquely
\[
r_B\asymp R,\qquad a_1=B/r_B,\qquad h_1=e a_1.
\tag{3.3}
\]

Define the exact one-variable slope selectors \(J_A,J_B\) to be one precisely on these physical one-count slope states (with the prescribed residual window/representation labels) and zero otherwise. Then the exact one-count constraint is simply
\[
J_AJ_B.
\tag{3.4}
\]
It carries no \(n\)-dependence and creates no representation multiplicity.

Notice that the original copy coefficient \(w_n(h_1,r_1,p_1)\) becomes a smooth **cross-side** function because \(h_1=h_1(B)\) while \(r_1=r_A\). This is not a problem: it is exactly the sort of fixed-dimensional smooth coupling to which the tensor approximation in §7 applies. What would have been fatal is a discrete arithmetic selector moving with \(n\); no such selector is present here.

**Classification:** proved exact one-count reduction.

---

## 4. Audit of all possible discrete hard-\(n\) masks

The pre-triangle ancestry writes the structured packet schematically as
\[
\frac1H\sum_h c_h
\sum_{n\asymp P}\eta_n
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G}^{p\ \mathrm{prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})e\!\left(\frac{Nh}{rpn}\right),
\tag{4.1}
\]
where the ancestry explicitly identifies \(\Gamma\) as the inherited **bounded deterministic one-count selector, smooth localizers and exact gcd restrictions**.

The remaining pieces audit as follows.

### 4.1 Hard Vaughan coefficient

The exact equality hard-\(n\) Vaughan reassembly used in the maintained ancestry replaces the live grouped asymmetric coefficient by the genuine von Mangoldt prime family \(\Lambda(n)\), plus a Type-I term already fixed-power negligible. The remaining endpoint/localizer dependence is restored by the certified Abel/Stieltjes ledger. Thus the live Stage-B hard variable is not an arbitrary sequence \(\eta_n\): it is
\[
\Lambda(n)\times\text{a controlled smooth/local weight}.
\tag{4.2}
\]

### 4.2 Unit and gcd conditions involving \(n\)

On the strict cell,
\[
|h|,R,G,D<P\asymp n.
\]
For prime \(n\), every supported \(h,r,p,A,B\) is therefore a unit modulo \(n\), except the single target-forced possibility \(n\mid N\). There is at most one such prime in the dyadic hard-prime interval; the ancestry already deletes it by a fixed-power estimate. Proper prime powers created temporarily in the \(\Lambda\) reassembly are likewise fixed-power sparse.

Moreover, since \(A,B<n\),
\[
(AB,cn)=1\iff(AB,c)=1.
\tag{4.3}
\]
The right side depends only on the bounded integer \(c\), hence is a finite product of sidewise local exclusions. It is not a moving hard-prime mask.

The numerator gcd conditions involving \(h\) and the residual/giant primes are automatic on the generic prime-residual cell because \(r,p>|h|\) by fixed powers; the target-divisor faces \(r\mid N\) or \(p\mid N\) are fixed-power sparse and may be removed before the analytic theorem. Remaining bounded gcd/local factors are sidewise or smooth after the normalized cell split.

### 4.3 Cross-slope coprimality

Keep \((A,B)=1\) exactly off shell by (2.3). G752 proved
\[
\|F_{A,d}\|_2^2\ll (P/d)L^{O(1)},\qquad
\|F_{B,d}\|_2^2\ll (P/d)L^{O(1)},
\]
so
\[
\sum_{d\ll D}|\mu(d)|\|F_{A,d}\|_2\|F_{B,d}\|_2
\ll P L^{O(1)}\sum_{d\ll D}\frac1d
\ll P L^{O(1)}.
\tag{4.4}
\]
Thus this exact arithmetic mask is already polylog-projective and contains no \(n\)-coordinate.

### 4.4 Prime diagonals

A supported equality tuple cannot have \(p_1=p_2=p\). Indeed (1.1) would give
\[
p(A-B)=cn.
\]
But \(p<G<P\asymp n\), \(p\nmid n\), and for large \(N\), \(p>|c|\), so \(p\nmid cn\), contradiction. Thus the discrete diagonal is empty on shell. Dropping its off-shell exclusion changes neither the exact incidence nor the one-dimensional archimedean main (the real diagonal intersection is lower-dimensional); it contributes at most a fixed-power negligible correction if isolated directly.

Consequently, after the explicit pieces above are removed or projected, **there is no hidden discrete arithmetic selector depending on the hard prime \(n\)**.

**Classification:** exact/fixed-power audit of the previously open G752 family.

---

## 5. Sign and root-number chronology

No new cancellation is taken from signs.

On the physical prime-residual pair,
\[
\mu(r_1)\mu(r_2)=(-1)(-1)=+1.
\tag{5.1}
\]
Equivalently the one-count semiprime signs \(\mu(q_i)\) also produce a constant positive pair. The deterministic one-count rule prevents an artificial signed sum over alternative factorizations.

The normalized Gauss/root-number phase is retained in the linear character expansion, where it reconstructs the physical reciprocal kernel. Only after the same-character quadratic Gram is opened does it meet its conjugate and become exactly \(1\). G812 starts its Stage-B replacement only after that legal reassembly and never invokes the root number again.

Thus no sign is reused after positivity and no sign is counted as part of the logarithmic gain.

---

## 6. The hard-prime reciprocal phase disappears on shell

For one copy the physical phase is
\[
e_n(-Nh\overline q)e\!\left(\frac{Nh}{qn}\right),
\qquad q=rp.
\tag{6.1}
\]
For the two-copy Gram, (1.1) gives
\[
h_2q_1-h_1q_2=kn.
\tag{6.2}
\]
Modulo \(n\),
\[
h_2\overline{q_2}\equiv h_1\overline{q_1}\pmod n,
\]
so the modular reciprocal pair is exactly \(1\). Also
\[
\frac Nn\left(\frac{h_1}{q_1}-\frac{h_2}{q_2}\right)
=-\frac{Nk}{q_1q_2}.
\]
Hence on the exact real affine shell the complete pair phase is
\[
\boxed{
\Phi(q_1,q_2)=e\!\left(-\frac{Nk}{q_1q_2}\right),
}
\tag{6.3}
\]
with **no hard-\(n\) dependence**.

Since \(q_i\asymp Q_0=N^{1/2}\), the unwrapped argument varies by only \(O_k(1)\) on a factor-two cell, and every normalized derivative is \(O_k(1)\). We therefore define the off-shell extension using (6.3) itself. This agrees exactly on the shell and belongs to the existing smooth/Abel class everywhere in the cell.

**Classification:** exact shell identity + legal smooth extension.

---

## 7. Polylog projective tensor lemma for the remaining smooth coefficient

After §§3--6 the coefficient has the form
\[
J_AJ_B\,1_{(A,B)=1}\,1_{(AB,c)=1}\,
U_A(A,p_1)U_B(B,p_2)
\,\Psi(A,p_1;B,p_2;n),
\tag{7.1}
\]
up to fixed-power sparse exceptional layers. Here \(U_A,U_B\) may include the exact one-count slope weights and the material factors \(c_{h_2(A)}\), \(c_{h_1(B)}\); the genuinely joint part \(\Psi\) consists only of inherited normalized smooth/localizer data and the slow phase (6.3).

The maintained concrete smooth implementation is \(C^{12}\). Its Poisson coefficient satisfies
\[
|c_h|\ll(1+|h|/H)^{-12},
\qquad
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1,
\tag{7.2}
\]
and the tail outside \(|h|\le HL^4\) is \(O(L^{-32})\) after the required derivative weights. Coupled smooth/lift/reciprocity factors are transferred by direct Abel; on each normalized fixed cell their mixed seminorms cost at most a fixed power of \(L\).

### Lemma G812.A — fixed-dimensional smooth projective approximation

Let \(\Psi(x,y,z)\) be a compactly supported fixed-dimensional \(C^{12}\) function on a normalized cell, with \(C^{12}\) seminorm \(\ll L^{C_0}\), where \(x\) collects the first slope-prime coordinates, \(y\) the second, and \(z=n/P\). For every fixed \(E>0\) there exists a separated expansion
\[
\Psi(x,y,z)
=\sum_{\rho\le L^{C(E)}}u_\rho(x)v_\rho(y)t_\rho(z)
+O(L^{-E})
\tag{7.3}
\]
uniformly on the cell, such that

- the number of terms is \(L^{O_E(1)}\);
- the sum of the relevant fixed smooth seminorms/projective coefficients is \(L^{O_E(1)}\);
- every \(t_\rho(n/P)\) is a fixed smooth prime weight with derivative norms \(L^{O_E(1)}\).

**Proof.** Extend the compact cell smoothly to a fixed torus and take a tensor Fourier expansion in the finitely many normalized coordinates. Twelve integrations by parts give polynomial decay of Fourier coefficients. Truncate each Fourier frequency at \(K=L^B\). Since the dimension is fixed and strictly below the available derivative budget after the already-separated unary factors are removed, choosing fixed \(B=B(E)\) makes the uniform tail \(O(L^{-E})\). Every retained Fourier mode is exactly a product of an \(x\)-mode, a \(y\)-mode and a \(z\)-mode. The number and \(\ell^1\) coefficient mass are fixed powers of \(K\), hence fixed powers of \(L\). QED.

The exact Möbius projector (2.3) is then tensored with (7.3). By (4.4) its restoration norm adds only one logarithmic factor, not a polynomial loss. The bounded-\(c\) local projector adds only \(O_c(1)\).

Thus the exact physical shell coefficient admits a **polylog-projective, exact-one-count off-shell extension**.

---

## 8. Prime-Fourier admissibility of every hard-prime coordinate

The scalar hard-prime factors produced in (7.3) are of the form
\[
t_\rho(n/P)\Lambda(n)
\tag{8.1}
\]
with fixed smooth support and \(L^{O(1)}\) normalized derivative bounds. They are therefore in the source class, not arbitrary bounded arrays.

Primary source checked independently and currently on arXiv:

- H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252v4 (current arXiv version dated 2013-12-30). The Main Theorem in §1.1 treats smoothed von-Mangoldt prime exponential sums and gives the required strong minor/tail bounds. Taking the small-denominator major cutoff to be a sufficiently large fixed power of \(\log P\), and applying fixed-order partial summation to the tensor weights, yields for every fixed \(M\)
  \[
  \sup_{\alpha\in\mathfrak m}
  \left|\sum_{n\asymp P}t_\rho(n/P)\Lambda(n)e(cn\alpha)\right|
  \ll P L^{-M}\,L^{O_E(1)}.
  \tag{8.2}
  \]
- H. A. Helfgott, *Major arcs for Goldbach's problem*, arXiv:1305.2897v4 (current arXiv version dated 2014-04-14). The paper gives rigorous major-arc formulas for controlled smooth prime sums and explicitly develops a wide smooth-weight class. The same fixed-order partial summation/Abel transfer puts (8.1) in that class.

The current arXiv records were checked on 2026-09-01; no later corrected/withdrawn version supersedes these v4 records.

This directly addresses G752's counterexample \(t_n=e(-cn\alpha_0)\): such an adversarial rapidly oscillating coefficient cannot arise from the bounded-frequency smooth tensor family (7.3).

**Classification:** literature-dependent source attachment, primary/current checked.

---

## 9. Projective \(L^2\) budget

For every fixed separated component, G724's injectivity gives
\[
\|F_{A,\rho}\|_2^2\ll P L^{O_E(1)},
\qquad
\|F_{B,\rho}\|_2^2\ll P L^{O_E(1)}.
\tag{9.1}
\]
After summing the Fourier-projective coefficients and the exact gcd projector with (4.4),
\[
\boxed{
\sum_\rho \mathcal T(t_\rho)
\|F_{A,\rho}\|_2\|F_{B,\rho}\|_2
\ll P L^{C_*}
}
\tag{9.2}
\]
for some fixed \(C_*\) depending only on the chosen compact cell and desired approximation order. This is precisely G752 condition (i).

No count of the \(D\) slope values appears as projective rank: the slope support is inside the \(L^2\) side factors.

---

## 10. Approximation error is small in the circle/incidence norm

Let \(W_{err}\) be the \(O(L^{-E})\) uniform error in (7.3), after the \(L^{-32}\) material tail and fixed-power exceptional layers have been separated.

Use the exact two sidewise Parseval bounds and the trivial long-prime mass:
\[
\begin{aligned}
\left|\int_0^1 F_{A,err}(\alpha)F_{B,err}(\alpha)E_n(\alpha)\,d\alpha\right|
&\le \|E_n\|_\infty\|F_A\|_2\|F_B\|_2\,L^{-E}\\
&\ll P^2L^{-E+O(1)}.
\end{aligned}
\tag{10.1}
\]
The corresponding weighted archimedean main error has the same or smaller bound because the smooth volume is bounded by the unoscillated product mass. Choose \(E\) larger than every fixed restoration exponent plus the desired Stage-B margin. Then the approximation error is \(P^2L^{-A}\) for arbitrarily prescribed fixed \(A\).

This is exactly the incidence-controlling norm demanded by G752 condition (iii).

---

## 11. Minor arcs

For one tensor component, combine (8.2) with Cauchy/Parseval in the two slope-prime factors:
\[
\begin{aligned}
|\mathcal C_{\rho,\mathfrak m}|
&\le
\sup_{\alpha\in\mathfrak m}|E_{t_\rho}(\alpha)|
\|F_{A,\rho}\|_2\|F_{B,\rho}\|_2.
\end{aligned}
\]
Summing projectively and using (9.2),
\[
\boxed{
|\mathcal C_{\mathfrak m}|
\ll P^2L^{-M+C_*}+P^2L^{-E+O(1)}.
}
\tag{11.1}
\]
Since \(M,E\) are arbitrary fixed constants at the source/approximation stage, this is \(P^2L^{-A}\) for any prescribed fixed \(A\).

---

## 12. Major arcs

G724's exact scaled-major synchronization says that if both short-prime phases \(A\alpha\) and \(B\alpha\) are major at the \(G\)-scale, then \(\alpha\) lies in a global polylogarithmic major arc. Thus the polynomial slope height creates no new major geometry.

For every retained tensor component all three prime factors are now in controlled smooth/local classes. Apply the ordinary componentwise major-arc expansions and Route342's conditioned local bookkeeping. Since the off-shell extension was chosen from the same real-shell smooth formula and the exact outer arithmetic selectors are retained, its principal term is the physical conditioned affine main
\[
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}.
\]
Summing the polylog projective family gives
\[
\boxed{
\mathcal C_{\mathfrak M}
=\mathfrak S_E\mathcal V_E
+O(P^2L^{-A})
}
\tag{12.1}
\]
for arbitrary fixed \(A\), after increasing the source constants by the fixed projective exponent. The approximation error is already covered by §10.

Therefore
\[
\boxed{
\mathcal I_{\rm physical}-\mathfrak S_E\mathcal V_E
\ll P^2L^{-A}
}
\tag{12.2}
\]
at the intermediate Lambda-weighted aggregate level, for any fixed prescribed \(A\).

This is stronger than the fixed extra logarithm required by the physical prime-residual Stage-B normalization.

---

## 13. Parent-facing Stage-B consequence

The hostile-certified parent requires, after all fixed normalization/restoration factors are charged, an extra fixed logarithmic saving over the raw prime-residual scale. Since (12.2) has arbitrary fixed logarithmic room at the intermediate circle level, choose \(A\) larger than the complete fixed restoration exponent. Then for some fixed \(\delta>0\),
\[
\boxed{
R^E_{\rm SS}
\ll Q_0P(\log N)^{-4-\delta}
}
\tag{13.1}
\]
on every fixed compact normalized prime-residual U1 equality cell, with the exact one-count physical coefficient and fixed adversarial target retained.

Thus the **physical prime-residual Stage-B extra-log deficit is discharged**.

What this does **not** do:

- it does not prove the signed Stage-A arithmetic main \(M_{arith}^E\) is small;
- it does not identify an opposite physical component for Stage A;
- it does not remove Route342's restoration obligation;
- it does not close whole U1 equality;
- it does not prove binary Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 14. Claim classification

| claim | G812 final status |
|---|---|
| perfect zero-contact strict blind | **NO — procedural blemish disclosed; three nonconclusive G776 lines accidentally surfaced** |
| shell-replacement identity | **proved exact** |
| physical one-count becomes sidewise slope selector | **proved exact** |
| hard Vaughan family reassembles to \(\Lambda(n)\) plus power-small Type I | **inherited hostile-certified** |
| hidden discrete hard-\(n\) gcd mask remains | **NO after explicit audit** |
| \((A,B)=1\) exact off-shell projector has polylog projective cost | **G752 proved / retained exactly** |
| residual Möbius supplies cancellation | **NO; pair is +1** |
| root number supplies later cancellation | **NO; chronology already spent** |
| reciprocal pair phase has moving hard-\(n\) frequency on shell | **NO; exact collapse** |
| remaining coefficient is fixed-dimensional smooth after selectors | **proved from maintained C12/Abel normalization + explicit selector audit** |
| polylog projective approximation with arbitrary fixed log accuracy | **proved lemma G812.A** |
| scalar hard-prime coordinates are prime-Fourier admissible | **YES; smooth class, Helfgott primary/current source checked** |
| approximation error controlled in circle/incidence norm | **proved** |
| minor-arc aggregate gets arbitrary fixed log saving | **proved from G724/G752 criterion + source class** |
| major-arc main matches Route342 conditioned physical main | **proved by exact-selector/same-real-shell extension + componentwise source expansion** |
| physical prime-residual Stage B | **CLOSED at child level** |
| Stage A arithmetic-main cancellation | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

## Frozen provisional conclusion

\[
\boxed{
\begin{array}{c}
\text{The G752 moving-Gram obstruction is an off-shell-extension artifact once the physical}\
\text{coefficient is first restricted to the exact affine shell and then re-extended legally.}\\
\text{Exact one-count is sidewise; all hard-}n\text{ arithmetic selectors disappear or are sparse;}\\
\text{the remaining smooth coefficient is polylog-projective with source-legal prime coordinates.}\\
\textbf{Hence physical prime-residual Stage B closes. Stage A and Goldbach remain open.}
\end{array}
}
\]

---

## 15. Post-freeze comparison with G776 / Route382

Formal comparison was performed only after the provisional was made read-only and hashed.

### Exact agreements

G776 independently states the same central theorem architecture:

1. **Shell replacement is exact.** Any theorem-facing coefficient agreeing with the physical weight on `Ap_1-Bp_2-cn=0` gives the same integer incidence after Fourier orthogonality.
2. **The reciprocal Gram phase loses hard-`n` dependence on shell.** The modular factors cancel and the Archimedean product is `e(-Nk/(q_1q_2))`.
3. **The surviving pair phase has tiny projective complexity.** G776 uses an explicit Taylor expansion of `e(-k x_1x_2)` with `O_M(log log N)` terms and bounded coefficient mass; G812 instead absorbs this bounded-variation factor into its fixed-dimensional smooth tensor lemma. These are compatible proofs of the same property.
4. **One-count slope grouping is injective.** Since `R^2>D`, one slope cannot contain two residual primes from the physical window.
5. **No positive-density hard-`n` arithmetic mask survives.** Unit conditions are automatic, target-divisor exceptions are fixed-power sparse, root-number chronology is already spent, and the hard Vaughan family reassembles to `Lambda(n)` plus a power-small Type-I remainder.
6. **The remaining smooth amplitude is polylog-projective.** Post-freeze checks of G418 and G528 confirm a fixed-polylog tensor/Abel ledger; G418 supplies arbitrary `N^{-A}` smooth tensor tails, while G528 explicitly removes any need for an uncontrolled `N^{o(1)}` smooth restoration.
7. **G724's projective norm and major/minor theorem attach.** Both derivations obtain projective mass `P L^{O(1)}` and arbitrary fixed-log minor-arc room, with the synchronized major arcs reconstructing Route342's conditioned singular-series main.

### G812-specific hostile guardrail

G752 proved that on exact incidence one may reduce the coprimality projector to finitely many `d|c`, but this identity is not valid termwise in separately truncated major/minor integrals. G812 therefore retains

\[
1_{(A,B)=1}=\sum_d\mu(d)1_{d|A}1_{d|B}
\]

before arc separation, with absolute projective cost `O(log D)`. This prevents shell replacement from silently changing an off-shell arithmetic selector. G776's final conclusion is compatible with this guardrail; Route382 can safely incorporate it explicitly.

### Comparison verdict

No G776-only hypothesis was found that is absent from the independently reconstructed physical ancestry. No exponent discrepancy, sign-reuse error, target average, representation multiplicity, or hidden hard-`n` mask was found. Route382's single-child candidate is therefore independently supported by G812, subject to the disclosed imperfect-zero-contact procedural blemish.

**Classification:** hostile duplicate mathematical **PASS**; perfect strict-blind protocol label **NO**.

---

## 16. Primary-source/current-version check

The positive analytic inputs remain Helfgott's smoothed prime exponential-sum papers. On 2026-09-01 the current arXiv records were checked directly:

- `arXiv:1205.5252v4`, *Minor arcs for Goldbach's problem*, v4 dated 2013-12-30;
- `arXiv:1305.2897v4`, *Major arcs for Goldbach's problem*, v4 dated 2014-04-14.

The arXiv records list those as the current versions; no withdrawn or later corrected replacement is indicated. The minor-arc paper explicitly studies `S_eta(alpha,x)=sum Lambda(n)e(alpha n)eta(n/x)`, and the major-arc paper explicitly develops rigorous formulas for controlled smooth prime sums. G812 uses them only for this source-admissible smooth class, never for arbitrary bounded hard-prime coefficients.

---

## 17. Final parent-facing conclusion

\[
\boxed{
\begin{array}{c}
\textbf{G812 independently confirms the G776/Route382 prime-residual Stage-B closure.}\\
\text{The moving-Gram obstruction is removed by exact shell replacement;}\\
\text{one-count is sidewise, hard-}n\text{ arithmetic masks are absent/sparse, and the remaining}\\
\text{coefficient has polylog projective mass with source-admissible smooth prime coordinates.}\\
\textbf{Physical prime-residual Stage B is closed at this interface.}\\
\textbf{Stage A, whole U1 equality, and binary Goldbach remain OPEN.}
\end{array}
}
\]
