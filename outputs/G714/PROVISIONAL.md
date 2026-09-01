# G714 PROVISIONAL — strict-blind H4 quadratic-discriminant factor-switch

Date: 2026-08-31

## Blind-fence statement

This provisional was derived **before** reading `outputs/G708`, Route362, Route367, or any derivative of those items. The only project inputs used were the hostile-certified Route345 frontier and its earlier certified ancestry (notably Route331 / G685 / G681), plus exact algebra and the task packet. No external analytic theorem is used positively below.

## Verdict before comparison

\[
\boxed{\textbf{EXACT FACTOR-SWITCH FOUND; BIJECTIVE COORDINATE, NOT A COUNTING GAIN.}}
\]

Route345's primitive packet admits an exact signed quadratic-discriminant coordinate. It removes the old product progression modulus `EE'/g = gXX'` from the displayed Liouville arguments and replaces the primitive two-Liouville sign by four unit-slope Liouville factors in one signed discriminant variable. The change of variables is one-to-one once the sign of the square root is retained; if only the square discriminant is retained, multiplicity is at most two.

This does **not** by itself save any tuples or any power of `log N`: it is an exact reparametrization of the same physical packet. Its value is theorem-facing, not counting.

Goldbach remains **OPEN**.

---

## 1. Starting packet

On Route345's exact cleaned support write

\[
E=gX,\qquad E'=gX',\qquad n=hY,\qquad n'=hY',
\]

with

\[
(g,h)=1,\qquad r=ghs,\qquad s\neq0,
\]

and the exact primitive relations

\[
X'-X=ahs,
\qquad
Y'-Y=-kgs,
\]

\[
kgX+ahY=c_2,
\]

\[
XY'-X'Y=-c_2s.
\]

The physical four-endpoint sign is already compressed as

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s),
\qquad
M=XY'=\frac{En'}{gh}.
\]

All physical squarefree, target-sieve, target-coprime, dyadic support, same-side/cross-gcd, one-count, root-number/kappa and Fourier/localizer selectors remain in force.

---

## 2. Exact quadratic equation

Eliminate `Y,Y'` while keeping `M=XY'`. Since

\[
Y'=\frac{c_2-kgX'}{ah},
\qquad X'=X+ahs,
\]

we obtain

\[
M=X\frac{c_2-kg(X+ahs)}{ah}.
\]

Put

\[
D:=ahkg.
\]

Then `X` obeys the exact quadratic

\[
\boxed{
kgX^2+(Ds-c_2)X+ahM=0.
}
\tag{P1}
\]

Its discriminant is

\[
\boxed{
\Delta=(c_2-Ds)^2-4DM.
}
\tag{P2}
\]

The physical packet forces this discriminant to be a perfect square.

---

## 3. Signed square-root coordinate

Define the **signed** square root

\[
\boxed{
z:=kg(X+X')-c_2.}
\tag{P3}
\]

Using the target equation one also has the symmetric identity

\[
\boxed{
z=c_2-ah(Y+Y').}
\tag{P4}
\]

Then

\[
\boxed{z^2=\Delta.}
\tag{P5}
\]

More strongly, all four primitive endpoints are recovered linearly from `(g,h,s,k,z)`:

\[
\boxed{
X=\frac{c_2-Ds+z}{2kg},
\qquad
X'=\frac{c_2+Ds+z}{2kg},
}
\tag{P6}
\]

\[
\boxed{
Y'=\frac{c_2-Ds-z}{2ah},
\qquad
Y=\frac{c_2+Ds-z}{2ah}.
}
\tag{P7}
\]

Hence

\[
\boxed{
M=\frac{(c_2-Ds)^2-z^2}{4D},
}
\tag{P8}
\]

and

\[
\boxed{
M+c_2s=\frac{(c_2+Ds)^2-z^2}{4D}.
}
\tag{P9}
\]

Equations (P6)--(P9) are exact, not asymptotic.

---

## 4. Multiplicity

### Signed coordinate

Given one physical tuple, (P3) defines a unique signed integer `z`. Conversely, given `(g,h,s,k,z)` satisfying the exact integrality/positivity/support selectors in (P6)--(P7), the four endpoints are uniquely reconstructed, and then

\[
E=gX,\ E'=gX',\ n=hY,\ n'=hY'
\]

recover the original tuple.

Therefore the signed coordinate has

\[
\boxed{\text{multiplicity exactly }1.}
\]

### Unsigned square discriminant

If one stores only `Delta=z^2`, there are at most two algebraic branches, `z` and `-z`. Both need not satisfy the physical divisibility/support selectors. Thus the unsigned square-discriminant coordinate has multiplicity at most two.

No divisor-function or `N^{o(1)}` multiplicity is introduced.

---

## 5. Exact physical selectors after switching

The factor-switch is legal only if the original selector domain is pulled back exactly. In the new coordinate the necessary literal conditions include:

1. **integrality**
   \[
   2kg\mid c_2-Ds+z,
   \qquad
   2kg\mid c_2+Ds+z,
   \]
   \[
   2ah\mid c_2-Ds-z,
   \qquad
   2ah\mid c_2+Ds-z;
   \]
   the second congruence in each pair follows from the first and `2Ds` but is retained here for exact endpoint recovery;
2. **positivity** of the four numerators in (P6)--(P7);
3. the original dyadic/compact support for `E,E',n,n',k` after reconstruction;
4. exact squarefree support of the four physical endpoint variables;
5. exact same-side gcd identities `(E,E')=g`, `(n,n')=h`, plus every maintained small cross-gcd selector;
6. all target-coprimality / target-sieve / one-count conditions inherited from Route345;
7. the exact physical Fourier/localizer/root-number/kappa coefficient evaluated at the reconstructed endpoints.

Nothing is relaxed to an arbitrary bounded weight.

---

## 6. Four unit-slope Liouville factors

The factor-switch has a useful exact sign identity. From (P6)--(P7),

\[
c_2-Ds+z=2kgX,
\]
\[
c_2-Ds-z=2ahY',
\]
\[
c_2+Ds+z=2kgX',
\]
\[
c_2+Ds-z=2ahY.
\]

Since Liouville is completely multiplicative and the constant factors occur in squares,

\[
\boxed{
\lambda(M)\lambda(M+c_2s)
=
\prod_{\epsilon=\pm1}
\lambda(c_2-Ds+\epsilon z)
\lambda(c_2+Ds+\epsilon z).
}
\tag{P10}
\]

Thus the physical four-Mobius sign becomes a four-point Liouville pattern in the **unit-slope variable `z`**. The enormous Route345 slope `gXX'` is absent from the four displayed Liouville forms.

This is the main theorem-interface advantage of the coordinate.

---

## 7. What happened to the giant progression modulus?

On one exact same-side `h` layer Route345 has

\[
M_\ell=M_0-gXX'\,\ell,
\]

because `k=k_0+ah\ell`.

Under the signed discriminant switch,

\[
z=kg(X+X')-c_2,
\]

so the same physical step is

\[
\boxed{
z_{\ell+1}-z_\ell=agh(X+X').}
\tag{P11}
\]

More invariantly, the new variable is constrained by the exact CRT-type integrality conditions in Section 5 rather than by a Liouville progression of modulus `gXX'`.

Therefore the product modulus `gXX'` is genuinely removed from the **Liouville slopes**, but it has not disappeared from the arithmetic content of the packet: it is encoded through the quadratic identity, endpoint reconstruction and congruence selectors.

---

## 8. No counting gain

The signed map is a bijection. Consequently

\[
\#\{\text{physical tuples before switch}\}
=
\#\{\text{physical signed-}z\text{ tuples after switch}\}.
\]

The square condition `Delta=z^2` is therefore not an additional rare event on the physical family; it is an identity forced by the original factorization.

In particular:

- trivial counting in the exact switched coordinates gives the same scale as trivial counting before switching;
- one may not claim a square-root-density saving merely because a generic integer discriminant is rarely a square;
- dropping the endpoint/divisibility selectors and counting square discriminants in a larger ambient box changes the problem and is not a legal upper bound for the signed packet at the desired logarithmic scale.

Hence

\[
\boxed{\textbf{the factor-switch is theorem-facing only, not a counting theorem.}}
\]

---

## 9. Narrow post-switch theorem target

The exact packet can be written schematically as

\[
\sum_{g,h,s,k,z}^{\mathrm{phys}}
\prod_{\epsilon=\pm1}
\lambda(c_2-Ds+\epsilon z)
\lambda(c_2+Ds+\epsilon z)
\,W_{\mathrm{phys}}(g,h,s,k,z),
\qquad D=ahkg,
\]

where the superscript `phys` means all selectors in Section 5 are imposed exactly.

This is structurally different from Route345's two-Liouville correlation on a macroscopic `M`-progression: the displayed multiplicative factors now have fixed slopes `+1/-1`, while the arithmetic complexity sits in the moving shifts `Ds`, the CRT integrality, and the exact physical kernel.

No claim is made that a current Chowla/Elliott theorem controls this family. The switch only exposes a new theorem interface.

---

## 10. Blind finite diagnostic

`outputs/G714/check_g714.py` verifies on thousands of exact populated small cases:

- the quadratic equation (P1);
- the square-discriminant identity (P2)--(P5);
- exact endpoint inversion (P6)--(P7);
- product reconstruction (P8)--(P9);
- exact four-unit-slope Liouville identity (P10);
- unsigned multiplicity `<=2` and signed multiplicity `=1`.

Observed output:

```text
PASS G714 quadratic discriminant / signed inverse: 6730 populated cases
PASS exact four unit-slope Liouville factorization
PASS unsigned square coordinate multiplicity <= 2; signed coordinate multiplicity = 1
```

The checker is diagnostic only; Sections 2--8 are direct algebraic arguments.

---

## 11. Blind provenance

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
430ec4fd659457980fc60de9e01b205d733e2e38f16da66e8961871e4cdcdb19  tasks/G714.md
49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef  Route345
32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae  Route331
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  G685 RESULT
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  G681 RESULT
cde7d90a4df1513e753f6af543d6eaf83d02c484467bd3b280fac454df41573f  check_g714.py
```

No forbidden comparison source was read before this provisional freeze.
