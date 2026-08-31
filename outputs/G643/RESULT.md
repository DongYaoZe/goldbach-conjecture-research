# G643 RESULT — hostile audit PASS for G633 split relative-trace target

Date: 2026-08-31
Durable child: `goldbach-g643-260831`
Logical session: `s_ec7b7eb86acb9c93241cc455`

## Verdict

**PASS, with two wording guardrails. No repair is required to G633's core split-selector reduction or its shortest energy theorem target. I30 remains OPEN. Goldbach remains OPEN.**

G643 directly re-read G633, Route297, the Route283/G616 normalization ancestry, the Assing–Blomer–Li and Blomer–Pascadi primary TeX, and primary Knightly–Li, Ngo, Bruggeman–Miatello–Pacharoni, and Shao–Shparlinski–Wijaya sources.

The hostile audit confirms all four substantive G633 claims requested by the task:

1. the quadratic selector is exactly **split**, not real-quadratic;
2. the DFI conductor/twist ledger is exact;
3. the cited existing theorems fail for identifiable structural or numerical reasons, with those two categories kept separate;
4. the I30 energy ledger `P^6 -> P^(11/2-2delta)` and same-`b` diagonal `P^5` is correct.

---

## 1. Exact split selector: PASS

On the primitive far core put
\[
a=b+d,\qquad c=ab=b(b+d),\qquad x=a+b=2b+d.
\]
Then
\[
\boxed{x^2-d^2=4c.}
\]
Conversely
\[
a=(x+d)/2,\qquad b=(x-d)/2
\]
on the parity-compatible branch. Hence `(x,d)` is precisely trace/difference data for the split quadratic algebra
\[
\boxed{\mathbf Q\times\mathbf Q},
\]
with norm `c=b(b+d)` and square discriminant `d^2`.

This is exact algebra, not a heuristic “quadratic norm” analogy.

Since `(a,b)=1`, also `(d,ab)=1`, and CRT gives
\[
\boxed{
S(A\bar d,k;a)S(A\bar d,k;b)=S(Ad,k;ab).
}
\]
G643 independently finite-checked 16,024 such CRT identities with maximum numerical error `<4e-13`.

**Classification: proved exact algebra / PASS.**

---

## 2. DFI delta conductor and paired twist: PASS

Retain both balanced factor arrays:
\[
a=s_1c_1,\qquad b=s_2c_2,
\qquad s_i,c_i\asymp P^{1/2}.
\]
The shift relation is
\[
F=s_1c_1-s_2c_2-d=0,
\]
with natural size `T~P`.

Assing–Blomer–Li's primary DFI lemma (`lem4`) supports the auxiliary modulus on
\[
q\ll T^{1/2},
\]
so here
\[
\boxed{q\ll P^{1/2+o(1)}}.
\]
The additive detector is exactly
\[
\boxed{
e_q(rF)
=e_q(rs_1c_1)e_q(-rs_2c_2)e_q(-rd).
}
\]
Thus the two one-side transforms necessarily share the same `q,r,d`, and the already-completed material frequency `k` remains common as well. G643 finite-checked the phase separation in 1,436 diagnostic cases.

**Classification: source-supported standard reduction / PASS.**

One guardrail: subsequent Fourier separation of the smooth DFI weight is only schematic until its transform norms and small/dyadic `F` pieces are charged. G633 does not need a zero-cost version of that step for its direct energy theorem, so this is a wording/proof-design guardrail rather than a repair of the conclusion.

---

## 3. Primary-source interface audit: structural versus numerical

### 3.1 Assing–Blomer–Li

Primary `thm-dr` is a **one-spectrum** Kuznetsov/spectral-large-sieve theorem. It permits arbitrary `b_{n,r,s}`, but the modulus cofactor `c` belongs to a smooth weight `g(c,d,n,r,s)` with derivative control. G633's balanced `beta_c` is an arbitrary arithmetic coefficient on exactly that cofactor, while the DFI twist also contributes `e_q(rsc)`.

Therefore the literal attachment fails first by **theorem shape / coefficient placement**.

The source also has an explicit outside `q^(3/2)` factor. At the top DFI conductor this is `P^(3/4)`. That is a genuine **secondary numerical tax**, but it should not be promoted by itself into an impossibility theorem because the remaining spectral factor depends on the precise parameter map.

**G633 verdict survives: structural mismatch first; numerical weakness second.**

### 3.2 Ordinary/adelic relative trace formula — Knightly–Li

Knightly–Li Theorem 7.14 is a relative/Kuznetsov trace formula on one `GL(2)/Q`: one automorphic basis, one Hecke eigenvalue insertion, two Fourier coefficients, and one Kloosterman modulus family for fixed level/test data.

It does not provide a black-box diagonal coupling of **two moving shifted levels** `b,b+d` with common `q,r,d,k` and two balanced factor arrays.

**Classification: structural theorem-shape mismatch / no located theorem.**

### 3.3 Real-quadratic Kloosterman formulae — Bruggeman–Miatello–Pacharoni

The primary paper works over a genuine real quadratic field `F`, with `c in O_F`, a nontrivial field automorphism, `Tr_{F/Q}` in the phase, and the corresponding Hilbert modular spectral formula.

G633's algebra is split `Q x Q`. The two factors `(b,b+d)` are not conjugates in a quadratic field. The split degeneration leaves a product-group/two-spectrum problem plus the additive relation between factors.

**Classification: structural nonsplit-vs-split orbit mismatch.**

### 3.4 Positive-discriminant modular roots — Ngo

Ngo Theorem 1.1 explicitly assumes an **irreducible** integral quadratic polynomial of positive discriminant. The G633 polynomial associated to the square selector factors and has square discriminant.

**Classification: structural hypothesis failure before any exponent comparison.**

### 3.5 Blomer–Pascadi 2026

Their quadratic-character mechanism is internal to one fixed modulus: for squarefree `c`, the relevant character is built from
\[
\operatorname{Tr}(g)^2-4
\]
for a matrix word `g mod c`. It does not convert the external moving selector
\[
d^2+4c=\square
\]
into a free averaging variable.

**Selector use: structural mismatch.**

There is also a separate numerical test. If one freezes the lcm modulus `c~P^2`, the actual argument-box geometry is extremely unequal `(M,N)=(P,1)`. Direct substitution into their general theorem gives
\[
P^{39/16+o(1)},
\]
while direct Weil gives only
\[
P^{2+o(1)}.
\]
The favorable factorable Pascadi branch gives `P^(7/3+o(1))`, also worse than Weil.

**Ordinary fixed-c use: shape-legal but numerically too weak.**

### 3.6 Shao–Shparlinski–Wijaya

Their Theorem 2.1 fixes a prime modulus and averages the **argument** of the normalized Kloosterman trace function over square-free integers. G633 needs a moving modulus `b(b+d)` together with two factor arrays and shifted-level coupling.

**Classification: structural variable-role/modulus mismatch.**

No audited source supplies the required two-spectrum estimate. Equally, none of these no-go statements proves that a bespoke split/product-group relative trace formula is impossible.

---

## 4. Energy ledger: independently PASS

Let
\[
\mathcal C_{d,k}
=
\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b).
\]

### 4.1 Natural scale

The certified completed family has:

- `P^2` balanced product-pair representations;
- `P` dual frequencies;
- product Weil size `P`;
- exterior completion factor `P/(ab)=P^{-1}`.

Hence
\[
\boxed{\text{natural normalized scale}=P^{3+o(1)}}.
\]
The inherited sufficient target is
\[
P^{11/4-\delta+o(1)},
\]
so the amplitude needs a `P^(1/4+delta)` gain.

### 4.2 Why the energy target is exactly `11/2-2delta`

Before the exterior `P^{-1}` factor, the desired `L1` bound is
\[
\sum_{d,k}|\mathcal C_{d,k}|
\ll P^{15/4-\delta+o(1)}.
\]
There are `P^(2+o(1))` `(d,k)` cells. Therefore Cauchy costs `P^(1+o(1))`, so it is sufficient that
\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}.
}
\]

### 4.3 Raw energy and required gain

The natural unnormalized `L1` scale is `P^4`. Across `P^2` cells, coefficient-blind energy is
\[
\boxed{P^{6+o(1)}}.
\]
Hence a successful two-spectrum theorem must save
\[
\boxed{P^{1/2+2\delta}}
\]
over raw energy — slightly more than a square-root-of-`P` gain.

### 4.4 Same-b diagonal

Opening the energy and setting `b_1=b_2` leaves `P^3` choices of `(d,k,b)` and four-Kloosterman square scale `P^2`, with only subpower representation/gcd costs on the trimmed core. Thus
\[
\boxed{\mathcal E_{b_1=b_2}\ll P^{5+o(1)}}.
\]
For every fixed `delta<1/4`,
\[
P^5=o(P^{11/2-2\delta}).
\]
So the literal same-`b` diagonal is **not** the obstruction.

All four G633 energy statements pass hostile recomputation.

---

## 5. Shortest theorem signature that would suffice

The cleanest sufficient statement avoids any unproved claim about how to implement the DFI separation.

For some fixed `epsilon>0`, prove on the hostile-certified trimmed packet
\[
\boxed{
\sum_{d,k}
\left|
\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b)
\right|^2
\ll P^{11/2-\epsilon+o(1)}.
}
\]

The statement must preserve:

- both balanced factorizations in `Gamma` and one-count multiplicity;
- fixed adversarial target/numerator;
- the far/sparse trims in `d,k` and certified gcd collars;
- the two shifted levels `b,b+d`;
- no target averaging;
- no reuse of Möbius/kappa signs after the positive Route252 second moment.

Taking `epsilon=2delta` gives G633's stated target. Equivalently this asks for a fixed energy saving strictly larger than `P^(1/2)` over the raw `P^6` scale.

A DFI/two-Kuznetsov proof would need a genuinely **joint two-spectrum/product-GL2 relative trace formula or large sieve**, uniform in the common auxiliary `q,r,d,k` and accepting both balanced coefficient arrays. Two independent existing Kuznetsov black boxes do not provide that correlation.

---

## 6. Diagnostic checker

`checker.py` / `checker.txt` independently verify:

- 5,579 split-selector identities;
- 16,024 common-reciprocal CRT Kloosterman identities, max error `<4e-13`;
- 1,436 DFI phase-separation identities, max error `<2.5e-14`;
- exact exponent arithmetic `6`, `11/2`, `5`, and the `1/2` energy deficit;
- fixed-modulus calibration `39/16`, `7/3`, versus Weil `2`.

These finite computations are diagnostics only.

---

## 7. Final classification

| G633 claim | G643 hostile verdict |
|---|---|
| split-selector `x^2-d^2=4c` | **PASS / proved exact** |
| split algebra `Q x Q`, not real quadratic field | **PASS** |
| DFI `q<=P^(1/2+o(1))` | **PASS / primary-source supported** |
| paired twists `e_q(±rsc)` | **PASS / exact** |
| ABL literal black-box closes two balanced sides | **NO; structural mismatch** |
| ABL `q^(3/2)` alone proves impossibility | **NO — wording guardrail** |
| BP internal quadratic character models external selector | **NO; structural mismatch** |
| ordinary one-GL2 RTF closes two moving shifted levels | **NO located theorem; structural mismatch** |
| real-quadratic/modular-root theorem directly attaches | **NO; structural hypotheses fail** |
| modern fixed-c bilinear bounds close actual frozen geometry | **NO; numerically weaker than Weil** |
| raw energy `P^6` | **PASS** |
| sufficient energy `P^(11/2-2delta)` | **PASS** |
| same-b diagonal `P^5` | **PASS; subcritical for delta<1/4** |
| missing energy gain `P^(1/2+2delta)` | **PASS** |
| bespoke split two-spectrum theorem exists in audited literature | **NOT FOUND / OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

### Bottom line

G643 finds **no source error and no exponent error requiring repair** in G633's central reduction. The proper interpretation is:

\[
\boxed{
\text{G633 split-selector / DFI geometry survives hostile audit,}
\quad
\text{but the required two-spectrum energy theorem remains new.}
}
\]

The two guardrails are about rhetoric/proof design, not the mathematical target: do not turn ABL's displayed `q^(3/2)` into a standalone impossibility theorem, and do not treat DFI-weight Fourier separation as literally cost-free without a transform-norm ledger.

**I30 remains OPEN. Goldbach remains OPEN.**
