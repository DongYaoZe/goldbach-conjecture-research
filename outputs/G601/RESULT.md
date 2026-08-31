# G601 RESULT — primitive far core becomes a common-reciprocal shifted-level Kloosterman problem; no current spectral closure

Date: 2026-08-31  
Durable child: `goldbach-g601-260831`  
Logical session: `s_f2d37ad1a0becde5e752d5ca`

## Executive verdict

**STRUCTURAL POSITIVE / ANALYTIC NEGATIVE.**

G601 does not obtain a new unconditional I30 primitive-far-core deletion. It does, however, sharpen Route252/G582's sparse-quadratic-level obstruction into a cleaner spectral coordinate.

On the hostile-certified primitive face

\[
a=l_1m_1,\qquad b=l_2m_2,\qquad (a,b)=1,
\qquad |a-b|>P^{3/4-\eta},
\]

the Poisson kernel is

\[
\frac{P}{ab}
\sum_{|k|\ll P^{1+o(1)}}W_{a,b}(k)
S(-A,k\bar b;a)S(A,k\bar a;b),
\tag{G601.1}
\]

with the original balanced factorization coefficient

\[
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}
\]

still present. The starting packet is already a positive second moment, so no Möbius/kappa cancellation is credited after this point.

Put

\[
d=a-b,\qquad a=b+d.
\]

Then `(a,b)=1` implies `(d,b(b+d))=1`, and the opposite-factor inverses in (G601.1) can be removed exactly:

\[
\boxed{
S(-A,k\bar b;b+d)S(A,k\bar a;b)
=
S(A\bar d,k;b+d)S(A\bar d,k;b).
}
\tag{G601.2}
\]

Equivalently,

\[
\boxed{
S(Ad,k;b(b+d))
=
S(A\bar d,k;b)S(A\bar d,k;b+d).
}
\tag{G601.3}
\]

Thus the remaining obstruction is better viewed as a **shifted-level/two-level double-Kloosterman correlation** on the linked moduli

\[
\boxed{b,\quad b+d,}
\]

with one common reciprocal parameter `A\bar d`, rather than merely as a mysterious opposite-modulus inverse coupling.

The analytic deficit is unchanged: Route252/G582's natural second-moment size is `P^(3+o(1))`, while the sufficient target is `P^(11/4-delta+o(1))`. Only a fixed `P^(1/4+delta)` gain is missing.

No current theorem audited through 31 Aug 2026 supplies that gain while preserving the linked levels, material `k`, fixed numerator `A`, and original balanced factorization coefficients. In particular:

- Assing–Blomer–Li's cusp Kuznetsov machinery **does** accept either one factor of (G601.2) after fixing `(d,k)`, but not the product of the two shifted levels;
- the direct ABL-one-factor + Weil treatment is already too weak on the far `d` range;
- Blomer–Risager–Shparlinski average a full/smooth modulus interval, not the sparse quadratic levels `b(b+d)`;
- Pascadi and Blomer–Pascadi fixed/factorable-modulus results remain numerically weaker than the needed joint family gain in the actual singleton-difference / material-`k` geometry;
- Creech's 2025 quadratic-polynomial theorem puts the quadratic polynomial in the **Kloosterman arguments**, not the modulus, and additionally requires an irreducible nonsquare-discriminant geometry incompatible with `b(b+d)`;
- the Aug-2026 Milićević–Robinson–Shupe product theorem is for one fixed high prime-power modulus, not two varying shifted levels;
- delta-symbol, Poisson in `b`/`d`, and spectral-reciprocity routes expose plausible new transforms but do not currently yield a theorem-level saving.

Therefore

\[
\boxed{\text{I30 primitive far core remains OPEN.}}
\]

and Goldbach remains **OPEN**.

---

## 1. Exact primitive-far-core target

Route252/G582 gives, after reciprocity and Poisson in the transformed modulus, the complete identity

\[
S(-A,k\bar b;a)S(A,k\bar a;b)
=S(A(a-b),k;ab).
\tag{1.1}
\]

The primitive far sector has

\[
(a,b)=1,
\qquad
P^{3/4-\eta}<|a-b|\ll P,
\qquad
a,b=P^{1+o(1)},
\tag{1.2}
\]

and the original balanced factors satisfy

\[
l_i,m_i\asymp P^{1/2},
\qquad
(l_i,m_i)\le P^{1/8+o(1)}.
\tag{1.3}
\]

The exact unnormalized sufficient theorem is

\[
\boxed{
\begin{aligned}
&\sum_{P^{3/4-\eta}<|d|\ll P}
\sum_{|k|\ll P^{1+o(1)}}
\left|
\sum_{\substack{l_1,m_1,l_2,m_2\asymp P^{1/2}\\
 l_1m_1-l_2m_2=d\\
 (l_i,m_i)\le P^{1/8+o(1)}\\
 (l_1m_1,l_2m_2)=1}}
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}
W_{a,b}(k)\\
&\qquad\qquad\qquad\times
S(-A,k\bar b;a)S(A,k\bar a;b)
\right|
\ll P^{15/4-\delta+o(1)}.
\end{aligned}}
\tag{1.4}
\]

The natural unnormalized scale is `P^(4+o(1))`. Since `P/(ab)=P^(-1+o(1))`, (1.4) implies the inherited second-moment target

\[
P^{11/4-\delta+o(1)}.
\]

Hence only `P^(1/4+delta)` cancellation beyond the natural size is required.

---

## 2. New exact common-reciprocal identity

Let

\[
d=a-b,
\qquad a=b+d.
\]

From `(a,b)=1`,

\[
(d,b)=(d,b+d)=1.
\tag{2.1}
\]

Modulo `a=b+d`, one has `b\equiv-d`, so

\[
\bar b\equiv-\bar d\pmod{b+d}.
\]

Modulo `b`, one has `a\equiv d`, so

\[
\bar a\equiv\bar d\pmod b.
\]

Using the standard simultaneous sign reversal and Kloosterman scaling identities gives (G601.2). This was independently finite-checked on several coprime tuples; comparison with both the original product and `S(Ad,k;b(b+d))` agreed to numerical roundoff (`<4\cdot10^{-13}`).

The key conceptual change is

\[
\boxed{
\text{opposite-factor inverse coupling}
\quad\longrightarrow\quad
\text{common reciprocal }d\text{ on two shifted levels }b,b+d.
}
\tag{2.2}
\]

For fixed `(d,k)`, define schematically

\[
\mathcal C_{d,k}
=
\sum_{b\asymp P}^{\rm exact\ factorizations}
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{2.3}
\]

where `\Gamma` denotes the original uncompressed four-factor coefficient, not an arbitrary replacement sequence. Then the exact target is simply

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|
\ll P^{15/4-\delta+o(1)}.
}
\tag{2.4}
\]

This is equivalent to Route252/G582's target, not a stronger conjecture.

---

## 3. Quadratic-level geometry and a second exact coordinate

The CRT-compressed modulus is

\[
c_d(b)=b(b+d)=b^2+db.
\tag{3.1}
\]

For `b\asymp P`,

\[
c_d(b+1)-c_d(b)=2b+d+1\asymp P,
\tag{3.2}
\]

so only `P` selected moduli lie in a `P^2`-scale interval.

The selector is equivalent to the square condition

\[
\boxed{
4c+d^2=(2b+d)^2.
}
\tag{3.3}
\]

Thus the same hard family has two exact faces:

1. **quadratic sparse modulus:** `S(Ad,k;b(b+d))`;
2. **shifted levels:** `S(A\bar d,k;b)S(A\bar d,k;b+d)`.

The second form is more compatible with existing one-level Kuznetsov technology, but still requires a genuinely two-level theorem.

---

## 4. A useful energy target

Applying Cauchy only to the already-required outer absolute `(d,k)` sum gives

\[
\sum_{d,k}|\mathcal C_{d,k}|
\le P^{1+o(1)}
\left(\sum_{d,k}|\mathcal C_{d,k}|^2\right)^{1/2}.
\tag{4.1}
\]

Therefore the stronger energy estimate

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}
}
\tag{4.2}
\]

would suffice.

Pure Weil/trivial treatment is `P^(6+o(1))`, so (4.2) asks for a `P^(1/2+2delta)` energy gain. Importantly, the literal `b_1=b_2` diagonal after expanding the energy is only

\[
P^{5+o(1)}
\tag{4.3}
\]

at the raw divisor/Weil scale. Hence the diagonal itself lies below the sufficient threshold. The missing estimate is genuinely an **off-diagonal shifted-level four-Kloosterman correlation**.

G601 does not prove (4.2); it records it as a potentially better future trace-formula interface.

---

## 5. Assing–Blomer–Li: one factor is now a literal match

ABL's generalized Kuznetsov lemma controls sums of the form

\[
\sum_{(c,r)=1}\frac1c\sum_m\alpha_mF(m,c)
S(m\bar r,\pm n;sc)
\tag{5.1}
\]

with fixed `r,s,n`.

After the new normalization, one Kloosterman factor has the exact assignment

\[
r=d,\qquad s=1,\qquad n=k,\qquad m=A,\qquad c=b.
\tag{5.2}
\]

So it is no longer correct to say that ABL's cusp machinery cannot see the reciprocal geometry at all: **it sees one factor exactly**.

The obstruction is the second factor

\[
S(A\bar d,k;b+d),
\]

which is an oscillatory modulus-dependent coefficient. The printed theorem does not permit this as an arbitrary coefficient in `c`, and absorbing it into the smooth weight violates the derivative assumptions.

Even replacing the second factor by Weil is too weak uniformly. The ABL bound contains an unavoidable `\sqrt d` branch. Undoing its `1/c` normalization costs `P`, and Weil on the other Kloosterman factor costs `P^{1/2+o(1)}`. Thus this route contains a contribution of size

\[
P^{3/2+o(1)}\sqrt d.
\tag{5.3}
\]

On `d>P^{3/4-\eta}` this is at least

\[
P^{15/8-\eta/2+o(1)},
\]

already above the rough pointwise scale `P^(7/4-delta)` that would be needed to obtain (2.4) by summing `(d,k)`.

This is a theorem-interface/exponent no-go, not a lower bound for the actual correlation.

---

## 6. Why a generalized cusp does not combine the two levels

ABL's cusp `1/s` framework organizes allowable Kloosterman moduli through the automorphic level; in the relevant printed formulas they appear as `sc` or the corresponding cusp-modulus family.

Trying to encode the other factor by taking `s=b` would require the first Kloosterman modulus to carry `b` as a divisor. But the first modulus is `b+d`, and primitiveness gives

\[
(b,b+d)=1.
\]

Taking `s=1` handles one factor but leaves the other shifted modulus outside the same trace formula.

So the exact remaining obstruction is

\[
\boxed{
\text{one Kuznetsov formula does not simultaneously average two coprime levels separated by }d.
}
\]

---

## 7. New literature near-match: Creech's quadratic-polynomial theorem

Because G601's modulus is quadratic in `b`, Steven Creech's 2025 preprint was audited directly from its source.

Its main theorem concerns an **irreducible** integer-valued quadratic

\[
q(r)=Ar^2+Br+C
\]

inside Hecke eigenvalues. Petersson then produces Kloosterman sums

\[
S(|q(r_1)|,|q(r_2)|;c),
\tag{7.1}
\]

where the quadratic polynomial sits in the two **arguments** and the modulus `c` still ranges over an ordinary spectral progression.

G601 requires the reverse configuration

\[
S(Ad,k;q_d(b)),
\qquad q_d(b)=b(b+d),
\tag{7.2}
\]

with the quadratic polynomial in the **modulus**.

There are also direct printed-hypothesis failures for `q_d`:

- `q_d(x)=x(x+d)` is reducible;
- its discriminant is the perfect square `d^2`;
- the far range `d>P^(3/4-eta)` violates Creech's `B\ll X^(1/2)` condition at `X\asymp P`;
- `D=d^2` violates the printed `D\ll X` condition.

Hence Creech is an informative but negative near-match. It confirms that the missing object is specifically a **quadratic-modulus trace theorem**.

---

## 8. Other current theorem interfaces

### Blomer–Risager–Shparlinski

Their Kuznetsov theorem averages a full or ordinarily smoothly weighted interval of moduli. It has no printed bound uniform in the sparse selector

\[
1_{\{c=b(b+d)\}}.
\]

Replacing the sparse oscillatory sum by the whole modulus interval is not a legal positive enlargement. The exact selector varies on the integer scale rather than the dyadic scale assumed by standard smooth Kuznetsov weights.

**Verdict: no direct attachment.**

### Pascadi / Blomer–Pascadi

Current fixed/factorable-modulus results are powerful for individual composite moduli, but G582's exact substitutions show that in the actual one-material-argument geometry they are weaker than the direct Weil benchmark before the full family is restored. The new shifted-level identity does not create the missing cross-level average.

**Verdict: no far-core deletion.**

### Delta-symbol

The square identity

\[
y^2-d^2-4c=0
\]

allows an exact delta-symbol representation of the sparse selector. But the induced conductor/frequency family remains tied to `d`, material `k`, fixed `A`, and both balanced factorizations. No audited theorem turns this into the required quarter-power gain.

**Verdict: plausible research direction only.**

### Poisson in `b` or `d`

The two moduli `b,b+d` move simultaneously. Ordinary Poisson requires a fixed periodic modulus; completing to a common modulus recreates `b(b+d)`. Poisson in `d` similarly moves both the level and reciprocal `\bar d`.

**Verdict: algebraic cycle without a new two-level estimate.**

### Spectral reciprocity

No current reciprocity formula found accepts the linked product

\[
S(A\bar d,k;b)S(A\bar d,k;b+d)
\]

with both levels varying and the original physical factorization coefficient retained. Converting it into a standard automorphic moment is itself the missing step.

### Milićević–Robinson–Shupe 2026

The Aug-2026 result treats products of shifted Kloosterman sums at one fixed odd high prime-power modulus. G601 has two varying generally unrelated moduli `b,b+d`.

**Verdict: no direct attachment.**

---

## 9. Sharp successor theorem after G601

The cleanest literal successor is a **shifted-level/two-level Kuznetsov large-sieve estimate** proving (2.4), namely cancellation in

\[
S(A\bar d,k;b)S(A\bar d,k;b+d)
\]

jointly over the exact balanced factorizations, fixed far `d` family and material `k`, with any fixed gain exceeding `P^(1/4)` globally.

An alternative sufficient theorem is the global energy bound (4.2). Because its raw diagonal is already below the target, a future trace formula can focus on the off-diagonal four-Kloosterman correlation rather than first overcoming a diagonal wall.

This is sharper than the Route252 phrase “sparse quadratic-level Kuznetsov”: the same obstruction may now be described as

\[
\boxed{
\text{two comparable shifted levels }b,b+d\text{ with common reciprocal numerator }A\bar d.
}
\]

---

## 10. Classification

| Claim | G601 verdict |
|---|---|
| primitive far-core natural scale / missing `P^(1/4+delta)` | **inherited hostile-certified and rechecked** |
| `(d,b(b+d))=1` | **PROVED exact algebra** |
| common-reciprocal identities (G601.2–3) | **PROVED exact algebra; finite-checked** |
| quadratic-level spacing / square identity | **PROVED exact algebra** |
| energy target `P^(11/2-2delta)` is sufficient | **PROVED by Cauchy/exponent ledger** |
| raw `b_1=b_2` energy diagonal `P^(5+o(1))` | **scale calculation** |
| ABL accepts one normalized Kloosterman factor | **YES, literal mapping** |
| ABL controls both shifted levels together | **NO** |
| ABL + Weil reaches required saving | **NO** |
| one generalized cusp unifies the two primitive levels | **NO** |
| Creech quadratic-polynomial theorem attaches | **NO: argument/modulus role and hypotheses fail** |
| BRS full-modulus Kuznetsov attaches | **NO: sparse-selector mismatch** |
| Pascadi / Blomer–Pascadi close the packet | **NO** |
| delta-symbol supplies a proved far-core gain | **NO** |
| one-variable Poisson decouples the family | **NO** |
| existing spectral reciprocity closes the two-level product | **NONE FOUND** |
| Aug-2026 fixed-prime-power product theorem attaches | **NO** |
| unconditional primitive-far-core deletion | **NOT PROVED** |
| meaningful new structural advance | **YES: common-reciprocal shifted-level coordinate + off-diagonal energy target** |
| I30 / Goldbach | **OPEN** |

---

## 11. Safeguards and provenance

Detailed derivations and theorem-source audit are in `outputs/G601/TRACE.md`. Creech's primary source archive is stored under `outputs/G601/sources/` for reproducibility.

No fixed Goldbach-target average was introduced. No sparse oscillatory modulus set was enlarged by positivity. No Möbius/kappa cancellation was reused after the positive second-moment reduction. No Lean/lake command was run. No push was performed.

**Goldbach remains OPEN.**
