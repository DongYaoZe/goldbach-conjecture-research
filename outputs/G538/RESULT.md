# G538 RESULT — H4 weighted divisor-target transversality has an exact one-conductor dichotomy; the bad branch contains the heavy d=1 layer

Date: 2026-08-31  
Durable child: `goldbach-g538-260831`  
Logical session: `s_2d5eeff7d37487f1cdb506a8`

## Verdict

**PARTIAL POSITIVE ARITHMETIC LEMMA / HOSTILE NO-GO FOR EXCEPTIONAL-SET TRANSVERSALITY / H4 STILL OPEN.**

Route226 asks whether the actual H4 divisor targets

\[
 h_d:=C/d,\qquad d\mid C,
\]

can avoid the exceptional reflected Möbius/Liouville targets strongly enough after weighting the layer by

\[
 w_B(d):=\frac{(B,d)}d.
\]

For Guo's one-conductor exceptional set there is an exact answer. Let `q0` be the unique possible Landau--Page primitive real conductor and let `Omega` be Guo's small major-denominator cap. Define

\[
 r_d:=\frac{q_0}{(q_0,C/d)}.
\]

Guo's arithmetic exception criterion is precisely `r_d<=Omega`. Since `C/d` divides `C`,

\[
 (q_0,C/d)\mid(q_0,C),
\]

and in fact prime-by-prime

\[
 \boxed{r_1\mid r_d\quad(d\mid C),\qquad
 r_1=\frac{q_0}{(q_0,C)}.}
\tag{G538.1}
\]

Hence

\[
\boxed{
\{d\mid C:r_d\le\Omega\}=\varnothing
\iff \frac{q_0}{(q_0,C)}>\Omega.
}
\tag{G538.2}
\]

If this set is nonempty, then **`d=1` is already in it**. Therefore the exact positive weighted exceptional mass

\[
 W_{\rm exc}(B,C;q_0,\Omega)
 :=\sum_{\substack{d\mid C\\r_d\le\Omega}}\frac{(B,d)}d
\]

obeys the sharp dichotomy

\[
\boxed{
 W_{\rm exc}=0
 \quad\text{or}\quad
 W_{\rm exc}\ge1.
}
\tag{G538.3}
\]

There is no intermediate uniform `log^{-A} N` transversality estimate available from the one-conductor exceptional-set structure alone. In the bad branch the unit weight `w_B(1)=1` occurs before any divisor averaging can help.

This strengthens G520's example `q0|C`: exact divisibility is not required. The full bad branch is already

\[
\boxed{
 \frac{q_0}{(q_0,C)}\le\Omega.
}
\tag{G538.4}
\]

Moreover, on the exact-divisibility subbranch `q0|C/d`, the exceptional quadratic character is **phase-aligned** on every primitive H4 fiber rather than oscillatory. After

\[
 d=(Bu,k),\qquad a=Bu/d,\qquad b=k/d,\qquad C'=C/d,
\]

we have

\[
 bE+an=C'.
\]

If `q0|C'`, `chi` is quadratic modulo `q0`, and `(abnE,q0)=1`, then

\[
 E\equiv-ab^{-1}n\pmod{q_0}
\]

and therefore

\[
\boxed{
 \chi(n)\chi(E)=\chi(-ab),
}
\tag{G538.5}
\]

which is independent of the affine parameter `t`. Thus a surviving double exceptional-character main in the two Möbius factors does **not** cancel inside the reflected fiber. It becomes an outer structured `u,k` twist. No audited theorem controls that full outer twist with the required arbitrary logarithmic saving in every H4 state.

Consequently:

> **Guo's one-conductor arithmetic isolates the H4 exceptional branch exactly, but it does not delete it. The bad branch contains the macroscopic `d=1` layer and can carry a coherent exceptional-character component. A successful H4 theorem must estimate the signed heavy layer / explicit exceptional main itself; ambient exceptional-set sparsity or divisor-target transversality cannot substitute for that estimate.**

Goldbach remains **OPEN**.

---

## 1. Exact divisor-target transversality lemma

Guo's exceptional shift set has the form

\[
 \mathcal E_R
 =\left\{1\le h\le H_R:
 \frac{q_0}{(q_0,h)}\le\Omega\right\}.
\tag{1.1}
\]

Insert the H4 target family `h=C/d`, `d|C`. Put

\[
 \rho_C:=\frac{q_0}{(q_0,C)}.
\tag{1.2}
\]

For a prime `p`, write

\[
 v_p(q_0)=a,\qquad v_p(C)=c,\qquad v_p(d)=j\le c.
\]

Then

\[
 v_p(r_d)
 =a-\min(a,c-j)
 =\max(0,a-c+j),
\tag{1.3}
\]

whereas

\[
 v_p(\rho_C)=\max(0,a-c).
\tag{1.4}
\]

Thus `v_p(r_d)>=v_p(rho_C)` for every prime, proving the divisibility in (G538.1). More generally, if `d_1|d_2|C`, then

\[
 r_{d_1}\mid r_{d_2}.
\tag{1.5}
\]

So the residual conductor is monotone as one moves away from the heavy `d=1` layer.

The exceptional criterion (1.1) now gives two cases.

### Good arithmetic branch

If

\[
 \rho_C>\Omega,
\]

then `r_d>=rho_C>Omega` for every divisor `d`. Hence no selected target `C/d` belongs to Guo's one-conductor exceptional set.

This is a real, exact transversality statement. It is stronger than a cardinality estimate because it is pointwise over the entire selected divisor family.

It is **not an H4 estimate**. Guo's theorem still concerns logarithmically weighted same-direction Liouville correlations in a different shift geometry; G500/G520's reflection, squarefree-component, unweighted, and coefficient-range mismatches remain.

### Bad arithmetic branch

If

\[
 \rho_C\le\Omega,
\]

then `d=1` itself satisfies the exception criterion. Because

\[
 w_B(1)=1,
\]

(G538.3) follows immediately.

This shows that no argument of the form

\[
 \text{``Guo has few exceptional shifts, therefore the weighted divisor family has small bad mass''}
\]

can be made uniform in the fixed adversarial target `C`.

---

## 2. Why the d=1 atom is genuinely heavy

Route226/G520 computed the fixed-layer absolute mass as

\[
 \mathcal M_d^{\rm abs}
 \asymp XY\frac{(B,d)}d
\tag{2.1}
\]

at leading scale. On `d=1`, the primitive pair condition has positive Euler density

\[
 \delta(B)
 =\frac1{\zeta(2)}
   \prod_{p\mid B}\left(1+\frac1p\right)^{-1},
\tag{2.2}
\]

with at worst inverse-iterated-logarithmic deterioration as `B` accumulates small primes. Thus this is not a single combinatorial atom of negligible physical size: the selected `d=1` component can carry

\[
 XY\,\delta(B)
\tag{2.3}
\]

absolute mass, far larger than `XY log^{-A}N` for any prescribed fixed `A` in the H4 parameter regime.

Therefore the lower bound `W_exc>=1` is exactly at the dangerous physical normalization.

---

## 3. Exact exceptional-character phase alignment on q0|C/d

The H4 primitive reduction is

\[
 bE+an=C',
\qquad
 a=Bu/d,\ b=k/d,\ C'=C/d,
\tag{3.1}
\]

with affine solutions

\[
 E=E_0-at,\qquad n=n_0+bt.
\tag{3.2}
\]

Assume `q0|C'` and restrict to the unit subcomponent

\[
 (abnE,q_0)=1.
\tag{3.3}
\]

For a primitive quadratic character `chi mod q0`, (3.1) gives

\[
 E\equiv-a\bar b\,n\pmod{q_0}.
\tag{3.4}
\]

Since `chi` is quadratic,

\[
 \chi(\bar b)=\chi(b),
 \qquad
 \chi(n)^2=1
\]

on units. Hence

\[
 \chi(E)\chi(n)
 =\chi(-a)\chi(\bar b)\chi(n)^2
 =\chi(-ab).
\tag{3.5}
\]

This is a fiberwise constant. `outputs/G538/check_g538.py` verified (3.5) in 5000 random prime-conductor cases, together with the divisor residual-conductor lemma.

The importance is structural rather than a claimed lower bound. KMT's variance theorems explicitly retain a most-correlated character main, and their Möbius specialization excludes multiples of one exceptional modulus because a Siegel-zero character can bias Möbius in progressions. If both reflected factors contribute such exceptional-character pieces, (3.5) says the character phases reinforce into a constant instead of oscillating in `t`.

Thus the exceptional main must stay in the ledger.

---

## 4. Primary-source stress: target alignment creates mains, not generic cancellation

Three source checks point in the same hostile direction.

### 4.1 Guo + KMT

Guo organizes every possible major-arc failure by one Landau--Page conductor `q0` and obtains (1.1). KMT's underlying real-valued variance theorem subtracts a most-correlated character; it is not a principal-only centering theorem. Their Möbius corollary explicitly allows a single exceptional modulus `q0` and excludes its multiples, stating that this is necessary if Siegel zeros exist because they bias Möbius in residue classes.

Therefore the Guo exception is not a bookkeeping artifact that may simply be set to zero.

### 4.2 Matomäki--Merikoski

Matomäki--Merikoski prove, under a quadratic Siegel zero, a uniform prime-pair/Goldbach asymptotic with an additional character-dependent main term. For the Goldbach form their main factor is

\[
 1+\chi(-1)
 \mathbf 1_{\varphi(2^r)\mid h}
 (-1)^{h/\varphi(2^r)}
 \prod_{\substack{p\mid q'\\p\nmid h}}\frac{-1}{p-2}.
\tag{4.1}
\]

When `q|h` and `h` is even, the product is empty and the 2-adic sign is `+1`, so (4.1) becomes

\[
\boxed{1+\chi(-1).}
\tag{4.2}
\]

Thus exact target alignment can **double** the ordinary prime-pair main for an even exceptional character, or cancel that leading main for an odd one. It is not uniformly a small perturbation.

This theorem is about `Lambda*Lambda`, not the H4 Möbius component, so it is not imported as an H4 estimate. It is source-level evidence that the aligned exceptional conductor creates genuine arithmetic main terms that must be tracked.

### 4.3 Reflected Liouville precedent

Mangerel's 2024 primary source records the De Koninck--Germán--Kátai Siegel-zero theorem for

\[
 \sum_{n<N}\lambda(n)\lambda(N-n),
\]

but explicitly with the restriction

\[
 (N,q_0)=1.
\]

That restriction excludes exactly the strongest G538 aligned branch `q0|C'`. So the known reflected-Liouville Siegel-zero cancellation does not remove the bad divisor-target case.

Mangerel's later quantitative sign-pattern theorem for `lambda(n),lambda(N-n)` is conditional on GRH and is a whole-convolution statement; it does not supply the required unconditional signed H4 component estimate.

---

## 5. Why ambient moment theorems still do not attach

Guo's long-shift and polynomial-window moment results are powerful ambient statements. They control harmonic Liouville correlations over consecutive shift windows, with strong exceptional-density conclusions in sufficiently long windows.

The H4 family is different in three simultaneous ways:

1. targets are the sparse arithmetic set `C/d`, `d|C`;
2. each target carries the nonuniform physical layer weight `(B,d)/d`;
3. the desired object is an unweighted/smooth reflected squarefree Möbius component with outer signed `mu(u) log k`, not Guo's whole harmonic same-direction Liouville correlation.

Even before (3), the exact dichotomy (G538.3) kills a density-only transfer: one exceptional target can be the `d=1` target carrying unit divisor weight and macroscopic physical mass.

---

## 6. Could the outer u,k signs cancel the aligned exceptional main?

Equation (G538.5) does not prove a lower bound for the H4 exceptional contribution. After the inner character phases collapse, the remaining term still carries the original outer Möbius/logarithmic signs and H4 endpoint/gcd restrictions.

So there is a logically possible escape:

> prove a new theorem showing that the **whole outer sum of the explicit exceptional-character main** cancels by `log^{-A}N`.

No audited theorem provides this uniformly in the actual H4 ranges and fixed adversarial `C`. In particular:

- one may not replace the signed outer sum by its absolute mass;
- one may not assume a Siegel-zero character is harmless for Möbius, since KMT isolates precisely that character;
- one may not use Matomäki--Merikoski's prime-pair main as if it were a Möbius-component theorem;
- one may not use reflected whole-Liouville cancellation sectorwise inside H4.

This outer exceptional-main problem is genuine new analytic content, not transversality bookkeeping.

---

## 7. Strongest reusable statement after G538

The safe theorem-facing statement is:

> **H4 one-conductor divisor-target lemma.** Let `q0` be Guo's unique possible exceptional primitive real conductor and let `Omega` be the major-denominator cap. For the H4 target family `h_d=C/d`, define `rho_C=q0/(q0,C)`. Then every selected target is Guo-arithmetically nonexceptional if `rho_C>Omega`. If `rho_C<=Omega`, the heavy target `d=1` is exceptional and the positive divisor weight of the exceptional family is at least one. Hence no uniform arbitrary-log weighted transversality estimate follows from exceptional-set sparsity. On the exact-divisibility subbranch `q0|C/d`, a quadratic exceptional character satisfies `chi(n)chi(E)=chi(-ab)` on primitive H4 fibers, so the double exceptional character phase is coherent. Any H4 closure must therefore either estimate this explicit exceptional main together with the outer signed variables, or prove the direct signed weighted fixed-target family estimate itself.

A minimal direct theorem remains

\[
\boxed{
\sum_{d\mid C}
\sum_{\substack{(Bu,k)=d}}
\mu(u)(\log k)
\sum_t
\mu(n_0+(k/d)t)
\mu(E_0-(Bu/d)t)
W_{u,k,d}(t)
\ll_A XY(\log N)^{-A},
}
\tag{7.1}
\]

uniformly for the Route226 H4 states and fixed adversarial `C`, with zero/principal/exceptional components retained until legitimate recombination.

A weaker but still genuinely new intermediate theorem would isolate only the one-conductor bad branch

\[
 \frac{q_0}{(q_0,C/d)}\le\Omega
\]

and prove (7.1) there after writing the exceptional-character main explicitly. G538 shows that such a theorem must include `d=1`; it cannot be obtained by summing a sparse exceptional target set.

---

## 8. Claim classification

| Claim | G538 verdict |
|---|---|
| Guo exceptional target criterion on `C/d` | **exactly `q0/(q0,C/d)<=Omega`** |
| Residual conductor minimized at `d=1` | **proved** |
| Any exceptional selected divisor target implies `d=1` exceptional | **proved** |
| Weighted exceptional mass can be `log^{-A}` from sparsity alone | **refuted; it is either 0 or at least 1** |
| If `q0/(q0,C)>Omega`, all selected targets avoid Guo exception arithmetic | **proved** |
| This good arithmetic branch attaches Guo directly to H4 | **no; geometry/weight/component mismatches remain** |
| `q0|C/d` quadratic character phases oscillate in the inner reflected fiber | **false; they satisfy `chi(n)chi(E)=chi(-ab)` on units** |
| Exceptional character main is automatically killed by principal centering | **false; KMT explicitly retains it** |
| Existing reflected Liouville Siegel-zero theorem covers `q0|C` | **no; cited result requires target coprime to exceptional modulus** |
| Matomäki--Merikoski exceptional-zero Goldbach theorem gives H4 component cancellation | **no; it instead exhibits an additional target-dependent prime main** |
| Current theorem package proves the weighted H4 family | **no** |
| Goldbach conjecture | **OPEN** |

---

## 9. Reproducibility and primary sources

Project inputs and hashes:

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G538.md`: `60FD0766FC9BE649A459AEACD59875594D3A84E71A2F26B437325B40B641190E`
- Route226: `573EF58CFED81C40D31183227771CA4D620FA1FF2864FAF527E5EE890E494A72`
- Route212: `B6450CA9559A17387570CF7BE9739ABD39C4FB095A26428CB3C0F1E61888DA00`
- Route219: `F640327C683C9B85A89853ABF052219502D5428ABEFAE20218CFFD189D6EEA47`
- G500 RESULT: `1599697D907A181E6CCDB234C95F93116A1EA68CF1CFDCBE598E4FF706ED8231`
- G520 RESULT: `A10895459C505E1628F9C495FE7AE2811CD5F67E15930E9219DA7063CADC88EB`

Primary source hashes:

- Guo v3 introduction: `CD00415C9738CAA2A92C231E2670442A52648B66F686F65C6891F8F289E9DD2F`
- Guo v3 one-conductor section: `698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`
- KMT primary introduction/theorem source: `B6372366F0822DF876F3E749F6EE9990763873F2901977187B6B5945A0DDB5CE`
- Mangerel 2024 reflected source: `08663FE3AD83B624608C6DD49485BAA17DB67356114E3024EA5E9D9F242A5EF5`
- Matomäki--Merikoski source: `C6A316639C89830B8E88606DE61B0927BBF11434BD751C8E89C25C0CF8A18479`
- Matomäki--Merikoski arXiv archive: `1F18317DCDC1F577C0CDD77768974F3908FCEC170BD484E4511CEA6767F8DA85`
- Mangerel conditional reflected source: `C4D809BC06F46EAFC8BB1F51D3872BE486BD6905AAF31EF6E6D9A3D8085BCD42`
- Mangerel conditional arXiv archive: `FA6FAF0151B29BE4B665AA9E23D6C43643EE0C64F3E73ED7F0D4C6A93744A8F7`

Checker:

- `outputs/G538/check_g538.py`
- SHA-256 `425AF942DC2944B8A0E73A74D7915C7CBF2ED59F58C7EA605D0C4E1562993B5F`
- passed 5000 random exceptional-target tests, 2000 residual-conductor monotonicity tests, and 5000 quadratic phase-alignment tests.

No Lean/lake command was used. No push was performed. All G538-owned writes are under `outputs/G538/`.
