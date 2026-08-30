# G65 RESULT — localized F4 `tau2×tau2` does not recover the missing root-endpoint logarithm

Date: 2026-08-29  
Durable child: `goldbach-g65-260829`  
Logical session: `s_6c3fd7474cd776a34ca75549`

## Executive verdict

The hostile audit is **negative for closure**, but it sharpens the remaining logarithmic target.

For the balanced semiprime root endpoint

`q=pr`, `p,r~P=x^(1/4)`,

and a localized pure-F4 four-factor cell grouped `2+2`, the special pair-convolution structure does **not** provide a free extra logarithm beyond prime-family density. Instead:

1. The exact pair coefficients have a genuine multiplicative-energy logarithm. For a standard quarter-scale positive cell,
   
   `||C||_2^2 ~ P^2 log P`,
   
   while the pair carrying the distinguished HB logarithm satisfies
   
   `||A||_2^2 ~ P^2 (log P)^3`.
   
   Thus the special `tau2×tau2` structure is not automatically cheaper than generic coefficients at the exact endpoint.

2. The balanced prime-pair family has size
   
   `~P^2/(log P)^2`.
   
   That is the entire primality-density saving. Sequential prime-modulus true-order estimates merely split the same two logs between p and r; counting another `1/(log P)^2` would double-count the family sparsity.

3. For the **unrestricted** localized F4 pair, any method that first separates the two pair quadratic forms and then uses Cauchy is forced by its equality diagonal to the bare scale `P^4`. After the physical Route006 `log q` coefficient, this is `P^4 log P`, whereas the local parent target is `o(P^4/(log P)^2)`. Restoring the sharp pair multiplicities therefore makes the generic separate-quadratic endpoint worse than the schematic log budget in Route026.

4. The relevant surviving sector is not unrestricted: Route037/G58 has already deleted every medium-prime cell. With the current cutoff, each original factor has all-gap density approximately
   
   `rho=(log P)^(-9/10)`.
   
   Here the special 2+2 organization does yield a **benchmark improvement**. If one grants, optimistically, a not-currently-published exact-root semiprime quadratic theorem that is sharp all the way down to the true diagonal of these sparse pair coefficients, then the physical four-factor scale would improve from G58's
   
   `P^4/(log P)^(8/5)`
   
   to
   
   `P^4/(log P)^(9/5)`.
   
   This still misses `o(P^4/(log P)^2)` by `log^(1/5)P`. Thus even the best separated-quadratic use of the special pair structure does **not** close the current endpoint.

5. Iwaniec's 2022 exact endpoint crop cannot be generated for free from the F4 logarithm. In a symmetrized pair,
   
   `2A(u)=(log u)C(u)`.
   
   Writing `w(u)=1-log u/log N0` gives exactly
   
   `A(u)=(log N0/2)(C(u)-w(u)C(u))`.
   
   Theorem 4 controls `wC`; the desired F4 logarithmic coefficient leaves the uncropped `C` boundary term with a full `log N0` coefficient. Dividing by the crop instead loses `log^2` in the coefficient norm. Partial summation does not remove this boundary term.

6. The strongest directly relevant 2025–26 fixed-modulus Kloosterman theorem, Pascadi's balanced-semiprime `c^(-1/12)` saving, also does not close the F4 form. Poisson-completing one pair leaves the other full pair outside. Restoring that outer pair makes the resulting fixed-q bound power-worse than the elementary character/Cauchy organization. Blomer–Pascadi's general fixed-modulus bounds are weaker in this specialization, and Pascadi's average-over-multiples corollary does not supply a free prime-cofactor density or absorb the untouched F4 pair.

7. A bare primitive-residue F4 AP theorem is still not the actual Route006 theorem. In the exact triangular Route006 form, writing `N-n=kh` gives, on squarefree support,
   
   `mu(k)mu(N-n)log(k/(N-n))=-mu(h)log h`.
   
   For the balanced semiprime layer `k=pr`, the pure-F4 contribution therefore contains the joint quotient coefficient
   
   `mu((N-n)/(pr)) log((N-n)/(pr))`.
   
   This coefficient depends simultaneously on the modulus and the total four-factor product and destroys the clean `A(chi)C(chi)` factorization. Hence a theorem for bare F4 progressions cannot be promoted to the Route006 reflected term without a further exact transport.

The most useful conclusion is therefore a sharper new-theorem interface: at the current all-gap cutoff, a direct **pre-Cauchy quartic semiprime estimate** must beat the separated diagonal benchmark by slightly more than `1/5` of a logarithm, and an actually Route006-safe version must retain the quotient-Mobius weight. No checked published theorem supplies that interface.

Goldbach remains open.

---

## 1. Exact localized `2+2` form

Let `P=x^(1/4)` and `L=log P`. For fixed smooth dyadic weights, put

`F_W(n)=sum_{b1b2b3b4=n, bi>1}(log b1) product_i W_i(b_i/P)`

in the equal-quarter model. Group the factors as

`A(u)=sum_{b1b2=u}(log b1)W_1(b1/P)W_2(b2/P)`,

`C(v)=sum_{b3b4=v}W_3(b3/P)W_4(b4/P)`.

Then exactly

`F_W(n)=sum_{uv=n}A(u)C(v)`.

The same endpoint geometry applies to the robust G61 survivor near `.18,.18,.32,.32`: pair one short and one long factor on each side, so both products again have length `x^(1/2)`; the individual logs remain fixed positive multiples of `log x`.

### Sharp `L1/L2` sizes

For

`C_P(u)=#{P<=a,b<2P:ab=u}`,

one has

`sum_u C_P(u)^2=Theta(P^2 log P)`.

Indeed, writing `a=gr`, `c=gs`, `(r,s)=1`, the equation `ab=cd` forces `b=sh`, `d=rh`. For comparable coprime r,s with maximum m, both g and h have `Theta(P/m)` choices, and there are `Theta(m)` such pairs; summing gives `P^2 sum_{m<=P}1/m`.

Thus for a standard positive smooth cell

`||C||_1~P^2`, `||C||_2^2~P^2L`,

and because the distinguished factor log is `Theta(L)`,

`||A||_1~P^2L`, `||A||_2^2~P^2L^3`.

The task-local `pair_energy_probe.py/.txt` gives a finite sanity check. Merely requiring the individual original factors to be squarefree does not provide a free logarithmic saving. Requiring the pair product itself to be squarefree would be a different, artificial support condition absent from pure F4.

---

## 2. Character and CRT form

For `(a,q)=1`, character orthogonality gives the exact centered localized discrepancy

`Delta_W(a;q)=1/phi(q) sum_{chi mod q, chi!=chi0} conjugate(chi(a))A(chi)C(chi)`,

where

`A(chi)=S_1^log(chi)S_2(chi)`,

`C(chi)=S_3(chi)S_4(chi)`.

For `q=pr`, CRT factors `chi=chi_p chi_r`. The ungrouped object is therefore a quartic character average over the two prime-modulus character families.

There are

`asymp P^2/L^2`

balanced prime-pair moduli. This is exactly the density that a hypothetical true-family-size semiprime large sieve would see. It must not be multiplied by another prime-pair-density factor after a CRT decomposition.

---

## 3. The diagonal barrier with the actual pair coefficients

For a positive pair coefficient B define

`V_q(B)=1/phi(q) sum_{chi!=chi0}|B(chi)|^2`.

Orthogonality gives

`V_q(B)=sum_{u==u' (mod q),(uu',q)=1}B(u)B(u')-|sum_(u,q)=1 B(u)|^2/phi(q)`.

At `q~P^2`, the equality diagonal contributes `P^2L` for C and `P^2L^3` for A. The principal subtraction is one logarithm smaller, so on the standard positive cell

`V_q(C)>=cP^2L`, `V_q(A)>=cP^2L^3`.

Summing over the balanced prime-pair family forces

`sum_q V_q(C)>=cP^4/L`,

`sum_q V_q(A)>=cP^4L`.

Consequently, a separated quadratic Cauchy argument has unavoidable bare scale

`sqrt((P^4/L)(P^4L))=P^4`.

The physical Route006 `log q` then gives `P^4L`. The required physical local scale is `o(P^4/L^2)`, equivalently a bare F4 bound `o(P^4/L^3)`.

This calculation does **not** prove that a genuinely quartic signed form cannot beat its quadratic diagonals. It proves that the missing saving cannot come from a sharper generic/separated quadratic constant alone.

A four-factor Holder treatment reaches the same boundary: fourth moments of the individual length-P character sums contain the same multiplicative-energy equality diagonal, and the four fourth roots multiply to `P^4`.

---

## 4. All-gap sector: exact log budget

Let each original factor lie in an all-gap set of density rho. Then the direct absolute physical estimate is

`P^4 L^2 rho^4`.

For the current Route037 cutoff, `rho~L^(-9/10)`, giving

`P^4/L^(8/5)`.

The pair equality diagonal now gives at least

`||C_gap||_2^2>=P^2rho^2`,

`||A_gap||_2^2>=P^2L^2rho^2`.

If one **optimistically grants** an exact-root semiprime quadratic theorem whose upper bound reaches precisely that true diagonal scale, the summed pair quadratics and Cauchy yield the bare benchmark

`P^4 rho^2/L`.

After the physical Route006 logarithm the benchmark is

`P^4 rho^2`.

For `rho=L^(-9/10)`, this is

`P^4/L^(9/5)`.

Hence special pair sparsity can plausibly account for only half of the current `log^(2/5)` absolute-value deficit in a separated-quadratic architecture. A further genuine pre-Cauchy gain of slightly more than `L^(-1/5)` is still required.

With the more general Route037 parameter `rho~L^{-(1-eta)}`, the optimistic physical benchmark is

`P^4/L^(2-2eta)`.

It approaches the target from above as `eta->0+`; even the formal endpoint rho=`L^-1` gives only big-O at the target, not the required little-o. `log_budget_audit.py/.txt` records these exact exponents.

---

## 5. Why primality/squarefreeness/roughness do not supply the missing log

- **Prime p,r:** already responsible for `P^2/L^2` moduli.
- **Distinct p,r:** the repeated-prime subfamily is negligible, not a logarithmic resource.
- **Nonunits:** quarter-scale factors divisible by p or r form a tiny structured subcase and do not alter the log budget; the character formula already excludes them.
- **Squarefree modulus:** does not make u or v squarefree.
- **Squarefree pair variables:** not part of F4. It cannot be added after the fact.
- **All-gap support:** excludes a medium prime interval; it is not equivalent to a fixed-power roughness condition and does not automatically satisfy Iwaniec's support condition.
- **Artificial density `rho~1/L` on every factor:** even granting it, the diagonal-sharp physical benchmark only reaches `O(P^4/L^2)`, not little-o.

---

## 6. Iwaniec Theorems 2/4 re-tested against the F4 logarithm

Iwaniec 2022 Theorem 2 is a root-minus-log theorem: at pair length `N~Q^2`, its parameter `D=Q/sqrt(N)` is constant and the growing logarithmic gain disappears; its stated root-minus-log hypothesis also fails.

The exact endpoint Theorem 4 has the crop

`w(u)=1-log u/log N0`.

For a symmetrized F4 pair,

`2A(u)=(log u)C(u)`,

hence

`A(u)=(log N0/2)(C(u)-w(u)C(u))`.

Thus the natural derivative/log identity does the opposite of what is needed: it writes the desired coefficient as a controlled cropped term **minus an uncropped endpoint term**. The uncropped term is precisely the missing theorem.

On a fixed multiplicative interval below N0, `w~1/L`; dividing by w to recover the original coefficient costs `L^2` in the quadratic norm and loses the theorem's single `1/L` family gain. The fully symmetrized F4 logarithm similarly leaves a nonzero uncropped `C(u)C(v)` component. No endpoint logarithm is recovered.

---

## 7. Pre-Cauchy dispersion/Kloosterman check

For fixed `q~P^2`, Poisson completion of one pair produces a bilinear Kloosterman sum with dual lengths `~q/P~P` and an outer Poisson factor `P^2/q^2~q^-1`.

Pascadi's strongest directly relevant fixed-modulus theorem for balanced semiprime q gives a relative `q^-1/12` improvement. At lengths P,P this gives, schematically,

`T_q(one pair)<<q^(5/12+o(1))`

after the Poisson normalization. But the untouched F4 pair still has `L1~qL`. Restoring it by triangle produces a power-sized loss; the resulting per-q bound is worse than the elementary character/Cauchy organization.

This is the same outer-factor lesson as G59 in a simpler F4 geometry: an inner Kloosterman saving is not a cell estimate until every external sum and normalization is restored.

Pascadi's Corollary 7.9 averages over moduli divisible by one fixed factor, not specifically the required moving prime-pair family with the second F4 pair retained. Restricting to prime cofactors does not manufacture an additional density saving. Blomer–Pascadi's general fixed-q estimates are weaker than Pascadi's balanced-semiprime specialization here.

Therefore current 2025–26 bilinear Kloosterman theorems do not supply the missing logarithm by direct insertion. A viable theorem must keep the outer pair and moving modulus family coupled before Cauchy/triangle.

---

## 8. Exact Route006 transport obstruction

Route006's exact triangular high-divisor term contains

`mu(k)mu(N-n)log(k/(N-n))`.

Write `N-n=kh`. On squarefree support,

`mu(k)mu(kh)log(1/h)=-mu(h)log h`.

Thus the balanced semiprime `k=pr` layer is

`-sum_{p,r~P}sum_{h,(h,pr)=1}mu(h)log h Lambda(N-prh)`

with the appropriate moving endpoint. After selecting pure F4 from the HB expansion, the coefficient becomes

`mu(h)log h`, `h=(N-b1b2b3b4)/(pr)`.

This is not a one-variable coefficient on either 2+2 pair and is not a fixed modulus weight. It couples q and the total product. Consequently:

- a bare primitive-residue localized F4 theorem is level (a);
- a balanced-semiprime family F4 theorem including the physical `log q` is level (b);
- the actual Route006 quotient-Mobius form is level (c).

Level (a) cannot be silently promoted to (c). G65 finds no current closure even for (a)/(b), and level (c) remains an additional exact transport requirement.

---

## 9. Weakest genuinely new input exposed

At the current `rho=L^(-9/10)` cutoff, define

`Q4=sum_{p,r~P} lambda_pr/phi(pr) sum_{chi!=chi0 mod pr} conjugate(chi(a)) product_i S_i(chi)`,

where the four `S_i` retain the actual localized factor supports, one retains the HB logarithm, and `|lambda_pr|<=1` allows the parent semiprime/coprimality/fine weights.

A clean sufficient **bare-F4** endpoint theorem is

`Q4=o(P^4/L^3)`.

The physical Route006 logarithm then gives `o(P^4/L^2)`. The optimistic separated diagonal benchmark at the current cutoff is `P^4/L^(14/5)`, so the new theorem needs a genuine quartic/pre-Cauchy saving slightly stronger than

`L^(-1/5)`.

A Route006-safe version must additionally retain

`h=(N-b1b2b3b4)/(pr)`, `mu(h)log h`, `(h,pr)=1`,

and the exact moving endpoint, and directly give the required `o(x/log^2x)` local bound. This is strictly more specialized than a generic semiprime large sieve and is not supplied by the checked literature.

---

## 10. Classification

| Claim | G65 verdict |
|---|---|
| Localized F4 admits exact 2+2 `tau2×tau2` grouping | **verified** |
| Unweighted pair L2-square is only `O(P^2)` | **refuted**; it is `Theta(P^2 log P)` for a standard positive cell |
| Distinguished-log pair L2-square is `Theta(P^2 log^3 P)` | **verified** |
| Prime-pair density gives `1/log^2 P` | **verified** |
| CRT/primewise true-order factors give an additional independent `1/log^2 P` | **refuted / double counting** |
| Generic/separated quadratic LS can beat the true pair diagonal | **refuted as an architecture** |
| Four-factor Holder evades the same multiplicative-energy diagonal | **refuted** |
| Current all-gap special pairing can improve the benchmark at all | **yes, conditionally**: ideal diagonal-sharp scale improves `log^-8/5` to `log^-9/5` physically |
| That ideal improvement closes the parent target | **no**; still short by `log^(1/5)` |
| Such an exact-root diagonal-sharp sparse semiprime quadratic theorem is already published | **not found / not supplied by checked sources** |
| Squarefree q implies squarefree pair variables | **false** |
| Current medium-gap support is Iwaniec small-prime roughness | **false** |
| Iwaniec endpoint crop is naturally canceled by the F4 logarithm | **refuted by exact identity** |
| Partial summation removes the uncropped boundary term | **refuted** |
| Pascadi fixed-q `q^-1/12` closes F4 after outer factors are restored | **refuted** |
| Blomer–Pascadi general fixed-q theorem closes it | **refuted** |
| Pascadi average-over-multiples supplies a free prime-cofactor log | **refuted** |
| Bare F4 AP theorem automatically estimates Route006 | **refuted** |
| Route006 semiprime layer has exact quotient weight `-mu(h)log h` | **verified** |
| A new direct quartic/pre-Cauchy log saving can still change the conclusion | **open; this is the sharp research target** |
| Goldbach conjecture | **open** |

---

## 11. Provenance / reproducibility

Primary local sources audited:

- Iwaniec 2022 PDF SHA-256 `86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.
- Maynard source tar SHA-256 `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.
- Assing–Blomer–Li source tar SHA-256 `F59123EDC1609F9B14A9201619624573C8CBD759439332D5E56438C13BDE05C5`.
- Motohashi 1976 PDF SHA-256 `C07DB13F6AE4750E8FFF4FB7122F2A44374669CA484CAFD1151B4B3E370F096C`.
- Blomer–Pascadi 2026 local source SHA-256 `8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`.
- Pascadi 2511.08445v2 primary arXiv current version checked for Theorem 1.2/7.1 and Corollary 7.9.

Task-local artifacts:

- `TRACE.md`
- `RESULT.md`
- `log_budget_audit.py`
- `log_budget_audit.txt`
- `pair_energy_probe.py`
- `pair_energy_probe.txt`

No Lean/lake command was run. No push was performed.
