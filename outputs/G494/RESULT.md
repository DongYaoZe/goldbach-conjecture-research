# G494 RESULT — the centered short-shift M2 collision is a super-long-modulus sub-BDH problem

Date: 2026-08-30  
Durable child: `goldbach-g494-260830`

## Classification

**PARTIAL / exact theorem-target compression; no fixed-power centered variance gain proved. Goldbach remains OPEN.**

G494 attacks the exact G477 centered collision

\[
h_1r_1r_2-h_2p_1p_2=kq,
\qquad |k|\ll H^2,
\]

after the principal/uniform baseline has already been subtracted. The self-diagonal is retained only as part of the signed centered identity; it is never used as a lower bound.

The main new conclusion is an exact change of viewpoint:

> **The G477 centered-variance target is a fixed-power sub-Barban–Davenport–Halberstam theorem for the legal Route125 coefficient**
> \[
> c(n)=\sum_{hp_1p_2=n} a_h b_1(p_1)b_2(p_2)
> \]
> **at moduli far longer than the square-root range.**

More precisely, on the balanced residual-free M2 strip

\[
\frac47<\beta<\frac7{12},
\qquad Q=N^{1/2},
\qquad H=N^{\beta-1/2+o(1)},
\qquad P_1,P_2=N^{\beta/2+o(1)},
\]
with
\[
U=P_1P_2=QH=N^{\beta+o(1)},
\]
the product variable
\[
 n=hp_1p_2
\]
has total dyadic scale
\[
\boxed{X:=HU=QH^2=N^{2\beta-1/2+o(1)}.}
\]
For prime `q~Q`, let
\[
C_q(a)=\sum_{\substack{n\equiv a\pmod q}}c(n),
\qquad
T_q=\sum_{(n,q)=1}c(n),
\]
and define the unit-residue centered energy
\[
\boxed{
E_q(c):=
\sum_{a\in(\mathbb Z/q\mathbb Z)^\times}
\left|C_q(a)-\frac{T_q}{q-1}\right|^2.
}
\tag{494.1}
\]
Then the G477 identity gives exactly, up to the inherited localizer notation,
\[
\boxed{
E_q(c)=D_q-\frac{|T|^2}{q-1},
\qquad
\mathcal V_q=qE_q(c).
}
\tag{494.2}
\]
Thus G477's sufficient new theorem
\[
\sum_{q\sim Q}\mathcal V_q
\ll Q^3H^2N^{-2\eta}
\]
is equivalent to
\[
\boxed{
\sum_{q\sim Q}^{\rm prime}E_q(c)
\ll QX\,N^{-2\eta}.
}
\tag{494.3}
\]

The ordinary large-sieve/BDH scale for the left side is exactly `QX` at the power level. Hence (494.3) is not merely another dispersion estimate: it requests a **fixed-power improvement below the natural centered variance scale**.

No theorem checked in the requested DFI/dispersion, determinant, divisor-correlation, delta/Kuznetsov, additive-combinatorial, or semiprime-distribution directions supplies (494.3) on the complete G494 family.

This does **not** prove that (494.3) is false. G477 already proves that the positive self-diagonal is not a lower bound for the centered variance. Rather, G494 isolates why all standard attachments are currently mismatched and sharpens the successor target.

---

## 1. Exact reduction from the six-variable collision to residue variance

The G477 full-congruence term is
\[
D_q=
\sum_{\substack{h_1,h_2,p_1,p_2,r_1,r_2\\
 h_1r_1r_2\equiv h_2p_1p_2\pmod q}}
A(h_1,p_1,p_2)\overline{A(h_2,r_1,r_2)}.
\]
Define
\[
c(n):=\sum_{hp_1p_2=n}A(h,p_1,p_2).
\tag{494.4}
\]
On the legal primitive M2 cells the prime-product representation multiplicity is bounded by `N^{o(1)}` and every theorem-facing smooth/tensor coefficient remains divisor-bounded/polylogarithmic as certified in Route194 and its hostile audits.

Regrouping by `n_1=h_1r_1r_2` and `n_2=h_2p_1p_2` gives
\[
D_q=
\sum_{\substack{n_1\equiv n_2\pmod q}}
c(n_1)\overline{c(n_2)}.
\tag{494.5}
\]
The exact principal subtraction in G477 is
\[
\frac{|T|^2}{q-1},
\qquad T=\sum_n c(n),
\]
so elementary residue-class Parseval yields (494.1)--(494.2).

This reindexing loses no sign: it is simply another expression for the already-centered G477 identity.

The fixed Goldbach target `N` has disappeared at this positive-moment stage, exactly as in G477. Hence G494 is a pure centered distribution problem for the coefficient `c`, not a place where a fixed-target exponential phase remains available for free cancellation.

**Status:** `proved_lemma`, conditional only on the already-certified G477/Route194 starting packet and legal localizer interface.

---

## 2. Scale geometry: why the modulus is exceptionally long

Write
\[
\theta:=2\beta-1,
\qquad \frac17<\theta<\frac16.
\]
Then in `Q`-scale,
\[
H=Q^{\theta+o(1)},
\qquad
P_i=Q^{\beta+o(1)}=Q^{(1+\theta)/2+o(1)},
\]
\[
U=Q^{1+\theta+o(1)},
\qquad
X=Q^{1+2\theta+o(1)}.
\tag{494.6}
\]
Therefore
\[
\boxed{
Q=X^{1/(1+2\theta)+o(1)}.
}
\tag{494.7}
\]
Across the M2 strip this means
\[
\boxed{
X^{3/4+o(1)}<Q<X^{7/9+o(1)},
}
\tag{494.8}
\]
with the orientation reversed as `beta` increases.

Exact endpoint landmarks are:

- `beta=4/7`: `X=N^(9/14)`, `Q=X^(7/9)`, `H=X^(1/9)`, `P=X^(4/9)`;
- `beta=7/12`: `X=N^(2/3)`, `Q=X^(3/4)`, `H=X^(1/8)`, `P=X^(7/16)`.

Thus even after using the short `h` factor to lengthen the arithmetic sequence from semiprime scale `U` to triple-product scale `X`, the modulus is still at least `X^(3/4)`.

At semiprime scale itself,
\[
Q=U^{1/(2\beta)+o(1)},
\]
so
\[
U^{6/7+o(1)}<Q<U^{7/8+o(1)}.
\tag{494.9}
\]
This is far beyond any ordinary two-prime arithmetic-progression distribution interface checked here.

---

## 3. Exact short-shift formulation

The congruence `n_1=n_2 mod q` may be written
\[
n_1-n_2=kq.
\]
Since `n_i~X` and the original factor geometry is more precise,
\[
|k|\ll H^2N^{o(1)}.
\tag{494.10}
\]
Because
\[
X=QH^2,
\]
this is exactly
\[
\boxed{|k|\ll X/Q.}
\tag{494.11}
\]
Hence the entire congruence family is the natural set of all multiples `kq` that fit inside the support length `X`.

In centered shifted-correlation language, (494.3) asks for fixed-power cancellation in
\[
\sum_{q\sim Q}^{\rm prime}
\left[
\sum_{|k|\ll X/Q}
\sum_n c(n+kq)\overline{c(n)}
-	ext{exact uniform residue baseline}
\right].
\tag{494.12}
\]
The `k=0` term is part of this centered signed aggregate. It must not be separated as a nonnegative lower bound.

There are about
\[
\frac{Q}{\log Q}\cdot H^2
\asymp \frac{X}{\log Q}
\tag{494.13}
\]
prime-modulus/shift pairs `(q,k)` at the power level. This observation is important for almost-all-shift theorems: the entire G494 shift family is itself `o(X)` in cardinality, so a theorem permitting `o(X)` exceptional shifts can, in principle, place every G494 shift in its exceptional set.

---

## 4. DFI / Linnik dispersion audit

### 4.1 What ordinary dispersion gives

For a general coefficient sequence of length `X`, character orthogonality gives
\[
E_q(c)=\frac1{q-1}\sum_{\chi\ne\chi_0}
\left|\sum_n c(n)\chi(n)\right|^2.
\tag{494.14}
\]
Summing `q~Q` and applying the multiplicative large sieve yields, since `Q^2>X` in the present range,
\[
\sum_{q\sim Q}E_q(c)
\ll QX\,N^{o(1)}.
\tag{494.15}
\]
This is exactly the G477 critical variance, not a gain.

Thus applying dispersion after G477 without retaining extra arithmetic structure is circular at the power level: the standard dispersion inequality is precisely the wall G494 is asked to beat.

### 4.2 Current unbalanced-convolution theorems do not reach the G494 modulus

Fouvry--Radziwiłł, *Level of distribution of unbalanced convolutions* (arXiv:1811.08672; published Ann. ENS), obtains a weak level `x^(1/2+1/66-epsilon)` for suitable unbalanced convolutions and applications to products of exactly two primes. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions* (arXiv:2604.25177, 2026), improves parts of the unbalanced range but remains in a modulus regime near the square-root scale and relies on a Siegel--Walfisz small factor / fixed-factor Kloosterman-fraction interface.

Those are important precedents for exploiting multiplicative factorization beyond the bare large sieve, but G494 requires
\[
Q\ge X^{3/4+o(1)},
\]
and moreover a centered **quadratic variance** with two copies of the prime-semiprime structure. No legal substitution of the G494 variables into either theorem was found.

Special modern distribution results with well-factorable or triply-well-factorable weights likewise do not match the present unweighted prime-modulus centered variance. A theorem about specially weighted outer moduli cannot be used merely because the inner coefficient factors.

**Verdict:** no positive `N^-eta` attachment from currently checked DFI/dispersion theorems.

---

## 5. Determinant-method audit

For fixed `kq`, the collision is the determinant equation
\[
\boxed{
\det\begin{pmatrix}
 h_1&h_2\\
 r_1r_2&p_1p_2
\end{pmatrix}=kq.
}
\tag{494.16}
\]
This superficially resembles determinant-surface counting problems, but three mismatches are decisive.

1. **Strong anisotropy.** The first row has size `H`, whereas the second row has size `U=QH`; their ratio is a full factor `Q`.
2. **Prime-semiprime restriction.** The lower-row entries are not arbitrary integers; each is a product of primes in prescribed dyadic boxes, with squarefree/distinctness and smooth localizers.
3. **Centering.** G494 does not need an upper bound for the number of determinant solutions. It needs the count with smooth arithmetic weights to agree with the exact uniform residue baseline to a fixed-power smaller error after summing the full `(q,k)` family.

An absolute determinant point-count estimate can be excellent and still be useless for (494.3), because the raw off-diagonal count is much larger than the desired centered remainder.

Recent uniform determinant-counting results for unrestricted integer matrices therefore provide geometric context but not the needed centered prime-restricted asymptotic. No determinant theorem checked here has an error term that can legally be transferred to (494.3).

**Verdict:** useful reparameterization, no fixed-power G494 gain.

---

## 6. Divisor correlations and shifted-convolution audit

After compression to `c(n)`, G494 is a shifted correlation over shifts `d=kq`:
\[
\sum_n c(n+d)\overline{c(n)}.
\tag{494.17}
\]
This invites comparison with additive-divisor and shifted-multiplicative-function problems.

However `c` is not an ordinary divisor function. It is a highly restricted triple convolution containing two prime-supported factors and one very short material-frequency factor. Replacing the prime factors by divisor majorants destroys exactly the fine centered information sought in (494.3): a majorant may control the raw count but cannot reproduce the principal baseline with a power-small signed error.

Classical binary/ternary additive-divisor asymptotics show that spectral/circle methods can evaluate closely related product-difference equations in model coefficient classes. But the available exponent-of-distribution benchmarks are still below the G494 super-long-modulus range, and no checked theorem is uniform for the entire structured shift set `d=kq` with the precise prime-semiprime weights.

### Almost-all shifts are not enough

A theorem that proves an asymptotic for all but `o(X)` shifts does not imply G494. The selected `(q,k)` family has only `O(X/log Q)` members at the pair-count level. Thus an exceptional set of size `o(X)` can still contain every selected shift.

What would be useful is either:

- a **uniform** shifted-correlation estimate on `d=kq`; or
- a quantitative exceptional-set theorem with exceptional count `o(X/log X)` plus enough structure to handle multiplicities and the prime-modulus restriction.

No such theorem was verified for the G494 coefficient.

**Verdict:** shifted-convolution language is exact, but present almost-all/divisor-correlation theorems do not establish (494.3).

---

## 7. Delta method / Kuznetsov audit

A delta-symbol treatment of
\[
h_1r_1r_2-h_2p_1p_2=kq
\]
would introduce additive moduli and, after transformations of the prime factors, Kloosterman-type sums. This is conceptually compatible with DFI/Kuznetsov technology.

The obstruction is not that Kloosterman cancellation is unavailable in principle. It is the complete interface:

- two semiprime products must remain simultaneously visible;
- both short variables `h_1,h_2` must remain visible;
- the physical modulus family `q~Q` must also be summed;
- `k` ranges through all `|k|<=H^2`;
- the principal/uniform term must be subtracted exactly;
- the final error must save a fixed power relative to `QX`.

A generic completion followed by absolute Cauchy loses the short-shift advantage and returns the same large-sieve scale. Existing Kuznetsov-based arithmetic-progression results checked here do not state an estimate for this six-variable centered family at `Q=X^(3/4..7/9)`.

Modern simultaneous-progression and `q`-van der Corput frameworks are closer in spirit but depend on factorable modulus/weight structures not present in the prime-modulus G494 variance and do not directly control its quadratic centered discrepancy.

**Verdict:** no current delta/Kuznetsov black-box attachment; success would require a new spectral theorem specialized to this joint family rather than a routine invocation.

---

## 8. Additive combinatorics audit

Matomäki--Teräväinen, *Products of primes in arithmetic progressions* (arXiv:2301.07679), proves powerful support statements: every reduced class is a product of three primes for cube-free moduli, and at least `(2/3-epsilon)phi(q)` classes are representable by a product of two primes. Szabó, *On the existence of products of primes in arithmetic progressions* (arXiv:2208.05762), also uses sieve/additive-combinatorial methods to prove product-of-primes representation results.

These results show that multiplicative dense-model ideas can overcome local character obstructions for **existence and support**. They do not imply small centered L2 variance.

Indeed a sequence may occupy `2/3` or even nearly all residue classes while having very uneven masses among those classes. Equation (494.3) asks for quantitative square-mean equidistribution with a fixed-power saving beyond the generic variance scale.

There is also a scale mismatch: those support results allow primes up to around the modulus scale, while the M2 prime factors lie in prescribed much shorter dyadic boxes with
\[
P=X^{4/9+o(1)}\text{ down to }X^{7/16+o(1)}<Q.
\]

**Verdict:** additive combinatorics gives no direct variance gain; support density cannot substitute for (494.3).

---

## 9. Semiprime-distribution audit

Before convolution with `h`, each semiprime product has scale
\[
U=N^\beta=QH.
\]
But the modulus satisfies
\[
Q=U^{6/7+o(1)}\text{ to }U^{7/8+o(1)}.
\tag{494.18}
\]
This is far beyond the ordinary known distribution range for products of two primes as a sequence in arithmetic progressions.

Fouvry--Radziwiłł's unbalanced-convolution theorem is a major two-prime distribution result but has level only slightly beyond `1/2` under its hypotheses. The short `h` convolution increases the total sequence length to `X=HU`, lowering the relative modulus to the interval `X^(3/4..7/9)`, but this is still much longer than the ranges in the currently audited prime/divisor distribution theorems.

Therefore neither treating the semiprime product first nor treating all three factors as a generic divisor-type convolution supplies the missing power.

**Verdict:** no current semiprime AP theorem reaches the G494 centered range.

---

## 10. Natural-size warning: the target is genuinely sub-BDH

For a generic sequence with L2 mass of order `X`, placing `X` weighted atoms into `q~Q` residue classes suggests centered energy of order `X` per modulus, hence
\[
\sum_{q\sim Q}E_q(c)\asymp QX
\tag{494.19}
\]
at the heuristic variance level.

The large sieve rigorously supplies an upper bound of this same power scale. G494 asks for
\[
QX\,N^{-2\eta}.
\]
Thus the centered-variance route requires **sub-generic / sub-BDH variance**.

This is a strategic warning, not a refutation:

- arithmetic sequences can have much smaller variance than a random model;
- the exact principal baseline may cancel large structured off-diagonal families;
- G477 explicitly gives an algebraic model where the centered variance vanishes despite a nonzero self-diagonal.

So no lower bound is claimed. But the reformulation explains why routine dispersion, determinant counts, or support theorems are unlikely to produce the desired power automatically.

It also separates two possible future strategies:

1. prove the very strong sub-BDH theorem (494.3); or
2. avoid the positive centered variance altogether and prove cancellation directly in the signed near-primitive Gauss-character moment of Route194/G448 before Cauchy destroys the fixed-target/Gauss phase.

The second target can in principle be smaller even when the positive variance remains at its natural scale.

---

## 11. Sharpened successor theorem

### G494 sub-BDH theorem target

Fix a compact substrip of
\[
4/7<\beta<7/12.
\]
Let `c(n)` be any legal separated Route125 M2 coefficient of the form (494.4), including the certified smooth weights, prime-box restrictions, squarefree/distinctness corrections and unit restrictions. Put
\[
X=QH^2.
\]

A sufficient theorem is: there exists a fixed `eta>0` such that uniformly in all legal localizers,
\[
\boxed{
\sum_{q\sim Q}^{\rm prime}
\sum_{a\in(\mathbb Z/q\mathbb Z)^\times}
\left|
\sum_{n\equiv a(q)}c(n)
-rac1{q-1}\sum_{(n,q)=1}c(n)
\right|^2
\ll QX\,N^{-2\eta}.
}
\tag{494.20}
\]
The near-primitive squarefree-conductor version must also be uniform under the subpower lift/descent variants retained by Route194/G448.

By (494.2), (494.20) gives
\[
\sum_q\mathcal V_q
\ll Q^2X N^{-2\eta}
=Q^3H^2N^{-2\eta},
\]
and then G477's final Cauchy plus the Route125 `H^{-1}` prefactor yields
\[
\boxed{N^{1-\eta+o(1)}=o(N/\log N).}
\]

### Equivalent short-shift target

The same theorem may be formulated as a signed asymptotic for
\[
\sum_{q\sim Q}
\sum_{|k|\ll H^2}
\sum_n c(n+kq)\overline{c(n)}
\]
after subtracting the exact unit-residue baseline, with total error
\[
\boxed{O(QX N^{-2\eta}).}
\tag{494.21}
\]
The `k=0` family must remain inside this signed centered formula rather than being paid separately.

No currently checked theorem proves either form.

---

## 12. Method classification table

| Direction requested by G494 | Exact useful reformulation | Current verdict |
|---|---|---|
| DFI / dispersion | centered BDH for `c=h*(prime)*(prime)` | **critical at `QX`; no fixed-power gain found** |
| determinant method | anisotropic determinant `h1u2-h2u1=kq` | **raw counting does not preserve principal centering; no attachment** |
| divisor correlations | shifted correlation `c(n+kq)c(n)` | **exact language, but coefficient/range mismatch** |
| delta / Kuznetsov | spectral treatment of the same shifted equation | **would need a new six-variable centered theorem** |
| additive combinatorics | multiplicative product-set density mod q | **support information too weak for L2 variance** |
| semiprime distribution | distribute `p1p2` first | **q is `U^(6/7..7/8)`, far beyond checked range** |
| almost-all shifts | discard exceptional d | **insufficient because selected shifts themselves form `o(X)` family** |
| direct signed Gauss route | stay before G477 positive moment | **still open and strategically distinct; not ruled out by G494** |

---

## 13. Literature provenance / interface notes

Primary/current sources checked for theorem interfaces include:

- Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672; dispersion via Bettin--Chandee and Duke--Friedlander--Iwaniec, with weak level `1/2+1/66` under the stated unbalanced/Siegel--Walfisz hypotheses.
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (2026); refined fixed-factor trilinear Kloosterman fractions and unbalanced convolution ranges near the square-root modulus scale.
- Kaisa Matomäki and Joni Teräväinen, *Products of primes in arithmetic progressions*, arXiv:2301.07679; multiplicative dense-model/additive-combinatorial representation results.
- Barnabás Szabó, *On the existence of products of primes in arithmetic progressions*, arXiv:2208.05762; sieve/additive-combinatorial existence results.
- Duke--Friedlander--Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23--43, as the classical reciprocal-dispersion precedent behind later unbalanced-convolution work.

Other current divisor/smooth/well-factorable and spectral papers were surveyed as range/interface comparisons. None is imported as a positive G494 theorem because their stated hypotheses do not match the complete centered M2 variance.

This is a bounded current-literature audit, not a claim that no future or unexamined theorem could address (494.20).

---

## 14. Claim-status ledger

| Statement | Status |
|---|---|
| G477 collision equals centered residue variance of compressed `c(n)` | **proved_lemma** |
| `X=QH^2=N^(2beta-1/2)` | **proved algebra** |
| required modulus range is `Q=X^(3/4..7/9)` | **proved algebra** |
| shift range is exactly `|k|<<X/Q=H^2` | **proved algebra / inherited support** |
| G477 sufficient theorem is equivalent to `sum E_q << QX N^-2eta` | **proved_lemma** |
| ordinary large-sieve/BDH upper bound is `QX N^o(1)` | **literature + direct normalization** |
| existing DFI/FR/Wright theorem directly proves G494 | **NO / interface mismatch** |
| determinant method directly proves centered power saving | **NO theorem found** |
| additive-combinatorial product coverage implies G494 variance | **refuted as an implication** |
| almost-all-shift result with `o(X)` exceptions suffices | **refuted as a logical implication** |
| natural variance must be at least `QX` | **NOT CLAIMED** |
| self-diagonal lower-bounds centered variance | **refuted already by G477; not used** |
| fixed-power sub-BDH gain (494.20) | **OPEN** |
| direct signed Route194/G448 joint Gauss gain | **OPEN** |
| M2 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## Parent-facing reusable statement

> **G494 centered-collision compression.**  
> On the hostile-certified Route194/G477 balanced M2 packet, compress each tuple `(h,p1,p2)` to `n=hp1p2` with its exact legal Route125 coefficient `c(n)`. Then G477's centered collision is exactly the unit-residue variance
> \[
> E_q(c)=\sum_{a\in(\mathbb Z/q\mathbb Z)^*}
> \left|\sum_{n\equiv a(q)}c(n)-\frac{1}{q-1}\sum_{(n,q)=1}c(n)\right|^2,
> \]
> and its sufficient fixed-gain theorem is
> \[
> \sum_{q\sim Q}E_q(c)\ll QX N^{-2\eta},
> \qquad X=QH^2.
> \]
> Here `Q=X^(lambda+o(1))` with `3/4<lambda<7/9`; equivalently the shifted family is `n1-n2=kq`, `|k|<=X/Q=H^2`. The ordinary large-sieve/BDH scale is exactly `QX`, so this asks for a genuine fixed-power sub-BDH theorem at super-long moduli. Current audited DFI/dispersion, determinant, divisor-correlation, delta/Kuznetsov, additive-combinatorial and semiprime-distribution results do not provide this interface. The statement is not impossible on diagonal grounds because G477 proves the self-diagonal is not a lower bound. Strategically, a direct signed near-primitive Gauss theorem before the positive moment remains a distinct alternative.

## Goldbach

**OPEN.** G494 gives an exact new coordinate and a sharper theorem target, but proves no fixed-power M2 variance saving and no Goldbach theorem.
