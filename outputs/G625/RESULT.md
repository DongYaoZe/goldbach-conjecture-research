# G625 RESULT — hostile audit of G616 I30 shifted two-level theorem target

**Status:** adversarial audit completed.  
**Verdict:** **G616 theorem target survives, with two wording corrections.**  
**I30:** **OPEN.**  
**Goldbach:** **OPEN.**

This audit independently rechecked the arithmetic powers, gcd averages, same-`b` energy diagonal, and every cited modern theorem interface behind G616 / Routes252–269–283. No whole-route closure is claimed.

## 1. Exact surviving geometry

On the inherited primitive cross-gcd face,

\[
a=l_1m_1\asymp P,\qquad b=l_2m_2\asymp P,\qquad (a,b)=1,
\]

with balanced `l_i,m_i\asymp P^{1/2}` and divisor-subpower factorization multiplicity. Put `d=a-b`. The exact CRT identity is

\[
S(-A,k\bar b;a)S(A,k\bar a;b)=S(Ad,k;ab).
\]

The original uncompressed coefficient

\[
\alpha_{l_1}\beta_{m_1}\overline{\alpha_{l_2}\beta_{m_2}}
\]

must be retained. Since the route has already passed through a positive second moment, no Möbius/kappa sign may be re-used afterward.

The completion factor is

\[
\frac{P}{ab}=P^{-1+o(1)}.
\]

The primitive far-core has natural normalized size `P^{3+o(1)}`. The inherited sufficient target is

\[
P^{11/4-\delta+o(1)},
\]

so the missing family gain is exactly `P^{1/4+\delta-o(1)}`.

## 2. Hostile arithmetic audit: all critical powers survive

### Sparse frequencies

For a frequency set `\mathcal K`, product Weil, `P^2` product-value pairs and the `P^{-1}` completion factor give

\[
\mathcal M_{\mathcal K}\ll P^{2+o(1)}|\mathcal K|.
\]

Thus

\[
|\mathcal K|\le P^{3/4-\eta}
\Longrightarrow
\mathcal M_{\mathcal K}\ll P^{11/4-\eta+o(1)}.
\]

The exponent `2+3/4=11/4` is correct.

The gcd average used here also survives the hidden floor term. For `D=(A,k)`,

\[
\sum_{a\asymp P}(D,a)^{1/2}
\ll
P\sigma_{-1/2}(D)
+
\sum_{\substack{e\mid D\\e\le2P}}e^{1/2}
\ll P^{1+o(1)}.
\]

The second term is the accumulated `+1` from `\#\{a:e\mid a\}\ll P/e+1`; it is only `P^{1/2+o(1)}` and is harmless.

For `T=P^{1/4+\eta}`,

\[
\#\{k\ll P:(A,k)\ge T\}
\le
\sum_{\substack{t\mid A\\t\ge T}}(P/t+1)
\ll P^{3/4-\eta+o(1)}.
\]

Again the `+1` sum contributes only `\tau(A)=P^{o(1)}`.

### Sparse shifts

For fixed `d`, the relation `a=b+d` leaves `P^{1+o(1)}` product pairs. The full `k` family, product Weil and completion give

\[
\mathcal M_d\ll P^{2+o(1)}.
\]

Hence any exceptional `d` set of cardinality at most `P^{3/4-\eta}` is `P^{11/4-\eta+o(1)}`. This is a cardinality deletion, not a stronger magnitude threshold.

### Numerator-gcd layers

Set

\[
h_a=(A,a),\quad h_b=(A,b),\quad H=h_ah_b.
\]

Primitive `(a,b)=1` gives `(h_a,h_b)=1`. Separate Weil yields

\[
|S_1S_2|\ll P^{1+o(1)}\sqrt{(k,H)}.
\]

The exact gcd sum is bounded by

\[
\sum_{k\le P}\sqrt{(k,H)}
\le
P\sigma_{-1/2}(H)+\sigma_{1/2}(H)
\ll P^{1+o(1)},
\]

because `H\le P^{2+o(1)}`. The second term is precisely the floor-count boundary contribution; it is not being dropped.

An exact `(h_a,h_b)` layer contains

\[
\ll(P/h_a+1)(P/h_b+1)\ll P^{2+o(1)}/H
\]

pairs on a nonempty dyadic range. Therefore the normalized layer cost is

\[
\frac{P^2}{H}\times P\times P\times P^{-1}
=P^{3+o(1)}/H.
\]

Thus `H\ge P^{1/4+\eta}` is target-small. The critical equality

\[
3-1/4=11/4
\]

is correct.

**Arithmetic verdict:** no failed exponent and no hidden `+1` loss was found.

## 3. Exact missing L1 / L2 theorem

Define, on the trimmed hard region and with all original factorization/local conditions retained,

\[
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b).
\]

The surviving region may impose

\[
|d|,|k|>P^{3/4-\eta},
\]

\[
(A,b)(A,b+d)\le P^{1/4+o(1)},
\qquad
(A,k)\le P^{1/4+o(1)},
\]

plus the inherited primitive cross-gcd, balanced-factorization and internal-gcd restrictions.

A **minimal sufficient L1 theorem at the current normalization** is

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|
\ll P^{15/4-\delta+o(1)}.
}
\]

Multiplying by the outer completion factor `P^{-1+o(1)}` gives the required `P^{11/4-\delta+o(1)}` I30 component bound.

A stronger sufficient energy theorem is

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}.
}
\]

Indeed there are `P^{2+o(1)}` pairs `(d,k)`, so Cauchy gives L1 at most `P^{1+o(1)}` times the square root of this energy.

Natural energy is `P^{6+o(1)}`; therefore the L2 theorem asks for a half-power saving at `\delta=0` and `P^{1/2+2\delta}` in general.

Via CRT, one may equivalently write the oscillatory kernel as

\[
S(Ad,k;b(b+d)),
\]

but any theorem used here must still retain the sparse quadratic level `b(b+d)`, the additive shift relation, the common frequency `k`, and the original balanced coefficient. A full smooth modulus average is not automatically a substitute.

## 4. Same-`b` diagonal: genuinely harmless, but only in energy

This is the main wording correction to G616.

There is **no separate same-`b` diagonal in the unsquared L1 correlation or the CRT-collapsed one-Kloosterman sum**. The object appears only after expanding

\[
|\mathcal C_{d,k}|^2
\]

with two variables `b_1,b_2` and taking `b_1=b_2`.

On that energy diagonal:

- `(d,k,b)` supplies `P^{3+o(1)}` choices;
- squaring a product of two Weil-size Kloosterman sums costs `P^{2+o(1)}`;
- inherited coefficient/factorization multiplicity is only subpower.

Hence

\[
\boxed{
\mathcal E_{b_1=b_2}\ll P^{5+o(1)}.
}
\]

The sufficient energy target is `P^{11/2-2\delta+o(1)}`. Therefore the diagonal is below target iff

\[
\boxed{\delta<1/4}.
\]

For the intended small fixed `\delta`, the same-`b` energy diagonal is genuinely harmless. The precise statement should be: **“the energy same-`b` diagonal is harmless for `\delta<1/4`.”**

## 5. Primary-source audit: shape mismatch versus weak numerics

The central hostile distinction is that not all failed attachments fail for the same reason.

| Source / method | Direct source finding | Classification for I30 |
|---|---|---|
| Assing–Blomer–Li | `thm-dr` is a one-family Kloosterman-fraction/Kuznetsov estimate with congruence level `q` and explicit outside `q^{3/2}` | **Shape mismatch** for literal two-level use; one-level guidance |
| literal two Kuznetsov formulas | Standard formulas do not directly preserve the additive relation `c_2-c_1=d` across two modulus families | **Shape mismatch / missing cross-spectrum theorem** |
| delta/circle separation | Detector creates an auxiliary progression/spectral level; it shortens but does not remove the coupled level | **No current source-legal closure** |
| Blomer–Risager–Shparlinski | Printed theorem averages a full/smooth modulus interval, not selector `c=b(b+d)` | **Shape mismatch** |
| Pascadi fixed modulus | Frozen `c=ab` slice genuinely fits the theorem; exact specialization is `P^{7/3+o(1)}` versus direct Weil `P^{2+o(1)}` | **Applicable but numerically too weak** |
| Pascadi modulus average | Fixed `a` gives a legal common divisor `q=a`, but moving singleton support forces an expensive fixed envelope | **Near-match; numerically useless for current family** |
| Blomer–Pascadi | Frozen fixed-`c` slice genuinely fits; exact specialization is `P^{39/16+o(1)}` versus direct Weil `P^2` | **Applicable but numerically too weak** |
| Kerr–Shparlinski–Wu–Xi | Product Fourier transform has both Kloosterman factors at one fixed common modulus `q` | **Shape mismatch**; useful alignment guidance |
| Milićević–Robinson–Shupe | Product theorem is at one odd prime-power modulus `p^n` | **Shape + modulus-family mismatch** |
| Yang spectral reciprocity | Theorem concerns GL(2) spectral fourth moments / conductor data, not raw additive levels `b,b+d` | **Shape mismatch / structural guidance** |

### Pascadi numerical calibration

The primary fixed-modulus theorem gives

\[
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{dM^3N}{c^3}+
\frac{fM^2}{c^2}+
\frac f{d^2}
\right)^{1/6}.
\]

At

\[
(M,N,c,d,f)=(P,1,P^2,P,P),
\]

the bracket is `P^{-1+o(1)}` and the coefficient norm product is `P^{1/2+o(1)}`. Thus

\[
P^{1/2}P^2P^{-1/6}=P^{7/3+o(1)}.
\]

This is worse than direct fixed-`c` Weil by `P^{1/3}`.

### Blomer–Pascadi numerical calibration

For `M=P,N=1,c=P^2`, the pieces of the primary `H(M,N,c)` have exponents

\[
-1/16,\ -1/8,\ -1/15,\ -5/18,\ -1/15.
\]

Hence `H=P^{-1/16+o(1)}` and

\[
P^{1/2}P^2P^{-1/16}=P^{39/16+o(1)},
\]

worse than direct Weil by `P^{7/16}`.

These two failures are **numerical failures on a genuinely legal frozen slice**, not theorem-shape failures there.

## 6. Why the other modern sources do not attach literally

### Assing–Blomer–Li / delta separation

The directly inspected ABL theorem handles one Kloosterman-fraction family with progression parameters and an explicit `q^{3/2}` factor. One can model one G616 level after freezing the other, but the source has no parameter for the second shifted Kloosterman factor as an oscillatory coefficient in the first level.

Introducing a delta detector for `c_2-c_1=d` produces an auxiliary arithmetic/spectral level. There is no printed theorem coupling two ABL spectra through the same detector with the required quarter-power gain. This is a current **theorem-shape gap**, not a proof that a future relative trace formula cannot work.

### Blomer–Risager–Shparlinski

For fixed `d`, CRT gives a Kloosterman sum on moduli

\[
c=b(b+d).
\]

BRS sums over full/smooth modulus intervals. It has no arbitrary sparse quadratic selector. Replacing the sparse oscillatory family by every modulus is not a legal monotone enlargement unless one first takes absolute values and destroys the desired cancellation.

### Kerr–Shparlinski–Wu–Xi

Their product transform has both factors at the same fixed modulus `q`. The I30 primitive levels `b,b+d` are coprime nontrivial moduli. CRT changes them to a one-sum product-modulus object rather than the source's same-modulus product. The theorem is excellent guidance for singular gcd/alignment strata but not a direct attachment.

### Milićević–Robinson–Shupe

Their current product theorem is at one odd prime-power modulus `q=p^n`. Coprime nontrivial `b,b+d` cannot both be powers of one prime. Again, CRT does not turn the I30 object into the theorem's same-modulus product.

### Yang

Yang's spectral reciprocity acts on weighted automorphic fourth moments and dual conductor data. It is not a raw shifted Kloosterman-level correlation theorem. Constructing a moment whose geometric side is exactly the I30 `b,b+d` family is itself a substantial new step and cannot be assumed for free.

## 7. Final claim ledger

| Claim | G625 status |
|---|---|
| sparse-`k` exponent `11/4` | **PROVED / passes** |
| large `(A,k)` count incl. floor `+1` | **PROVED / passes** |
| sparse-`d` exponent `11/4` | **PROVED / passes** |
| numerator-gcd `P^3/H` incl. floor `+1` | **PROVED / passes** |
| numerator wall `H=P^{1/4}` | **PROVED exponent ledger** |
| L1 target `P^{15/4-\delta}` | **PROVED sufficient theorem target** |
| energy target `P^{11/2-2\delta}` | **PROVED sufficient theorem target** |
| same-`b` energy diagonal `P^5` | **PROVED under inherited coefficient bounds** |
| same-`b` harmlessness | **YES for `\delta<1/4`; energy only** |
| Pascadi `P^{7/3}` | **LITERATURE + exact substitution; too weak** |
| Blomer–Pascadi `P^{39/16}` | **LITERATURE + exact substitution; too weak** |
| BRS directly covers `b(b+d)` | **NO; shape mismatch** |
| KSWX directly covers `b,b+d` | **NO; shape mismatch** |
| MRS directly covers `b,b+d` | **NO; shape/modulus mismatch** |
| Yang directly gives the shifted-level theorem | **NO; shape mismatch** |
| standard delta + two current Kuznetsov theorems close I30 | **NOT FOUND / OPEN** |
| required shifted-level L1/L2 theorem exists in cited literature | **NOT FOUND / OPEN** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

## 8. Hostile verdict

**G616 passes G625's source/interface audit, with two sharpenings:**

1. **Separate shape failure from numerical weakness.** Pascadi and Blomer–Pascadi genuinely apply after freezing a single full modulus, but their exact `(P,1,P^2)` exponents are already worse than direct Weil. BRS, KSWX, MRS, Yang and the literal two-level Kuznetsov attachment fail primarily because their printed theorem signatures do not match the shifted two-level family.
2. **Qualify the diagonal statement.** The `P^{5+o(1)}` same-`b` contribution is an energy-expansion diagonal and is below the required energy target only with the explicit condition `\delta<1/4`. There is no separate same-`b` diagonal in the unsquared L1/CRT-collapsed form.

No hidden current theorem was found that supplies the missing fixed-target shifted-level quarter-power gain while retaining the original coefficient and additive level coupling. The exact missing object remains the L1 theorem above, or the stronger L2 energy theorem.

**No I30 closure and no Goldbach proof results. Goldbach remains OPEN.**
