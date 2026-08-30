# G372 — Adversarial Route141 theorem-interface audit

Date: 2026-08-30  
Role: independent hostile theorem-interface audit  
Goldbach: **OPEN**

## Verdict

**PASS, with a strict scope limitation.** I did not find a fatal defect in Route141's proposed dual Siegel–Walfisz orientation.

The key coefficient statement survives hostile checking:

\[
\boxed{
\kappa(n)(n/X)^{it},\qquad \kappa=\mu*\mu,
}
\]

satisfies Maynard's exact Siegel–Walfisz condition uniformly for every fixed polylogarithmic twist range

\[
|t|\le (\log X)^C.
\]

Maynard's Zhang-type Type-II proposition genuinely imposes the SW hypothesis only on one coefficient sequence. Its other sequence is arbitrary divisor-bounded, and the proof confirms that no hidden SW hypothesis is imposed on that second side. Therefore the lifted Route138 product progression may be oriented with `kappa(m)` as Maynard's SW-side coefficient and the separated smooth `f` coefficient as the arbitrary side.

This validates the **dual M-orientation polygon** and hence the union of the F and M polygons, but only for the same **reduced, selected-factorable, centered modulus discrepancy** to which Route138 applies. It does not delete the principal term, cover nonfactorable moduli, or prove a complete H5/Route125 box estimate.

Claim status:

- twisted-kappa SW transfer: **proved_lemma**;
- Maynard Proposition 5.3 theorem statement/application: **literature**;
- legal swapping of the two application variables after the SW transfer: **proved theorem-interface mapping, literature-dependent**;
- dual polygon and union: **proved_lemma from Maynard's displayed inequalities**;
- complete Route125/H5 deletion: **open**.

---

## 1. Primary-source theorem audit

### Source

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250 (2020 preprint; later Memoirs of the AMS 306 (2025), no. 1544, DOI 10.1090/memo/1544).

Primary text independently read from

`outputs/G127/sources/maynard_III/Uniform.tex`.

The two exact interfaces used here are:

1. **Definition 1 / equation `eq:SiegelWalfisz`**, arXiv PDF physical p. 8.
2. **Proposition 5.3 / `prpstn:Zhang`**, arXiv PDF physical p. 9, with proof in Section 13 (“Zhang-style Type II estimate”).

### Maynard's exact SW condition

A sequence `alpha_n` is Siegel–Walfisz if for every `d,q>=1`, every reduced class `(a,q)=1`, and every `A>1`,

\[
\left|
\sum_{\substack{n\sim X\\n\equiv a\pmod q\\(n,d)=1}}\alpha_n
-
\frac1{\phi(q)}
\sum_{\substack{n\sim X\\(n,dq)=1}}\alpha_n
\right|
\ll_A
\frac{X\tau(d)^{O(1)}}{(\log X)^A}.
\tag{1}
\]

Maynard explicitly notes immediately afterwards that `mu(n)` satisfies (1).

The auxiliary coprimality parameter `d` is important: Route141 needs closure under convolution in precisely this stronger form, not merely an ordinary reduced-residue AP estimate.

### Maynard Proposition 5.3

Let `alpha_n,beta_m` be divisor-bounded complex coefficients, with SW required of `alpha_n`. Put

\[
Q_1Q_2=x^{1/2+\delta},
\qquad NM\asymp x.
\]

If

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\tag{2}
\]

and

\[
x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1},
\tag{3}
\]

then Maynard controls, with arbitrary logarithmic saving, the full `q_1,q_2` L1 family of centered product-progression discrepancies

\[
\sum_{n\sim N}\alpha_n
\sum_{m\sim M}\beta_m
\left(
1_{nm\equiv a\pmod{q_1q_2}}
-rac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}
\right),
\tag{4}
\]

uniformly over the nested reduced residue classes in the proposition.

The TeX statement contains a harmless obvious typo in the beta divisor bound (`tau(n)^A` appears where the beta index is `m`). The surrounding text states that both coefficients are essentially arbitrary, and the Section 13 proof applies Cauchy–Schwarz in the theorem's `m` variable and eliminates the beta coefficients without invoking an SW property for beta. Thus the required asymmetry is exactly as Route141 claims: **only the alpha/n side must be SW**.

### Averaging and fixed-target audit

Maynard averages the modulus factors `q_1,q_2`; he does **not** average the Goldbach target. The fixed even Goldbach integer determines the residue class of the product progression. On the reduced sector `(a,N)=1`, that is a legal reduced residue and is absorbed by Maynard's supremum over residue classes.

Therefore no “almost all target” or shift-averaging substitution is being used.

---

## 2. Reusable lemma: polylog-twisted kappa is Maynard-SW

### Lemma

Fix `C>0`. For every `A>0`, uniformly for

\[
|t|\le (\log X)^C,
\]

the sequence

\[
\alpha_t(n)=\kappa(n)(n/X)^{it},
\qquad \kappa=\mu*\mu,
\]

satisfies Maynard's exact condition (1): for all `d,q>=1` and `(a,q)=1`,

\[
\boxed{
\sum_{\substack{n\sim X\\n\equiv a(q)\\(n,d)=1}}\alpha_t(n)
-rac1{\phi(q)}
\sum_{\substack{n\sim X\\(n,dq)=1}}\alpha_t(n)
\ll_{A,C}
X\tau(d)^{O(1)}(\log X)^{-A}.
}
\tag{5}
\]

Also

\[
|\kappa(n)|\le\tau(n).
\tag{6}
\]

Hence `alpha_t` is an admissible SW-side coefficient in Proposition 5.3.

### Proof

Set

\[
g_t(n)=\mu(n)n^{it}.
\]

Then, coefficientwise,

\[
(g_t*g_t)(n)
=n^{it}(\mu*\mu)(n)
=n^{it}\kappa(n).
\tag{7}
\]

The factor `X^{-it}` in (5) has modulus one and can be ignored.

#### Step 1: twisted mu

From Maynard's stated SW property for `mu`, dyadic decomposition gives a prefix version, with an arbitrarily large logarithmic exponent `B`,

\[
D_\mu(V;a,q,d)
\ll_B
V\tau(d)^{O(1)}(\log V)^{-B}+V^{1/2+o(1)}.
\tag{8}
\]

For the scales used below, `V>=X^{1/2}`, so `log V\asymp log X`. Abel summation against `v^{it}` costs `O(1+|t|)`, since

\[
\left|\frac d{dv}v^{it}\right|=|t|/v.
\]

Thus

\[
D_{\mu,t}(V;a,q,d)
\ll_{B,C}
(1+|t|)
\left(
V\tau(d)^{O(1)}(\log X)^{-B}+V^{1/2+o(1)}
\right).
\tag{9}
\]

#### Step 2: exact hyperbola decomposition with the auxiliary `d`

Consider the cumulative convolution discrepancy up to `x`. Let `y=sqrt x`. Because `(a,q)=1`, a solution

\[
uv\equiv a\pmod q
\]

forces `(u,q)=(v,q)=1`. Moreover

\[
(uv,d)=1\iff (u,d)=(v,d)=1.
\]

Therefore the progression-side convolution sum is exactly

\[
2\sum_{\substack{u\le y\\(u,dq)=1}}g_t(u)
\sum_{\substack{v\le x/u\\v\equiv a\bar u(q)\\(v,d)=1}}g_t(v)
-
\sum_{\substack{u\le y\\(u,dq)=1}}g_t(u)
\sum_{\substack{v\le y\\v\equiv a\bar u(q)\\(v,d)=1}}g_t(v).
\tag{10}
\]

The principal quantity

\[
\frac1{\phi(q)}
\sum_{uv\le x,(uv,dq)=1}g_t(u)g_t(v)
\]

has the identical hyperbola expansion, with each inner progression sum in (10) replaced by

\[
\frac1{\phi(q)}\sum_{v\le V,(v,dq)=1}g_t(v).
\]

Subtracting makes every inner bracket exactly a twisted-mu discrepancy of the form (9). This proves that the extra coprimality in Maynard's definition transfers correctly; no assumption `(d,q)=1` is needed.

#### Step 3: short-variable audit

For every `u<=sqrt x` in the long hyperbola piece,

\[
V=x/u\ge\sqrt x,
\]

and the rectangle correction has inner length exactly `sqrt x`. Hence the proof never asks for SW cancellation on a sub-power or genuinely short interval.

Using (9), the logarithmic part sums to

\[
\ll
(1+|t|)x\tau(d)^{O(1)}(\log x)^{1-B},
\]

while the power remainder is

\[
x^{1/2}\sum_{u\le\sqrt x}u^{-1/2}
=x^{3/4+o(1)},
\]

with the rectangle producing the same size. Thus

\[
D_{\kappa,t}(x;a,q,d)
\ll_{B,C}
(1+|t|)
\left(
x\tau(d)^{O(1)}(\log x)^{1-B}
+x^{3/4+o(1)}
\right).
\tag{11}
\]

Take `|t|<=(log x)^C` and request `B>A+C+3`. Passing from cumulative sums to `n~X` by subtraction proves (5).

This completes the lemma. `□`

### Sign audit

The hyperbola proof takes absolute values only after an inner signed Möbius SW discrepancy has been isolated. The loss is one harmonic `log X`, which is explicitly absorbed by spare log powers. This is not the forbidden operation of replacing the original signed Goldbach aggregate by termwise absolute values.

---

## 3. Mellin/log weights and the orientation swap

The Route125/138 lifted box is

\[
\mathcal S
=-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W.
\tag{12}
\]

The already-audited smooth separation of the coupled log weights gives a finite/polylogarithmic family of tensor modes plus an arbitrary-log-small Fourier/Mellin tail. In the dual orientation, each material mode has:

- on the SW side,
  \[
  \kappa(m)(m/M)^{it},
  \]
  which is admissible by (5);
- on the arbitrary side, the normalized smooth `f` coefficient, including `(f/F)^{it}`, which is bounded and therefore divisor-bounded.

The polylogarithmic number/range of Mellin modes and the restored logarithmic amplitudes cost only `(log X)^{O(1)}`. Maynard's proposition saves an arbitrary fixed power of `log X`, so one simply requests spare powers.

Any `log a` term arising from `log b=log((N-mf)/a)` is an outer modulus scalar of logarithmic size; it need not be hidden inside a modulus-dependent coefficient sequence. The smooth dependence on `mf` is separated before theorem use.

The primary theorem already aggregates the complete selected dyadic `q_1,q_2` family in L1. Consequently there is no unrecorded polynomial factor-family restoration after applying Proposition 5.3.

**Conclusion:** after the twisted-kappa lemma, swapping the original `m` and `f` roles with respect to Maynard's labels is legal. The proposition does not distinguish them except through the SW hypothesis and the corresponding length condition.

---

## 4. Exponent ledger from the primary theorem

Use `X` for the global Goldbach scale. Write

\[
A=X^\alpha,
\qquad M=X^\beta,
\qquad F=X^{1-\beta},
\]

and factor the selected modulus as

\[
A=Q_1Q_2,
\qquad Q_1=X^\rho,
\qquad Q_2=X^{\alpha-\rho}.
\]

Since Maynard has `Q_1Q_2=x^{1/2+delta}`,

\[
\delta=\alpha-rac12.
\]

If the SW-side sequence has length exponent `gamma`, (2) and (3) become

\[
12\alpha-5\rho<4-10\epsilon,
\tag{13}
\]

and

\[
\rho+2\alpha-1+\epsilon<\gamma<1-\rho-\epsilon.
\tag{14}
\]

Equivalently a legal factor exponent must exist in

\[
\boxed{
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min\left(
\gamma-2\alpha+1-\epsilon,
1-\gamma-\epsilon
\right).
}
\tag{15}
\]

Eliminating `rho` gives the exact fixed-margin polygon

\[
\boxed{
22\alpha-5\gamma<9-15\epsilon,
\qquad
12\alpha+5\gamma<9-15\epsilon.
}
\tag{16}
\]

### F orientation — Route138

Take the smooth `f` factor as SW, so `gamma=1-beta`. Then

\[
\boxed{
22\alpha+5\beta<14-15\epsilon,
\qquad
12\alpha-5\beta<4-15\epsilon,
}
\tag{17}
\]

or

\[
\boxed{
\frac{12\alpha-4}{5}+3\epsilon
<\beta<
\frac{14-22\alpha}{5}-3\epsilon.
}
\tag{18}
\]

### M orientation — dual Route141

Take `kappa(m)` as SW, so `gamma=beta`. Then

\[
\boxed{
22\alpha-5\beta<9-15\epsilon,
\qquad
12\alpha+5\beta<9-15\epsilon,
}
\tag{19}
\]

or

\[
\boxed{
\frac{22\alpha-9}{5}+3\epsilon
<\beta<
\frac{9-12\alpha}{5}-3\epsilon.
}
\tag{20}
\]

Each orientation is nonempty only when

\[
\boxed{
\alpha<\frac9{17}-\frac{15}{17}\epsilon.
}
\tag{21}
\]

At `alpha=1/2`, (18) and (20) coincide exactly:

\[
\boxed{
\frac25+3\epsilon<\beta<\frac35-3\epsilon.
}
\tag{22}
\]

Thus the dual theorem does **not** move the first `A~sqrt X` Route138 wall.

---

## 5. Union of the two polygons

For readable epsilon-free open-limit notation put

\[
L_F=\frac{12\alpha-4}{5},
\quad
U_F=\frac{14-22\alpha}{5},
\]

\[
L_M=\frac{22\alpha-9}{5},
\quad
U_M=\frac{9-12\alpha}{5}.
\]

For every `alpha>1/2`,

\[
L_F<L_M,
\qquad
U_F<U_M,
\]

so the new M interval is shifted toward larger `beta`.

The F and M intervals overlap exactly when

\[
L_M<U_F
\iff
\alpha<\frac{23}{44}
\tag{23}
\]

in epsilon-free shorthand. With the literal source margin this is

\[
\alpha<\frac{23}{44}-\frac{15}{22}\epsilon.
\tag{24}
\]

Hence the open-limit union is:

\[
\boxed{
\begin{array}{ll}
\alpha=1/2:& 2/5<\beta<3/5,\\[2mm]
1/2<\alpha<23/44:& L_F<\beta<U_M,\\[2mm]
23/44<\alpha<9/17:&
L_F<\beta<U_F\quad\text{or}\quad L_M<\beta<U_M.
\end{array}}
\tag{25}
\]

At `alpha=23/44`, the epsilon-free closures meet at `beta=1/2`; the inequalities are strict, and every fixed positive source epsilon leaves an actual gap around `beta=1/2`.

As `alpha->9/17` from below, the F wing collapses toward

\[
(\alpha,\beta)=(9/17,8/17),
\]

while the M wing collapses toward

\[
(\alpha,\beta)=(9/17,9/17).
\]

Neither endpoint is included.

---

## 6. Genuinely new cells produced by the dual orientation

Relative to Route138's F orientation alone, the new cells are exactly the part of M not already in F.

### Overlap regime

For

\[
\frac12<\alpha<\frac{23}{44},
\]

the union is connected and the genuinely new upper strip is

\[
\boxed{
\frac{14-22\alpha}{5}<\beta<
\frac{9-12\alpha}{5}.
}
\tag{26}
\]

### Split-wing regime

For

\[
\frac{23}{44}\le\alpha<\frac9{17},
\]

the M wing is new relative to F:

\[
\boxed{
\frac{22\alpha-9}{5}<\beta<
\frac{9-12\alpha}{5}.
}
\tag{27}
\]

Every actual theorem invocation must restore the `+3epsilon` and `-3epsilon` margins in (20).

### Removing cells already fully covered by Route135 BC

If “genuinely new” is interpreted more strategically as “new relative to F **and** outside the already-complete Route135 Bettin–Chandee smooth-box region,” the binding BC upper boundary for `alpha>=1/2` is

\[
B_{BC}(\alpha)=
\begin{cases}
(17-14\alpha)/19,&1/2\le\alpha\le17/33,\\
(17-19\alpha)/14,&\alpha\ge17/33.
\end{cases}
\tag{28}
\]

The crossings are

\[
U_F=B_{BC}\quad\Longleftrightarrow\quad\alpha=37/71,
\]

and

\[
L_M=B_{BC}\quad\Longleftrightarrow\quad\alpha=211/403.
\]

Thus a compact description of the strategically new dual discrepancy cells is

\[
\boxed{
\frac12<\alpha<\frac{23}{44}:
\quad
\max(U_F,B_{BC})<\beta<U_M,
}
\tag{29}
\]

and

\[
\boxed{
\frac{23}{44}\le\alpha<\frac9{17}:
\quad
\max(L_M,B_{BC})<\beta<U_M.
}
\tag{30}
\]

This comparison must not blur theorem types: Route135 gives a complete smooth-box bound, whereas Maynard gives only the centered discrepancy of a selected factorable modulus anatomy.

---

## 7. Factorability and family ledger

The polygon inequalities alone do not certify a modulus. For each orientation one still needs a selected dyadic factorization

\[
a=q_1q_2
\]

whose exponent `rho` lies in the actual interval (15). The legal rho interval changes when `gamma` changes from `1-beta` to `beta`.

Consequently:

1. the union (25) is a union of **parameter cells in which an appropriate factorable anatomy can be estimated**;
2. it does not assert that one fixed divisor choice works simultaneously in both orientations;
3. it does not cover prime, giant-prime, or otherwise nonfactorable moduli lacking the required divisor scale;
4. Maynard already performs the `q_1,q_2` L1 aggregation, so there is no subsequent polynomial family count to restore for the chosen factorable family;
5. the smooth/Mellin tensor family costs only polylogarithmically and is absorbed by arbitrary-log theorem savings.

These restrictions agree with the hostile-certified scope of Route097/138.

---

## 8. Principal term and zero-mode guardrail

Route135 has closed the **complete** transformed smooth-box zero mode. That fact does not allow one to delete a partial Maynard principal term anatomy-by-anatomy.

Proposition 5.3 controls the centered discrepancy

\[
1_{nm\equiv a(q)}-rac{1_{(nm,q)=1}}{\phi(q)}.
\]

When Route138/141 is applied only to a factorable subset of moduli, its principal contribution must remain in the global arithmetic bookkeeping until the complementary modulus anatomies are treated and the complete principal/zero structure is legally recombined.

Therefore the following inference is invalid:

> “Both Maynard orientations cover `(alpha,beta)`, therefore the entire lifted box in that cell is negligible.”

What is proved is only:

> the **factorable reduced centered discrepancy** is negligible in either polygon, with fixed source margin.

No use was made of withdrawn DRZ arXiv:2601.00292 v1.

---

## 9. Reusable theorem interface

The following is the strongest reusable output of G372.

### Dual-SW Maynard interface

Let a central Route125/138 lifted dyadic block have global scale `X`, modulus length `A=X^alpha`, product factors `M=X^beta` and `F=X^(1-beta)`, and fixed even Goldbach target. Restrict to a reduced selected-factorable modulus subsector admitting

\[
a=q_1q_2,
\qquad q_1=X^\rho,
\qquad q_2=X^{\alpha-\rho}.
\]

After the already-audited smooth tensor/Mellin separation, either of the following is a legal application of Maynard Proposition 5.3:

**F orientation**

\[
\frac{12\alpha-4}{5}+3\epsilon<\beta<
\frac{14-22\alpha}{5}-3\epsilon;
\]

**M orientation**

\[
\frac{22\alpha-9}{5}+3\epsilon<\beta<
\frac{9-12\alpha}{5}-3\epsilon,
\]

provided the corresponding rho interval (15) is nonempty with fixed positive margin.

In the M orientation the SW coefficient is

\[
\kappa(m)(m/M)^{it},
\qquad |t|\le(\log X)^C,
\]

which satisfies Maynard's exact SW definition by the lemma in Section 2.

For either orientation, after restoring the polylogarithmic smooth/log family,

\[
\boxed{
\text{selected reduced factorable centered discrepancy}
\ll_A X(\log X)^{-A}
}
\]

for every requested fixed `A`, uniformly in the fixed Goldbach target through Maynard's residue-class supremum.

This interface **does not include** the selected anatomy's principal term or the nonfactorable complement.

---

## 10. Final classification

- `kappa=mu*mu` plain SW in Maynard's exact auxiliary-coprimality sense: **PROVED_LEMMA**.
- Polylog Mellin-twisted kappa SW: **PROVED_LEMMA**.
- Short hyperbola variables invalidate the transfer: **NO**; all inner SW scales are at least square-root size.
- Extra `(n,d)=1` condition invalidates convolution closure: **NO**; it is preserved exactly by the hyperbola subtraction.
- Maynard Proposition 5.3 secretly requires the arbitrary beta side to be SW: **NO**, by primary statement and Section 13 proof.
- Swapping Route138's `m,f` variables with respect to Maynard's labels: **LEGAL after the kappa-SW lemma**.
- Dual M polygon (19)–(20): **PROVED from the primary theorem inequalities**.
- Union (25) and new cells (26)–(27): **PROVED**.
- Extension at `alpha=1/2`: **NONE**; both orientations give the same `2/5<beta<3/5` open-limit window.
- Complete Route125/H5 box deletion from the dual polygon: **NOT PROVED**.
- Principal-term completion: **OPEN outside the already-certified complete-box contexts**.
- Nonfactorable modulus complement: **OPEN**.
- Goldbach conjecture: **OPEN**.
