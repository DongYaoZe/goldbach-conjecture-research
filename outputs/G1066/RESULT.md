# G1066 RESULT — exceptional short-v low-complexity main extraction

Date: 2026-09-02
Durable child: `goldbach-g1066-260902`
Fixed target: one arbitrary sufficiently large adversarial even integer `N` throughout.

## Verdict

\[
\boxed{
\textbf{SHARP NONCANCELLATION OBSTRUCTION.}
}
\]

G1066 continues frozen G1002 on the low-complexity matched short-\(v\) core.  The requested unconditional global main+arbitrary-log-error theorem is **not** available from the current project/source chain.  However, the exceptional main can now be isolated to the exact point at which new analysis is required, and the hoped-for free physical recombination cancellation is ruled out.

The key facts are:

1. G1002's exact global change of variables \(z=e y\) removes every target-factor Möbius/exceptional-character sign but leaves the genuine quotient arithmetic direction
   \[
   a(y):=\lambda(y)\chi_*(y).
   \]
2. Its unrestricted Dirichlet series is exactly
   \[
   \boxed{
   D_*(s):=\sum_{n\ge1}\frac{\lambda(n)\chi_*(n)}{n^s}
   =\frac{L(2s,\chi_*^2)}{L(s,\chi_*)},\qquad \Re s>1.
   }
   \tag{1066.1}
   \]
3. If the synchronized exceptional zero \(\beta_*\) exists, it is real and simple.  Hence \(D_*(s)\) has the **nonzero** simple residue
   \[
   \boxed{
   \kappa_{\rm exc}
   :=\operatorname*{Res}_{s=\beta_*}D_*(s)
   =\frac{L(2\beta_*,\chi_*^2)}{L'(\beta_*,\chi_*)}\ne0.
   }
   \tag{1066.2}
   \]
4. Multiplying (1066.2) by the already-frozen G709 first-projector residue
   \[
   \rho_{\rm proj}^*(\tau)
   =-\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)}
   \tag{1066.3}
   \]
   gives the mandatory matched residue scalar
   \[
   \boxed{
   -\frac{
   L(2\beta_*,\chi_*^2)
   L'(\beta_*-2i\tau,\chi_*)
   }{L'(\beta_*,\chi_*)^2}.
   }
   \tag{1066.4}
   \]
   Thus the quotient recombination has not produced an opposite exceptional main: it has recovered the same matched **double-residue scale** in the dephased coordinate.
5. G709 already proves that a genuinely nonprincipal mask twist cannot occupy the matched projector+moving-label double pole.  Therefore there is no auxiliary matched pole with a forced opposite sign available to cancel (1066.4).
6. The remaining cancellation question is entirely in the **literal physical weight**.  A cancellation theorem would have to prove that a specific weighted exceptional-projection moment is zero.  Current one-count/support algebra does not imply this, and G1002 allows isolated/singleton state sectors in which there is no second target state to pair against.

So the strongest rigorous conclusion is:

\[
\boxed{
\begin{array}{c}
\text{the bare exceptional residue is explicit and nonzero;}\\
\text{physical target recombination does not cancel it identically;}\\
\text{any cancellation must be a genuinely new weighted analytic theorem;}\\
\text{the whole low-complexity short core remains OPEN.}
\end{array}}
\tag{1066.5}
\]

\[
\boxed{\text{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting point

Let
\[
d=(B,C),\qquad R(z)=C-Bz.
\]
On the frozen G1002 survivor one has
\[
h<H=\exp(D(\log\log N)^2),
\qquad
D_H(z)\le T_A=(\log N)^{O_A(1)},
\tag{1066.6}
\]
and the exact G832/G1002 primitive/shared support is
\[
e=e_0(z)f,\quad f\mid T(z),
\qquad
a=A_2(z)b,\quad b\mid A_1(z),
\qquad h=ea,
\tag{1066.7}
\]
with
\[
g_h=de.
\tag{1066.8}
\]
All physical factor/product/ratio selectors, squarefree conditions, short-\(v\) restriction, affine positivity, primitive mask, frequency localization, endpoint convention and one-count coefficient are retained by literal zero extension.

For fixed \((z,e)\), G1002 aggregates the shared state exactly as
\[
\mathcal B_{H,e;\lambda,\tau}(z)
=
\sum_{\substack{b\mid A_1(z)\\eA_2(z)b<H}}
\widetilde{\mathcal A}^{\rm sh}_{eA_2(z)b,\lambda,\tau}
\left(\frac{z}{eA_2(z)b}\right).
\tag{1066.9}
\]
No norm has been taken here.

The exact low-complexity fixed-\(z\) coefficient is
\[
\begin{aligned}
\mathcal C_{\lambda,\tau}^{\rm core}(z)
={}&1_{\rm phys\text{-}base}(z)1_{D_H(z)\le T_A}\lambda(z)\\
&\times\sum_e
\sigma(r_{de})\mu(de)(de)^{1-\beta_*}
\chi_*\left(-\frac{Bz}{de}\right)
1_{(R(z)/(de),de)=1}
\mathcal B_{H,e;\lambda,\tau}(z),
\end{aligned}
\tag{1066.10}
\]
where the displayed \(e\)-sum means exactly the G1002 physical support.

G709 supplies the first-projector matched short main in the form
\[
\boxed{
\mathfrak S_{\rm core}^{(1)}
=
\frac{q_*}{\varphi(q_*)}
\int_{\mathbb R}
\rho_{\rm proj}^*(\tau)
\sum_{R(z)>0}
R(z)^{\beta_*-i\tau-1}
\mathcal C_{\lambda,\tau}^{\rm core}(z)
\frac{d\tau}{2\pi}.
}
\tag{1066.11}
\]
If the synchronized exceptional character does not exist, this matched exceptional branch is absent and G1066 is vacuous.  Hence below assume \(\chi_*\) and its real simple zero \(\beta_*\) exist.

---

## 2. Exact dephased physical normal form

For one nonzero state in (1066.10), G1002 proves that \(e\mid C\), \((d,e)=1\), and the legal global change of variables is
\[
\boxed{z=e y.}
\tag{1066.12}
\]
Because \(e\) is squarefree,
\[
\lambda(e)=\mu(e),
\]
so
\[
\lambda(ey)\mu(de)=\mu(d)\lambda(y).
\tag{1066.13}
\]
Also
\[
R(ey)=e\left(\frac Ce-By\right)
\tag{1066.14}
\]
and the character argument simplifies as an integer identity
\[
-\frac{Bey}{de}=-\frac{By}{d}.
\tag{1066.15}
\]
Consequently
\[
\boxed{
\begin{aligned}
&R(ey)^{\beta_*-i\tau-1}
\lambda(ey)\mu(de)(de)^{1-\beta_*}
\chi_*\left(-\frac{Bey}{de}\right)\\
&\qquad=
\mu(d)d^{1-\beta_*}e^{-i\tau}
\left(\frac Ce-By\right)^{\beta_*-i\tau-1}
\lambda(y)\chi_*\left(-\frac{By}{d}\right).
\end{aligned}}
\tag{1066.16}
\]
This is exact and occurs before positivity.

On every populated coherent cell G755 gives
\[
(B/d,q_*)=1.
\tag{1066.17}
\]
The physical character-unit condition in (1066.10) then also forces \((y,q_*)=1\).  Hence
\[
\chi_*\left(-\frac{By}{d}\right)
=
\chi_*\left(-\frac Bd\right)\chi_*(y).
\tag{1066.18}
\]

Define the complete zero-extended physical weight
\[
\boxed{
\begin{aligned}
\mathcal W_{e,\lambda,\tau}(y):={}&
1_{\rm phys\text{-}base}(ey)
1_{D_H(ey)\le T_A}
\sigma(r_{de})\\
&\times1_{(R(ey)/(de),de)=1}
\mathcal B_{H,e;\lambda,\tau}(ey).
\end{aligned}}
\tag{1066.19}
\]
All signs not explicitly spent in (1066.13) are kept here, including the coherent \(r=1/2\) root sign.  No Buchstab sign is reopened and no \(\kappa\)- or root-number sign is reused after a norm.

Set
\[
K_d:=
\frac{q_*}{\varphi(q_*)}
\mu(d)d^{1-\beta_*}
\chi_*\left(-\frac Bd\right).
\tag{1066.20}
\]
Then (1066.11) becomes the exact pair-reindexed form
\[
\boxed{
\begin{aligned}
\mathfrak S_{\rm core}^{(1)}
=K_d\int_{\mathbb R}\rho_{\rm proj}^*(\tau)
\sum_e e^{-i\tau}
\sum_y &\lambda(y)\chi_*(y)
\left(\frac Ce-By\right)^{\beta_*-i\tau-1}\\
&\times\mathcal W_{e,\lambda,\tau}(y)
\frac{d\tau}{2\pi}.
\end{aligned}}
\tag{1066.21}
\]
The \((z,e)\leftrightarrow(e,y)\) change is bijective at the state-pair level: \(z=ey\) and \(y=z/e\).  Thus (1066.21) preserves the physical one-count exactly.  It is not an averaging over Goldbach targets; \(N\) is fixed throughout.

**Classification:** exact algebra from frozen G1002/G709 interfaces.

---

## 3. The quotient exceptional pole is nonzero

For \(\Re s>1\), complete multiplicativity gives prime by prime
\[
\sum_{k\ge0}\lambda(p^k)\chi_*(p^k)p^{-ks}
=\frac1{1+\chi_*(p)p^{-s}}.
\tag{1066.22}
\]
If \(p\nmid q_*\), then \(\chi_*(p)^2=1\), and
\[
\frac1{1+\chi_*(p)p^{-s}}
=
\frac{1-\chi_*(p)p^{-s}}{1-p^{-2s}}.
\tag{1066.23}
\]
For \(p\mid q_*\), both sides have trivial local factor one under the Dirichlet-character zero convention.  Multiplying the local identities proves (1066.1).

The synchronized zero is simple, so
\[
L(s,\chi_*)
=L'(\beta_*,\chi_*)(s-\beta_*)+O((s-\beta_*)^2),
\qquad
L'(\beta_*,\chi_*)\ne0.
\tag{1066.24}
\]
Because \(\beta_*>1/2\),
\[
2\beta_*>1.
\]
For real primitive \(\chi_*\), \(\chi_*^2\) is the principal character on numbers coprime to \(q_*\), so
\[
L(2\beta_*,\chi_*^2)
=
\zeta(2\beta_*)
\prod_{p\mid q_*}(1-p^{-2\beta_*})
>0.
\tag{1066.25}
\]
Therefore (1066.2) follows and is nonzero.

This is stronger than the G1002 statement that the quotient direction is merely “main-producing”: its bare exceptional residue is now written explicitly.

**Classification:** proved elementary Euler-product/Laurent lemma plus the frozen/current-source simple-zero input.

---

## 4. Exact residue-level recombination with the projector

Frozen G709 gives
\[
\rho_{\rm proj}^*(\tau)
=-\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)}.
\tag{1066.26}
\]
Therefore the product of the quotient residue (1066.2) with the projector residue is exactly (1066.4):
\[
\boxed{
\rho_{\rm proj}^*(\tau)\kappa_{\rm exc}
=-\frac{
L(2\beta_*,\chi_*^2)L'(\beta_*-2i\tau,\chi_*)
}{L'(\beta_*,\chi_*)^2}.
}
\tag{1066.27}
\]
At \(\tau=0\), this reduces to
\[
\boxed{
-\frac{L(2\beta_*,\chi_*^2)}{L'(\beta_*,\chi_*)}\ne0.
}
\tag{1066.28}
\]
Thus there is no scalar identity in the synchronized exceptional data which annihilates the main.

The denominator order \(L'(\beta_*)^{-2}\) is exactly the matched double-residue order already visible in G709 before G1002's target dephasing.  The \(z=e y\) recombination has therefore changed coordinates, not removed the exceptional main.

G709 also proves an exact pole-ledger deletion: every genuinely nonprincipal mask twist has different projector/moving labels and cannot occupy the matched double pole.  Such a mask sector cannot provide an equal-and-opposite matched Laurent residue to (1066.27).

**Classification:** new exact recombination of two frozen/proved residue identities.

---

## 5. What an actual localized main theorem would have to say

A crucial guardrail is that (1066.1) is the **unrestricted** Dirichlet series.  The literal physical factor \(\mathcal W_{e,\lambda,\tau}(y)\) in (1066.21) is not a harmless constant: it contains arithmetic support, the low-complexity gate and the actual physical localizer.  Therefore G1066 does **not** insert (1066.1) directly into (1066.21) and call the result an asymptotic.

To state the precise missing interface, consider one exact subpacket on which all discrete arithmetic masks have first been fixed/expanded and the remaining \(y\)-weight is a Mellin-ready smooth compactly supported function
\[
G_{e,\tau}(y)
:=
\left(\frac Ce-By\right)^{\beta_*-i\tau-1}
\mathcal W_{e,\lambda,\tau}(y).
\tag{1066.29}
\]
Write
\[
\widehat G_{e,\tau}(s)
:=\int_0^\infty G_{e,\tau}(x)x^{s-1}\,dx.
\tag{1066.30}
\]
Whenever a **source-legal weighted contour theorem** justifies Mellin inversion and moving the \(D_*(s)\) contour through \(s=\beta_*\), the mandatory residue on that packet is
\[
\boxed{
\kappa_{\rm exc}\widehat G_{e,\tau}(\beta_*).
}
\tag{1066.31}
\]
Thus the matched physical exceptional-main template is
\[
\boxed{
\begin{aligned}
\mathfrak M_{\rm exc,core}
={}&-K_d
\frac{L(2\beta_*,\chi_*^2)}{L'(\beta_*,\chi_*)^2}\\
&\times
\int_{\mathbb R}
L'(\beta_*-2i\tau,\chi_*)
\sum_e e^{-i\tau}
\widehat G_{e,\tau}(\beta_*)
\frac{d\tau}{2\pi}.
\end{aligned}}
\tag{1066.32}
\]
Equation (1066.32) is a **mandatory residue template**, not a proved whole-core asymptotic.  Current project inputs do not supply the weighted localized contour shift with arbitrary-log remainder for the full zero-extended physical coefficient.

This distinction is load-bearing.  The bare pole is proved; the passage from the literal physical short functional to (1066.32) plus \(O_A(XY(\log N)^{-A})\) is the missing theorem.

---

## 6. Physical recombination cancellation criterion

Formula (1066.32) identifies the only place where target-state recombination could cancel the matched exceptional main.  Define the physical exceptional projection
\[
\boxed{
\mathcal P_{\rm phys}(\tau)
:=
\sum_e e^{-i\tau}\widehat G_{e,\tau}(\beta_*).
}
\tag{1066.33}
\]
Then an exact recombination cancellation would require, at minimum, the weighted identity
\[
\boxed{
\int
L'(\beta_*-2i\tau,\chi_*)
\mathcal P_{\rm phys}(\tau)
\frac{d\tau}{2\pi}=0,
}
\tag{1066.34}
\]
with the literal physical packet decomposition.

Nothing in the frozen algebra implies (1066.34):

- the target Möbius/character factor has already disappeared in (1066.16), so there is no \(\mu(e)\chi_*(e)\) sign left to pair;
- \(e^{-i\tau}\) is genuine but can occur on a singleton \(e\)-family and equals one at \(e=1\);
- the intercept \(C/e\) changes with \(e\), so even two active states do not carry identical physical transforms;
- the shared \(b\)-states were aggregated exactly with constant bare arithmetic scalar, but their literal localizers need not cancel;
- primitive singleton Walsh factors are nonzero by frozen G832/G1002;
- G1002's irreducible low-complexity sector permits \(D_H(z)=1\), so a universal proof by pairing physical states is impossible at the algebraic level;
- G709 removes genuine nonprincipal mask twists from the matched double-pole channel, so no forced opposite matched residue is available there either.

The singleton statement is a **mechanism obstruction**, not a claim that every admissible target necessarily realizes a particular singleton row.  It proves that the current state algebra does not contain a universal sign-reversing involution; an analytic theorem must control the literal physical projection itself.

Thus “physical recombination cancels the exceptional main” is **not proved and is not an algebraic identity**.

---

## 7. Sharp successor theorem

The weakest theorem which would genuinely continue G1066 is now more precise than G1002's schematic (main+error) request.

For each fixed \(A>0\), on the G1002 low-complexity survivor prove a decomposition
\[
\boxed{
\mathfrak S_{\rm core}^{(1)}
=
\mathfrak M_{\rm exc,core}
+O_A(XY(\log N)^{-A}),
}
\tag{1066.35}
\]
where \(\mathfrak M_{\rm exc,core}\) is the literal weighted exceptional projection dictated by (1066.32), after all discrete physical masks are handled source-legally.

Then one needs **one** of the following genuinely new facts:

1. prove the physical moment identity (1066.34) exactly;
2. prove a fixed/logarithmic saving for (1066.34) from signed variation of the actual localizers across parallel lines;
3. identify another already-retained exceptional main with the same Laurent order and prove an exact opposite residue/localizer identity.

Option 3 cannot come from the nonprincipal matched mask sectors, by G709.  Bare target-divisor pairing, primitive-support pairing and the exceptional character itself are already ruled out as free mechanisms.

---

## 8. Sign, chronology and one-count firewall

No sign resource is recycled in G1066.

1. The inherited first-projector residue is taken exactly as frozen in G709.
2. G1002's \(z=e y\) switch is performed before any new absolute value.
3. \(\lambda(e)\mu(e)=1\) is an exact algebraic cancellation, not a positivity estimate.
4. The coherent \(r=1/2\) sign \(\sigma(r_{de})\), primitive mask and every remaining physical coefficient stay inside \(\mathcal W\).
5. No spent Möbius, \(\kappa\), root-number, Walsh or Buchstab sign is later reintroduced.
6. The map of indexed states \((z,e)\mapsto(e,z/e)\) is bijective, so no factorial or divisor multiplicity is created.
7. All sums concern the same fixed adversarial target \(N\); there is no target averaging.

---

## 9. Diagnostic

`outputs/G1066/check_g1066.py` checks:

- 500 exact squarefree target-dephasing sign identities;
- the local Euler identity behind (1066.1) for both real character signs;
- the simple-pole times projector-residue denominator/order identity giving (1066.27);
- the nonzero \(\tau=0\) scalar;
- finite instances of the \((e,y)\leftrightarrow(e,z)\) pair bijection;
- the elementary singleton recombination obstruction.

It ends with

`G1066 DIAGNOSTIC PASS`.

The script is diagnostic only.  The infinite statements above are algebraic/Euler-product consequences of the stated inputs.

---

## 10. Evidence / provenance gate

Positive project inputs were frozen, hash-valid and read-only when checked:

- G1002 immediate parent: `b0e077da2f0157534d8fb9f8f43df40fa5ba8be606f2bc74acf0a630fb45b258`;
- G941: `655e484fbc3ca19ff9abfa167bf18f672222ebb185edca574ea06416aa9fe07d`;
- G832: `bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6`;
- G755: `19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e`;
- G709: `7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`.

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`457e24f071db707ae8e7def97122be278042d9b5fb85a070cc1fa6a9bbe1f375`.

Primary/current source audit: the current Wiley full-text record for O. Klurman, A. P. Mangerel and J. Teräväinen, *Multiplicative functions in short arithmetic progressions*, **Proc. London Math. Soc. 127 (2023), 366–446**, DOI `10.1112/plms.12546`, was checked on 2026-09-02.  Its Landau–Page discussion still states that the possible exceptional zero is real and simple and belongs to a unique real character.  A targeted current search surfaced no correction/erratum changing that input.  The preserved local primary KMT source `mainthms.tex` has SHA-256

`48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

G1066 introduces no new external theorem asserting the missing weighted contour shift; that step is explicitly left open.

---

## 11. Claim-status ledger

| statement | status |
|---|---|
| G1002 low-complexity parallel-line normal form | **frozen proved project input** |
| G709 synchronized first-projector residue | **frozen literature-dependent project input** |
| exact first-residue pair form (1066.21) | **new proved algebraic normal form** |
| quotient Euler product (1066.1) | **proved elementary lemma** |
| nonzero quotient residue (1066.2) | **proved from simple-zero input** |
| matched scalar (1066.27) | **new proved residue recombination identity** |
| nonprincipal mask supplies opposite matched double pole | **NO; excluded by frozen G709** |
| target Möbius/character sign survives after \(z=e y\) | **NO; exactly spent** |
| target-state pairing forces the main to zero | **REFUTED as a universal algebraic mechanism** |
| full literal physical main+arbitrary-log error formula (1066.35) | **OPEN** |
| physical projection (1066.34) vanishes | **OPEN / requires new theorem** |
| whole low-complexity short-\(v\) core negligible | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing theorem

> **G1066 exceptional-main/noncancellation theorem.**  On the frozen G1002 low-complexity matched short-\(v\) core, the exact state-pair switch \(z=e y\) preserves one-count and transforms the first-projector residue into a parallel-line functional whose only exposed quotient arithmetic direction is \(\lambda(y)\chi_*(y)\); all target-factor Möbius/exceptional-character signs are spent exactly, while the genuine phase \(e^{-i\tau}\), intercept \(C/e\), coherent root sign and literal physical localizer remain.  The unrestricted quotient Dirichlet series is \(L(2s,\chi_*^2)/L(s,\chi_*)\), and the synchronized real simple exceptional zero \(\beta_*\) gives the nonzero residue \(L(2\beta_*,\chi_*^2)/L'(\beta_*,\chi_*)\).  Combining it with the frozen projector residue produces the matched double-residue scalar \(-L(2\beta_*,\chi_*^2)L'(\beta_*-2i\tau,\chi_*)/L'(\beta_*,\chi_*)^2\), nonzero already at \(\tau=0\).  Thus physical recombination does not algebraically cancel the exceptional main.  Any actual cancellation must instead prove a new weighted identity for the literal exceptional projection \(\sum_e e^{-i\tau}\widehat G_{e,\tau}(\beta_*)\).  Current inputs do not justify the required whole-core localized Mellin/contour theorem, and singleton low-complexity sectors rule out a universal state-pairing argument.  Therefore the sharp G1066 output is a noncancellation obstruction and an explicit successor theorem, not an arbitrary-log deletion.  H4 and binary Goldbach remain open.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
