# G601 TRACE — I30 sparse quadratic-level / shifted-level double-Kloosterman spectral attack

Date: 2026-08-31
Durable child: `goldbach-g601-260831`
Logical session: `s_f2d37ad1a0becde5e752d5ca`

## 0. Protocol and source scope

Read directly before the audit:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G601.md`;
- `synthesis/PARENT_ROUTE_252_hostile_certified_I30_close_product_double_Kloosterman.md`;
- `outputs/G582/RESULT.md` (the exact primitive-far-core reduction underlying Route252);
- the relevant I30 numerator provenance in `synthesis/PARENT_ROUTE_241_hostile_certified_I30_large_cross_gcd_second_moment.md`.

The starting packet is already a **positive second moment**. No Möbius/kappa sign is credited after that point. The Goldbach target and inherited nonzero numerator `A` remain fixed and adversarial; Route241 permits

\[
0<|A|\le P^{2+o(1)}.
\]

No oscillatory sparse modulus family is enlarged by positivity.

Primary/current theorem interfaces audited independently:

1. Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, primary TeX `literature/assing_blomer_li_2005.13915.tex`, especially `thm-dr` and `lem5` (Kuznetsov at the cusp `1/s`).
2. Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445 / current 2026 publication source, especially the composite fixed-modulus theorem and modulus-average corollary. Primary TeX: `outputs/G584/sources/pascadi_2511.08445_main.tex`.
3. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (27 Jul 2026); current abstract and local primary TeX in `literature/blomer_pascadi_2607.24311/main.tex`.
4. Valentin Blomer, Morten S. Risager, Igor E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, arXiv:2411.17823v3 / JLMS 112 (2025), especially the full-modulus triple sum and second moment. Current arXiv record checked 31 Aug 2026.
5. Steven Creech, *Cancellation in Sums of Hecke Eigenvalues Over Quadratic Polynomials and Mass Equidistribution*, arXiv:2508.18666. Primary source downloaded independently to `outputs/G601/sources/creech_2508.18666.tar` and unpacked under `outputs/G601/sources/creech_src/`.
6. Djordje Milićević, Catherine Robinson, Chloe Shupe, *Sums of products of Kloosterman sums to prime power moduli*, arXiv:2608.21346 (21 Aug 2026), current arXiv abstract checked 31 Aug 2026.

Targeted current searches through 31 Aug 2026 found no printed theorem for the exact shifted-level product / quadratic-modulus family below. This is a literature-search conclusion, not an impossibility theorem.

No Lean/lake. No push. All G601 writes are under `outputs/G601`.

## 1. Exact Route252 primitive far core

On the compulsory primitive cross-gcd face put

\[
a=l_1m_1,\qquad b=l_2m_2,\qquad (a,b)=1,
\qquad a,b=P^{1+o(1)}.
\]

The inherited far condition is

\[
|a-b|>P^{3/4-\eta}
\tag{1.1}
\]

for fixed small `eta>0`, together with the balanced uncompressed factorizations and the internal-gcd guard

\[
(l_i,m_i)\le P^{1/8+o(1)}.
\]

After reciprocity and Poisson in the physical transformed modulus `C~P`, the nonzero-frequency kernel is

\[
\boxed{
\frac{P}{ab}\sum_{|k|\ll P^{1+o(1)}}W_{a,b}(k)
S(-A,k\bar b;a)S(A,k\bar a;b).
}
\tag{1.2}
\]

CRT gives

\[
S(-A,k\bar b;a)S(A,k\bar a;b)
=S(A(a-b),k;ab).
\tag{1.3}
\]

The coefficient remains literally

\[
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}};
\]

G601 never replaces the physical factorization family by free arbitrary coefficients when claiming a result.

The natural second-moment scale after the `P/(ab)=P^{-1+o(1)}` factor is

\[
P^{3+o(1)},
\]

while the inherited sufficient target is

\[
P^{11/4-\delta+o(1)}.
\]

Equivalently the unnormalized theorem target is the G582/Route252 bound

\[
\boxed{
\sum_d\sum_k\left|\sum_{a-b=d}^{\rm exact\ factorizations}
\alpha_{l_1}\beta_{m_1}\overline{\alpha_{l_2}\beta_{m_2}}
W_{a,b}(k)
S(-A,k\bar b;a)S(A,k\bar a;b)
\right|
\ll P^{15/4-\delta+o(1)}.
}
\tag{1.4}
\]

The natural unnormalized size is `P^(4+o(1))`; only a `P^(1/4+delta)` gain is missing.

## 2. New G601 algebra: fixed difference removes the opposite-factor inverse

Set

\[
d=a-b,\qquad a=b+d.
\]

Because `(a,b)=1`,

\[
(d,b)=1,\qquad(d,b+d)=1,\qquad(d,b(b+d))=1.
\tag{2.1}
\]

Modulo `a=b+d`, `b\equiv-d`, hence

\[
\bar b\equiv-\bar d\pmod a.
\]

Modulo `b`, `a\equiv d`, hence

\[
\bar a\equiv\bar d\pmod b.
\]

Using both simultaneous sign reversal

\[
S(-m,-n;c)=S(m,n;c)
\]

and the scaling identity

\[
S(m,n;c)=S(mr,n\bar r;c),\qquad(r,c)=1,
\]

we obtain the exact factor-by-factor identity

\[
\boxed{
S(-A,k\bar b;b+d)S(A,k\bar a;b)
=
S(A\bar d,k;b+d)S(A\bar d,k;b),
}
\tag{2.2}
\]

where each `\bar d` is taken modulo its displayed modulus. Consequently

\[
\boxed{
S(Ad,k;b(b+d))
=
S(A\bar d,k;b)S(A\bar d,k;b+d).
}
\tag{2.3}
\]

This was finite-checked on several coprime tuples against both the original CRT product and the single modulus `b(b+d)`; residuals were numerical roundoff (`<4e-13`).

### Interpretation

Route252 says “the two factors are cross-coupled through the opposite modulus.” G601 sharpens that statement after the **required fixed-d reorganization**:

\[
\boxed{
\text{the cross-coupling can be normalized to one common fixed reciprocal parameter }d,
}
\]

but the price is that the two Kloosterman moduli are the linked shifted pair

\[
\boxed{b,\ b+d.}
\tag{2.4}
\]

Thus the missing object is equivalently a **shifted-modulus double-Kloosterman correlation**. This is a genuine structural improvement, not an analytic saving.

For fixed `(d,k)` write schematically

\[
\mathcal C_{d,k}
=
\sum_{b\asymp P}^{\rm exact\ balanced\ factorizations}
\Gamma_{b+d,b}\,W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{2.5}
\]

where `Gamma` is notation for the original uncompressed four-factor coefficient, not a newly free sequence. The sufficient target remains

\[
\sum_{d,k}|\mathcal C_{d,k}|\ll P^{15/4-\delta+o(1)}.
\tag{2.6}
\]

## 3. Exact sparse-level geometry

The single-Kloosterman form has level

\[
c_d(b)=b(b+d)=b^2+db.
\tag{3.1}
\]

For fixed `d` and `b~P`,

\[
c_d(b+1)-c_d(b)=2b+d+1\asymp P,
\tag{3.2}
\]

so `P` physical moduli occupy an interval of length `P^2` at density `P^{-1}`.

There is an exact square-discriminant description:

\[
\boxed{4c+d^2=(2b+d)^2.}
\tag{3.3}
\]

A finite diagnostic at `P=1000` and `d=200,800,1500` returned 1001 levels, span `3.2e6,3.8e6,4.5e6`, minimum gaps `2201,2801,3501`, and verified (3.3) exactly.

Thus there are two equivalent spectral faces:

1. sparse quadratic **moduli** `c=b(b+d)`;
2. shifted comparable moduli `(b,b+d)` with common reciprocal numerator `A\bar d`.

The second face is the more useful G601 normalization.

## 4. A legal energy reformulation — but no theorem closes it

Applying Cauchy only to the already-required outer `d,k` absolute sum is legal:

\[
\sum_{d,k}|\mathcal C_{d,k}|
\le P^{1+o(1)}
\left(\sum_{d,k}|\mathcal C_{d,k}|^2\right)^{1/2}.
\tag{4.1}
\]

Therefore it is sufficient to prove the shifted-level fourth-moment/energy bound

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{4.2}
\]

Pure Weil gives only `P^(6+o(1))`, so (4.2) asks for a `P^(1/2+2delta)` energy saving. At the raw divisor-count scale the `b_1=b_2` diagonal of the expanded energy is only

\[
P^{5+o(1)},
\tag{4.3}
\]

including the `d,k,b` families and the four Weil factors. Hence the literal diagonal lies safely below (4.2); the missing estimate is an **off-diagonal shifted-level four-Kloosterman correlation**, not a diagonal obstruction.

This is useful theorem design, but G601 does not prove the off-diagonal bound.

## 5. Assing–Blomer–Li: the new common inverse is legal for ONE factor, not for the product

The common-inverse form (2.2) makes ABL much closer than the coarse Route252 wording suggests.

Their Lemma `lem5` bounds

\[
\sum_{(c,r)=1}\frac1c\sum_m\alpha_mF(m,c)
S(m\bar r,\pm n;sc)
\tag{5.1}
\]

with fixed `r,s,n`. For one factor of (2.2), the exact assignment is

\[
r=d,\qquad s=1,\qquad n=k,\qquad m=A,\qquad c=b.
\tag{5.2}
\]

Thus **one** shifted-level factor is literally in the ABL cusp/Kuznetsov geometry after fixing `d,k`.

However the second factor

\[
S(A\bar d,k;b+d)
\]

is an oscillatory `b`-dependent coefficient. The printed lemma permits a smooth `F(m,c)` and a coefficient sequence in `m`; it does not permit an arbitrary second Kloosterman factor depending on the modulus `c`. Absorbing it into `F` violates the derivative hypotheses; taking its absolute Weil bound destroys the needed correlation.

### Quantitative one-factor no-gain

Even granting primitive Weil for the discarded second factor, `lem5` cannot supply the missing quarter-power uniformly. With `C~P`, `r=d`, `s=1`, `n~P`, singleton `m=A` at scale `M~|A|`, and `Z=1`, the printed RHS contains the unavoidable term

\[
\sqrt r=\sqrt d.
\tag{5.3}
\]

The lemma has `1/c`; returning to an unweighted `b~P` sum costs `P`. Weil on the second modulus costs another `P^{1/2+o(1)}`. Therefore this direct one-factor insertion has a branch of size

\[
P^{3/2+o(1)}\sqrt d.
\tag{5.4}
\]

On the far sector `d>P^{3/4-eta}`, this is at least the exponent

\[
P^{15/8-\eta/2+o(1)},
\tag{5.5}
\]

whereas a uniform pointwise `(d,k)` route would need roughly `P^(7/4-delta)` to imply (2.6). Thus ABL+Weil does not certify the desired gain even before the potentially large `A`-dependent terms are counted.

This is a theorem-substitution no-go, not a lower bound on the actual sum.

### Why the `1/s` cusp does not magically encode both levels

ABL's generalized cusp machinery ultimately uses cusp `1/s` and allowable Kloosterman moduli organized by the level, for example `sc` in `lem5`. Trying to set `s=b` to absorb the opposite modulus would force the Kloosterman modulus to be divisible by `b`, while the first primitive modulus is `a=b+d` with `(a,b)=1`. Setting `s=1` is legal only for one factor and leaves the second shifted modulus outside the trace formula.

So the exact failure point is not “Kuznetsov never sees inverses”; it is **one trace formula does not simultaneously see two coprime shifted levels**.

## 6. Creech 2025: highly relevant title, wrong slot in the Kloosterman sum

Creech's current preprint was independently downloaded because it is the closest search hit involving quadratic polynomials and Kloosterman cancellation.

Its main theorem assumes an **irreducible** integer-valued quadratic

\[
q(r)=Ar^2+Br+C
\]

with coefficient/discriminant restrictions including

\[
A\ll X^{\epsilon_0},\qquad B\ll X^{1/2},\qquad C\ll X^{1-\epsilon_0},
\qquad D=B^2-4AC\ll X.
\tag{6.1}
\]

The theorem averages squares of Hecke-eigenvalue sums `lambda_f(|q(r)|)` over weights/forms. In the proof, Petersson produces Kloosterman sums of the shape

\[
\boxed{S(|q(r_1)|,|q(r_2)|;c),}
\tag{6.2}
\]

with the modulus `c` still running over a full spectral progression.

G601 needs the exact reverse role:

\[
\boxed{S(Ad,k;q_d(b)),\qquad q_d(b)=b(b+d).}
\tag{6.3}
\]

So Creech proves cancellation for **quadratic Kloosterman arguments**, not quadratic Kloosterman moduli.

There are also literal hypothesis failures if one tries to identify `q=q_d` anyway:

- `q_d(x)=x(x+d)` is reducible;
- its discriminant is `d^2`, a perfect square;
- on the far sector `d>P^(3/4-eta)`, `B=d` is far larger than the printed `X^(1/2)` range for `X~P`;
- `D=d^2` is far larger than the printed `D<<X` range.

Thus Creech is a **sharp near-match/no-match certificate**, not a positive attachment. It also clarifies the correct name of the missing object: a quadratic-**modulus** trace theorem, not merely a theorem “involving a quadratic polynomial.”

## 7. BRS full-modulus Kuznetsov and the selector problem

Blomer–Risager–Shparlinski prove a strong triple sum over a **complete modulus interval** and a corresponding second moment. Their current arXiv v3 record is dated 21 Aug 2025; there is no Aug-2026 revision to import.

Their smooth-modulus version is especially strong, but the smoothing is a normal low-bandwidth weight on the full `c` interval. G601 has the exact selector

\[
1_{\{c=b(b+d):b\asymp P\}}.
\]

Replacing it by all `c~P^2` is not a valid positive enlargement of an oscillatory sum. An exact smooth bump interpolation of the integer selector would have to resolve unselected integers adjacent to selected levels, so it is not a standard `W(c/P^2)` Kuznetsov weight; the derivatives live on microscopic rather than dyadic scale. No printed BRS bound with that selector dependence is available.

Identity (3.3) suggests detecting the selector by a square condition instead, but that requires a new arithmetic transform; BRS does not supply it.

**BRS verdict: no direct attachment.**

## 8. Pascadi / Blomer–Pascadi factorable-modulus inputs

The factorization

\[
c=b(b+d)
\]

is exactly the kind of comparable composite factorization that makes current fixed-modulus Kloosterman theorems attractive. G582 already performs the literal exponent substitutions:

- Pascadi's strongest fixed-composite-modulus theorem in the actual singleton-difference / `k`-interval geometry gives `P^(7/3+o(1))` at fixed `c`, worse than direct Weil `P^(2+o(1))`;
- Blomer–Pascadi 2026 gives `P^(39/16+o(1))` in the same actual fixed-`c` geometry, also worse than Weil;
- Pascadi's modulus-average corollary is structurally legal after fixing one `P`-sized common divisor, but even a gifted short support specialization gives `P^(17/6+o(1))` after the Poisson factor, again worse than the direct fixed-side estimate.

The new common-inverse representation (2.2) does not improve those exponents: each individual modulus is now `~P`, but the second shifted Kloosterman remains an oscillatory modulus-dependent coefficient and the existing bilinear theorems do not estimate their product across the shift.

**Factorable-modulus verdict: no certified far-core saving.**

## 9. Delta-symbol / square-discriminant detection

Equation (3.3)

\[
4c+d^2=y^2,\qquad y=2b+d
\]

shows a possible alternative to an explicit sparse selector. One may introduce a delta symbol for

\[
y^2-d^2-4c=0.
\tag{9.1}
\]

At scale `c~P^2`, the natural delta conductor is itself polynomial (`~P` in the standard square-root conductor regime). The resulting transform introduces a new modulus/frequency family that must remain coupled to:

- `d` in the Kloosterman numerator;
- the material dual `k~P`;
- both balanced factorizations of `b` and `b+d`;
- the fixed adversarial `A`.

No audited delta-symbol theorem returns a net `P^(1/4+delta)` gain for this exact packet. The available two-dimensional delta-symbol literature is designed for systems/intersections of quadratic equations and is not a black box for the linked Kloosterman kernel (6.3).

**Status: plausible research direction, no theorem-level attachment.**

## 10. Poisson in b or d cycles back to the same coupled object

After (2.2), varying `b` changes both moduli `b` and `b+d`. Therefore the summand is not periodic modulo one fixed modulus in `b`; an ordinary Poisson completion cannot be applied without first introducing a common modulus/lcm. The common modulus is precisely

\[
b(b+d),
\]

which recreates (2.3).

Likewise, Poisson in `d` changes the second modulus `b+d` and the reciprocal parameter `\bar d`. Completing it again introduces a product/lcm comparable to the original quadratic level.

So direct one-variable Poisson is an algebraic cycle unless accompanied by a genuinely new two-level spectral estimate.

## 11. Spectral reciprocity and the exact two-level theorem deficit

Current spectral reciprocity formulas concern structured automorphic spectral moments with independently organized level/conductor parameters and Hecke coefficients. G601 first needs a trace formula for

\[
S(A\bar d,k;b)S(A\bar d,k;b+d)
\tag{11.1}
\]

with both levels varying and linked by the same additive difference. Converting (11.1) into a standard automorphic moment is itself the missing trace-formula step; no existing reciprocity identity found in the audit performs it for arbitrary physical factorization coefficients.

The cleanest name for the missing input is therefore:

\[
\boxed{\text{a shifted-level / two-level Kuznetsov large-sieve theorem}.}
\]

It must preserve the common reciprocal parameter `d`, the same material `k`, the fixed numerator `A`, and the original balanced factorization arrays.

## 12. Very recent Aug-2026 Kloosterman-product result

Milićević–Robinson–Shupe, arXiv:2608.21346 (21 Aug 2026), prove strong complete bounds for products of additively shifted Kloosterman sums to one **fixed odd high prime-power modulus** `q=p^n`, with generic savings about `q^{-1/ceil(k/2)}`.

G601 instead has two varying comparable moduli `b` and `b+d`, or their varying product `b(b+d)`, generally with unrelated prime factorizations. The source does not average such moduli and does not provide a shifted-level trace formula.

**Newest-source verdict: no direct attachment.**

## 13. Sharp successor formulations after G601

### Target A — literal shifted-level L1 theorem

Using (2.2), the Route252/G582 theorem target can be rewritten without opposite-factor inverses:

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
\alpha_{l_1}\beta_{m_1}\overline{\alpha_{l_2}\beta_{m_2}}
W_{a,b}(k)\\
&\qquad\qquad\qquad\times
S(A\bar d,k;b+d)S(A\bar d,k;b)
\right|
\ll P^{15/4-\delta+o(1)}.
\end{aligned}}
\tag{13.1}
\]

Here `a=l_1m_1=b+d`, `b=l_2m_2`, and each inverse `\bar d` is modulo the corresponding displayed modulus. This is exactly equivalent to the G582 target, not a stronger conjecture.

### Target B — weaker-looking global energy theorem

By (4.1), it suffices to prove

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{13.2}
\]

The raw diagonal is only `P^(5+o(1))`; hence (13.2) asks specifically for an off-diagonal spectral gain before positive energy grows to the trivial `P^6` level.

This formulation may be more suitable for a future two-level trace formula because it turns the required `P^(1/4+delta)` L1 saving into only a `P^(1/2+2delta)` improvement over the trivial global shifted-level energy.

Neither (13.1) nor (13.2) is proved here.

## 14. Classification

| Statement | G601 status |
|---|---|
| Route252/G582 primitive far-core normalization and `P^(1/4+delta)` deficit | **inherited hostile-certified / rechecked** |
| `(d,b(b+d))=1` on primitive face | **proved exact algebra** |
| common-reciprocal identity (2.2)/(2.3) | **proved exact algebra + finite diagnostic** |
| quadratic-level spacing and square-discriminant identity (3.2)/(3.3) | **proved exact algebra** |
| global Cauchy energy sufficient condition (4.2) | **proved inequality/exponent ledger** |
| raw energy diagonal `P^(5+o(1))` | **divisor/Weil scale calculation** |
| ABL `lem5` accepts one factor after fixed-d normalization | **YES, literal theorem mapping** |
| ABL controls the two shifted factors jointly | **NO** |
| ABL + Weil yields required quarter-power | **NO; printed `sqrt(d)` branch is already too large on far sector** |
| generalized cusp `1/s` makes the two coprime shifted levels one trace family | **NO; allowable modulus structure fails** |
| Creech quadratic-polynomial theorem applies | **NO: quadratic is in argument not modulus; reducible/square-discriminant and coefficient ranges also fail** |
| BRS full-modulus theorem accepts exact quadratic selector | **NO** |
| Pascadi / Blomer–Pascadi current theorems close the shifted-level product | **NO** |
| delta-symbol gives a proved nonempty far-core deletion | **NO; research direction only** |
| Poisson in b/d decouples levels for free | **NO; cycles back to product level** |
| current spectral reciprocity gives a two-level identity | **none found** |
| Milićević–Robinson–Shupe 2026 prime-power product theorem attaches | **NO** |
| new unconditional I30 primitive far-core deletion | **NOT PROVED** |
| meaningful advance | **YES: exact common-reciprocal shifted-level coordinate + energy target** |
| I30 / Goldbach | **OPEN** |

## 15. Source provenance

Primary URLs checked/current through 31 Aug 2026:

- https://arxiv.org/abs/2607.24311
- https://arxiv.org/abs/2511.08445
- https://arxiv.org/abs/2411.17823
- https://arxiv.org/abs/2508.18666
- https://arxiv.org/abs/2608.21346

Creech source archive is preserved locally under G601 for theorem auditing. Finite computations are diagnostics only and are not evidence for the asymptotic analytic estimate.

No Lean/lake. No push. Goldbach remains OPEN.

## 16. Completion hash

RESULT.md SHA-256: `37f25a11900b7c76b90c7a6b22131fe00900a03494dc773128972ef2f7c14dac`
Secret scan: PASS. Scope validation: PASS.

