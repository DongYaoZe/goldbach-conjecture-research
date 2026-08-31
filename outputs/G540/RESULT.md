# G540 RESULT — balanced I30 cross-modulus audit

## Verdict

**NO UNCONDITIONAL FIXED-POWER IMPROVEMENT BELOW `P^(15/8)` FOUND.**

The Route214/G501 balanced transformed I30 packet remains bounded, up to `P^{o(1)}`, by the Irving exponent

\[
\boxed{P^{15/8}}.
\]

G540 does, however, isolate a sharper theorem target than the previous generic “improve Irving” formulation: the first surviving obstruction is an **off-diagonal cross-modulus reciprocal second moment**, and any successful replacement must save at least a fixed `P^{1/4+\delta}` from its natural scale.

Goldbach remains OPEN.

---

## 1. Exact theorem-facing packet

After the hostile-certified Route214/G501 reciprocity/Fourier/Vaughan reductions, freeze every short packet parameter and write

\[
W_C
=
\sum_{l\asymp P^{1/2}}
\sum_{m\asymp P^{1/2}}
\alpha_l\beta_m
\,e_C(A\overline{lm}),
\tag{1.1}
\]

where

- `A` is fixed on the packet;
- the coefficient arrays are independent of `C` and divisor bounded;
- `C` ranges over a physical sparse family `\mathcal C(P)` of cardinality `P^{1+o(1)}`;
- after the already-certified Route214/G501 scalar/twist removal, that physical family may be enlarged to the full dyadic integer family `C\asymp P` for an upper bound.

The relevant aggregate is

\[
T(P)=\sum_{C\in\mathcal C(P)}|W_C|.
\tag{1.2}
\]

Irving Lemma 3.2 in the balanced regime

\[
Q\asymp P,\qquad L\asymp M\asymp P^{1/2}
\]

gives

\[
\boxed{T(P)\ll P^{15/8+o(1)}}.
\tag{1.3}
\]

This is the current wall.

---

## 2. The exact second-moment target

Apply Cauchy only in the modulus variable:

\[
T(P)^2
\le
P^{1+o(1)}
\sum_{C\asymp P}|W_C|^2.
\tag{2.1}
\]

Hence an improvement

\[
T(P)\ll P^{15/8-\kappa}
\]

for any fixed `\kappa>0` would follow from a second-moment estimate of the form

\[
\boxed{
\sum_{C\asymp P}|W_C|^2
\ll
P^{11/4-\delta}
}
\tag{2.2}
\]

for some fixed `\delta>0`.

The natural generic second-moment scale is

\[
P^{3+o(1)}.
\]

Thus the missing input must create at least

\[
\boxed{P^{1/4+\delta}}
\]

cancellation in the modulus-averaged second moment.

Opening the square gives the exact phase

\[
e_C\!\left(A(\overline{n_1}-\overline{n_2})\right)
=
e_C\!\left(A(n_2-n_1)\overline{n_1n_2}\right),
\qquad n_i=l_im_i\asymp P.
\tag{2.3}
\]

The diagonal `n_1=n_2` contributes only

\[
P^{2+o(1)}
\]

to (2.2), far below the target `P^{11/4}`. Therefore the obstruction is not diagonal multiplicity. It is the **off-diagonal cross-modulus reciprocal correlation** in (2.3).

---

## 3. Why compression loses the needed structure

Compress the product variable

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m.
\]

Then

\[
\|\gamma\|_2=P^{1/2+o(1)}.
\tag{3.1}
\]

Dualizing the modulus `l^1` norm and using reciprocity turns the problem into a standard balanced two-variable Kloosterman-fraction form with both length scales about `P` and both `l^2` coefficient norms `P^{1/2+o(1)}`.

The audited current bounds then give:

\[
\text{Bettin--Chandee:}\qquad P^{39/20+o(1)},
\tag{3.2}
\]

and Shen's 2026 Part II combined DFI/BC lemma gives

\[
P^{47/24+o(1)}.
\tag{3.3}
\]

Numerically,

\[
\frac{39}{20}=1.95,
\qquad
\frac{47}{24}\approx1.95833,
\qquad
\frac{15}{8}=1.875.
\]

Both are weaker than Irving. Therefore the product decomposition `n=lm` is not cosmetic: **compressing it before exploiting the modulus average destroys exactly the structure a successful theorem must retain.**

---

## 4. Baker prime-variable average

Using Baker's prime-variable averaged Kloosterman theorem directly with modulus and prime scales both `P` gives

\[
P^{23/12+o(1)}.
\tag{4.1}
\]

Since

\[
\frac{23}{12}-\frac{15}{8}=\frac1{24},
\]

this is worse than the current wall by the fixed factor `P^{1/24}`.

If one instead first opens the `C`-second moment, reciprocity produces a denominator of size `P^2` and a summation interval of length `P`; Baker then returns the natural `P^3` second-moment scale, which restores through Cauchy to `P^2`.

Thus Baker does not create the required `P^{1/4}` cross-modulus second-moment saving.

---

## 5. Shen 2026 Part I: factorable-modulus route

G540 independently read Qixiang Shen, *A problem of D. H. Lehmer in short intervals. I* (`arXiv:2607.07710`). Its incomplete Kloosterman input applies when the modulus `q` is squarefree and all prime factors are at most `q^\eta`, with `\eta` sufficiently small.

After opening the G540 second moment, the reciprocal modulus is essentially

\[
q=n_1n_2\asymp P^2,
\]

where each `n_i=l_im_i` has factors of size `P^{1/2}`. Hence the printed small-prime-factor hypothesis is not available for arbitrarily small `\eta`; the theorem cannot legally be inserted into the whole G540 off-diagonal family.

More strongly, even if this hypothesis is **gifted for free**, the first useful arithmetic exponent pair

\[
(\kappa,\lambda)=\left(\frac16,\frac23\right)
\]

would bound an interval of length `P` modulo `P^2` by

\[
P^{5/6+o(1)}.
\]

Summing over `P^2` off-diagonal pairs gives

\[
P^{17/6+o(1)}
\]

for the second moment and therefore

\[
P^{23/12+o(1)}
\tag{5.1}
\]

after Cauchy. Again this is worse than `15/8` by `1/24`.

Higher arithmetic-exponent-pair iterations were optimized in the G540 checker; the restored first-moment exponent moves toward `2`, not below `15/8`.

So the factorable-modulus route fails both legally and quantitatively.

---

## 6. Character large sieve

Expanding the reciprocal additive phase in multiplicative characters and using the generic multiplicative-character large sieve yields only

\[
\sum_{C\asymp P}|W_C|^2
\ll P^{3+o(1)}.
\tag{6.1}
\]

This is exactly the natural scale. Restoring by Cauchy gives `P^{2+o(1)}`.

Therefore ordinary character orthogonality does not see the needed `P^{1/4}` off-diagonal cancellation.

---

## 7. Kuznetsov / spectral large sieve

G540 audited the current Assing--Blomer--Li spectral/Kuznetsov machinery from *Uniform Titchmarsh divisor problems*, including their multilinear Kloosterman-sum theorem and spectral-large-sieve normalization.

For the opened G540 second moment the forced geometric scales are roughly

\[
c\asymp P,
\qquad
r\asymp P^2,
\qquad
n\asymp P,
\]

with the fixed packet numerator carried into the reciprocal phase.

Substitution into their displayed `K(a,C,D,N,R,S)` ledger does not beat the natural `P^3` scale of (6.1). Their theorem gains decisively in the Titchmarsh dispersion geometry, but the G540 balanced reciprocal geometry places the large product variable in the wrong theorem slot and leaves too large a spectral-large-sieve term.

Thus no legal ABL/Kuznetsov attachment audited here reaches (2.2).

This is an interface-and-normalization conclusion, not a claim that no future Kuznetsov argument can solve the packet.

---

## 8. Modern complete-Kloosterman bilinear bounds

G540 read the current Blomer--Pascadi source (`arXiv:2607.24311` in the project literature). In its critical square-root-length regime the general-modulus theorem saves

\[
c^{-1/32}
\]

against the fixed-modulus trivial bound.

Even granting a perfect attachment to the G540 fixed-modulus packet and then restoring `P` moduli trivially gives

\[
P^{2-1/32+o(1)}=P^{63/32+o(1)},
\tag{8.1}
\]

which is still worse than `P^{15/8}`.

Likewise, the strongest balanced semiprime-style saving audited in the project, `1/12`, would restore to

\[
P^{2-1/12+o(1)}=P^{23/12+o(1)}.
\tag{8.2}
\]

Hence a fixed-modulus theorem that is followed by trivial modulus restoration must save more than

\[
\boxed{P^{-1/8}}
\]

pointwise merely to cross the Irving wall. The currently audited complete-Kloosterman bounds do not do so.

The important lesson is again that any successful complete-Kloosterman approach must preserve a nontrivial modulus average rather than finish one modulus at a time.

---

## 9. Higher moments, modulus anatomy, and cofactors

G540 also checked the following escape routes.

### Existing Irving higher moments

Reopening Irving's higher-moment hierarchy does not improve the balanced extremizer. The existing mechanism is already optimized at the `15/8` contribution relevant here.

### Higher moments in the new `C`-average

Taking `2r`-th moments of the modulus family creates increasingly complicated reciprocal diagonal varieties. Even under the optimistic Shen arithmetic-exponent-pair input, the restored first-moment exponent worsens toward `2`. No fixed positive gain over `15/8` emerges.

### Factor anatomy

The I30 endpoint cofactors are mesoscopic/subpower on the relevant packet. A finite-depth second-high decomposition does not force a new factor `P^\nu` with fixed `\nu>0` uniformly: the next surviving divisor may remain immediately above the moving roughness scale.

### Vector-valued cofactors

Retaining the subpower cofactors as an extra vector index can prevent avoidable losses, but an index set of size `P^{o(1)}` cannot by itself supply the fixed `P^{-\kappa}` required by Route226. A useful vector theorem would still need a genuinely new cross-modulus power saving.

---

## 10. Exact missing theorem

The cleanest next theorem target isolated by G540 is:

> **Balanced product-sensitive reciprocal modulus-average target.** For fixed numerator `A` and divisor-bounded arrays `\alpha_l,\beta_m`, uniformly in the hostile-certified I30 packet parameters, prove
> \[
> \sum_{C\asymp P}
> \left|
> \sum_{l,m\asymp P^{1/2}}
> \alpha_l\beta_m e_C(A\overline{lm})
> \right|^2
> \ll P^{11/4-\delta}
> \]
> for some fixed `\delta>0`, while retaining the `l\cdot m` product structure through the modulus average.

Equivalently, one must save at least

\[
P^{1/4+\delta}
\]

from the natural off-diagonal second-moment scale.

A theorem of this form would imply

\[
T(P)\ll P^{15/8-\delta/2+o(1)}
\]

and hence move the Route226 fixed-`\alpha` wall past `8/15`. By contrast, all audited routes that first compress `lm`, first complete one modulus, or use a generic large sieve lose too much structure before this saving can occur.

---

## 11. Exact arithmetic audit

`outputs/G540/checker.py` verifies with exact rational arithmetic:

\[
15/8,
\qquad
11/4,
\qquad
3-11/4=1/4,
\]

plus all quoted comparison exponents:

\[
39/20,
\quad
47/24,
\quad
23/12,
\quad
63/32.
\]

It also verifies that a hypothetical `P^{15/8-\kappa}` theorem would move the Route226 wall to

\[
\alpha<\frac{8}{15-8\kappa}.
\]

Checker status at completion: **PASS**.

---

## 12. Source/provenance note

Primary/current sources independently inspected during G540 include:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes* (through the hostile-certified cached source and G501/G521 source audit).
2. R. C. Baker, *Kloosterman sums with prime variable*.
3. Qixiang Shen, *A problem of D. H. Lehmer in short intervals. I*, arXiv:2607.07710.
4. Qixiang Shen, *A problem of D. H. Lehmer in short intervals. II*, arXiv:2607.06575.
5. Bettin--Chandee / DFI interfaces as printed and used in Shen Part II and audited earlier in the project.
6. Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*.
7. Valentin Blomer and Alexandru Pascadi, current bilinear complete-Kloosterman source `arXiv:2607.24311` in the project literature.
8. Baker--Munsch--Shparlinski source already cached in the project.

Detailed source hashes and theorem-interface notes are preserved in `TRACE.md`.

No Lean/lake was used. No push was performed.

**Final status: no new Goldbach proof; `P^{15/8}` survives, with the missing `P^{1/4+\delta}` cross-modulus second-moment cancellation isolated explicitly.**
