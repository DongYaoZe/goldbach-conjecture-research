# G715 RESULT — hostile audit of the G708 / Route362 H4 square-discriminant coordinate

Date: 2026-08-31  
Durable child: `goldbach-g715-260831`  
Logical session: `s_83df34792a549d45c7acb752`

## Executive verdict

\[
\boxed{\textbf{HOSTILE PASS WITH TWO SCOPE / CONVERSE CLARIFICATIONS; NO H4 SAVING.}}
\]

G715 independently re-derived the algebra of G708/Route362 from the hostile-certified primitive H4 packet and searched the relevant quadratic-root, binary-quadratic-form, half-integral-weight/Kuznetsov, Salié-sum and square/polynomial-sieve literature.

The central G708 structural claims survive:

1. for fixed `(g,h,k,s,M)`, the primitive endpoint `X` obeys the exact quadratic
   \[
   kgX^2+(akghs-c_2)X+ahM=0;
   \]
2. its discriminant is the exact square
   \[
   \Delta=(c_2-akghs)^2-4akghM=z^2;
   \]
3. there are at most two algebraic positive roots, and the two signs of `z=sqrt(Delta)` are exactly those two quadratic roots, not a second hidden multiplicity;
4. every **legal** root reconstructs at most one physical primitive endpoint tuple;
5. the common-discriminant / double-reflection identities are exact;
6. the primitive divisor-pair selector reconstructs exactly one residue class modulo
   \[
   gXX'=EE'/g;
   \]
7. the standard identity `lambda=mu*1_square` is completely degenerate on the certified C4 support: the unique surviving square divisor is the already-exposed cross gcd `p` (respectively `q`).

No hidden divisor-function family or missing square-root factor was found.

Two precision repairs should accompany any promotion of Route362.

### Repair A — the converse uses inherited primitive coprimality

The bare quadratic equation does not, in isolation, imply `X|M`. The converse reconstruction uses

\[
(X,ah)=1,
\]

which is indeed forced on the hostile-certified physical support: `(a,E)=1` with `E=gX` gives `(a,X)=1`, while the same-endpoint coprimality `(E,n)=1`, together with `n=hY`, gives `(X,h)=1`. Then the quadratic congruence

\[
ahM\equiv0\pmod X
\]

implies `X|M`, so `Y'=M/X` is integral. Thus G708's converse is valid with its inherited-support qualifier, but this coprimality should be stated explicitly whenever the quadratic equation is used as a stand-alone theorem interface.

### Repair B — the `z`-step is not the Route345 physical `M` progression

For fixed `(g,h,k,s)`, the linear endpoint equation admits the auxiliary lattice move

\[
X\mapsto X+ah,\qquad Y'\mapsto Y'-kg,
\]

and therefore

\[
z=kgX-ahY'\mapsto z+2akgh=z+2P.
\]

This is correct. But it is **not** the same progression as Route345/G685's physical same-side-layer coordinate

\[
M_\ell=M_0-(EE'/g)\ell,
\]

which keeps `E,E'` fixed and varies `k`. The two lattices are different coordinate slices of the same determinant packet. Route362 should call `z -> z+2P` an auxiliary fixed-`(g,h,k,s)` root lattice, not the original physical progression. This distinction matters when testing progression theorems.

These are scope/converse repairs, not refutations of the square-discriminant factor-switch.

The source audit finds **no literal attachable theorem** producing the required fixed negative logarithmic power. In fact, the new discriminant geometry is more degenerate than a generic binary quadratic-form problem:

\[
(c_2-Ps)^2-z^2=4PM
\]

is the split hyperbolic form `U^2-V^2`, of square discriminant. Equivalently,

\[
(C_--z)(C_-+z)=4PM.
\]

Thus class-group / nonsplit quadratic-form intuition does not create a new arithmetic family; it returns the primitive divisor-pair factorization. The half-integral-weight and Salié/Kloosterman theorems inspected average genuine moduli and fixed/suitably factored parameters. G708 has a moving physical equality-square selector, Liouville signs and no free Kloosterman-modulus average. Standard square/polynomial sieves are nonnegative counting devices and, applied after absolute values, erase exactly the Liouville cancellation that H4 still needs.

Therefore the maintained successor remains a **signed aggregate square-discriminant two-Liouville theorem with the physical kernel retained**. No current audited source proves it.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Hostile-certified starting packet

On one cleaned ordinary-H4 state, retain the Route345/G685 primitive variables

\[
g=(E,E'),\qquad h=(n,n'),\qquad (g,h)=1,
\qquad r=ghs,
\]

and

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY'.
\]

The populated packet has

\[
(X,X')=(Y,Y')=(X,Y)=(X',Y')=1
\]

plus the inherited squarefree, target-coprime, target-sieve, one-count, support and physical Fourier/localizer/root-number selectors.

The exact increments and endpoint equations are

\[
X'-X=ahs,
\qquad
Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2.
\]

The primitive determinant is

\[
XY'-X'Y=-c_2s.
\]

Define

\[
M:=XY'=\frac{En'}{gh}.
\]

Then

\[
M+c_2s=X'Y=\frac{E'n}{gh}
\]

and the complete endpoint Möbius sign is exactly

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=
\lambda(M)\lambda(M+c_2s).
\]

This is the certified input audited by G715; no target average is introduced.

---

## 2. Quadratic equation and discriminant — PASS

Set

\[
P:=akgh.
\]

Fix `(g,h,k,s,M)`. From

\[
X'=X+ahs,\qquad Y'=M/X,
\]

and

\[
kgX'+ahY'=c_2,
\]

we obtain

\[
kgX+Ps+ah\frac{M}{X}=c_2.
\]

Multiplication by `X` gives

\[
\boxed{kgX^2+(Ps-c_2)X+ahM=0.}
\tag{715.1}
\]

The discriminant is

\[
\Delta=(c_2-Ps)^2-4(kg)(ah)M
=(c_2-Ps)^2-4PM.
\]

But the shifted endpoint equation is

\[
kgX+ahY'=c_2-Ps.
\]

Consequently

\[
\boxed{
\Delta=(kgX-ahY')^2.
}
\tag{715.2}
\]

Thus with

\[
z:=kgX-ahY'
\]

one has exactly

\[
\boxed{z^2=(c_2-Ps)^2-4PM.}
\tag{715.3}
\]

No approximation, averaging or positivity is used.

**Verdict:** G708 equations (708.3)--(708.4) PASS.

---

## 3. Converse reconstruction and exact root multiplicity

The quadratic formula gives

\[
\boxed{
X=\frac{c_2-Ps+z}{2kg},
\qquad
Y'=\frac{c_2-Ps-z}{2ah}.
}
\tag{715.4}
\]

Thus the two square roots `z` and `-z` are not an independent extra family: they are exactly the two possible algebraic roots of (715.1). If `Delta=0`, they coincide. Hence

\[
\boxed{\#\{\text{positive algebraic }X\text{-roots}\}\le2.}
\]

A legal root must satisfy the inherited integrality, positivity, support and gcd selectors. In particular the converse uses `(X,ah)=1` as explained in Repair A. Then (715.1) implies `X|M`, so

\[
Y'=M/X,\qquad X'=X+ahs,\qquad Y=Y'+kgs
\]

are uniquely reconstructed. The endpoint equations and determinant follow back by substitution.

Therefore:

- fixed `(g,h,k,s,M,z)` gives at most one physical tuple;
- fixed `(g,h,k,s,M)` gives at most two legal physical roots;
- summing over both signs of `z` with the legal-root selector incurs at most the constant factor two;
- no `tau(M)`, `2^{omega(M)}`, square-root-class or hidden factorization count is restored.

A finite independent diagnostic over `50,787` small algebraic configurations found maximum positive-root multiplicity exactly `2`; `18,282` of those examples had two algebraic positive roots. This is diagnostic only; the proof above is exact.

**Verdict:** the G708 `O(1)` root multiplicity PASS; wording should be “at most two legal roots”, not “unique root”.

---

## 4. Common-discriminant / reflection identities — PASS

Put

\[
C_-:=c_2-Ps,
\qquad
C_+:=c_2+Ps.
\]

Using `z=kgX-ahY'` and the endpoint equations gives

\[
\boxed{
C_- -z=2ahY',\qquad C_-+z=2kgX,
}
\tag{715.5}
\]

and, because `Y=Y'+kgs` and `X'=X+ahs`,

\[
\boxed{
C_+-z=2ahY,\qquad C_++z=2kgX'.
}
\tag{715.6}
\]

Therefore

\[
4PM=C_-^2-z^2,
\qquad
4P(M+c_2s)=C_+^2-z^2.
\tag{715.7}
\]

Applying complete multiplicativity of Liouville,

\[
\begin{aligned}
&\lambda(C_--z)\lambda(C_-+z)
\lambda(C_+-z)\lambda(C_++z)\\
&=\lambda((4P)^2M(M+c_2s))\\
&=\lambda(M)\lambda(M+c_2s).
\end{aligned}
\tag{715.8}
\]

The two same-slope pairings have difference `2Ps`, while the two cross-pairings satisfy

\[
(C_--z)+(C_++z)=2c_2,
\]

\[
(C_-+z)+(C_+-z)=2c_2.
\]

So the “two linked dilated shifts” and “two linked fixed-target reflections” descriptions are exact.

**Verdict:** PASS.

---

## 5. The discriminant is a split form, not a generic quadratic-form family

This is the main conceptual clarification added by G715.

Equation (715.7) is

\[
C_-^2-z^2=4PM,
\]

i.e.

\[
\boxed{(C_--z)(C_-+z)=4PM.}
\tag{715.9}
\]

As a binary quadratic form in `(C_-,z)`, `U^2-V^2` is split over `Q` and has square discriminant. Consequently the square-discriminant coordinate should not be advertised as if it automatically opened the technology for generic nonsplit/fundamental-discriminant binary quadratic forms or closed geodesics. Factoring the split form simply returns the endpoint divisor pair in (715.5).

This does **not** make Route362 false. The coordinate remains theorem-facing because it removes the literal giant progression modulus and exposes `O(1)` root multiplicity. But its algebraic geometry is degenerate in exactly the direction that prevents an automatic class-group/spectral gain.

---

## 6. Primitive divisor-pair reconstruction and progression step — PASS

From

\[
M=XY',\qquad M+c_2s=X'Y,
\]

one has

\[
X\mid M,\qquad X'\mid M+c_2s,\qquad X'=X+ahs.
\tag{715.10}
\]

The shifted endpoint equation modulo `g` is

\[
ahY'\equiv c_2\pmod g.
\]

On the certified support `(ah,g)=1`, so

\[
\boxed{M/X=Y'\equiv c_2(ah)^{-1}\pmod g.}
\tag{715.11}
\]

Because `(X,X')=1`, the first two divisibility conditions choose one residue class of `M` modulo `XX'`.

To lift this class modulo `g`, use the squarefree endpoint support:

\[
E=gX\ \text{squarefree}\Rightarrow (g,X)=1,
\]

\[
E'=gX'\ \text{squarefree}\Rightarrow (g,X')=1.
\]

Writing `M=M_0+tXX'`, division by `X` changes the quotient by `tX' mod g`; since `(X',g)=1`, (715.11) selects exactly one `t mod g`. Hence the complete selector is exactly one class modulo

\[
\boxed{gXX'=EE'/g.}
\tag{715.12}
\]

An independent finite diagnostic checked `29,428` such unique lifts.

Thus G708's divisor-pair reconstruction and its match with the hostile-certified Route345/G685 physical progression step are correct.

**Verdict:** PASS.

---

## 7. Two different progression coordinates must not be conflated

The exact Route345/G685 same-side physical progression is obtained by fixing `E,E'` and varying the descended coefficient `k` through the legal `h`-class:

\[
M_\ell=M_0-(EE'/g)\ell.
\tag{715.13}
\]

Separately, fixing `(g,h,k,s)` and moving through integer solutions of

\[
kgX+ahY'=c_2-Ps
\]

gives

\[
X\mapsto X+ah,\qquad Y'\mapsto Y'-kg,
\]

so

\[
\boxed{z\mapsto z+2P.}
\tag{715.14}
\]

Both statements are correct. They are not the same one-dimensional slice. The latter is an auxiliary root lattice; its physical support may be trimmed by endpoint and gcd selectors. Any future use of a “progression-of-starts” theorem must specify which slice is being averaged and preserve the corresponding moving physical coefficient.

**Verdict:** G708 (708.24) algebra PASS; Route362 wording should include this scope clarification.

---

## 8. `lambda = mu * 1_square` degeneracy — PASS

The identity

\[
\boxed{\lambda(n)=\sum_{d^2\mid n}\mu(n/d^2)}
\tag{715.15}
\]

is exact.

The certified C4 anatomy writes

\[
M=p^2AD,
\qquad
M+c_2s=q^2BC,
\]

where the displayed factors are squarefree with the inherited pairwise coprimalities.

If

\[
\mu(M/d^2)\ne0,
\]

then every prime occurring to exponent two in `M` must be removed once by `d`, and no exponent-one prime from `AD` can occur in `d` because then `d^2` would not divide `M`. Thus

\[
\boxed{d=p}
\]

is the unique surviving square divisor, and

\[
\lambda(M)=\mu(AD).
\]

Likewise the shifted argument has the unique survivor `d=q` and value `mu(BC)`.

A finite independent diagnostic checked `1,918` squarefree C4-shaped examples.

Hence the standard square-divisor decomposition creates no new bilinear length or extra averaging parameter. It simply recovers the already-exposed endpoint Möbius signs.

**Verdict:** PASS.

---

## 9. Primary-source audit: quadratic roots and half-integral spectral theory

### 9.1 Duke--Friedlander--Iwaniec, *Weyl sums for quadratic roots*

The primary source studies

\[
W_h(D;c)=\sum_{b\bmod c\atop b^2\equiv D\,(c)}e(hb/c)
\]

and obtains cancellation after a smooth **average over the modulus `c`**, for fixed positive odd fundamental discriminant `D` and frequency `h`, with explicit uniform dependence.

The associated correction/erratum was also checked. Its corrected square condition changes one subsidiary theorem but explicitly preserves the applications/conclusions of the Weyl-sum work. G715 uses no DFI theorem positively.

There is no literal specialization to Route362:

- G708 has an integer equality square, not merely roots modulo a freely averaged modulus;
- the natural form is split and its corresponding discriminant parameter is itself a square/degenerate object;
- `P,s,M` and the Liouville/physical kernel move together;
- no independent smooth `c`-average is present.

Creating such a modulus by an auxiliary detection would introduce a new Liouville-weighted root/Kloosterman transform, outside the printed DFI theorem.

### 9.2 Andersen--Duke and Qihang Sun

The inspected current half-integral-weight Kloosterman results give strong uniform estimates for sums

\[
\sum_{c\le X}\frac{S(m,n,c,\nu)}c
\]

(or plus-space analogues) after averaging the Kloosterman **modulus**, with precise hypotheses on multiplier systems and the square/fundamental decomposition of the fixed Fourier indices.

Sun's same-sign theorem is especially uniform in the Fourier parameters and contains the expected exceptional spectral terms. But Route362 has no exact pre-existing Kloosterman-modulus family of this type. Passing from the equality-square selector to a Kuznetsov geometric side would require a nontrivial transform that must keep the physical Liouville and localizer coefficients. No source theorem supplies that transform for free.

Therefore these results are valuable templates for a future derived spectral coordinate, not currently attachable black boxes.

### 9.3 Louvel, *The first moment of Salié sums*

Louvel proves an asymptotic/`X^{3/4+eps}` error for normalized Salié sums averaged over moduli in an arithmetic progression. Importantly, the exceptional half-integral-weight/theta situation can produce a **linear main term** for special square-shaped parameters.

This is a warning rather than a gain for G708: even after a successful Salié reexpression, square/degenerate parameters may carry a structured main term that must be retained and recombined. The theorem still requires a modulus average with fixed `m,n`; it does not control the moving Liouville-weighted Route362 packet.

**Verdict for the half-integral/Kuznetsov line:** no literal theorem attachment found.

---

## 10. Primary-source audit: square / polynomial sieves

Classical square-sieve and modern polynomial-sieve frameworks bound the number of ambient parameter values for which a polynomial is a square (or more generally has a specified polynomial preimage). They are fundamentally counting/upper-bound mechanisms built from nonnegative weights and character sums.

The Route362 square condition is not an accidental rare restriction on the physical packet. By Sections 2--3 it is an exact coordinate change of the already-populated endpoint tuples, with at most two roots. The natural H4 unsaved scale already counts those physical tuples. Thus a coefficient-blind square sieve can at best recover the dimensional sparsity that the factor-switch has already exposed; it does not generate a logarithmic saving relative to the physical state count.

More importantly, applying a square sieve after absolute values spends

\[
\lambda(M)\lambda(M+c_2s),
\]

the very cancellation still required. A signed square-sieve variant would need estimates for mixed Liouville × quadratic-character/root sums with moving physical coefficients. That is a new theorem target, not a consequence of the standard sieve lemma.

Bonolis--Pierce's polynomial-sieve work greatly expands which algebraic thin sets can be counted, but its nontrivial theorem assumes a nonsingular higher-dimensional polynomial-cover setting; Route362 is the split two-factor equality (715.9) with an exact physical signed parametrization. No literal specialization was found.

**Verdict:** no square-sieve deletion of H4.

---

## 11. Current binary-form Chowla comparison

The current Diao theorem on Liouville values of binary forms proves strong statements for **almost all forms ordered by their coefficient height**. Its exceptional set is small in a combinatorial cube of coefficient space.

Route362 instead concerns one highly structured split form / moving physical family attached to a fixed adversarial Goldbach target. There is no averaging over a positive-dimensional cube of independent form coefficients. The theorem therefore cannot be used to infer the needed estimate for this prescribed packet.

Likewise prime-value technology for positive-definite binary quadratic forms is geometrically distinct from the split form `U^2-V^2` and does not preserve the linked two-Liouville sign.

**Verdict:** useful comparison only; no positive attachment.

---

## 12. What a genuinely attachable spectral theorem would have to look like

A future half-integral/Kuznetsov route would first need an **exact signed transform** of the physical packet into something like

\[
\sum_c \alpha_c
S_{1/2}(m(c),n(c);c),
\]

where:

- the `c`-family has enough independent length for spectral cancellation;
- the physical `lambda(M)lambda(M+c_2s)` or an equivalent unsquared sign remains inside `alpha_c` in a theorem-legal norm;
- moving `P,s,M,z` and the target `c_2` satisfy the source theorem's Fourier-index and level hypotheses;
- theta/exceptional main terms are explicitly retained and recombined;
- the transform does not take a positive norm that recreates the unsaved H4 energy.

No audited source provides this precursor transformation. Hence citing a powerful half-integral Kuznetsov bound alone does not close Route362.

---

## 13. Sharp remaining theorem after hostile audit

Let `Omega_quad(d,e)` denote the exact cleaned physical H4 family with every inherited selector. Put

\[
P=akgh,
\qquad
\Delta=(c_2-Ps)^2-4PM.
\]

The shortest direct successor remains: prove, for some fixed `delta>0`,

\[
\boxed{
\sum_{(g,h,k,s,M)\in\Omega_{\rm quad}(d,e)}
\lambda(M)\lambda(M+c_2s)
\sum_{z^2=\Delta\atop z\text{ legal}}
W_{\rm phys}(g,h,k,s,M,z)
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}.
}
\tag{715.16}
\]

The inner root count is at most two and causes no hidden logarithmic loss.

Equivalent exact formulations may use:

- the primitive divisor-pair plus quotient selector;
- the split square-discriminant equation;
- two linked dilated-shift Liouville pairs;
- two linked fixed-target reflections.

G715's source search does not identify a theorem proving (715.16).

---

## 14. Claim-by-claim classification

| Claim | G715 verdict |
|---|---|
| Route345 primitive two-Liouville packet | **hostile-certified input** |
| quadratic equation | **PASS / proved_lemma** |
| square-discriminant identity | **PASS / proved_lemma** |
| converse from a bare quadratic equation without inherited gcds | **needs repair** |
| converse on certified physical support | **PASS / proved_lemma** |
| positive-root multiplicity `<=2` | **PASS / proved_lemma** |
| `±sqrt(Delta)` creates an additional family count | **NO** |
| common-discriminant factorization | **PASS / proved_lemma** |
| two linked shift pairings | **PASS** |
| two linked fixed-target reflections | **PASS** |
| `z -> z+2P` algebra | **PASS** |
| `z -> z+2P` is the original Route345 physical progression | **NO; scope repair** |
| divisor-pair selector | **PASS** |
| unique quotient lift modulo `g` | **PASS** |
| progression step `gXX'=EE'/g` | **PASS** |
| hidden divisor-function restoration | **NO** |
| `lambda=mu*1_square` creates new bilinear length | **NO; exact collapse** |
| generic binary-quadratic-form theory directly applies | **NO; split square-discriminant geometry** |
| DFI quadratic-root theorem directly applies | **NO** |
| current half-integral Kuznetsov/Kloosterman theorem directly applies | **NO** |
| Salié first moment directly applies | **NO** |
| standard square/polynomial sieve gives H4 log saving | **NO** |
| random-binary-form Chowla directly applies | **NO** |
| aggregate signed theorem (715.16) | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 15. Primary-source provenance

Primary files directly inspected/cached during G715:

- Duke--Friedlander--Iwaniec, *Weyl sums for quadratic roots*:  
  SHA-256 `0501D04689C53B37B9D99D0E11A3B6FFCB3148F5D93B0E72AC36FD139A53FF7C`.
- DFI correction/erratum:  
  SHA-256 `226762478F5A70BBE594267E31F9CC9F5818C014687E3EB67CE5A62C5327AA0F`.
- Andersen--Duke, corrected author PDF on modular invariants / half-integral Kloosterman sums:  
  SHA-256 `3A3F50EF7526B782CC6637B4434F13CB5525684EB78F86C6C9E0FB94C58734A7`.
- Qihang Sun, *Uniform bounds for Kloosterman sums of half-integral weight, same-sign case*, primary TeX:  
  SHA-256 `094AE192E01EF4E34921507074ECABBAF66BFC1D60B1737B6CEF5BF43468871D`.
- Benoit Louvel, *The first moment of Salie sums*, primary TeX:  
  SHA-256 `EF93CE1D375E7F7EA3765F2717B8C30A0A1E4D44D8E15327C06A57C023F7B2CE`.
- Yijie Diao, *Liouville function, von Mangoldt function and norm forms at random binary forms*, current primary arXiv/published theorem checked directly online.
- Dante Bonolis--Lillian Pierce, *Application of a polynomial sieve: beyond separation of variables*, primary arXiv theorem checked directly online.

No corrected/withdrawn result is used positively. Indeed, no external analytic theorem is used to establish the structural PASS; all promoted G715 mathematics is exact algebra from the certified H4 packet.

---

## Final parent-facing conclusion

G715 independently certifies the useful core of Route362. The hard H4 packet can legally be factor-switched to

\[
kgX^2+(akghs-c_2)X+ahM=0,
\]

with at most two legal roots and exact square discriminant

\[
(c_2-akghs)^2-4akghM=z^2.
\]

The factor-switch does not hide a divisor-family cost. The primitive divisor-pair progression and the C4 square-divisor collapse are also correct.

The strongest hostile clarification is that the resulting quadratic form is **split**:

\[
(C_--z)(C_-+z)=4PM.
\]

Therefore generic quadratic-form/class-group technology does not automatically enter, and every spectral root theorem inspected requires an additional modulus-averaging transform that the physical packet does not presently possess. Standard square sieves spend the Liouville sign and only recount the exact thin parametrization.

Promote Route362 as a certified structural coordinate only with the two explicit scope repairs above. Do not promote it as an analytic H4 saving.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
