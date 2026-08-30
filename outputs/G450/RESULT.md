# G450 RESULT — hostile no-free-lunch certificate for the Route190 critical wall

Date: 2026-08-30  
Durable child: `goldbach-g450-260830`  
Logical session: `s_fa1bac4a8bac0507196d2a6d`

## Classification

**Status:** `proved_lemma` for the separate-moment no-free-lunch map and primitive diagonal obstructions; `open` for any positive-power saving in the signed joint Gauss moment. **No M2 deletion. Goldbach remains open.**

## 0. Verdict

For the residual-free balanced M2 geometry
\[
Q=N^{1/2},\qquad U=P_1P_2=QH=N^\beta,
\qquad H=N^{\beta-1/2},
\qquad \frac47<\beta<\frac7{12},
\]
the exact near-primitive joint character expression is
\[
\mathfrak G=
\sum_{q\sim Q}^{sf}\frac{\mu(q)}{\phi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
\tag{0.1}
\]

The hostile audit finds **no legal positive-power improvement from standard separate moments**. More precisely:

1. The short-frequency second moment really is forced at fixed-power scale `Q^2H` by exact character orthogonality on the primitive prime-modulus subfamily.
2. Every fixed even moment of either individual prime polynomial is likewise forced at its natural `Q^2` fixed-power scale. In particular, a fourth-moment refinement cannot replace the conductor factor `Q^2` by `Q^{2-delta}` uniformly.
3. Legal same-box squarefree semiprime cells force the semiprime variance to the `Q^2U` fixed-power scale (up to prime-density logarithms). For arbitrary **disjoint** prime localizers this is not a proved lower asymptotic; any saving there would itself be a new mixed prime-prime correlation theorem.
4. Any Cauchy/Hölder architecture built only from natural separate finite even moments and family cardinality algebraically returns the same Route190 fixed-power wall.
5. Burgess and Polya--Vinogradov are worse than the trivial estimate on
   \[
   H=Q^\theta,\qquad \theta=2\beta-1\in(1/7,1/6).
   \]
6. Restricting to primitive characters does not save a power. Exact conductor decomposition makes polynomially imprimitive characters easier, but leaves the near-primitive conductors — especially prime `q` and primitive `chi` — exactly critical.

After restoring all Route125 factors, including its macroscopic logarithmic lift, the standard separate-moment argument is still only
\[
\boxed{\mathcal B_{M2}\ll N^{1+o(1)}}.
\tag{0.2}
\]
It does not give `o(N/log N)`.

This is a **no-free-lunch theorem for a proof architecture**, not a lower bound for (0.1). The signed joint moment may still cancel. Any successful improvement must retain a correlation that separate absolute moments discard.

---

## 1. Primitive `H_chi` energy is a true lower-bound obstruction

Take only prime moduli `q~Q`. Every nonprincipal character modulo such a `q` is primitive. Since `H<q`, the h-support occupies distinct residue classes, so exactly
\[
\sum_{\chi\bmod q}|H_\chi|^2
=(q-1)\sum_h|a_h|^2.
\tag{1.1}
\]
The principal term obeys
\[
\left|\sum_h a_h\right|^2
\le H\sum_h|a_h|^2=o\!\left(q\sum_h|a_h|^2\right),
\]
hence for a nondegenerate legal localizer
\[
\boxed{
\sum_{\chi\ne\chi_0}|H_\chi|^2\asymp qH.
}
\tag{1.2}
\]
Summing only prime `q` in the dyadic interval yields
\[
\gg \frac{Q^2H}{\log Q}.
\tag{1.3}
\]
Thus a uniform separate theorem
\[
\sum_{q,\chi}^{*}|H_\chi|^2
\ll Q^2H N^{-\eta}
\]
is impossible for every fixed `eta>0`.

Power mean also gives, for every fixed `k>=1`,
\[
\sum_{\chi\ne\chi_0}|H_\chi|^{2k}
\gg qH^k,
\tag{1.4}
\]
so passing to a higher finite moment does not remove the fixed-power diagonal scale.

**Claim status:** `proved_lemma`; this is a genuine lower-bound obstruction for the **separate H moment**.

---

## 2. Prime second/fourth moments are also fixed-power saturated

For one prime box `P_i<Q`, put
\[
M_i:=\sum_{p\sim P_i}|b_i(p)|^2
\asymp \frac{P_i}{\log N}.
\]
Again for prime `q~Q`, orthogonality and `P_i<q` give
\[
\sum_{\chi\ne\chi_0}|P_{i,\chi}|^2
\asymp qM_i.
\tag{2.1}
\]
By power mean,
\[
\sum_{\chi\ne\chi_0}|P_{i,\chi}|^{2k}
\gg qM_i^k.
\tag{2.2}
\]
In particular
\[
\boxed{
\sum_{\chi\ne\chi_0}|P_{i,\chi}|^4
\gg q\frac{P_i^2}{\log^2N}.
}
\tag{2.3}
\]
Therefore ordinary fourth moments of one prime character sum cannot yield a uniform fixed-power saving in the full M2 localizer class.

**Claim status:** `proved_lemma`.

---

## 3. What the semiprime `Q^2U` diagonal does — and does not — prove

A subtle distinction is essential.

### 3.1 Uniform-class obstruction: yes

For a legal same-box squarefree cell, write
\[
D_\chi=
\sum_{p_1\ne p_2}b(p_1)b(p_2)\chi(p_1p_2)
=P_\chi^2-R_\chi,
\]
where
\[
R_\chi=\sum_p b(p)^2\chi(p^2).
\]
From (2.1) and power mean,
\[
\sum_{\chi\ne\chi_0}|P_\chi|^4\gg qM^2,
\]
while orthogonality gives
\[
\sum_\chi|R_\chi|^2\ll qM.
\]
Since `M` is a fixed positive power up to logarithms, the square-diagonal subtraction is lower order in `L^2`. Hence
\[
\boxed{
\sum_{\chi\ne\chi_0}|D_\chi|^2\gg qM^2.
}
\tag{3.1}
\]
After summing prime moduli, this is precisely the `Q^2U` fixed-power semiprime variance scale, with the expected `log^{-2}N` prime density.

Thus there cannot be a **uniform** separate semiprime-moment theorem saving `N^{-eta}` over all legal M2 cells.

### 3.2 Every separated localizer: no lower-bound theorem

For two distinct/disjoint prime boxes, separate `L^2` data for `P_{1,chi}` and `P_{2,chi}` do not force
\[
\sum_\chi |P_{1,\chi}P_{2,\chi}|^2
\]
to have a matching lower bound: anticorrelation between the two character profiles is logically possible.

Therefore the hostile correction to Route190 wording is:

> `Q^2U` is a genuine fixed-power obstruction for the uniform localizer class, and is attained by legal same-box cells; it is **not** proved here as a lower asymptotic for every adversarial separated pair of localizers.

A saving for the exact separated cells would already constitute a new **mixed prime-prime correlation theorem**, not an ordinary separate-moment refinement.

**Claim status:** first paragraph `proved_lemma`; universal separated-box lower bound `open`.

---

## 4. General Cauchy/Hölder no-free-lunch identity

Suppose a proof separates the three polynomials and uses finite even moments at their natural diagonal scales. Write schematically
\[
\|H_\chi\|_{2k_0}
\ll Q^{1/k_0}H^{1/2}N^{o(1)},
\]
\[
\|P_{i,\chi}\|_{2k_i}
\ll Q^{1/k_i}\left(\frac{P_i}{\log N}\right)^{1/2}N^{o(1)}.
\tag{4.1}
\]
Whenever the corresponding product-polynomial length exceeds `Q^2`, the length term in the multiplicative large sieve only makes (4.1) worse, so such moments cannot improve the wall.

Set
\[
S=\frac1{2k_0}+\frac1{2k_1}+\frac1{2k_2}\le1.
\]
Hölder uses the unused exponent through the family cardinality
\[
|\mathcal F|^{1-S}=Q^{2(1-S)+o(1)}.
\]
The Gauss/phi coefficient on the primitive near-full-conductor layer is `Q^{-1/2+o(1)}`. Therefore the complete Q-power is identically
\[
Q^{-1/2}
Q^{1/k_0+1/k_1+1/k_2}
Q^{2(1-S)}
=Q^{3/2}.
\tag{4.2}
\]
The length factor is
\[
H^{1/2}(P_1P_2)^{1/2}/\log N
=(HU)^{1/2}/\log N
=Q^{1/2}H/\log N.
\tag{4.3}
\]
Thus every such architecture returns
\[
\boxed{
|\mathfrak G_{near}|
\ll \frac{Q^2H}{\log N}N^{o(1)}.
}
\tag{4.4}
\]
This includes the standard `L^2-L^2` Cauchy split and the `L^2-L^4-L^4` allocation, as well as higher-moment interpolations with a family-counting factor.

The original Route125 logarithmic lift satisfies on the macroscopic M2 support
\[
\frac{\log b\log f}{\log(mf)}\asymp\log N.
\]
Consequently the `1/log N` in (4.4) is consumed after full physical restoration, giving (0.2).

**Claim status:** `proved_lemma` for this class of separate-moment Hölder architectures.

---

## 5. Burgess and Polya--Vinogradov cannot exploit short `H`

In q-scale,
\[
H=Q^\theta,
\qquad \frac17<\theta<\frac16.
\]
Burgess gives
\[
H^{1-1/r}Q^{(r+1)/(4r^2)+\varepsilon}.
\]
It beats the trivial bound `H` only if
\[
\theta>\frac{r+1}{4r}>\frac14.
\tag{5.1}
\]
This is impossible throughout M2. Even allowing arbitrary `r` on cube-free moduli does not change the threshold below `1/4` enough to reach `theta<=1/6`.

Polya--Vinogradov gives `O(Q^{1/2}\log Q)`, which is far larger than `H`.

So neither pointwise theorem can supply the missing power. Mean-value Burgess refinements also cannot uniformly power-save the **separate** H energy because (1.2) is an exact primitive-modulus lower bound.

**Claim status:** `proved_lemma` from the stated Burgess/PV bounds.

---

## 6. Primitive restriction and exact conductor repair

Primitive restriction is not an escape: prime `q~Q` already provides a critical subfamily of `~q` primitive nonprincipal characters with `|tau_q(chi)|=sqrt q` and the moment lower bounds above.

Late hostile cross-check G446 identified a necessary repair to the literal all-character Route190/G418 proof. If `q=rs` is squarefree and `chi mod q` is induced by primitive `chi* mod r`, then on `(A,q)=1`
\[
\tau_q(\chi;A)
=\mu(s)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*),
\]
so
\[
\boxed{
\mu(q)\tau_q(\chi;A)
=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
}
\tag{6.1}
\]
Thus one must decompose conductors before using the primitive large sieve; replacing every imprimitive Gauss sum by `sqrt q` and then applying the primitive theorem to all characters is not legal.

The repair strengthens rather than weakens the G450 map:

- fixed-power conductor drops are already power-saving;
- G448 proves every polynomial lift `s=q/r>=Q^delta` gains a fixed power;
- the hoped-for lift Möbius sign cancels exactly in (6.1);
- the unresolved wall is near-primitive `r=QN^{-o(1)}`, especially `s=1`.

Hence **primitive restriction does not create a power saving**; it isolates the true hard subfamily.

**Claim status:** conductor formula/near-primitive localization late-cross-checked against G446/G448; G450's primitive no-free-lunch theorem is independent of those siblings.

---

## 7. Literature audit: no off-the-shelf positive power found

Primary sources independently checked include:

- Robert C. Vaughan, *Math 571 Chapter 5: The Large Sieve* (2025), Theorem 4: primitive-character multiplicative large sieve with `(L+Q^2)`.
- D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219: the standard Burgess exponent used in Section 5.
- Yoichi Motohashi, *On almost-primes in arithmetic progressions*, J. Math. Soc. Japan 28 (1976), 363--383.
- Kaisa Matomäki and Joni Teräväinen, *Products of primes in arithmetic progressions*, arXiv:2301.07679 / J. Reine Angew. Math.: fixed-modulus character mean values, Burgess-driven large-value refinements, and dense-model methods for products of primes.

The last two show that almost-prime/product-of-primes distribution can exploit more structure than a naive second moment, but neither states the varying-modulus, fixed-adversarial-target near-primitive estimate required here. In particular, no checked theorem gives
\[
\sum_{q\sim Q}\sum_{\chi}^{*}
|P_{1,\chi}P_{2,\chi}|^2
\ll Q^2U N^{-\eta}
\]
uniformly for the exact M2 separated localizers, nor a joint `H_chi`--semiprime moment with a positive power after restoring the full q-family.

This is a bounded literature audit, not a proof that no conceivable theorem exists anywhere.

---

## 8. What correlation must survive

The no-free-lunch certificate does **not** imply
\[
|\mathfrak G|\gg Q^2H N^{-o(1)}.
\]
Moment diagonals constrain absolute energies, not the signed correlation. Cancellation can still occur in
\[
\boxed{
\mu(q)\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
}
\tag{8.1}
\]

Therefore any successful successor must retain at least one genuinely joint feature discarded by separate Cauchy/Hölder. Three legal targets are:

1. **Near-primitive joint Gauss theorem.** For some fixed `eta>0`,
   \[
   \mathfrak G_{near}\ll Q^2H N^{-\eta}
   \]
   uniformly in fixed adversarial `N` and Route125 localizers. This is the cleanest sufficient target.
2. **Mixed prime-prime variance theorem** on the exact separated prime boxes, proving a fixed-power saving unavailable on the uniform same-box class.
3. **Joint large-values theorem** showing that large `H_chi` and large `P_{1,chi}P_{2,chi}` cannot coexist at their separate natural frequencies, while retaining the Gauss/fixed-target or conductor phase.

Conductor-lift cancellation can help only before absolute values and only after the exact formula (6.1); there is no surviving `mu(s)` sign to exploit.

A sufficiently strong logarithmic saving could also suffice, but after restoring the prime density and the Route125 `~log N` physical factor one needs more than the standard single prime-density logarithm. Any fixed positive N-power gain is safely sufficient.

---

## 9. Certified operation map

| Operation | Can it cross exponent 1 by itself? | Reason |
|---|---|---|
| Separate `H` second moment + large sieve | **No** | exact prime-q diagonal forces `Q^2H` fixed-power scale |
| Higher finite even moments of `H` | **No** | power-mean diagonal saturation; high product length can only worsen LS |
| Separate prime fourth moments | **No** | exact L2 + power mean forces `q(P/log N)^2` fourth-moment scale |
| Same-box semiprime variance improvement | **No uniformly** | legal cells attain `Q^2U` fixed-power scale |
| Disjoint-box semiprime variance | **Potentially** | no diagonal lower theorem here; would be a new mixed correlation result |
| Rearranged Cauchy/Hölder of natural separate moments | **No** | invariant identity (4.2)--(4.4) |
| Burgess on `H_chi` | **No** | `H<Q^{1/4}` by a large margin |
| Polya--Vinogradov on `H_chi` | **No** | worse than trivial `H` |
| Restrict to primitive characters | **No** | prime-q primitive subfamily already critical |
| Exact conductor decomposition | **Partial positive only** | deletes polynomially imprimitive range; near-primitive slice survives |
| Full signed joint Gauss correlation | **Open / right target** | separate diagonals do not lower-bound the signed joint sum |

---

## 10. Parent-facing conclusion

Route190's strategic claim survives hostile audit with two precision repairs:

1. the literal all-character large-sieve step must be conductor-decomposed before applying the primitive theorem; and
2. the claim that semiprime variance is “diagonally saturated” should be interpreted as a **uniform-class fixed-power obstruction**, not a proved lower asymptotic for every separated localizer.

After these repairs, the no-free-lunch conclusion is stronger and cleaner:

\[
\boxed{
\text{Every standard architecture that separates }
H_\chi,P_{1,\chi},P_{2,\chi}
\text{ into ordinary finite moments is fixed-power critical.}
}
\]

Polynomially imprimitive characters are not the wall. The wall is the near-primitive joint correlation. No existing theorem checked here supplies a positive power on the full required q-family.

A new theorem must retain the joint phase (8.1), or replace one of its separated products by a genuinely mixed correlation estimate. This is not a proof that such cancellation is impossible.

**No M2 deletion is obtained. Binary Goldbach remains open.**
