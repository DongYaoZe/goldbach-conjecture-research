# G633 — Direct I30 shifted-level two-Kuznetsov / split relative-trace audit

Date: 2026-08-31

## Verdict

**NEW EXACT SPLIT-SELECTOR REDUCTION + NEGATIVE CERTIFICATE FOR CURRENT BLACK-BOX TWO-KUZNETSOV / REAL-QUADRATIC ATTACHMENTS. THE BESPOKE RELATIVE-TRACE ESTIMATE ITSELF IS NOT PROVED. I30 REMAINS OPEN. GOLDBACH REMAINS OPEN.**

G633 independently rechecked the Route252/G616 hard packet and then pushed the proposed two-level spectral route one structural step further. The useful new conclusion is that the sparse quadratic selector is not a genuine real-quadratic norm family: it is a **split quadratic norm / split-torus** family. This identifies the correct relative-trace geometry and rules out several tempting but wrong spectral shortcuts.

No source-legal theorem currently located supplies the required saving slightly beyond `P^(1/4)` while retaining both balanced product factorizations.

---

## 1. Certified starting packet rechecked

On the primitive far I30 core write

\[
a=l_1m_1,\qquad b=l_2m_2,\qquad d=a-b,
\]

with

\[
l_i,m_i\asymp P^{1/2},\qquad a,b\asymp P,\qquad (a,b)=1,
\]

and keep the original coefficient

\[
\alpha_{l_1}\beta_{m_1}\overline{\alpha_{l_2}\beta_{m_2}}.
\]

The inherited elementary deletions allow the decisive theorem to be restricted to

\[
|d|>P^{3/4-\eta},\qquad |k|>P^{3/4-\eta},
\]

with the Route252 internal-gcd restriction and the G616 material-gcd trims

\[
(A,a)(A,b)\le P^{1/4+o(1)},\qquad (A,k)\le P^{1/4+o(1)}.
\]

The normalized completed kernel is

\[
\frac{P}{ab}\sum_k W_{a,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b).
\tag{1.1}
\]

The natural normalized hard-family size is `P^(3+o(1))`; the sufficient target is

\[
P^{11/4-\delta+o(1)},
\]

so only a gain `P^(1/4+delta)` is missing.

The same-`b` diagonal in the trace-formula-friendly energy is `P^(5+o(1))`, below the sufficient energy target

\[
P^{11/2-2\delta+o(1)}
\]

for any fixed small `delta<1/4`. Thus the diagonal is not the obstruction.

The exact common-reciprocal identity was independently checked. Since `(a,b)=1` and `d=a-b`, one has `(d,ab)=1` and

\[
\boxed{
S(A\bar d,k;b)S(A\bar d,k;b+d)
=S(Ad,k;b(b+d)).
}
\tag{1.2}
\]

`checker.py` verified (1.2), together with the selector identities below, in 15043 finite test cases. These computations are diagnostics, not asymptotic evidence.

---

## 2. New exact split-selector lemma

Put

\[
c=b(b+d),\qquad x=2b+d.
\]

Then identically

\[
\boxed{x^2=d^2+4c.}
\tag{2.1}
\]

Equivalently, the sparse modulus family `c=b(b+d)` is exactly the family for which `d^2+4c` is a square with the required parity/range condition.

More structurally, regard

\[
(b,b+d)\in \mathbf Q\times\mathbf Q.
\]

Its split quadratic trace and norm are

\[
\operatorname{Tr}(b,b+d)=2b+d=x,
\qquad
\operatorname{Nm}(b,b+d)=b(b+d)=c,
\]

and its quadratic discriminant is

\[
\operatorname{Tr}^2-4\operatorname{Nm}=d^2.
\tag{2.2}
\]

Thus the selector is a **split quadratic algebra** (`Q x Q`) norm family. Its discriminant is always a perfect square. It is not the nonsplit positive-discriminant geometry of a real quadratic field.

For fixed legal `d`, the map `b -> b(b+d)` is injective on the positive dyadic packet because its derivative/difference has size `b+(b+d)\asymp P`. Hence the selector contains only `P^(1+o(1))` moduli inside a natural `c\asymp P^2` interval of length `P^(2+o(1))`. Replacing it by a full modulus interval through positivity is therefore both logically invalid for an oscillatory sum and quantitatively destructive.

This split observation rules out the most tempting quadratic-field shortcut:

- real-quadratic/Hilbert Kloosterman trace formulae are built from a nonsplit real quadratic algebra/field;
- positive-discriminant quadratic-root Weyl-sum theorems such as Ngo's 2024 theorem assume an irreducible quadratic polynomial, whereas the relevant split polynomial has square discriminant and factors;
- the relation (2.1) can be encoded by a unary-theta square coefficient, but after this encoding the Kloosterman modulus is `(x^2-d^2)/4` and the balanced coefficient is attached separately to `(x-d)/2` and `(x+d)/2`; no located half-integral-weight theorem accepts that full coupled packet.

So a correct relative trace formula, if one exists, must be a **split / product-group construction**, not a Hilbert-real-quadratic substitution.

---

## 3. What delta + two Kuznetsov actually has to transform

Retain the balanced factors and write

\[
a=s_1c_1,\qquad b=s_2c_2,
\qquad s_i,c_i\asymp P^{1/2}.
\]

The additive relation is

\[
s_1c_1-s_2c_2=d.
\tag{3.1}
\]

The DFI delta symbol quoted in the Assing--Blomer--Li primary source gives, for a quantity of size `T\asymp P`, auxiliary moduli

\[
q\ll P^{1/2+o(1)}
\]

and inserts the common phase

\[
e_q\!\big(r(s_1c_1-s_2c_2-d)\big).
\]

After the routine Fourier separation of the smooth delta weight, the two geometric sides that a literal double Kuznetsov would have to handle have the shape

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
\tag{3.2}
\]

Here `alpha^-`, `beta^-` denote the conjugate-side arrays, and all inherited primitive/gcd/localizer restrictions remain in force.

This is a sharper interface than merely saying “apply two Kuznetsov formulae”. There are **three simultaneous nonstandard features**:

1. the Kloosterman modulus is the balanced product `sc`, and both factors carry independent divisor-bounded coefficient arrays;
2. the delta detector produces the arithmetic, nonseparable twist `e_q(rsc)` with `q` as large as `P^(1/2+o(1))`;
3. the two transforms have to remain correlated through the same `q,r,d,k`, rather than be bounded separately.

A theorem controlling (3.2) only after compressing `alpha_s beta_c` into an arbitrary modulus coefficient loses the only remaining balanced structure. A theorem controlling the two signs separately and then taking absolute values likewise loses the desired cross-level correlation.

---

## 4. Why the closest current Kuznetsov inputs do not close (3.2)

### 4.1 Assing--Blomer--Li

Their primary `thm-dr` genuinely handles one Kuznetsov/spectral-large-sieve family with cusp/progression parameters. It allows an arbitrary coefficient `b_{n,r,s}`, but the modulus cofactor `c` is carried by a **smooth** weight satisfying derivative bounds. The arbitrary balanced coefficient on the second modulus factor in (3.2) is not such a smooth weight.

Moreover, turning `e_q(rsc)` into residue classes in `c` creates an arithmetic-progression problem whose printed theorem has an outside `q^(3/2)` cost even before the remaining spectral-size factors are estimated. At the top DFI range `q\asymp P^(1/2)`, this displayed prefactor is already `P^(3/4)`; the theorem statement alone therefore gives no uniform quarter-power saving after literal residue splitting. Any successful use would have to recover that loss through new joint orthogonality across the two spectral sides, which is not part of the black-box theorem. This does not prove that a new joint transform is impossible; it rules out the literal existing theorem attachment.

### 4.2 Blomer--Pascadi 2026

Their primary theorem is a fixed-modulus bilinear Kloosterman theorem. Its quadratic character is produced from the **internal** discriminant `Tr(g)^2-4` of an `SL_2(Z/cZ)` word at fixed `c`. It does not turn the external sparse selector

\[
d^2+4c=\square
\]

into a free averaging variable, and it does not average over the moving moduli `c=b(b+d)` with the original balanced coefficients.

### 4.3 Ordinary / adelic relative trace formula

Knightly--Li's Kuznetsov relative trace formula on `GL_2/Q` is a one-`GL_2` trace formula with fixed local test data, two Fourier coefficients, and a Hecke insertion. It is important conceptual evidence that Kuznetsov can be organized as a relative trace formula, but it does not provide the required diagonal coupling of **two moving shifted levels** with (3.1), (3.2), and the sparse split selector.

### 4.4 Real-quadratic / modular-root spectral formulae

The square-discriminant identity (2.2) is decisive: the relevant quadratic algebra is split. Real-quadratic Kloosterman spectral formulae and the positive-discriminant irreducible quadratic-root literature therefore have the wrong orbit geometry. They cannot be invoked by simply calling `b(b+d)` a quadratic norm.

---

## 5. Exact off-diagonal object and shortest missing estimate

Define, on the fully trimmed packet,

\[
\mathcal C_{d,k}
=
\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{5.1}
\]

where

\[
\Gamma_{b+d,b}
=
\sum_{\substack{l_1m_1=b+d\\l_2m_2=b}}
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}
\tag{5.2}
\]

with the inherited internal-gcd constraints.

Expanding the energy gives the exact off-diagonal geometric object

\[
\begin{aligned}
\mathfrak E_{\rm off}
=
\sum_{d,k}
\sum_{\substack{b_1\ne b_2}}
&\Gamma_{b_1+d,b_1}\overline{\Gamma_{b_2+d,b_2}}
W_{b_1+d,b_1}(k)\overline{W_{b_2+d,b_2}(k)}\\
&\times
S(A\bar d,k;b_1+d)S(A\bar d,k;b_1)
\overline{S(A\bar d,k;b_2+d)S(A\bar d,k;b_2)}.
\end{aligned}
\tag{5.3}
\]

The same-`b` part is already `P^(5+o(1))`; hence the **shortest sufficient new estimate** is simply

\[
\boxed{
\mathfrak E_{\rm off}
\ll P^{11/2-2\delta+o(1)}
}
\tag{5.4}
\]

for some fixed `delta>0`, uniformly in the legal fixed adversarial numerator and localizers.

What a genuine split relative trace formula would do is convert (5.3), or equivalently the paired delta blocks (3.2), into a correlation of two Kuznetsov spectra with a common delta modulus and common `(d,k)`. The missing spectral input is therefore not an individual spectral large sieve. It is a **two-spectrum shifted-convolution/large-sieve estimate** that preserves the balanced factors and gains `P^(1/2+2delta)` on the raw energy `P^(6+o(1))`.

A useful theorem-design statement is:

> **Split shifted-level relative-trace target.** Construct a product-`GL_2` / two-Kuznetsov transform for the paired blocks (3.2), with the common `q,r,d,k` left coupled, and prove that its off-diagonal spectral side is bounded by (5.4). The theorem must accept divisor-bounded independent arrays on both factors of each modulus `s_i c_i`; it may not replace the selector by all `c\asymp P^2`, and it may not spend coefficient signs after the positive second moment.

This is strictly sharper than the older statement “prove a two-Kuznetsov estimate”: it identifies the split orbit, the delta conductor, the bilinear modulus twist, and the exact off-diagonal norm to beat.

---

## 6. Classification

| Claim | G633 classification |
|---|---|
| Route252 far primitive double-Kloosterman packet | **rechecked project input** |
| common-reciprocal / CRT identity (1.2) | **PROVED exact algebra; finite diagnostic passed** |
| `c=b(b+d)` iff `d^2+4c` is the corresponding square | **PROVED exact algebra** |
| selector is split quadratic norm with discriminant `d^2` | **PROVED exact algebraic reinterpretation** |
| real-quadratic/Hilbert trace formula directly models selector | **NO: wrong nonsplit geometry** |
| Ngo positive-discriminant irreducible quadratic-root theorem directly models selector | **NO: relevant polynomial is split/reducible** |
| DFI delta creates `q<=P^(1/2+o(1))` and paired twist `e_q(±rsc)` | **PROVED standard reduction from inspected primary delta lemma** |
| current ABL black-box theorem handles both balanced cofactor arrays plus paired delta twist | **NO** |
| current Blomer--Pascadi fixed-modulus quadratic-character theorem handles external selector | **NO** |
| ordinary one-GL2 relative trace formula closes the paired moving levels | **NO LOCATED THEOREM** |
| same-`b` energy diagonal is the obstruction | **NO: subcritical** |
| off-diagonal estimate (5.4) | **OPEN / shortest sufficient missing estimate** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 7. Source status

Primary/project files directly inspected are hashed in `SOURCE_MANIFEST.txt`. In particular:

- Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, primary TeX, especially the DFI delta lemma and `thm-dr`;
- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, primary TeX, especially the fixed-modulus bilinear theorem and the internal `Tr(g)^2-4` quadratic-character mechanism;
- Route252, Route269, Route283, and G616 project reductions.

Additional literature was searched only for **negative/interface comparison**, not used to prove a positive bound: Knightly--Li (adelic Kuznetsov relative trace formula, arXiv:1202.0189), Ngo (positive-discriminant roots of irreducible quadratics, BLMS 2024 / arXiv:2107.13301), and recent work on Kloosterman sums over special integer sets. None supplies (5.4) in the split shifted-level geometry.

No withdrawn/corrected theorem is used positively. No Lean/lake was run. No push was performed.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

### Independent trim check note

The G616 trims used above were rederived inside G633 rather than imported blindly: a fixed `k` costs `P^(2+o(1))` after normalization; exact numerator-gcd layer `H=(A,a)(A,b)` costs `P^(3+o(1))/H`; frequencies with `(A,k)>=T` have cardinality `P^(1+o(1))/T`; and one fixed `d` costs `P^(2+o(1))`. These give the stated `P^(3/4-eta)` sparse deletions and `P^(1/4+eta)` gcd thresholds without spending a physical sign.

