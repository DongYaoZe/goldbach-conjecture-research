# G625 TRACE — hostile source/interface audit of G616 I30 two-level target

Date: 2026-08-31
Durable child: `goldbach-g625-260831`
Logical session: `s_c3daeafd9f5ddd71d17e862a`
Mode: adversarial, fixed-target, source-facing

## 0. Scope and discipline

This child audits G616's proposed two-level theorem target for the surviving I30 core. It does **not** attempt to promote a whole-route closure. The target even integer remains fixed/adversarial; no target averaging is introduced. Physical Möbius/kappa signs are not re-used after the inherited positive second-moment reduction has erased them.

No Lean/lake was used. No push was performed. Only `outputs/G625/` is written. Goldbach remains **OPEN**.

The audit has four jobs:

1. recompute every relevant power of `P` in the sparse-frequency, sparse-shift, numerator-gcd and energy reductions;
2. audit the divisor/gcd averages including the usually hidden `+1` terms from floors;
3. read the cited primary sources directly and distinguish a theorem that is *shape-inapplicable* from one that is *shape-applicable but numerically too weak*;
4. state the exact minimal shifted-level theorem which would close this I30 component at the inherited normalization, and verify the same-`b` energy diagonal against that target.

## 1. Exact source ledger

Project/protocol sources:

- `00_RESEARCH_PROTOCOL.md` — SHA256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G625.md` — `5fc872e3ec9d357cf631f11ce08e029926732086fd41039936b4e9748574e921`
- `outputs/G616/RESULT.md` — `ce2e96c314aeb988fa6e7c3e33dd68741bff8b1bf165fa6bfc8940db3714f78a`
- `outputs/G616/TRACE.md` — `bf2b0e2a3847db5c96f0c1ad96109dfbe20eb8033cb5b1daf4955d63497932d5`
- `outputs/G616/checker.py` — `5cccbf9e5689cb652b500e8a1eea0c58a2182d0c3c29c7b5857daa70788cf8a2`
- `outputs/G601/RESULT.md` — `37f25a11900b7c76b90c7a6b22131fe00900a03494dc773128972ef2f7c14dac`
- `outputs/G582/RESULT.md` — `4ffc021ef9e3dc7ee88a426ffa07aa1e1febad1a0859afaae03d494e6e9620b7`
- Route252 — `23d96f0be0da030c8d405161c8dcd06b6cb3d691158612594ddeccaa208fa6ca`
- Route269 — `96f8945c3ec4584ee0c01737b0a66cd43b2cee8932c69f2e70f87801ed510687`
- Route283 — `379c9475e7e2c60026920b02433803327505479b5e8280db6501fc6acd0dee66`

Primary-source copies read directly:

- Assing–Blomer–Li, cached TeX — `d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`
- Blomer–Risager–Shparlinski, cached TeX — `5685a5fcd90f180e36f7270f23b3e79213e73a6b3812ab9c92d488b0193e59f1`
- Pascadi, cached TeX — `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`
- Blomer–Pascadi, cached TeX — `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`
- Kerr–Shparlinski–Wu–Xi, cached text — `6c44443429a14916b24bc535d9c46120ac08f86abd78f4311e00e26c9120d446`
- Milićević–Robinson–Shupe, cached TeX — `a9e512b5b7964085bb3ee31008779c0963cd5d6f295a2b5cc357d20854dbdc63`
- Yang, cached TeX — `c56ea5cf50555d5eeb4a67dd7a2c1532fa92fc571bfdb6f4c5c513bf4a0be0c2`

The primary statements, not sibling summaries, are used to classify theorem interfaces below.

## 2. Inherited I30 geometry and normalization

On the hostile-certified primitive cross-gcd face, the transformed Type-II variables satisfy

\[
a=l_1m_1\asymp P,\qquad b=l_2m_2\asymp P,\qquad (a,b)=1,
\]

with balanced factorizations `l_i,m_i \asymp P^{1/2}` and only divisor-subpower multiplicity. Put

\[
d=a-b.
\]

The exact CRT identity is

\[
S(-A,k\bar b;a)S(A,k\bar a;b)=S(A(a-b),k;ab)=S(Ad,k;ab),
\]

where the bars are modulo the opposite factor. The coefficient array remains the original uncompressed

\[
\alpha_{l_1}\beta_{m_1}\overline{\alpha_{l_2}\beta_{m_2}}.
\]

The Poisson/completion normalization contributes

\[
\frac{P}{ab}=P^{-1+o(1)}.
\]

The absolute natural size of the primitive far-core family is therefore `P^{3+o(1)}` and the inherited sufficient second-moment target is

\[
P^{11/4-\delta+o(1)}.
\]

Thus the missing gain is exactly

\[
P^{1/4+\delta-o(1)}.
\]

This normalization is the baseline for every check below.

## 3. Sparse-frequency reduction: exponent and hidden boundary term

For a set `\mathcal K` of frequencies, product Weil gives one `P^{1+o(1)}` factor for the two Kloosterman sums. Summing the `P^2` product-value pairs, multiplying by `|\mathcal K|`, and then applying `P/(ab)=P^{-1+o(1)}` gives

\[
\mathcal M_{\mathcal K}\ll P^{2+o(1)}|\mathcal K|.
\]

Therefore

\[
|\mathcal K|\le P^{3/4-\eta}
\quad\Longrightarrow\quad
\mathcal M_{\mathcal K}\ll P^{11/4-\eta+o(1)}.
\]

The exponent `2+3/4=11/4` is exact.

For the gcd refinement with `D=(A,k)`, G616 uses

\[
\sum_{a\asymp P}(D,a)^{1/2}
\le
\sum_{e\mid D} e^{1/2}\#\{a\asymp P:e\mid a\}.
\]

The exact floor estimate is

\[
\#\{a\asymp P:e\mid a\}\ll P/e+1,
\]

hence

\[
\sum_{a\asymp P}(D,a)^{1/2}
\ll P\sigma_{-1/2}(D)+\sum_{e\mid D,e\le 2P}e^{1/2}.
\]

The second, often omitted, `+1` contribution is at most `P^{1/2+o(1)}` because only `e\le2P` contribute and the number of divisors is subpower. It is smaller than the main `P^{1+o(1)}` term. Thus the sparse-frequency proof survives the hostile boundary check.

For the large `(A,k)` exceptional set, with `T=P^{1/4+\eta}`,

\[
\#\{k\ll P:(A,k)\ge T\}
\le
\sum_{\substack{t\mid A\\t\ge T}}(P/t+1).
\]

The first part is `P^{3/4-\eta+o(1)}`; the accumulated `+1` part is `\tau(A)=P^{o(1)}` for the legal polynomial-size fixed target numerator. Hence the asserted sparse deletion is valid.

**Classification:** proved arithmetic reduction; no literature input needed beyond Weil.

## 4. Sparse-shift reduction

For a fixed `d`, the relation `a=b+d` leaves `P^{1+o(1)}` balanced product pairs. The full `k` family has size `P^{1+o(1)}`. Product Weil costs `P^{1+o(1)}`, and completion returns `P^{-1+o(1)}`. Hence

\[
\mathcal M_d\ll P^{2+o(1)}.
\]

An exceptional set of shifts of cardinality at most `P^{3/4-\eta}` therefore contributes at most

\[
P^{11/4-\eta+o(1)}.
\]

Again `2+3/4=11/4` is exact. This is a cardinality robustness statement, not an improvement of the magnitude threshold for `|d|`.

**Classification:** proved arithmetic reduction.

## 5. Numerator-gcd layer: full hostile audit

Set

\[
h_a=(A,a),\qquad h_b=(A,b),\qquad H=h_ah_b.
\]

Because `(a,b)=1`, one also has `(h_a,h_b)=1`. Separate Weil gives

\[
|S_1S_2|\ll P^{1+o(1)}\sqrt{(k,H)}.
\]

The exact divisor majorant is

\[
\sum_{k\le K}\sqrt{(k,H)}
\le
K\sigma_{-1/2}(H)+\sigma_{1/2}(H).
\]

For `K\asymp P` and `H\le P^{2+o(1)}`,

\[
K\sigma_{-1/2}(H)=P^{1+o(1)},
\qquad
\sigma_{1/2}(H)\le H^{1/2}\tau(H)=P^{1+o(1)}.
\]

Thus the usually dangerous `+1` term in the multiple count is genuinely harmless, not silently discarded.

For an exact layer `(h_a,h_b)`, the number of dyadic pairs is bounded by

\[
(P/h_a+O(1))(P/h_b+O(1)).
\]

A nonempty dyadic layer has `h_a,h_b\ll P`, so each `+1` is absorbed by the corresponding `P/h_i` up to an absolute factor. Therefore

\[
\#\{(a,b)\text{ in the layer}\}\ll P^{2+o(1)}/H,
\]

including balanced-factorization multiplicity. The normalized layer cost is consequently

\[
\frac{P^2}{H}
\times P
\times P
\times P^{-1}
=P^{3+o(1)}/H.
\]

Hence

\[
H\ge P^{1/4+\eta}
\quad\Longrightarrow\quad
\mathcal M(H)\ll P^{11/4-\eta+o(1)}.
\]

The exponent `3-1/4=11/4` is exact.

**Classification:** proved arithmetic reduction; the hostile `+1` audit passes.

## 6. L1 and energy normalizations

Define the shifted-level correlation on the surviving hard region by

\[
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)
S(A\bar d,k;b),
\]

with the inherited balanced-factorization coefficient and all local/gcd restrictions retained.

There are `P^{2+o(1)}` pairs `(d,k)`. For a fixed pair, there are `P^{1+o(1)}` values of `b`, while product Weil is `P^{1+o(1)}`. Thus

\[
|\mathcal C_{d,k}|\text{ has natural absolute scale }P^{2+o(1)}.
\]

Accordingly,

\[
\sum_{d,k}|\mathcal C_{d,k}|
\text{ has natural scale }P^{4+o(1)},
\]

and after the `P^{-1}` completion factor the original normalized family has natural scale `P^{3+o(1)}`.

A sufficient L1 theorem is therefore

\[
\boxed{
\sum_{d,k}|\mathcal C_{d,k}|
\ll P^{15/4-\delta+o(1)}.
}
\]

For the energy

\[
\mathcal E:=\sum_{d,k}|\mathcal C_{d,k}|^2,
\]

the natural scale is `P^6`. Since Cauchy gives

\[
\sum_{d,k}|\mathcal C_{d,k}|
\le P^{1+o(1)}\mathcal E^{1/2},
\]

a sufficient energy theorem is

\[
\boxed{
\mathcal E\ll P^{11/2-2\delta+o(1)}.
}
\]

The energy theorem therefore needs a `P^{1/2+2\delta}` saving from the natural `P^6` scale; at `\delta=0` this is the quoted half-power energy gain.

## 7. Same-`b` diagonal: what is and is not true

This point needs a wording correction.

There is no separately identifiable “same-`b` diagonal” in the raw L1 correlation or in the CRT-collapsed one-Kloosterman representation. The diagonal is created only after expanding

\[
|\mathcal C_{d,k}|^2
\]

into two `b` variables, say `b_1,b_2`, and taking `b_1=b_2`.

On that energy diagonal, the indices `(d,k,b)` contribute `P^{3+o(1)}` choices. The square of a product of two individual Weil-size Kloosterman sums contributes `P^{2+o(1)}`. The original coefficient/factorization multiplicities are divisor-subpower on the inherited support. Therefore

\[
\boxed{
\mathcal E_{b_1=b_2}\ll P^{5+o(1)}.
}
\]

Compare with the sufficient target

\[
P^{11/2-2\delta+o(1)}.
\]

The diagonal is genuinely below target precisely when

\[
5<11/2-2\delta,
\quad\text{i.e.}\quad
\boxed{\delta<1/4}.
\]

The intended theorem only seeks a small fixed `\delta`, so this condition is compatible with the route. At `\delta=0` the diagonal has a clean `P^{1/2}` margin.

**Hostile correction:** say “the energy same-`b` diagonal is harmless for `\delta<1/4`.” Do **not** speak of a separately deletable same-`b` diagonal in the unsquared L1/CRT-collapsed form.

## 8. Assing–Blomer–Li: one-level Kuznetsov, not a literal two-level theorem

The directly inspected theorem `thm-dr` sums one Kloosterman-fraction family in variables `c,d,n,r,s`, with congruence constraints `c\equiv c_0`, `d\equiv d_0 (mod q)`, phase

\[
e\!\left(an\frac{\overline{rd}}{sc}\right),
\]

and an explicit outside factor `q^{3/2}` in the bound. Its proof sends this one family through Kuznetsov and a spectral large sieve.

After freezing suitable data, one G616 factor can resemble this one-level geometry. But the printed theorem has no parameter accepting a second Kloosterman factor at the additively shifted level `b+d` as an oscillatory coefficient in the first modulus family.

A delta/circle detector for `c_2-c_1=d` introduces an auxiliary progression/spectral level. ABL shows that a single such level can be charged, but it does not provide a theorem coupling **two** ABL spectral families across the same detector family. The explicit `q^{3/2}` also warns that treating the detector level as free is numerically illegal.

**Classification:** theorem-shape mismatch for literal G616 two-level use; useful one-level structural guidance. This is not an impossibility theorem for a future relative trace formula.

## 9. Blomer–Risager–Shparlinski

The directly inspected “Triple Sum” theorem averages Kloosterman sums over a full/smooth modulus interval `c\le X` (or its smooth analogue). It does not permit an arbitrary modulus selector concentrated on

\[
c=b(b+d).
\]

For fixed `d`, CRT compresses the G616 product to

\[
S(Ad,k;b(b+d)).
\]

This is a sparse quadratic sequence of moduli. One cannot replace the sparse oscillatory sum by the complete modulus interval as an upper-bound enlargement without first taking absolute values, which would destroy the desired cancellation.

**Classification:** theorem-shape mismatch, not a failure of the printed numerical exponent.

## 10. Pascadi: a genuine frozen-slice interface which is numerically worse than Weil

For the fixed-modulus theorem `thm:MN-bilinear-forms-composite`, the directly inspected bound is

\[
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{dM^3N}{c^3}+
\frac{fM^2}{c^2}+
\frac f{d^2}
\right)^{1/6}.
\]

For the actual frozen-lcm geometry

\[
M=P,\quad N=1,\quad c=P^2,\quad d=f=P,
\]

the parenthesis has dominant size `P^{-1}`. The singleton-by-`k` coefficient norm product is `P^{1/2+o(1)}`. Therefore

\[
P^{1/2}P^2P^{-1/6}=P^{7/3+o(1)}.
\]

Direct fixed-`c` Weil is only `P^{2+o(1)}`. So the source theorem is worse by `P^{1/3+o(1)}`.

This is an important classification distinction: the fixed-`c` theorem is **genuinely applicable** to the frozen slice; it simply has the wrong unbalanced numerical strength.

The modulus-average corollary is also structurally legal after fixing `a`, since the moduli `c=ab` share the divisor `q=a`. However, the moving singleton `A(a-b) mod c` must be covered by a fixed envelope. Even the favorable short-envelope calibration inherited from G582 is worse than direct Weil. Thus this near-interface gives no useful deletion.

**Classification:** frozen one-level slice = applicable but numerically too weak; full moving two-level problem = not supplied by the theorem.

## 11. Blomer–Pascadi: likewise numerically weak on the frozen slice

The primary theorem `thm:bilinear-forms-general` gives

\[
\|\alpha\|\|\beta\|c^{1+o(1)}H(M,N,c).
\]

At

\[
M=P,\quad N=1,\quad c=P^2,
\]

the five relevant pieces of `H` have exponents

\[
-1/16,\ -1/8,\ -1/15,\ -5/18,\ -1/15,
\]

so the binding term is `P^{-1/16}`. With coefficient norm product `P^{1/2+o(1)}`,

\[
P^{1/2}P^2P^{-1/16}=P^{39/16+o(1)}.
\]

This is worse than direct fixed-modulus Weil `P^2` by `P^{7/16+o(1)}`.

**Classification:** genuinely applicable but numerically too weak on a fixed-lcm slice; no printed two-level shifted-modulus theorem for the full family.

## 12. Kerr–Shparlinski–Wu–Xi

The primary source's Section 4.2 studies a Fourier transform of a product of normalized Kloosterman sums of the form

\[
T(x,y,z;q)
=q^{-1}\sum_{t\bmod q}K_q(x,t)K_q(y,t)e_q(-zt),
\]

where both factors live at the **same fixed modulus `q`**. The strength depends on gcd/alignment structure and is highly relevant as a model for singular configurations.

The G616 primitive levels are `b` and `b+d`, with `(b,b+d)=1` and both greater than one. They are not two instances of the same modulus. CRT replaces their product by one Kloosterman sum modulo `b(b+d)`; that is a different object from the source's fixed-common-modulus product.

**Classification:** theorem-shape mismatch for literal attachment; valuable structural guidance about alignment/gcd singularities.

## 13. Milićević–Robinson–Shupe, August 2026

The directly inspected main theorem treats complete sums of products of additively shifted normalized Kloosterman sums at one odd prime-power modulus

\[
q=p^n,
\]

with savings controlled by an alignment invariant. This is a powerful same-modulus result.

In the G616 primitive core, `(b,b+d)=1` and both levels are nontrivial. They therefore cannot simultaneously be powers of one prime. CRT again turns the pair into a single Kloosterman sum at the product modulus, not into the source's same-prime-power product.

**Classification:** both modulus-family narrowing and theorem-shape mismatch; useful guidance, no direct theorem insertion.

## 14. Yang 2026 spectral reciprocity

The primary theorem is a symmetric spectral reciprocity for weighted fourth moments of GL(2) `L`-functions, with automorphic data, dual moments and correction terms. Amplification naturally produces multiplicative conductor/square-level structure.

This is not a theorem about the raw geometric correlation

\[
\sum_b S(A\bar d,k;b+d)S(A\bar d,k;b)
\]

with an additive relation between the two Kloosterman levels. Producing an automorphic moment whose geometric side is exactly G616's shifted-level family, with the original balanced coefficient and fixed adversarial target, is itself the missing new theorem construction.

**Classification:** theorem-shape mismatch / structural guidance only. “Two levels” on the spectral/conductor side must not be conflated with the additive Kloosterman levels `b,b+d`.

## 15. Literal two-Kuznetsov and delta-symbol separation

A formal split writes

\[
c_1=b,\qquad c_2=b+d,
\qquad c_2-c_1=d.
\]

An exact additive detector modulo a large `Q` inserts twists `e_Q(\pm r c_i)`. Standard Kuznetsov formulas accept smooth Bessel/modulus weights, not arbitrary externally imposed oscillatory modulus twists of this coupled form. Splitting into residue classes turns the detector into arithmetic progression/level conditions rather than removing it.

A circle/delta symbol can shorten the detector modulus, but it does not make the common auxiliary level disappear. Applying two independent one-level Kuznetsov bounds after Cauchy loses the very cross-level correlation one seeks to exploit, and current one-level progression theorems do not supply the missing cross-spectrum estimate.

**Classification:** no current source-legal chain found. This is an open theorem-shape problem, not a proved impossibility statement.

## 16. Exact minimal missing theorem

On the trimmed hard region retain:

\[
|d|,|k|>P^{3/4-\eta},
\]

\[
(A,b)(A,b+d)\le P^{1/4+o(1)},
\qquad
(A,k)\le P^{1/4+o(1)},
\]

together with the inherited primitive cross-gcd, balanced-factorization and internal-gcd restrictions and the actual coefficient `\Gamma_{b+d,b}`.

Then the following pointwise fixed-target shifted-level L1 estimate is sufficient at the current normalization:

\[
\boxed{
\sum_{d,k}
\left|
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b)
\right|
\ll P^{15/4-\delta+o(1)}.
}
\]

After multiplication by `P/(b(b+d))=P^{-1+o(1)}`, this gives the desired `P^{11/4-\delta+o(1)}` component bound.

A stronger sufficient L2/energy theorem is

\[
\boxed{
\sum_{d,k}
\left|
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b)
\right|^2
\ll P^{11/2-2\delta+o(1)}.
}
\]

The L1 statement is “minimal” only in the sense of the present reduction and normalization: it asks exactly for the missing quarter-power family gain without adding an unnecessary squaring. The L2 statement is stronger but convenient because Cauchy converts it to L1.

Equivalently, by CRT, one may write the inner oscillation using `S(Ad,k;b(b+d))`; however any usable theorem must retain the sparse quadratic level `b(b+d)` and the inherited coefficient/factorization coupling. A theorem for a smooth full interval of arbitrary moduli is not automatically a substitute.

## 17. Claim classification ledger

| Claim | Hostile classification |
|---|---|
| Sparse-`k` `P^{11/4-\eta}` reduction | **PROVED / passes** |
| Large `(A,k)` exceptional-set count including `+1` | **PROVED / passes** |
| Sparse-`d` `P^{11/4-\eta}` reduction | **PROVED / passes** |
| Numerator-gcd layer `P^{3}/H` including `+1` terms | **PROVED / passes** |
| Wall `H=P^{1/4}` | **PROVED exponent ledger** |
| Natural L1 scale `P^4` before completion / `P^3` after | **PROVED exponent ledger** |
| L1 sufficient target `P^{15/4-\delta}` | **PROVED sufficient theorem target** |
| Natural energy `P^6` | **PROVED exponent ledger** |
| L2 sufficient target `P^{11/2-2\delta}` | **PROVED sufficient theorem target** |
| same-`b` energy diagonal `P^5` | **PROVED under inherited divisor-bounded coefficients** |
| same-`b` diagonal harmless | **YES for `\delta<1/4`; energy statement only** |
| Pascadi fixed-`c` `P^{7/3}` | **LITERATURE + exact substitution; applicable but weak** |
| Blomer–Pascadi fixed-`c` `P^{39/16}` | **LITERATURE + exact substitution; applicable but weak** |
| BRS covers sparse `b(b+d)` moduli | **NO; theorem-shape mismatch** |
| KSWX directly covers levels `b,b+d` | **NO; common-modulus shape mismatch** |
| MRS directly covers levels `b,b+d` | **NO; same prime-power modulus mismatch** |
| Yang reciprocity directly yields shifted-level estimate | **NO; spectral-moment shape mismatch** |
| Standard delta + two printed Kuznetsov theorems close target | **NOT FOUND / OPEN** |
| New shifted-level L1/L2 theorem exists in current literature | **NOT FOUND / OPEN** |
| I30 closed | **NO** |
| Goldbach | **OPEN** |

## 18. Final hostile verdict

G616's arithmetic theorem target survives this audit. I found **no failed `P` exponent and no hidden gcd-floor boundary term** in the sparse-frequency, sparse-shift or numerator-gcd deletions. The modern-source negative claims also survive direct primary-source inspection.

Two wording corrections are necessary:

1. Pascadi and Blomer–Pascadi should not be lumped into a generic “shape mismatch”: on the frozen single-modulus slice they genuinely attach, but their exponents are worse than direct Weil. Their failure there is **numerical**; only the restoration to the full shifted two-level family becomes a shape/interface issue.
2. The “same-`b` diagonal” is an **energy-expansion** diagonal, not a separately deletable object in the unsquared L1/CRT-collapsed expression. Its `P^{5+o(1)}` size is safely below the sufficient energy target exactly for `\delta<1/4`.

Subject to those sharpenings, G616's theorem-facing conclusion is hostile-certified: the current missing object really is a new fixed-target shifted-level correlation theorem preserving the additive relation `b+d`, the same frequency `k`, the sparse quadratic CRT level and the original balanced coefficient structure.

No whole-route closure follows. **Goldbach remains OPEN.**
