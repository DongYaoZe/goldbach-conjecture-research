# G642 RESULT — blind hostile duplicate PASS for the I30 split-selector geometry, with a sharper DFI/two-Kuznetsov interface

Date: 2026-08-31
Durable child: `goldbach-g642-260831`
Logical session: `s_2733311c339c27c7faf0e748`

## Verdict

**PASS on G633 / Route297's central structural reduction. No I30 closure. Goldbach remains OPEN.**

G642 was run under a strict blindness fence. Before reading G633, Route297, Route298, or any synthesis known to derive from them, it independently reconstructed the sparse selector geometry from hostile-certified Routes252/269/290 and froze a blind `PROVISIONAL.md` read-only.

Blind provisional SHA-256:

```text
eb1c2d3ffa6f17567410580bce730300fcc4bbdc5208933392543f333eebd010
```

After unblinding, the independently derived core agrees with G633:

1. the sparse modulus selector
   \[
   c=b(b+d)
   \]
   is **split quadratic / split-torus geometry**, not an irreducible real-quadratic norm family;
2. its exact square-discriminant identity is
   \[
   \boxed{d^2+4c=(2b+d)^2};
   \]
3. the equivalent split-algebra trace/norm identity is
   \[
   \boxed{(a+b)^2-4ab=(a-b)^2=d^2},
   \qquad a=b+d;
   \]
4. the same-`b` energy diagonal is only
   \[
   P^{5+o(1)},
   \]
   below the sufficient energy target
   \[
   \boxed{P^{11/2-2\delta+o(1)}}
   \]
   for every fixed small `0<delta<1/4`, so the diagonal is **not** the obstruction;
5. the missing theorem is genuinely off-diagonal: one needs a split/two-spectrum shifted-level estimate giving a gain
   \[
   P^{1/2+2\delta}
   \]
   over raw `P^(6+o(1))` energy.

G642 also directly source-checks the theorem-facing DFI/Kuznetsov interface and sharpens the blind provisional in one important way. If one wants to preserve both balanced product factorizations, the relevant delta equation is not the product-level square equation itself but

\[
\boxed{s_1c_1-s_2c_2-d=0},
\qquad
s_i,c_i\asymp P^{1/2}.
\]

The Assing--Blomer--Li primary source quotes the Duke--Friedlander--Iwaniec delta symbol with auxiliary modulus `q<<T^(1/2)`. Since the product-shift has size `T~P`, the correct coefficient-preserving DFI conductor is

\[
\boxed{q\ll P^{1/2+o(1)}}.
\]

After delta separation and routine Fourier separation of the smooth delta weight, each side is forced into a block of the form

\[
\boxed{
\mathcal K_{q,r}^{\pm}(d,k;\xi)
=
\sum_{s,c\asymp P^{1/2}}
\alpha_s^{\pm}\beta_c^{\pm}
V_{d,k,q,\xi}^{\pm}(s,c)
 e_q(\pm rsc)
 S(A\bar d,k;sc).
}
\]

The two signs/sides must remain correlated through the same `q,r,d,k`. Existing one-spectrum Kuznetsov/spectral-large-sieve black boxes do not simultaneously accept:

- both independent balanced coefficient arrays on the two factors of the modulus `sc`;
- the arithmetic product twist `e_q(rsc)` from the delta detector;
- and the joint two-spectrum correlation needed to obtain the missing quarter-power.

Therefore G633's current-black-box no-attachment verdict also passes hostile source audit. This does **not** prove that a new joint relative-trace/Kuznetsov theorem cannot work; it identifies the exact missing theorem shape.

---

## 1. Hostile-certified starting point

On the primitive far I30 core, write

\[
a=l_1m_1,\qquad
b=l_2m_2,\qquad
d=a-b,
\]

with balanced factors

\[
l_i,m_i\asymp P^{1/2},
\qquad a,b\asymp P,
\qquad (a,b)=1.
\]

Hence

\[
(d,a)=(d,b)=1.
\]

Route269 gives the exact common-reciprocal identity

\[
S(-A,k\bar b;a)S(A,k\bar a;b)
=
S(A\bar d,k;a)S(A\bar d,k;b),
\]

and CRT gives

\[
\boxed{
S(Ad,k;ab)
=
S(A\bar d,k;a)S(A\bar d,k;b).
}
\tag{1}
\]

Route290's normalized kernel is

\[
\boxed{
\frac{P}{ab}
S(A\bar d,k;b)
S(A\bar d,k;b+d).
}
\tag{2}
\]

The dense hard core may be restricted to

\[
|d|,|k|>P^{3/4-\eta}
\]

and the hostile-certified small numerator/frequency gcd ranges. The natural normalized family is `P^(3+o(1))`; the sufficient target is

\[
P^{11/4-\delta+o(1)},
\]

so the missing normalized gain is `P^(1/4+delta)`.

No physical Möbius/kappa sign is re-used after the already-positive I30 second-moment stage.

---

## 2. Exact split-selector lemma

Set

\[
c:=ab=b(b+d),
\qquad
x:=2b+d=a+b.
\]

Then identically

\[
\boxed{
x^2=d^2+4c.
}
\tag{3}
\]

Equivalently,

\[
\boxed{
4c=(x-d)(x+d).
}
\tag{4}
\]

The positive orbit is recovered uniquely by

\[
\boxed{
b=\frac{x-d}{2},
\qquad
a=\frac{x+d}{2}.
}
\tag{5}
\]

The parity condition is `x==d (mod 2)`. Since `(a,b)=1`,

\[
\boxed{(x-d,x+d)=2.}
\tag{6}
\]

There are two equivalent discriminant descriptions.

### 2.1 Selector-polynomial discriminant

The polynomial

\[
X^2+dX-c
\]

factors as

\[
\boxed{
X^2+dX-c=(X-b)(X+a).
}
\tag{7}
\]

Its discriminant is

\[
\boxed{
\Delta_{\rm sel}=d^2+4c=x^2.
}
\tag{8}
\]

So the selector polynomial is reducible and has square discriminant on every physical point.

### 2.2 Split-algebra trace/norm discriminant

Regard the pair

\[
(b,a)\in\mathbf Q\times\mathbf Q.
\]

Its split trace and norm are

\[
\operatorname{Tr}=a+b=x,
\qquad
\operatorname{Nm}=ab=c.
\]

Therefore

\[
\boxed{
\operatorname{Tr}^2-4\operatorname{Nm}
=x^2-4c
=(a-b)^2=d^2.
}
\tag{9}
\]

Thus the correct quadratic algebra is the split algebra

\[
\boxed{\mathbf Q\times\mathbf Q,}
\]

not a genuine quadratic field. The sparse selector is a split hyperbola / split-torus orbit.

### 2.3 Diagnostic checks

Independent finite diagnostics performed before unblinding:

- 151,831 coprime positive tuples checked exactly for (3)--(9), parity recovery, and gcd identity (6): all PASS;
- 5,194 direct Kloosterman enumerations checked the CRT/common-reciprocal identity (1), maximum floating discrepancy below `5e-13`: PASS.

These computations are diagnostics only; the identities above are proved algebraically.

---

## 3. Why an irreducible real-quadratic shortcut is wrong

The square discriminants (8)--(9) are decisive.

Any route that replaces the selector by a nonsplit real-quadratic norm problem changes the orbit. In particular, the physical selector is already parametrized by the two rational factors

\[
\frac{x-d}{2}=b,
\qquad
\frac{x+d}{2}=a.
\]

Thus the correct relative-trace heuristic is product/split, morally involving two `GL_2` spectra, not one Hilbert modular spectrum over a real quadratic field.

This is an algebraic no-go for the **geometry substitution**, not a statement that every spectral method must fail.

---

## 4. Product-level sparse-modulus formulation

By (1), the two Kloosterman sums may be compressed to

\[
S(Ad,k;c),
\qquad c=ab.
\]

For fixed `d`, the positive map

\[
b\mapsto b(b+d)
\]

is injective, since

\[
b_2(b_2+d)-b_1(b_1+d)
=(b_2-b_1)(b_1+b_2+d).
\]

Hence the selected modulus set has only `P^(1+o(1))` values inside a natural `c~P^2` interval containing `P^(2+o(1))` integers.

A full-modulus positive enlargement would therefore erase a full `P` of sparsity and, more importantly, would discard the two balanced product coefficients. It is not a legal shortcut.

One may encode the selector by

\[
x^2-d^2-4c=0.
\]

A direct DFI delta on this product-level equation has natural size `P^2` and therefore auxiliary conductor of order `P`. That encoding is algebraically valid but is **not** the coefficient-preserving two-Kuznetsov route used in the final theorem interface below.

---

## 5. Correct coefficient-preserving DFI separation

Keep the balanced factors explicitly:

\[
a=s_1c_1,
\qquad
b=s_2c_2,
\qquad
s_i,c_i\asymp P^{1/2}.
\]

The exact shift equation is

\[
\boxed{
s_1c_1-s_2c_2-d=0.
}
\tag{10}
\]

This is the right object for a literal DFI separation because it retains all four physical balanced factors.

### 5.1 Primary DFI source

Directly inspected Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, primary TeX:

`outputs/G616/sources/assing_blomer_li_2005.13915.tex`

SHA-256:

```text
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be
```

Their Lemma `lem4`, quoting Duke--Friedlander--Iwaniec, states for `|n|<<T`:

\[
\delta_{n=0}
=
\sum_{q\ll T^{1/2}}\frac1q
\sum_{r\bmod q}^{*}
 e_q(rn)\Delta_q(n),
\]

with the standard derivative bounds on `Delta_q`.

Since (10) has scale `T~P`, the exact theorem-facing conductor is

\[
\boxed{q\ll P^{1/2+o(1)}.}
\tag{11}
\]

The delta character factors as

\[
e_q(r(s_1c_1-s_2c_2-d))
=
e_q(-rd)e_q(rs_1c_1)e_q(-rs_2c_2).
\]

After smooth Fourier separation of `Delta_q`, the two sides are forced into blocks

\[
\boxed{
\mathcal K^{\pm}_{q,r}(d,k;\xi)
=
\sum_{s,c\asymp P^{1/2}}
\alpha_s^{\pm}\beta_c^{\pm}
V^{\pm}_{d,k,q,\xi}(s,c)
 e_q(\pm rsc)
 S(A\bar d,k;sc).
}
\tag{12}
\]

This is an exact theorem-shape reduction, not a bound.

---

## 6. Why two current independent Kuznetsov black boxes do not close the packet

The key point is not merely that there are two Kloosterman sums. A successful transform must keep the two blocks (12) correlated through the same

\[
(q,r,d,k).
\]

Three nonstandard features occur simultaneously:

1. each Kloosterman modulus is a balanced product `sc`, with **two independent divisor-bounded coefficient arrays** on its factors;
2. DFI introduces the arithmetic product twist
   \[
   e_q(\pm rsc),
   \]
   with `q` as large as `P^(1/2+o(1))`;
3. the required saving is joint across the two spectral outputs; taking separate positive norms destroys precisely the common-variable covariance one hopes to exploit.

### 6.1 Assing--Blomer--Li theorem `thm-dr`

The same primary source was inspected directly. Its printed theorem has:

- arbitrary coefficient `b_{n,r,s}`;
- a smooth compactly supported `g(c,d,n,r,s)` satisfying derivative bounds in the modulus coordinates `c,d`;
- progression conditions modulo `q`;
- an explicit outside factor `q^(3/2)`.

A literal application to (12) fails the printed interface:

- one balanced array may be placed in the arbitrary coefficient coordinates;
- the independent array on the second modulus factor cannot simultaneously be absorbed into the required smooth `c`-weight;
- the twist `e_q(rsc)` is arithmetic, not a smooth modulus deformation; residue-class decomposition activates the progression modulus and its `q^(3/2)` cost;
- applying the theorem separately to both signs/sides erases the common `q,r,d,k` correlation.

Thus the current ABL black box does not prove the desired quarter-power saving while preserving the full packet.

This is a source-level theorem-interface no-go, not a universal impossibility theorem for new Kuznetsov machinery.

### 6.2 Refinement of the elementary fixed-argument objection

Before unblinding, G642 also noted that ordinary fixed-argument Kuznetsov does not literally accept

\[
S(A\bar d,k;sc)
\]

as a modulus sum because `\bar d` depends on the varying modulus. This is a valid obstruction for the simplest one-cusp presentation, but generalized cusp/Kloosterman-fraction formulae are more flexible.

The robust source-level obstruction is therefore the stronger one above: current black boxes do not simultaneously accept the two independent balanced modulus arrays, the DFI product twist, and the required joint two-spectrum correlation.

---

## 7. Exact energy target

Define the trimmed raw shifted-level packet

\[
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}
W_{b+d,b}(k)
S(A\bar d,k;b+d)
S(A\bar d,k;b),
\tag{13}
\]

with

\[
\Gamma_{b+d,b}
=
\sum_{\substack{l_1m_1=b+d\\l_2m_2=b}}
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}},
\]

and all inherited internal-gcd/localizer restrictions retained.

Open the energy:

\[
\sum_{d,k}|\mathcal C_{d,k}|^2
=\mathfrak E_{\rm diag}+\mathfrak E_{\rm off}.
\]

The hostile-certified raw energy scale is

\[
P^{6+o(1)}.
\]

The sufficient target is

\[
\boxed{
\mathfrak E
\ll P^{11/2-2\delta+o(1)}.
}
\tag{14}
\]

Equivalently, one needs a raw-energy gain

\[
\boxed{P^{1/2+2\delta}.}
\tag{15}
\]

This corresponds to the missing normalized gain `P^(1/4+delta)`.

---

## 8. Same-b diagonal is not the obstruction

On `b_1=b_2`, the energy diagonal has size

\[
\boxed{
\mathfrak E_{\rm diag}\ll P^{5+o(1)}.
}
\tag{16}
\]

This is consistent with the raw scale count: `d,k,b` contribute `P^(3+o(1))` tuples and the square of the two-Kloosterman product contributes `P^(2+o(1))` on the trimmed central scale.

For every fixed

\[
0<\delta<1/4,
\]

we have

\[
5<\frac{11}{2}-2\delta.
\]

Therefore

\[
\boxed{
\text{same-}b\text{ diagonal is strictly subcritical.}
}
\tag{17}
\]

The shortest honest missing estimate is purely off-diagonal:

\[
\boxed{
\mathfrak E_{\rm off}
\ll P^{11/2-2\delta+o(1)}
}
\tag{18}
\]

for some fixed `delta>0`.

Any future relative-trace construction is useful only insofar as its spectral side proves (18).

---

## 9. Comparison with G633 / Route297 after unblinding

Blind provisional frozen before comparison:

```text
eb1c2d3ffa6f17567410580bce730300fcc4bbdc5208933392543f333eebd010
```

Post-unblind comparison:

| Claim | G642 verdict |
|---|---|
| `c=b(b+d)` square-discriminant identity | **independently proved / PASS** |
| split algebra `Q x Q` rather than real quadratic field | **independently proved / PASS** |
| common-reciprocal CRT product | **independently finite-checked / PASS** |
| full-modulus interval replacement legal | **NO / PASS on G633 warning** |
| coefficient-preserving DFI conductor `q<<P^(1/2+o(1))` | **source-checked / PASS** |
| paired DFI blocks carry `e_q(±rsc)` | **PASS** |
| current ABL one-spectrum black box accepts both balanced arrays | **NO / source-checked PASS** |
| separate positive spectral norms preserve the needed cross-level correlation | **NO** |
| same-`b` diagonal obstructs the target | **NO / independently reproduced** |
| shortest sufficient energy target | **`E_off << P^(11/2-2delta+o(1))` / PASS** |
| complete I30 closure | **NO / OPEN** |
| Goldbach | **OPEN** |

The only refinement relative to the blind provisional is internal to G642: the alternate product-level square-equation delta has natural conductor `P`, while the **correct coefficient-preserving two-Kuznetsov pipeline** uses the product-shift equation (10) and conductor `P^(1/2+o(1))`. G633 already uses the correct latter route.

Hence G633 itself requires no repair on this point.

---

## 10. Classification

| Item | G642 classification |
|---|---|
| split selector identities (3)--(9) | **proved_lemma** |
| quadratic selector irreducible | **REFUTED** |
| selector modeled by nonsplit real quadratic field | **REFUTED as direct identification** |
| common-reciprocal CRT identity | **hostile-certified input + independent finite diagnostic** |
| DFI conductor for balanced product-shift | **literature/source-checked: `P^(1/2+o(1))`** |
| paired delta blocks (12) | **proved structural reduction from DFI lemma + smooth separation** |
| current ABL black box closes a single side with both balanced arrays preserved | **NO / theorem-interface mismatch** |
| two separate ABL/Kuznetsov bounds close the pair | **NO; joint correlation is lost** |
| same-`b` diagonal critical | **NO** |
| off-diagonal energy estimate (18) | **OPEN / shortest sufficient missing estimate** |
| G633 / Route297 central geometry | **PASS** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 11. Provenance

Pre-unblind inputs:

- `tasks/G642.md`: `d7efe9d69b132f69ceca20620ad5981105af40d8c2d8a9cce7cff0833b632816`;
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route252: `23d96f0be0da030c8d405161c8dcd06b6cb3d691158612594ddeccaa208fa6ca`;
- Route269: `96f8945c3ec4584ee0c01737b0a66cd43b2cee8932c69f2e70f87801ed510687`;
- Route290: `51097e840397c40c4f50649c5c87acd0b969a647a5521c716c8c52544ce12ca3`.

Primary source read after blind algebra was established:

- Assing--Blomer--Li primary TeX: `d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`.

Post-freeze comparison only:

- G633 RESULT: `5664463e0cfd3cfb3974ded90fa65c85b8e71fc92897ac4f6273f17bece745ff`;
- Route297: `991b29d8471e7f69ef8f21e5c35ad3d2e9f2eb24727ac2a9075a3f00146d6b4a`;
- Route298: `00bfaee41534993391a987de2e337f9eddceab4a7f924d3075cd263d8ae3b2f0`.

No withdrawn/corrected theorem is used positively. No Lean/lake. No push.

## Bottom line

G642 independently reproduces the decisive G633 geometry:

\[
\boxed{
\text{sparse I30 selector}
\;c=b(b+d)
\quad\Longleftrightarrow\quad
\text{split square-discriminant orbit},
}
\]

not an irreducible quadratic-field orbit.

The correct coefficient-preserving delta route exposes a pair of balanced Kloosterman blocks with common `q,r,d,k` and twist `e_q(±rsc)`. Current one-spectrum black boxes cannot preserve both balanced modulus factors and the required joint correlation. The same-`b` diagonal is already below target, so the only live theorem is an **off-diagonal split two-spectrum covariance / relative-trace estimate** at

\[
\boxed{
\mathfrak E_{\rm off}\ll P^{11/2-2\delta+o(1)}.
}
\]

That estimate is not proved here.

**I30 remains OPEN. Goldbach remains OPEN.**
