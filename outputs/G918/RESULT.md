# G918 RESULT — Poisson/Ramanujan resonance audit of the Stage-A A0 constant mode

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g918-260901`  
Logical session: `s_0bb41c781676c8e5bf29a2c6`

## Verdict

\[
\boxed{\textbf{NEW EXACT RESONANCE FILTER / STRUCTURAL NO-GO FOR A FREE A0 SAVING}}
\]

with one genuine positive component:

\[
\boxed{\textbf{ALL NONRESONANT LOW-MODULUS RAMANUJAN MATERIAL MODES ARE POWER-SMALL}}
\]

but

\[
\boxed{\textbf{THE RESONANT MODES REASSEMBLE THE A0 CONSTANT PROJECTION; A0 REMAINS OPEN.}}
\]

G918 attacks the surviving Stage-A constant mode after the centered A1 theorem of frozen G865.  The exact remaining scalar is

\[
\boxed{
\mathcal X_0
=\sum_{c\ne0}\kappa_E(c)X_c,
\qquad
\kappa_E(c)=\mathfrak A_E(c)-1,
}
\tag{0.1}
\]

where `c=O(1)` is the physical bounded nonzero quotient and `X_c` is the exact signed Stage-A affine-volume covariance of G688/G706/G819/G820.  Frozen G706/G820 give

\[
\boxed{
X_{-c}=\overline{X_c},
\qquad
\kappa_E(-c)=\kappa_E(c)\in\mathbb R,
}
\tag{0.2}
\]
so the complete physical orientation pair is

\[
\boxed{
\mathcal X_0
=2\sum_{c>0}\kappa_E(c)\operatorname{Re}X_c.
}
\tag{0.3}
\]

The actual material Poisson coefficient from frozen G864 is, on one smooth cell,

\[
\boxed{c_h=\widehat W(h/H_q),\qquad H_q\asymp H,}
\tag{0.4}
\]

and because the pre-Poisson `f`-profile `W` is supported away from zero, the complete two-sided family has the exact reverse-Poisson identity

\[
\boxed{
\sum_{h\in\mathbb Z}c_h=0.
}
\tag{0.5}
\]

G918 determines exactly how much of this cancellation survives the primitive-gcd/Ramanujan bookkeeping relevant to A0.

Let `D>=2`, `(b,D)=1`, and let `d` be one exact divisor state coming from a condition `d|a`.  For a compact smooth normalized test `F`, define

\[
S_{d,D,b}(H)
:=H^{-1}\sum_{t\in\mathbb Z}
F(dt/H)e(bdt/D).
\tag{0.6}
\]

Poisson summation gives the exact dual formula

\[
\boxed{
S_{d,D,b}(H)
=\frac1d\sum_{m\in\mathbb Z}
\widehat F\!\left(\frac Hd\left(m-\frac{bd}{D}\right)\right).
}
\tag{0.7}
\]

Put `g=(d,D)`.  Since `(b,D)=1`,

\[
\left\|\frac{bd}{D}\right\|
\ge \frac gD
\]

unless `D|d`.  Therefore, for every fixed `A>0`,

\[
\boxed{
D\nmid d
\quad\Longrightarrow\quad
S_{d,D,b}(H)
\ll_A
\frac1d\left(\frac{dD}{Hg}\right)^A
\|F\|_{C_A}.
}
\tag{0.8}
\]

For the bounded/polylogarithmic `D,d` states in the Stage-A local Euler/Ramanujan expansion and the strict U1 scale `H=N^{\beta-1/2}`, this is fixed-power small and hence beats every fixed logarithm.

The exact resonance condition is

\[
\boxed{D\mid d.}
\tag{0.9}
\]

In that case the additive mode has become principal on the restricted progression and (0.7) has the main term

\[
\boxed{
S_{d,D,b}(H)
=\frac1d\widehat F(0)
+O_A\!\left(\frac1d(d/H)^A\|F\|_{C_A}\right).
}
\tag{0.10}
\]

On a physical fixed-sign/oriented Stage-A cell,

\[
F(x)=\widehat W(\sigma e x)U(x,s),
\]

so ordinary one-sided Euler/Poisson summation gives instead

\[
\boxed{
H^{-1}\sum_{t>0}F(dt/H)
=\frac1d\int_0^\infty F(x)\,dx
+O\!\left(\frac dH L^C\right).
}
\tag{0.11}
\]

The Archimedean functional in (0.11) is generically nonzero.  Thus the nonresonant modes are genuinely deleted, while the resonant modes become exactly the one-sided principal channel identified by G864.

For the literal Ramanujan sum

\[
c_D(a)=\sum_{b\bmod D\atop(b,D)=1}e(ab/D),
\]

the same statement is visible as the exact finite identity

\[
\boxed{
\frac1D\sum_{t\bmod D}c_D(dt)
=
\begin{cases}
0,&D\nmid d,\\
\phi(D),&D\mid d.
\end{cases}}
\tag{0.12}
\]

This is the precise `zero-mean -> gcd restriction -> resonance` mechanism requested in G918.

The crucial conclusion is that the resonant states are not a negligible exceptional set.  They are exactly the states that reconstruct the hostile-certified primitive material constant projection.  At an unconditioned odd prime `p\nmid c`, the primitive pair domain has density

\[
1-p^{-2},
\]
while the exact local Stage-A constant mean is

\[
\boxed{
m_p(c)=\frac{p^2}{p^2-1}=(1-p^{-2})^{-1}.}
\tag{0.13}
\]

Equivalently,

\[
\boxed{
\left(\sum_{d\mid p}\frac{\mu(d)}{d^2}\right)m_p(c)
=(1-p^{-2})\frac{p^2}{p^2-1}=1.
}
\tag{0.14}
\]

Thus the primitive-gcd Möbius layer does not create an extra cancellation: its resonant density is precisely normalized by the local constant projection.  If `p|c`, the physical support forces both material coordinates to be units and the local factor is already the constant

\[
\boxed{m_p(c)=\frac p{p-1}.}
\tag{0.15}
\]

Multiplying the local means gives the frozen G820 flat constant

\[
\boxed{
\mathfrak A_{\rm flat}(c)
=\frac{\pi^2}{4}
\prod_{p\mid c,\ p>2}\left(1+\frac1p\right),
}
\tag{0.16}
\]

so

\[
\kappa_{\rm flat}(c)=\mathfrak A_{\rm flat}(c)-1
\]

is a fixed same-order scalar, not a decaying logarithmic coefficient.

This explains the relation between frozen G864 and G865 sharply:

- G864 proves that genuine nonprincipal low-modulus material modes are annihilated by the actual Poisson coefficient;
- G865 opens the exact primitive-gcd/local-divisor states and proves that their small-state main terms reconstruct `\mathfrak A_E(c)` exactly, so the centered A1 multiplier cancels;
- G918 identifies the same reconstruction as a **Ramanujan resonance phenomenon**: the states that escape the zero-mean filter are exactly the principal resonances, and after the A1 subtraction they leave the constant A0 scalar (0.1).

There is therefore no legal second use of the same zero-mean/Ramanujan cancellation to remove A0.

### Physical root/orientation audit

The orientation does not provide a hidden minus sign.  G819's continuous shell is

\[
\iint \Phi(p_1,p_2)
\delta(Ap_1-Bp_2-C)\,dp_1dp_2.
\tag{0.17}
\]

On the displayed `A,B>0` orientation this is

\[
\frac1B\int
\Phi\!\left(p_1,\frac{Ap_1-C}{B}\right)dp_1.
\]

For arbitrary orientation the Dirac-delta rule uses the **absolute** Jacobian `1/|B|`.  Reversing a root or swapping the two physical Gram copies therefore does not contribute an orientation sign.  The exact physical involution instead conjugates the complete cell and sends `c->-c`, yielding (0.2)--(0.3), not antisymmetry.

Likewise, the normalized root-number factor has already been used in the earlier exact character/reciprocal reassembly and is paired with its conjugate in the quadratic Gram.  The prime-residual Möbius pair is `+1`.  Neither sign may be reused after that chronology.

Hence the proposed A0 closure by “recombine both roots, use the full two-sided zero mean, then invoke Ramanujan cancellation” fails for two independent exact reasons:

1. same-scale Stage-A shell/projective weights turn the bare two-sided coefficient mean into a nonzero Archimedean pairing;
2. the exact gcd/projector restrictions create principal Ramanujan resonances, and those resonances reconstruct the nonzero constant projection `\mathfrak A_E(c)`.

This is a structural no-go for that **free algebraic cancellation architecture**.  It is not a lower bound for the true signed scalar `\mathcal X_0`: cancellation across distinct outer states or across the finitely many positive `c` fibres could still occur by a genuinely new covariance theorem.

The weakest honest remaining target is therefore the aggregate fixed-target theorem

\[
\boxed{
\left|
2\sum_{c>0}
\kappa_E(c)\operatorname{Re}X_c
\right|
\ll
Q_0P(\log N)^{-4-\delta}
}
\tag{0.18}
\]

for some fixed `\delta>0`, with each `X_c` represented after nonresonant material modes have been deleted and with only the explicit resonant Archimedean operators, primitive-gcd one-count structure, residual primes, hard prime, and fixed-target slow phase retained.  This aggregate theorem is weaker than a separate bound for every `X_c` and is the natural successor interface.

No external analytic theorem is used positively in G918.  The new results are exact Poisson/Ramanujan algebra plus the frozen project identities above.  No target averaging, Lean/lake, or push is used.

\[
\boxed{\textbf{A0 remains OPEN. U1 equality remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate

Frozen/hash-valid positive inputs used by G918:

- G706 — exact Stage-A `X_c` object, phase collapse, fibre rigidity consequences, and Hermitian `c<->-c` symmetry;
- G819 — exact continuous-shell/projective representation of `X_c` and primitive-gcd projector;
- G820 — constant-gauge scalar `\mathcal X_0`, explicit `\mathfrak A_E(c)` and flat closed form;
- G864 — actual physical Poisson coefficient, exact complete two-sided zero mean, nonprincipal material-mode deletion, and one-sided Archimedean operator;
- G865 — fixed-power closure of centered A1 and exact reconstruction of the constant primitive material projection from small divisor states.

At the final G918 dependency check:

- `outputs/G915/RESULT.md` existed but was writable and had no `RESULT.sha256`, so it was treated only as provisional evidence and not used positively;
- `outputs/G916/RESULT.md` did not exist;
- `outputs/G917/RESULT.md` did not exist.

Thus G918 does not rely on an unfinished A0 sibling.

---

## 2. Exact A0 object after G865

Frozen G820 gives

\[
\mathcal U
=\mathcal X_0+\mathcal J,
\qquad
\mathcal X_0=\sum_c\kappa_E(c)X_c.
\tag{2.1}
\]

Frozen G865 closes the centered A1 part to arbitrary fixed logarithmic accuracy (indeed with a fixed power on strict cells), so the Stage-A arithmetic issue at this interface is no longer the full local-density multiplier.  It is the constant scalar (2.1).

No `c`-family cardinality is problematic: only `O(1)` bounded physical nonzero values occur.  Any remaining gain must be cancellation in the signed scalar itself.

The exact orientation involution gives

\[
\mathcal X_0
=2\sum_{c>0}\kappa_E(c)\operatorname{Re}X_c.
\tag{2.2}
\]

This is already the strongest free algebraic compression supplied by the `+/-c` symmetry.

---

## 3. Full two-sided Poisson zero mean

On one physical smooth `f` cell, frozen G864 derives directly

\[
c_h=\widehat W(h/H_q),
\qquad H_q=q/F\asymp H.
\tag{3.1}
\]

If `W` is supported in a fixed compact interval away from zero, reverse Poisson gives

\[
\sum_h\widehat W(h/H_q)
=H_q\sum_mW(H_qm)=0
\tag{3.2}
\]

for large `H_q`.

Two warnings are exact:

1. Stage A has already separated the original Poisson zero mode, so the nonzero two-sided family alone sums to `-c_0`, not zero.
2. The physical Stage-A test is not the constant function.  For a smooth same-scale test `U`,
   \[
   H^{-1}\sum_h\widehat W(h/H)U(h/H)
   =\int_{\mathbb R}\widehat W(x)U(x)dx+o(1),
   \tag{3.3}
   \]
   which is generically nonzero.

Thus (3.2) is a genuine coefficient identity, but it is not automatically a covariance identity.

---

## 4. Exact divisor/Ramanujan resonance lemma

Let

\[
F(x)=\widehat W(\sigma e x)U(x,s)
\]

or any fixed smooth compact normalized test with the same seminorm bounds.  Restrict to `a=dt` and insert one additive frequency `e(ba/D)` with `(b,D)=1`.  Then

\[
H^{-1}\sum_tF(dt/H)e(bdt/D)
\]

is (0.6).  Ordinary Poisson in `t` yields (0.7).

Let `g=(d,D)`.  Reducing `bd/D` to lowest terms gives denominator `D/g`, because `b` is a unit modulo `D`.  Hence either

- `D|d`, so the frequency is an integer and is principal; or
- its distance to the nearest integer is at least `g/D`.

Repeated integration by parts in `\widehat F` proves (0.8).

For a Ramanujan sum, expand

\[
c_D(a)=\sum_{b\bmod D}^{*}e(ba/D).
\]

Every frequency obeys the same resonance criterion because every `b` is a unit.  Thus all unit frequencies become principal simultaneously iff `D|d`.  Averaging over a complete `t mod D` period gives (0.12) exactly.

**Classification:** new `proved_lemma`.

---

## 5. Why the resonances are exactly A0 rather than a small error

The primitive material projector is

\[
1_{(a_1,a_2)=1}
=\sum_{d\mid a_1,\ d\mid a_2}\mu(d).
\tag{5.1}
\]

On slowly varying material weights, each condition `d|a_i` has first-order density `1/d`.  Therefore the common-gcd layer carries the familiar local density

\[
\sum_{d\mid p}\frac{\mu(d)}{d^2}
=1-\frac1{p^2}.
\tag{5.2}
\]

At an unconditioned odd prime `p\nmid c`, the hostile-certified local affine singular factor has mean over the primitive pair domain

\[
m_p(c)=\frac{p^2}{p^2-1}.
\tag{5.3}
\]

Equations (5.2)--(5.3) give the exact normalization (0.14).

This is not a numerical accident.  The primitive residue space contains `p^2-1` of the `p^2` pairs; the constant projection is normalized relative to that conditioned domain.  The same gcd states which turn the Ramanujan frequency principal are therefore the states needed to restore the conditioned constant mean.

For `p|c`, `(AB,C)=1` forces both material slopes to be units and the local factor is already constant `p/(p-1)`.  No material zero-mean mode exists there to exploit.

Multiplication over primes yields (0.16), or the correspondingly conditioned `\mathfrak A_E(c)` when the finite local set `E` has already been removed.  This is exactly the constant mode multiplying `X_c` in (0.1).

**Classification:** new exact interpretation of frozen G820/G865 local identities; no new analytic input.

---

## 6. Relation to the G865 A1 closure

G865 succeeds because A1 is defined with the subtraction

\[
\mathfrak S_E-\mathfrak A_E(c).
\]

After the actual material coefficient equidistributes the small divisor classes, the resonant main reconstructed by the primitive-gcd/local-divisor states is exactly `\mathfrak A_E(c)` and therefore cancels algebraically.

A0 contains no such subtraction.  Its coefficient is

\[
\mathfrak A_E(c)-1.
\]

Trying to apply the same Ramanujan cancellation again would count the reconstruction twice: the nonprincipal part has already been removed, while the principal resonances are precisely what define the surviving constant mode.

Thus the A1 proof and the G918 no-go are consistent facets of the same exact local mechanism.

---

## 7. Physical orientation / root audit

The continuous Stage-A affine volume is represented by a Dirac delta.  For

\[
g(p_2)=Ap_1-Bp_2-C,
\]

the root rule is

\[
\delta(g(p_2))
=\frac1{|B|}\delta\!\left(p_2-\frac{Ap_1-C}{B}\right).
\tag{7.1}
\]

The Jacobian is absolute.  A reversal of orientation therefore does not insert `sgn(B)`.

The exact physical swap exchanges the two Gram copies and sends

\[
(h_1,q_1)\leftrightarrow(h_2,q_2),
\qquad k\mapsto-k,
\qquad c\mapsto-c.
\]

The coefficient, slow target phase and affine volume are conjugated/relabelled, giving

\[
X_{-c}=\overline{X_c}.
\]

Since `\kappa_E(c)` is even and real, the pair is `2\kappa_E(c)Re X_c`, not zero.

The root-number factor is a separate object and has already been spent in the exact pre-positive character/reciprocal reassembly.  It is paired with its conjugate in the Gram.  The residual Möbius signs also multiply to `+1` on the prime-residual pair.  G918 uses neither again.

**Classification:** exact chronology/orientation audit; no hidden sign.

---

## 8. What survives and the weakest successor theorem

After G918, a legal proof may first delete:

- every genuinely nonprincipal bounded/polylog material additive mode;
- every Ramanujan mode whose modulus `D` does not divide the active primitive-gcd divisor state;
- the centered A1 Euler modes already closed by G865;
- ordinary Poisson tails and fixed-power exceptional cells already removed upstream.

What remains is the resonant principal part.  On a projective decomposition of G819, its material coordinates may be replaced by the explicit one-sided Archimedean operators of G864, with the `1/d` factors and the exact Möbius `d` projector retained.  The residual/hard-prime state and the fixed-target slow phase remain coherent.

A sufficient aggregate theorem is (0.18).  Equivalently, after inserting the G819/G864 projective representation, prove a fixed logarithmic saving for the coherent sum of the resonant Archimedean side operators over the exact primitive-gcd, residual-prime, hard-prime and bounded-`c` states before any coefficient-uniform positive norm.

No theorem uniform over arbitrary one-sided smooth material weights can obtain this merely from (0.5): the resonant operator has a genuine nonzero constant channel.  A successful result must exploit correlation across distinct physical outer states, or an unsplit Stage-A/Stage-B identity that restores a discrete oscillatory variable before the Archimedean main is taken.

---

## 9. Diagnostics

`outputs/G918/CHECKER.py` verifies finite algebra only.  Preserved output:

```text
PASS Ramanujan full-period zero mean cases=59
PASS exact divisor/Ramanujan resonance cases=2457
PASS primitive-density/A0-normalization cases=13
PASS Hermitian c/-c pairing cases=12
PASS zero-linear-mean does not force determinant/Gram covariance zero
G918 diagnostics PASS (finite checks are diagnostic only)
```

The checker verifies:

- exact full-period zero mean of nontrivial Ramanujan sums;
- exact resonance formula (0.12);
- local identity `(1-p^-2)m_p=1`;
- Hermitian rather than antisymmetric orientation pairing;
- a toy reminder that a linear zero-mean coefficient need not annihilate a quadratic/fibre covariance.

The asymptotic Poisson estimates are proved in Sections 3--4, not by finite computation.

---

## 10. Claim ledger

| Claim | G918 status |
|---|---|
| G865 centered A1 fixed-power theorem | **frozen input** |
| exact A0 scalar `X0=sum_c kappa_E(c)X_c` | **frozen G820 input** |
| actual coefficient `c_h=hat W(h/H_q)` | **frozen G864 input** |
| full two-sided `sum_h c_h=0` | **frozen G864 / exact Poisson** |
| same-scale Stage-A test preserves that zero mean | **NO** |
| nonprincipal unit frequency after `d|a` is power-small | **NEW PROVED LEMMA** |
| exact resonance criterion | **`D|d`, NEW PROVED LEMMA** |
| resonant Ramanujan mode becomes principal | **PROVED** |
| primitive-gcd resonances reconstruct local constant projection | **PROVED interpretation of exact frozen identities** |
| local normalization `(1-p^-2)m_p=1` for `p\nmid c` | **PROVED** |
| root/orientation reversal supplies a minus Jacobian | **NO; delta Jacobian is absolute** |
| `c<->-c` gives antisymmetric cancellation | **NO; Hermitian pair** |
| root number or residual Möbius supplies a reusable sign | **NO; chronology forbids / pair is +1** |
| full A0 fixed-log or fixed-power bound | **OPEN** |
| aggregate theorem (0.18) | **OPEN successor target** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Provenance

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
6ecd5c5c321d1ea68c4053476d6a18aebfca8c701e982860a006ec723a89e39f  tasks/G918.md
b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611  outputs/G706/RESULT.md
4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  outputs/G819/RESULT.md
09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc  outputs/G820/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8  outputs/G865/RESULT.md
```

No external theorem is used positively.  No target averaging is used.  No Lean/lake command is run.  No push is performed.  Task-owned writes are confined to `outputs/G918`.

---

## Parent-facing reusable statement

> **G918 audits the last obvious Poisson/Ramanujan escape route for Stage-A A0.**  The actual material coefficient has the exact full two-sided zero mean from G864, and after restricting to `d|a` a unit additive/Ramanujan frequency modulo `D` remains power-small unless `D|d`.  The latter condition is the exact resonance: then the frequency becomes principal and the material sum produces the nonzero one-sided Archimedean operator with `1/d` mass.  These resonant gcd states are not exceptional noise.  At every unconditioned odd prime `p\nmid c`, the primitive-gcd density is `1-p^-2` while the Stage-A constant local mean is its reciprocal `p^2/(p^2-1)`; for `p|c` the local factor is already constant `p/(p-1)`.  Thus the resonant states reconstruct exactly the constant projection `A_E(c)` which G865 subtracts to close A1, leaving A0 with coefficient `A_E(c)-1`.  The affine delta-shell root carries an absolute Jacobian, and the physical opposite orientation satisfies `X_-c=conj(X_c)` with even real `kappa_E`, so the pair is `2 kappa_E(c) Re X_c`, not zero.  Root-number and residual Möbius signs are already spent and cannot be reused.  Therefore nonresonant Ramanujan modes are genuinely deleted, but the same zero-mean mechanism cannot be applied a second time to close A0.  The remaining honest target is a fixed-log bound for the aggregate real scalar `2 sum_{c>0} kappa_E(c) Re X_c`, retaining the resonant Archimedean operators and exact outer-state covariance.  A0, U1 equality and Goldbach remain open.
